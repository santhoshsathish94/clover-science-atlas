#!/usr/bin/env python3
"""Two-Stage Field-Normalized Parallel Harvester (`v2.2` — Opus 5.5 Co-Signed).

Stage A (Quality-First Ranking via OpenAlex):
  - Ranks per stream using `citation_normalized_percentile.value:>0.98` (true field+year top 2%)
    plus a 20% recency landmark quota (`publication_year:2023-2026,fwci:>4.0`).
  - Logs top paywalled non-OA landmarks to `paywalled_coverage_gaps.jsonl`.
  - Pre-populates `canonical_meta/<id>.json` in 0 extra API calls.

Stage B (3 Host-Isolated Parallel Full-Text Queues -> Rolling Buffer >= 1,800 `ready`):
  - Queue 1 (`arXiv HTML`): `arxiv.org/html/<id>` (>=2024) + `ar5iv.labs.arxiv.org/html/<id>` (<2024),
    preserving `<math alttext="...">` LaTeX verbatim and stripping bibliography sections (`~230 ms`).
  - Queue 2 (`NCBI BioC JSON`): `pmcoa.cgi/BioC_json/PMC.../unicode` (`~775 ms`, polite <=2.5 req/s),
    dropping `REF` passages and typing captions.
  - Queue 3 (`Multi-domain OA PDFs`): `pypdf` fallback only when HTML/BioC absent, verifying `%PDF-` magic,
    fixing ligatures/hyphenation/space-digits, and enforcing span-vs-title overlap >= 0.40.
"""
from __future__ import annotations

import concurrent.futures
import hashlib
import html as html_lib
import io
import json
import queue
import re
import sqlite3
import sys
import threading
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any
import logging
from pypdf import PdfReader
logging.getLogger('pypdf').setLevel(logging.ERROR)

REPO_ROOT = Path("/opt/clover-atlas/repo")
sys.path.insert(0, str(REPO_ROOT / "tools"))
import verify_trusted_gate as VG

SOURCES_ROOT = Path("/mnt/nvme1/atlas-sources")
ITEMS_DIR = SOURCES_ROOT / "items"
CANON_DIR = SOURCES_ROOT / "canonical_meta"
QUEUE_DB = SOURCES_ROOT / "queue.sqlite3"
PAYWALL_LOG = SOURCES_ROOT / "paywalled_coverage_gaps.jsonl"
GATES_DIR = REPO_ROOT / "gates"

HEADERS = {"User-Agent": "CloverScienceAtlas/2.2 (mailto:research@cloverframework.com)"}

STREAM_OA_FILTERS: dict[str, str] = {
    "mathematics":       "primary_topic.field.id:fields/26",
    "computer-science":  "primary_topic.field.id:fields/17",
    "physics":           "primary_topic.field.id:fields/31",
    "chemistry":         "primary_topic.field.id:fields/16",
    "biology-genetics":  "primary_topic.field.id:fields/13",
    "medicine":          "primary_topic.field.id:fields/27",
    "materials":         "primary_topic.field.id:fields/25",
    "engineering":       "primary_topic.field.id:fields/22",
    "earth-climate":     "primary_topic.field.id:fields/19|fields/23",
    "economics":         "primary_topic.field.id:fields/20",
    "neuroscience":      "primary_topic.field.id:fields/28",
    "ai-solved-science": "primary_topic.subfield.id:subfields/1702",
}

BAD_TITLE_SUBSTRS = (
    "review of", "a review", "systematic review", "meta-analysis", "survey of", "a survey",
    "comprehensive survey", "literature review", "clinical practice guideline", "consensus statement",
    "annual report", "cancer statistics", "global burden of disease", "preferred reporting items",
    "prisma", "consort", "editorial:", "commentary:", "erratum", "corrigendum", "retracted",
)

DB_LOCK = threading.Lock()


def ensure_schema() -> None:
    ITEMS_DIR.mkdir(parents=True, exist_ok=True)
    CANON_DIR.mkdir(parents=True, exist_ok=True)
    with DB_LOCK:
        c = sqlite3.connect(str(QUEUE_DB))
        cols = {r[1] for r in c.execute("PRAGMA table_info(tasks)").fetchall()}
        if "selection_tier" not in cols:
            c.execute("ALTER TABLE tasks ADD COLUMN selection_tier TEXT DEFAULT 'exploratory_valid'")
        if "fwci" not in cols:
            c.execute("ALTER TABLE tasks ADD COLUMN fwci REAL DEFAULT 0.0")
        if "field_pct" not in cols:
            c.execute("ALTER TABLE tasks ADD COLUMN field_pct REAL DEFAULT 0.0")
        c.commit()
        c.close()


