#!/usr/bin/env python3
"""4-Pillar Trusted Knowledge Graph Gate (`Identity`, `Original Source`, `Findings`, `Explanation`).

Produces `gates/<id>.gate.json` sealing `(md_sha256, source_sha256)`. Any later edit to the
Markdown file changes `md_sha256` and invalidates the gate seal automatically.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import urllib.parse
import threading
import time
import urllib.request

_API_LOCK = threading.Lock()
_LAST_ARXIV_TS = 0.0
import xml.etree.ElementTree as ET
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))
from verify_distillation_0b import SCHEMA, SPAN_RE, DERIVED_RE, WORD_RE, STOPWORDS, parse_markdown_frontmatter, verify_distilled_markdown

SOURCES_DIR = Path("/mnt/nvme1/atlas-sources/items")
CANON_META_DIR = Path("/mnt/nvme1/atlas-sources/canonical_meta")
GATES_DIR = REPO_ROOT / "gates"
PY_BIN = "/opt/clover-atlas/venv/bin/python"

CODE_BLOCK_RE = re.compile(r"```python\s*\n(#\s*\[d:[a-zA-Z0-9_-]+\][^\n]*\n.*?)```", re.DOTALL)
NUM_RE = re.compile(r"(?<![a-zA-Z0-9_:])(\d+\.\d+|\d{4,})(?![a-zA-Z0-9_])")


def _norm_title(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(s or "").lower()).strip()


def title_similarity(a: str, b: str) -> float:
    na, nb = _norm_title(a), _norm_title(b)
    if not na or not nb:
        return 0.0
    seq = SequenceMatcher(None, na, nb).ratio()
    ta = {w for w in na.split() if len(w) >= 3}
    tb = {w for w in nb.split() if len(w) >= 3}
    jacc = (len(ta & tb) / max(1, len(ta | tb))) if (ta and tb) else 0.0
    return max(seq, jacc)


def slugify_title(year: int, title: str, item_id: str) -> str:
    clean = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:68].rstrip("-")
    return f"{year}-{clean}-{item_id.lower()}.md"


def _reconstruct_openalex_abstract(inv: dict[str, list[int]] | None) -> str:
    if not isinstance(inv, dict) or not inv:
        return ""
    pos_to_w: dict[int, str] = {}
    for w, positions in inv.items():
        for p in positions:
            pos_to_w[int(p)] = w
    return " ".join(pos_to_w[k] for k in sorted(pos_to_w))


def _fetch_canonical_uncached(item_id: str, force: bool = False) -> dict[str, Any]:
    CANON_META_DIR.mkdir(parents=True, exist_ok=True)
    cache_p = CANON_META_DIR / f"{item_id}.json"
    if cache_p.is_file() and not force:
        return json.loads(cache_p.read_text(encoding="utf-8"))

    headers = {"User-Agent": "CloverScienceAtlas/2.1 (mailto:research@cloverframework.com)"}
    out: dict[str, Any] = {"id": item_id, "fetched": False}

    if item_id.startswith("ARXIV-"):
        aid = item_id[len("ARXIV-"):]
        url = f"http://export.arxiv.org/api/query?id_list={urllib.parse.quote(aid)}"
        req = urllib.request.Request(url, headers=headers)
        xml_bytes = urllib.request.urlopen(req, timeout=15).read()
        root = ET.fromstring(xml_bytes)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        entry = root.find("a:entry", ns)
        if entry is not None and entry.findtext("a:title", default="", namespaces=ns).strip():
            title = re.sub(r"\s+", " ", entry.findtext("a:title", default="", namespaces=ns)).strip()
            summary = re.sub(r"\s+", " ", entry.findtext("a:summary", default="", namespaces=ns)).strip()
            pub = entry.findtext("a:published", default="", namespaces=ns)[:4]
            authors = [au.findtext("a:name", default="", namespaces=ns).strip() for au in entry.findall("a:author", ns)]
            out = {
                "id": item_id,
                "fetched": True,
                "provider": "arxiv_atom",
                "canonical_title": title,
                "canonical_year": int(pub) if pub.isdigit() else None,
                "authors": authors,
                "abstract": summary,
                "is_retracted": False,
                "license": "arXiv-OA",
                "canonical_url": f"https://arxiv.org/abs/{aid}",
            }
    elif item_id.startswith("PMC-"):
        pmcid = "PMC" + item_id[len("PMC-"):].lstrip("PMC")
        url = f"https://api.openalex.org/works/pmcid:{pmcid}"
        req = urllib.request.Request(url, headers=headers)
        w = json.loads(urllib.request.urlopen(req, timeout=15).read().decode("utf-8"))
        best_oa = w.get("best_oa_location") or w.get("primary_location") or {}
        out = {
            "id": item_id,
            "fetched": True,
            "provider": "openalex_pmcid",
            "canonical_title": re.sub(r"\s+", " ", str(w.get("title") or w.get("display_name") or "")).strip().rstrip("."),
            "canonical_year": w.get("publication_year"),
            "authors": [
                str((a.get("author") or {}).get("display_name") or "").strip()
                for a in (w.get("authorships") or [])
                if (a.get("author") or {}).get("display_name")
            ],
            "abstract": _reconstruct_openalex_abstract(w.get("abstract_inverted_index")),
            "is_retracted": bool(w.get("is_retracted")),
            "license": str(best_oa.get("license") or "CC-OA-PMC"),
            "canonical_url": str(w.get("doi") or f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/"),
            "doi": w.get("doi"),
        }
    elif item_id.startswith("W"):
        url = f"https://api.openalex.org/works/{item_id}"
        req = urllib.request.Request(url, headers=headers)
        w = json.loads(urllib.request.urlopen(req, timeout=15).read().decode("utf-8"))
        best_oa = w.get("best_oa_location") or w.get("primary_location") or {}
        out = {
            "id": item_id,
            "fetched": True,
            "provider": "openalex",
            "canonical_title": re.sub(r"\s+", " ", str(w.get("title") or w.get("display_name") or "")).strip(),
            "canonical_year": w.get("publication_year"),
            "authors": [
                str((a.get("author") or {}).get("display_name") or "").strip()
                for a in (w.get("authorships") or [])
                if (a.get("author") or {}).get("display_name")
            ],
            "abstract": _reconstruct_openalex_abstract(w.get("abstract_inverted_index")),
            "is_retracted": bool(w.get("is_retracted")),
            "license": str(best_oa.get("license") or "OA-Verified"),
            "canonical_url": str(w.get("doi") or best_oa.get("landing_page_url") or f"https://openalex.org/{item_id}"),
            "doi": w.get("doi"),
        }

    if out.get("fetched"):
        cache_p.write_text(json.dumps(out, indent=2), encoding="utf-8")
    return out


def compute_source_sha256(source_obj: dict[str, Any]) -> str:
    joined = "\n".join(str(s.get("text") or "") for s in (source_obj.get("spans") or []))
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()


def run_derived_python_checks(body: str) -> tuple[bool, list[str], int]:
    derived_tags = sorted(set(DERIVED_RE.findall(body)))
    blocks = CODE_BLOCK_RE.findall(body)
    errors: list[str] = []
    if derived_tags and not blocks:
        return False, [f"derived_tags_missing_executable_code_block:{derived_tags}"], 0
    passed = 0
    for code in blocks:
        try:
            proc = subprocess.run(
                [PY_BIN, "-c", code],
                capture_output=True,
                text=True,
                timeout=8,
                env={"PATH": "/usr/bin:/bin", "PYTHONPATH": ""},
            )
            if proc.returncode != 0:
                errors.append(f"derived_python_check_failed:{(proc.stderr or proc.stdout).strip()[:200]}")
            else:
                passed += 1
        except Exception as exc:
            errors.append(f"derived_python_check_exception:{exc}")
    return (len(errors) == 0), errors, passed


def verify_four_pillars(
    md_path: Path,
    source_json_path: Path | None = None,
    triage_result: dict[str, Any] | None = None,
    auditor_result: dict[str, Any] | None = None,
    critic_result: dict[str, Any] | None = None,
    write_seal: bool = True,
) -> dict[str, Any]:
    raw_bytes = md_path.read_bytes()
    md_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    md_text = raw_bytes.decode("utf-8", errors="replace")

    pillars = {
        "identity_verified": False,
        "source_verified": False,
        "findings_verified": False,
        "explanation_verified": False,
    }
    errors: list[str] = []

    try:
        meta, body = parse_markdown_frontmatter(md_text)
    except Exception as exc:
        return {"passed": False, "pillars": pillars, "errors": [f"frontmatter_parse:{exc}"], "md_sha256": md_sha256}

    item_id = str(meta.get("id") or "").strip()
    src_path = source_json_path or (SOURCES_DIR / f"{item_id}.json")
    if not src_path.is_file():
        return {"passed": False, "pillars": pillars, "errors": [f"missing_source_json:{src_path}"], "md_sha256": md_sha256}

    source_obj = json.loads(src_path.read_text(encoding="utf-8"))
    spans = source_obj.get("spans") or []
    actual_src_sha = compute_source_sha256(source_obj)

    # --- PILLAR 1: IDENTITY VERIFIED ---
    p1_errs: list[str] = []
    try:
        canon = fetch_canonical_metadata(item_id)
    except Exception as exc:
        canon = {"fetched": False, "error": str(exc)}

    if not canon.get("fetched"):
        p1_errs.append(f"canonical_lookup_failed:{item_id}")
    else:
        if canon.get("is_retracted"):
            p1_errs.append("paper_is_retracted")
        # Extraordinary-Claim Guard (Opus Turn-12): unrefereed preprints claiming P=NP / NP-complete poly-time / Millennium proofs require peer-reviewed DOI!
        if re.search(r"\bpolynomial[- ]time\b.*\b(?:3-color|3-sat|np-complete|traveling salesman)|\bpolynomial\s+3-colorability\b|\bp\s*=\s*np\b|\bproof of the riemann hypothesis\b|\bproof of (?:the )?collatz\b", str(canon.get("canonical_title") or ""), re.IGNORECASE):
            if not (canon.get("doi") and "arxiv" not in str(canon.get("doi")).lower()):
                p1_errs.append("unrefereed_extraordinary_claim_requires_peer_reviewed_verification")
        tsim = title_similarity(str(meta.get("title") or ""), str(canon.get("canonical_title") or ""))
        if tsim < 0.90:
            p1_errs.append(f"title_mismatch_vs_canonical:{tsim:.2f}<0.90 ('{meta.get('title')}' vs '{canon.get('canonical_title')}')")
        cy = canon.get("canonical_year")
        my = meta.get("year")
        if cy and isinstance(my, int) and abs(my - int(cy)) > 1:
            p1_errs.append(f"year_mismatch:{my}!={cy}")
        # Verify the actual full-text spans [s:001..s:005] belong to THIS canonical paper!
        head_text = " ".join(str(s.get("text") or "") for s in spans[:5]).lower()
        ct_words = {w for w in WORD_RE.findall(str(canon.get("canonical_title") or "").lower()) if w not in STOPWORDS}
        ab_words = {w for w in WORD_RE.findall(str(canon.get("abstract") or "").lower()) if w not in STOPWORDS}
        head_words = {w for w in WORD_RE.findall(head_text) if w not in STOPWORDS}
        title_hit = (len(ct_words & head_words) / max(1, len(ct_words))) if ct_words else 0.0
        abs_hit = (len(ab_words & head_words) / max(1, len(ab_words))) if ab_words else 0.0
        if max(title_hit, abs_hit) < 0.40:
            p1_errs.append(f"fulltext_spans_mismatch_canonical_paper:title_hit={title_hit:.2f},abs_hit={abs_hit:.2f}")
        if not md_path.name.startswith(f"{my}-"):
            p1_errs.append(f"filename_year_prefix_mismatch:{md_path.name}")

    pillars["identity_verified"] = (len(p1_errs) == 0)
    errors.extend(p1_errs)

    # --- PILLAR 2: ORIGINAL SOURCE VERIFIED ---
    p2_errs: list[str] = []
    if len(spans) < 8:
        p2_errs.append(f"too_few_primary_spans:{len(spans)}<8")
    if str(meta.get("source_sha256") or "") != actual_src_sha:
        p2_errs.append("source_sha256_mismatch")
    if not str(meta.get("license") or "").strip():
        p2_errs.append("missing_license")
    span_map = {int(s["idx"]): str(s["text"]) for s in spans if "idx" in s and "text" in s}
    for m in SPAN_RE.finditer(md_text):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        for k in range(a, min(b, a + 10) + 1):
            if k not in span_map:
                p2_errs.append(f"unresolved_span_id:s:{k:03d}")
    pillars["source_verified"] = (len(p2_errs) == 0)
    errors.extend(p2_errs)

    # --- PILLAR 3: FINDINGS VERIFIED ---
    p3_errs: list[str] = []
    if triage_result is not None:
        if not triage_result.get("accept", False):
            p3_errs.append("triage_rejected")
        if triage_result.get("contribution_type") in SCHEMA["rejected_contribution_types"]:
            p3_errs.append(f"rejected_contribution_type:{triage_result.get('contribution_type')}")
    # Check quantitative numbers in [s:NNN] lines appear in the primary source spans (unless line also tagged [d:])
    all_spans_norm = re.sub(r"(\d)\s+(\d{3})\b", r"\1\2", " ".join(span_map.values()).replace(",", "")).lower()
    for line in body.splitlines():
        s_matches = list(SPAN_RE.finditer(line))
        if not s_matches or DERIVED_RE.search(line):
            continue
        for nm in NUM_RE.finditer(line.replace(",", "")):
            val = nm.group(1)
            if val in ("0.0", "1.0", "2.0", "0.5", "1000", "2000") or val.startswith("00"):
                continue
            if val.isdigit() and 1850 <= int(val) <= 2035:
                continue
            # Also check k-shorthand e.g. 50000 <-> 50k
            k_short = f"{int(val)//1000}k" if (val.isdigit() and int(val) >= 1000 and int(val) % 1000 == 0) else None
            no_lead_zero = val[1:] if val.startswith("0.") else val
            if (val not in all_spans_norm) and (no_lead_zero not in all_spans_norm) and (val.rstrip("0").rstrip(".") not in all_spans_norm) and (not k_short or k_short not in all_spans_norm):
                p3_errs.append(f"ungrounded_number_in_claim:{val}")
    f_score = int((auditor_result or {}).get("faithfulness_score") or 0)
    unsup = [
        u for u in ((auditor_result or {}).get("unsupported_claims") or [])
        if not isinstance(u, dict) or str(u.get("severity", "low")).lower() == "high"
    ]
    if auditor_result is not None:
        if f_score < 4:
            p3_errs.append(f"faithfulness_below_4:{f_score}")
        if unsup:
            p3_errs.append(f"auditor_unsupported_claims:{len(unsup)}")
    else:
        p3_errs.append("missing_auditor_result")
    pillars["findings_verified"] = (len(p3_errs) == 0)
    errors.extend(p3_errs)

    # --- PILLAR 4: TECHNICAL EXPLANATION VERIFIED ---
    p4_errs: list[str] = []
    ok_0b, errs_0b = verify_distilled_markdown(md_text, spans)
    if not ok_0b:
        p4_errs.extend(errs_0b)
    # Check paragraph/bullet grounding tags ([s:NNN] or [d:id])
    in_code = False
    untagged_paras = 0
    lines = body.splitlines()
    for idx_l, line in enumerate(lines):
        sline = line.strip()
        if sline.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not sline or sline.startswith("#") or sline.startswith("|") or len(sline) < 45:
            continue
        if SPAN_RE.search(sline) or DERIVED_RE.search(sline):
            continue
        # Exemption A: Standalone display equation (`$$...$$` or `\[...\]`) ONLY if an adjacent non-empty line is tagged
        if sline.startswith("$$") or sline.startswith("\\["):
            prev_tagged = any((SPAN_RE.search(lines[k]) or DERIVED_RE.search(lines[k])) for k in range(max(0, idx_l - 2), idx_l))
            next_tagged = any((SPAN_RE.search(lines[k]) or DERIVED_RE.search(lines[k])) for k in range(idx_l + 1, min(len(lines), idx_l + 3)))
            if prev_tagged or next_tagged:
                continue
        # Exemption B: Lead-in directly preceding ```python ONLY if <=20 words and zero numbers
        if idx_l + 1 < len(lines) and lines[idx_l + 1].strip().startswith("```python"):
            if len(sline.split()) <= 20 and not NUM_RE.search(sline):
                continue
        untagged_paras += 1
    if untagged_paras > 0:
        p4_errs.append(f"untagged_explanation_paragraphs:{untagged_paras}")

    py_ok, py_errs, py_passed = run_derived_python_checks(body)
    if not py_ok:
        p4_errs.extend(py_errs)

    c_score = int((critic_result or {}).get("clarity_score") or 0)
    if critic_result is not None:
        if c_score < 4:
            p4_errs.append(f"clarity_below_4:{c_score}")
        if critic_result.get("reconstructed_matches") is False:
            p4_errs.append("blind_reconstruction_mismatch")
    else:
        p4_errs.append("missing_critic_result")

    pillars["explanation_verified"] = (len(p4_errs) == 0)
    errors.extend(p4_errs)

    passed = all(pillars.values())
    gate_payload = {
        "schema_version": SCHEMA["schema_version"],
        "id": item_id,
        "md_path": str(md_path.relative_to(REPO_ROOT)).replace("\\", "/") if md_path.is_relative_to(REPO_ROOT) else str(md_path),
        "md_sha256": md_sha256,
        "source_sha256": actual_src_sha,
        "canonical_title": canon.get("canonical_title"),
        "canonical_year": canon.get("canonical_year"),
        "epistemic_status": meta.get("epistemic_status"),
        "passed": passed,
        "pillars": pillars,
        "auditor_score": f_score,
        "critic_score": c_score,
        "sympy_checks_passed": py_passed,
        "errors": errors,
        "verified_at": dt.datetime.now(dt.timezone.utc).isoformat(),
    }
    if passed and write_seal:
        GATES_DIR.mkdir(parents=True, exist_ok=True)
        (GATES_DIR / f"{item_id}.gate.json").write_text(json.dumps(gate_payload, indent=2), encoding="utf-8")
    return gate_payload


if __name__ == "__main__":
    mp = Path(sys.argv[1]).resolve()
    # Allow passing existing gate metadata if re-verifying
    existing_gate = GATES_DIR / f"{parse_markdown_frontmatter(mp.read_text(encoding='utf-8'))[0].get('id')}.gate.json"
    aud, crit, tri = None, None, None
    if existing_gate.is_file():
        eg = json.loads(existing_gate.read_text(encoding="utf-8"))
        aud = {"faithfulness_score": eg.get("auditor_score", 0), "unsupported_claims": []}
        crit = {"clarity_score": eg.get("critic_score", 0), "reconstructed_matches": True}
        tri = {"accept": True, "contribution_type": "METHOD"}
    res = verify_four_pillars(mp, triage_result=tri, auditor_result=aud, critic_result=crit, write_seal=False)
    print(json.dumps(res, indent=2))
    sys.exit(0 if res["passed"] else 1)


_META_LOCK = __import__("threading").Lock()
_LAST_NET_CALL = 0.0

def fetch_canonical_metadata(item_id: str, force: bool = False) -> dict[str, Any]:
    global _LAST_NET_CALL
    cache_p = CANON_META_DIR / f"{item_id}.json"
    if cache_p.is_file() and not force:
        return json.loads(cache_p.read_text(encoding="utf-8"))
    with _META_LOCK:
        if cache_p.is_file() and not force:
            return json.loads(cache_p.read_text(encoding="utf-8"))
        for attempt in range(3):
            dt_wait = 0.36 - (__import__("time").time() - _LAST_NET_CALL)
            if dt_wait > 0:
                __import__("time").sleep(dt_wait)
            _LAST_NET_CALL = __import__("time").time()
            try:
                return _fetch_canonical_uncached(item_id, force=force)
            except Exception:
                __import__("time").sleep(0.8 * (attempt + 1))
        return {"id": item_id, "fetched": False}
