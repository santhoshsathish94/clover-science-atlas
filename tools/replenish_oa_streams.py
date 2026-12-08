#!/usr/bin/env python3
"""Continuous Primary-Source Open-Access Stream Replenisher (`arXiv e-print` + `Europe PMC JATS XML`).

Continuously stocks all 12 streams in `/mnt/nvme1/atlas-sources/queue.sqlite3` up to `>= 30`
canonical-verified `ready` papers per stream so the 20-GPU team never runs dry overnight!
"""
from __future__ import annotations

import json
import re
import sqlite3
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path("/opt/clover-atlas/repo")
sys.path.insert(0, str(REPO_ROOT / "tools"))
import harvest_horizon1_k3 as H
import verify_trusted_gate as VG

QUEUE_DB = Path("/mnt/nvme1/atlas-sources/queue.sqlite3")
HEADERS = {"User-Agent": "CloverScienceAtlas/2.1 (mailto:research@cloverframework.com)"}

# Primary-source discovery queries per stream (`arXiv` category/search + `Europe PMC` open-access fulltext JATS XML)
STREAM_SOURCES = {
    "mathematics":       ("arxiv", "cat:math.CO+OR+cat:math.NT+OR+cat:math.AP+OR+cat:math.PR"),
    "computer-science":  ("arxiv", "cat:cs.DS+OR+cat:cs.IT+OR+cat:cs.CC+OR+cat:cs.LG"),
    "physics":           ("arxiv", "cat:quant-ph+OR+cat:cond-mat.supr-con+OR+cat:gr-qc+OR+cat:physics.optics"),
    "materials":         ("arxiv", "cat:cond-mat.mtrl-sci+OR+cat:cond-mat.mes-hall"),
    "engineering":       ("arxiv", "cat:eess.SY+OR+cat:math.OC+OR+cat:physics.flu-dyn"),
    "earth-climate":     ("arxiv", "cat:physics.ao-ph+OR+cat:physics.geo-ph"),
    "economics":         ("arxiv", "cat:econ.EM+OR+cat:econ.TH+OR+cat:cs.GT"),
    "chemistry":         ("arxiv", "cat:physics.chem-ph+OR+cat:cond-mat.soft"),
    "ai-solved-science": ("arxiv", "ti:AlphaFold+OR+ti:AlphaTensor+OR+ti:GNoME+OR+ti:GraphCast+OR+cat:cs.AI"),
    "medicine":          ("epmc",  '(OPEN_ACCESS:Y) AND (IN_EPMC:Y) AND (PUB_TYPE:"Journal Article") AND NOT (PUB_TYPE:"Review") AND ("randomized" OR "mechanism" OR "therapy" OR "clinical trial")'),
    "biology-genetics":  ("epmc",  '(OPEN_ACCESS:Y) AND (IN_EPMC:Y) AND (PUB_TYPE:"Journal Article") AND NOT (PUB_TYPE:"Review") AND ("CRISPR" OR "genome" OR "transcription" OR "single-cell")'),
    "neuroscience":      ("epmc",  '(OPEN_ACCESS:Y) AND (IN_EPMC:Y) AND (PUB_TYPE:"Journal Article") AND NOT (PUB_TYPE:"Review") AND ("cortex" OR "synaptic" OR "neural circuit" OR "hippocampus")'),
}


def _already_known(iid: str) -> bool:
    conn = sqlite3.connect(str(QUEUE_DB))
    r = conn.execute("SELECT 1 FROM tasks WHERE id=?", (iid,)).fetchone()
    conn.close()
    return r is not None


def _verify_and_enqueue(res: dict, stream: str, solved_by: str = "Human") -> bool:
    iid = res["id"]
    spans = res.get("spans") or []
    if len(spans) < 14:
        return False
    cm = VG.fetch_canonical_metadata(iid)
    if not cm.get("fetched") or cm.get("is_retracted"):
        return False
    head = " ".join(str(s.get("text", "")) for s in spans[:5]).lower()
    ct_w = {w for w in VG.WORD_RE.findall(cm["canonical_title"].lower()) if w not in VG.STOPWORDS}
    ab_w = {w for w in VG.WORD_RE.findall(str(cm.get("abstract", "")).lower()) if w not in VG.STOPWORDS}
    hd_w = {w for w in VG.WORD_RE.findall(head) if w not in VG.STOPWORDS}
    hit = max((len(ct_w & hd_w) / max(1, len(ct_w))) if ct_w else 0.0, (len(ab_w & hd_w) / max(1, len(ab_w))) if ab_w else 0.0)
    if hit < 0.40:
        return False
    conn = sqlite3.connect(str(QUEUE_DB))
    conn.execute(
        "INSERT OR IGNORE INTO tasks (id, stream, title, year, solved_by, source_tier, source_url, n_spans, depth, status) VALUES (?,?,?,?,?,?,?,?,0,'ready')",
        (iid, stream, cm["canonical_title"], int(cm["canonical_year"] or 2022), solved_by, res["source_tier"], res["source_url"], len(spans)),
    )
    conn.commit()
    conn.close()
    return True