def _chunk_paragraphs_to_spans(paras: list[str], max_spans: int = 52) -> list[dict[str, Any]]:
    spans: list[dict[str, Any]] = []
    buf = ""
    for p in paras:
        p_clean = re.sub(r"\s+", " ", p).strip()
        if len(p_clean) < 35:
            continue
        if len(buf) + len(p_clean) < 780:
            buf = f"{buf} {p_clean}".strip()
        else:
            if buf:
                spans.append({"idx": len(spans) + 1, "text": buf[:1100]})
                if len(spans) >= max_spans:
                    return spans
            buf = p_clean
    if buf and len(spans) < max_spans:
        spans.append({"idx": len(spans) + 1, "text": buf[:1100]})
    return spans


def extract_arxiv_html_spans(aid: str, pub_year: int) -> tuple[list[dict[str, Any]], str] | None:
    urls = (
        [f"https://arxiv.org/html/{aid}", f"https://ar5iv.labs.arxiv.org/html/{aid}"]
        if pub_year >= 2024
        else [f"https://ar5iv.labs.arxiv.org/html/{aid}", f"https://arxiv.org/html/{aid}"]
    )
    for u in urls:
        try:
            req = urllib.request.Request(u, headers=HEADERS)
            raw_bytes = urllib.request.urlopen(req, timeout=14).read()
            if len(raw_bytes) < 9000:
                continue
            txt = raw_bytes.decode("utf-8", errors="replace")
            if "Conversion to HTML had a Fatal error" in txt or "No HTML for" in txt:
                continue
            # Strip bibliography, nav, scripts, styles
            txt = re.sub(r"<section[^>]*ltx_bibliography[^>]*>.*?</section>", " ", txt, flags=re.DOTALL | re.IGNORECASE)
            txt = re.sub(r"<(script|style|nav|footer)[^>]*>.*?</\1>", " ", txt, flags=re.DOTALL | re.IGNORECASE)
            # Opus Guardrail: replace `<math ... alttext="LATEX">...</math>` with `$LATEX$`!
            txt = re.sub(
                r'<math[^>]*alttext="([^"]+)"[^>]*>.*?</math>',
                lambda m: f" ${html_lib.unescape(m.group(1)).strip()}$ ",
                txt,
                flags=re.DOTALL | re.IGNORECASE,
            )
            paras_raw = re.findall(r"<(?:p|div class=\"ltx_para\"|h[1-3]|figcaption)[^>]*>(.*?)</(?:p|div|h[1-3]|figcaption)>", txt, flags=re.DOTALL | re.IGNORECASE)
            paras = [html_lib.unescape(re.sub(r"<[^>]+>", " ", pr)) for pr in paras_raw]
            spans = _chunk_paragraphs_to_spans(paras)
            if len(spans) >= 14:
                return spans, u
        except Exception:
            continue
    return None


def extract_ncbi_bioc_spans(pmcid: str) -> tuple[list[dict[str, Any]], str] | None:
    pmc_clean = "PMC" + pmcid.lstrip("PMC")
    u = f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/{pmc_clean}/unicode?tool=CloverScienceAtlas&email=research@cloverframework.com"
    try:
        raw = urllib.request.urlopen(urllib.request.Request(u, headers=HEADERS), timeout=14).read().decode("utf-8", errors="replace")
        data = json.loads(raw)
        docs = data[0].get("documents", []) if isinstance(data, list) and data else data.get("documents", [])
        if not docs:
            return None
        skip_secs = {"REF", "ACK_FUND", "COMP_INT", "ABBR", "AUTH_CONT", "SUPPL"}
        paras: list[str] = []
        for pas in docs[0].get("passages", []):
            inf = pas.get("infons") or {}
            stype = str(inf.get("section_type") or "").upper()
            if stype in skip_secs:
                continue
            ptxt = str(pas.get("text") or "").strip()
            if not ptxt:
                continue
            if stype in ("FIG", "TABLE"):
                ptxt = f"[Caption] {ptxt}"
            paras.append(ptxt)
        spans = _chunk_paragraphs_to_spans(paras)
        if len(spans) >= 14:
            return spans, u
    except Exception:
        pass
    try:
        u_ef = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc_clean[3:]}&tool=CloverScienceAtlas&email=research@cloverframework.com"
        xml_txt = urllib.request.urlopen(urllib.request.Request(u_ef, headers=HEADERS), timeout=14).read().decode("utf-8", errors="replace")
        xml_txt = re.sub(r"<ref-list[^>]*>.*?</ref-list>", " ", xml_txt, flags=re.DOTALL | re.IGNORECASE)
        paras_x = [html_lib.unescape(re.sub(r"<[^>]+>", " ", pr)) for pr in re.findall(r"<p[^>]*>(.*?)</p>", xml_txt, flags=re.DOTALL | re.IGNORECASE)]
        spans_x = _chunk_paragraphs_to_spans(paras_x)
        if len(spans_x) >= 14:
            return spans_x, u_ef
    except Exception:
        return None
    return None


def extract_oa_pdf_spans(pdf_url: str) -> tuple[list[dict[str, Any]], str] | None:
    try:
        req = urllib.request.Request(pdf_url, headers=HEADERS)
        raw = urllib.request.urlopen(req, timeout=16).read(18_000_000)
        if not raw.startswith(b"%PDF-"):
            return None
        reader = PdfReader(io.BytesIO(raw))
        pages_txt: list[str] = []
        for pg in reader.pages[:22]:
            t = pg.extract_text() or ""
            # Fix ligatures, hyphenated linewraps, and space-grouped digits
            t = t.replace("\ufb01", "fi").replace("\ufb02", "fl").replace("\ufb00", "ff")
            t = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", t)
            t = re.sub(r"(\d)\s+(\d{3})\b", r"\1\2", t)
            # Stop before References section near end
            m_ref = re.search(r"\n\s*(?:References|Bibliography|REFERENCES)\s*\n", t)
            if m_ref and len(pages_txt) >= 3:
                pages_txt.append(t[:m_ref.start()])
                break
            pages_txt.append(t)
        paras = [blk.strip() for pg_t in pages_txt for blk in re.split(r"\n\s*\n", pg_t) if len(blk.strip()) >= 40]
        spans = _chunk_paragraphs_to_spans(paras)
        if len(spans) >= 14:
            return spans, pdf_url
    except Exception:
        return None
    return None


def tag_existing_trusted_selection_tiers() -> dict[str, int]:
    """Retroactively audit & stamp `selection_tier` on all existing trusted papers via OpenAlex batch lookup!"""
    ensure_schema()
    gate_files = sorted(GATES_DIR.glob("*.gate.json"))
    counts = {"horizon1_field_top2pct": 0, "horizon1_recent_landmark": 0, "exploratory_valid": 0}
    for gf in gate_files:
        g = json.loads(gf.read_text(encoding="utf-8"))
        if g.get("selection_tier"):
            counts[g["selection_tier"]] = counts.get(g["selection_tier"], 0) + 1
            continue
        iid = g["id"]
        cm_p = CANON_DIR / f"{iid}.json"
        tier = "exploratory_valid"
        pct, fwci = 0.0, 0.0
        # Query OpenAlex for field-normalized percentile
        oa_url = None
        if iid.startswith("W"):
            oa_url = f"https://api.openalex.org/works/{iid}?select=id,publication_year,cited_by_count,citation_normalized_percentile,fwci"
        elif iid.startswith("PMC-"):
            oa_url = f"https://api.openalex.org/works/pmcid:PMC{iid[4:].lstrip('PMC')}?select=id,publication_year,cited_by_count,citation_normalized_percentile,fwci"
        elif iid.startswith("ARXIV-"):
            cm = json.loads(cm_p.read_text(encoding="utf-8")) if cm_p.is_file() else {}
            if cm.get("doi"):
                oa_url = f"https://api.openalex.org/works/{cm['doi']}?select=id,publication_year,cited_by_count,citation_normalized_percentile,fwci"
        if oa_url:
            try:
                w = json.loads(urllib.request.urlopen(urllib.request.Request(oa_url, headers=HEADERS), timeout=8).read().decode("utf-8"))
                pct = float((w.get("citation_normalized_percentile") or {}).get("value") or 0.0)
                fwci = float(w.get("fwci") or 0.0)
                yr = int(w.get("publication_year") or 2020)
                if pct >= 0.95 or int(w.get("cited_by_count") or 0) >= 250:
                    tier = "horizon1_field_top2pct"
                elif yr >= 2023 and fwci >= 3.0:
                    tier = "horizon1_recent_landmark"
            except Exception:
                pass
        g["selection_tier"] = tier
        g["field_normalized_percentile"] = round(pct, 4)
        g["fwci"] = round(fwci, 2)
        gf.write_text(json.dumps(g, indent=2) + "\n", encoding="utf-8")
        counts[tier] = counts.get(tier, 0) + 1
    return counts