def replenish_stream(stream: str, target_ready: int = 28, offsets: dict[str, int] = {}) -> int:
    conn = sqlite3.connect(str(QUEUE_DB))
    cur_ready = conn.execute("SELECT COUNT(*) FROM tasks WHERE stream=? AND status='ready'", (stream,)).fetchone()[0]
    conn.close()
    if cur_ready >= target_ready:
        return 0

    need = min(10, target_ready - cur_ready)
    kind, query = STREAM_SOURCES[stream]
    start = offsets.get(stream, 0)
    added = 0

    if kind == "arxiv":
        url = f"http://export.arxiv.org/api/query?search_query={query}&start={start}&max_results=25&sortBy=relevance&sortOrder=descending"
        offsets[stream] = start + 25
        req = urllib.request.Request(url, headers=HEADERS)
        xml_bytes = urllib.request.urlopen(req, timeout=20).read()
        root = ET.fromstring(xml_bytes)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("a:entry", ns):
            if added >= need:
                break
            id_url = entry.findtext("a:id", default="", namespaces=ns).strip()
            m = re.search(r"arxiv\.org/abs/([0-9]{4}\.[0-9]{4,5})", id_url)
            if not m:
                continue
            aid = m.group(1)
            iid = f"ARXIV-{aid}"
            if _already_known(iid):
                continue
            title = re.sub(r"\s+", " ", entry.findtext("a:title", default="", namespaces=ns)).strip()
            if any(bad in title.lower() for bad in ("survey", "review of", "overview of", "tutorial")):
                continue
            pub_y = entry.findtext("a:published", default="2022", namespaces=ns)[:4]
            time.sleep(0.5)
            res = H.harvest_one({
                "id": iid, "stream": stream, "arxiv": aid,
                "year": int(pub_y) if pub_y.isdigit() else 2022,
                "solved_by": "AI+Human" if stream == "ai-solved-science" else "Human",
                "title": title,
            })
            if res and _verify_and_enqueue(res, stream, "AI+Human" if stream == "ai-solved-science" else "Human"):
                added += 1
                print(f"[replenish] +{iid} ({stream}) spans={len(res['spans'])} title={title[:56]}", flush=True)
    else:
        page = (start // 25) + 1
        offsets[stream] = start + 25
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={urllib.parse.quote(query)}&sort=CITED%20desc&pageSize=25&page={page}&format=json"
        req = urllib.request.Request(url, headers=HEADERS)
        data = json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8"))
        for r in data.get("resultList", {}).get("result", []):
            if added >= need:
                break
            pmcid = str(r.get("pmcid") or "").strip()
            if not pmcid.startswith("PMC"):
                continue
            iid = f"PMC-{pmcid[3:]}"
            if _already_known(iid):
                continue
            title = re.sub(r"\s+", " ", str(r.get("title") or "")).strip().rstrip(".")
            if any(bad in title.lower() for bad in ("review", "survey", "guideline", "consensus")):
                continue
            pub_y = str(r.get("pubYear") or "2020")
            time.sleep(0.4)
            res = H.harvest_one({
                "id": iid, "stream": stream, "pmcid": pmcid,
                "year": int(pub_y) if pub_y.isdigit() else 2020,
                "solved_by": "Human", "title": title,
            })
            if res and _verify_and_enqueue(res, stream, "Human"):
                added += 1
                print(f"[replenish] +{iid} ({stream}) spans={len(res['spans'])} title={title[:56]}", flush=True)
    return added


def main() -> None:
    offsets: dict[str, int] = {}
    while True:
        total_added = 0
        for st in sorted(STREAM_SOURCES.keys()):
            try:
                total_added += replenish_stream(st, target_ready=28, offsets=offsets)
            except Exception as exc:
                print(f"[replenish-warn] {st}: {exc}", flush=True)
            time.sleep(1.0)
        if total_added == 0:
            time.sleep(60)
        else:
            time.sleep(10)


if __name__ == "__main__":
    main()