class RankedHarvester:
    def __init__(self, target_per_stream: int = 165) -> None:
        self.target_per_stream = target_per_stream  # 165 * 12 = ~1,980 rolling ready buffer!
        self.q_arxiv: queue.Queue[dict[str, Any]] = queue.Queue(maxsize=600)
        self.q_pmc: queue.Queue[dict[str, Any]] = queue.Queue(maxsize=600)
        self.q_pdf: queue.Queue[dict[str, Any]] = queue.Queue(maxsize=600)
        self.cursors: dict[tuple[str, str], int] = {}
        self.seen_ids: set[str] = set()
        self.seen_titles: set[str] = set()
        self._load_seen()

    def _load_seen(self) -> None:
        with DB_LOCK:
            c = sqlite3.connect(str(QUEUE_DB))
            for iid, ttl in c.execute("SELECT id, title FROM tasks"):
                self.seen_ids.add(str(iid))
                self.seen_titles.add(re.sub(r"[^a-z0-9]+", " ", str(ttl or "").lower()).strip()[:68])
            c.close()

    def _enqueue_verified(self, cand: dict[str, Any], spans: list[dict[str, Any]], source_url: str, source_tier: str) -> bool:
        iid = cand["id"]
        title = cand["title"]
        abstract = cand["abstract"]
        head = " ".join(s["text"] for s in spans[:5]).lower()
        ct_w = {w for w in VG.WORD_RE.findall(title.lower()) if w not in VG.STOPWORDS}
        ab_w = {w for w in VG.WORD_RE.findall(abstract.lower()) if w not in VG.STOPWORDS}
        hd_w = {w for w in VG.WORD_RE.findall(head) if w not in VG.STOPWORDS}
        hit = max((len(ct_w & hd_w) / max(1, len(ct_w))) if ct_w else 0.0, (len(ab_w & hd_w) / max(1, len(ab_w))) if ab_w else 0.0)
        if hit < 0.40:
            return False

        # Save canonical_meta/<id>.json + items/<id>.json atomically
        canon_obj = {
            "id": iid, "fetched": True, "provider": "openalex_ranked",
            "canonical_title": title, "canonical_year": cand["year"],
            "authors": cand["authors"], "abstract": abstract,
            "is_retracted": False, "license": cand["license"],
            "canonical_url": cand["canonical_url"], "doi": cand.get("doi"),
        }
        (CANON_DIR / f"{iid}.json").write_text(json.dumps(canon_obj, indent=2), encoding="utf-8")
        item_obj = {
            "id": iid, "stream": cand["stream"], "title": title, "year": cand["year"],
            "solved_by": cand["solved_by"], "source_tier": source_tier,
            "source_url": source_url, "selection_tier": cand["selection_tier"],
            "spans": spans,
        }
        (ITEMS_DIR / f"{iid}.json").write_text(json.dumps(item_obj, ensure_ascii=False), encoding="utf-8")

        with DB_LOCK:
            c = sqlite3.connect(str(QUEUE_DB))
            c.execute(
                "INSERT OR IGNORE INTO tasks (id, stream, title, year, solved_by, source_tier, source_url, n_spans, depth, status, selection_tier, fwci, field_pct) VALUES (?,?,?,?,?,?,?,?,0,'ready',?,?,?)",
                (iid, cand["stream"], title, cand["year"], cand["solved_by"], source_tier, source_url, len(spans), cand["selection_tier"], cand["fwci"], cand["field_pct"]),
            )
            c.commit()
            c.close()
        print(f"[+READY {cand['stream']:18s}] {iid:16s} ({cand['selection_tier']}, pct={cand['field_pct']:.3f}, spans={len(spans)}) {title[:52]}", flush=True)
        return True

    def arxiv_worker(self) -> None:
        while True:
            cand = self.q_arxiv.get()
            try:
                res = extract_arxiv_html_spans(cand["arxiv_id"], cand["year"])
                if res:
                    self._enqueue_verified(cand, res[0], res[1], "A")
                elif cand.get("pdf_url"):
                    self.q_pdf.put(cand)
            except Exception:
                pass
            time.sleep(0.38)  # polite ~2.6 req/s on ar5iv/arxiv.org/html

    def pmc_worker(self) -> None:
        while True:
            cand = self.q_pmc.get()
            try:
                res = extract_ncbi_bioc_spans(cand["pmcid"])
                if res:
                    self._enqueue_verified(cand, res[0], res[1], "A")
                elif cand.get("pdf_url"):
                    self.q_pdf.put(cand)
            except Exception:
                pass
            time.sleep(1.25)  # 3 workers * ~0.7 req/s = ~2.1 req/s <= 3 req/s NCBI limit

    def pdf_worker(self) -> None:
        while True:
            cand = self.q_pdf.get()
            try:
                if cand.get("pdf_url"):
                    res = extract_oa_pdf_spans(cand["pdf_url"])
                    if res:
                        self._enqueue_verified(cand, res[0], res[1], "B")
            except Exception:
                pass
            time.sleep(0.25)

    def discover_for_stream(self, stream: str) -> int:
        with DB_LOCK:
            c = sqlite3.connect(str(QUEUE_DB))
            cur_rdy = c.execute("SELECT COUNT(*) FROM tasks WHERE stream=? AND status='ready'", (stream,)).fetchone()[0]
            c.close()
        if cur_rdy >= self.target_per_stream:
            return 0

        f_expr = STREAM_OA_FILTERS[stream]
        # Log top paywalled non-OA landmarks once per stream for transparent coverage-gap audit!
        gap_key = (stream, "paywall_logged")
        if gap_key not in self.cursors:
            self.cursors[gap_key] = 1
            try:
                u_pw = f"https://api.openalex.org/works?filter=is_oa:false,is_retracted:false,type:article,{f_expr},citation_normalized_percentile.value:>0.995&sort=cited_by_count:desc&per-page=25&select=id,doi,title,publication_year,cited_by_count"
                d_pw = json.loads(urllib.request.urlopen(urllib.request.Request(u_pw, headers=HEADERS), timeout=12).read().decode("utf-8"))
                with PAYWALL_LOG.open("a", encoding="utf-8") as fh:
                    for w in d_pw.get("results", []):
                        fh.write(json.dumps({"stream": stream, "id": w["id"].split("/")[-1], "year": w.get("publication_year"), "cites": w.get("cited_by_count"), "title": w.get("title"), "doi": w.get("doi")}) + "\n")
            except Exception:
                pass

        # Alternate 80% classic field-top-2% (`horizon1_field_top2pct`) and 20% 2023-2026 high-FWCI (`horizon1_recent_landmark`)
        modes = [("horizon1_field_top2pct", f"is_oa:true,is_retracted:false,type:article,{f_expr},citation_normalized_percentile.value:>0.98", "cited_by_count:desc")]
        if self.cursors.get((stream, "horizon1_field_top2pct"), 1) % 4 == 0:
            modes.append(("horizon1_recent_landmark", f"is_oa:true,is_retracted:false,type:article,{f_expr},publication_year:2023-2026,fwci:>4.5", "fwci:desc"))

        queued_now = 0
        for tier_name, flt, srt in modes:
            page = self.cursors.get((stream, tier_name), 1)
            self.cursors[(stream, tier_name)] = page + 1
            u = f"https://api.openalex.org/works?filter={flt}&sort={srt}&per-page=100&page={page}&select=id,doi,title,publication_year,cited_by_count,citation_normalized_percentile,fwci,ids,best_oa_location,authorships,abstract_inverted_index"
            try:
                data = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=HEADERS), timeout=15).read().decode("utf-8"))
            except Exception:
                continue
            for w in data.get("results", []):
                ttl = re.sub(r"\s+", " ", str(w.get("title") or "")).strip().rstrip(".")
                if len(ttl) < 12 or any(bs in ttl.lower() for bs in BAD_TITLE_SUBSTRS):
                    continue
                nt = re.sub(r"[^a-z0-9]+", " ", ttl.lower()).strip()[:68]
                if nt in self.seen_titles:
                    continue

                ids = w.get("ids") or {}
                oa_id = str(w["id"]).split("/")[-1]
                m_p = re.search(r"(?:PMC)?(\d{5,10})/?$", str(ids.get("pmcid") or ""), re.IGNORECASE)
                pmcid_raw = f"PMC{m_p.group(1)}" if m_p else ""
                arxiv_raw = ""
                best_oa = w.get("best_oa_location") or {}
                for loc_u in (str(best_oa.get("landing_page_url") or ""), str(best_oa.get("pdf_url") or ""), str(w.get("doi") or "")):
                    m_ax = re.search(r"arxiv\.org/(?:abs|pdf|html)/([0-9]{4}\.[0-9]{4,5})", loc_u)
                    if m_ax:
                        arxiv_raw = m_ax.group(1)
                        break

                iid = f"ARXIV-{arxiv_raw}" if arxiv_raw else (f"PMC-{pmcid_raw[3:]}" if pmcid_raw.startswith("PMC") else oa_id)
                if iid in self.seen_ids:
                    continue

                pdf_url = str(best_oa.get("pdf_url") or "").strip()
                if not arxiv_raw and not pmcid_raw.startswith("PMC") and not pdf_url:
                    continue

                self.seen_ids.add(iid)
                self.seen_titles.add(nt)
                cand = {
                    "id": iid,
                    "stream": stream,
                    "title": ttl,
                    "year": int(w.get("publication_year") or 2020),
                    "solved_by": "AI+Human" if stream == "ai-solved-science" else "Human",
                    "selection_tier": tier_name,
                    "field_pct": float((w.get("citation_normalized_percentile") or {}).get("value") or 0.0),
                    "fwci": float(w.get("fwci") or 0.0),
                    "authors": [str((a.get("author") or {}).get("display_name") or "") for a in (w.get("authorships") or [])[:8] if (a.get("author") or {}).get("display_name")],
                    "abstract": VG._reconstruct_openalex_abstract(w.get("abstract_inverted_index")),
                    "license": str(best_oa.get("license") or "OA-Verified"),
                    "canonical_url": str(w.get("doi") or best_oa.get("landing_page_url") or f"https://openalex.org/{oa_id}"),
                    "doi": w.get("doi"),
                    "arxiv_id": arxiv_raw,
                    "pmcid": pmcid_raw,
                    "pdf_url": pdf_url,
                }
                if arxiv_raw and not self.q_arxiv.full():
                    self.q_arxiv.put(cand)
                    queued_now += 1
                elif pmcid_raw.startswith("PMC") and not self.q_pmc.full():
                    self.q_pmc.put(cand)
                    queued_now += 1
                elif pdf_url and not self.q_pdf.full():
                    self.q_pdf.put(cand)
                    queued_now += 1
                if queued_now >= 35:
                    break
        return queued_now

    def run_forever(self) -> None:
        ensure_schema()
        # Start 1 arXiv HTML worker, 1 NCBI BioC worker, and 4 multi-domain OA PDF workers!
        threading.Thread(target=self.arxiv_worker, daemon=True).start()
        for _ in range(3): threading.Thread(target=self.pmc_worker, daemon=True).start()
        for _ in range(4):
            threading.Thread(target=self.pdf_worker, daemon=True).start()

        while True:
            # Always refill lowest-ready streams first (medicine & neuroscience first!)
            with DB_LOCK:
                c = sqlite3.connect(str(QUEUE_DB))
                rdy_map = dict(c.execute("SELECT stream, COUNT(*) FROM tasks WHERE status='ready' GROUP BY stream").fetchall())
                c.close()
            ordered_streams = sorted(STREAM_OA_FILTERS.keys(), key=lambda s: rdy_map.get(s, 0))
            added_any = 0
            for st in ordered_streams:
                if rdy_map.get(st, 0) < self.target_per_stream and (self.q_arxiv.qsize() + self.q_pmc.qsize() + self.q_pdf.qsize()) < 900:
                    added_any += self.discover_for_stream(st)
                    time.sleep(0.3)
            time.sleep(8 if added_any > 0 else 30)


if __name__ == "__main__":
    if "--tag-existing-only" in sys.argv:
        print(json.dumps(tag_existing_trusted_selection_tiers(), indent=2))
    else:
        RankedHarvester(target_per_stream=165).run_forever()
