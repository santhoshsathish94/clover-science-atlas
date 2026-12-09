#!/usr/bin/env python3
"""
Problem-Driven Frontier Harvester (`harvest_problem_driven_obstacles.py`).
Replaces generic encyclopedia harvesting: reads `pending` obstacles from `harvester_obstacle_requests`
(generated live by the 20 New-Research GPUs + Humanity's Needs tracks), fetches open-access primary
research papers from arXiv HTML/ar5iv (`>= 10` LaTeX-preserving spans), and queues them into PostgreSQL
`tasks` with `selection_tier = 'problem_driven'` for the 4 Reading GPUs (`BoxA = eng-00..03`),
keeping the full 4-Pillar Verification Gate intact!
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, "/opt/clover-atlas/repo/tools")
import pg_atlas as PG
import harvest_ranked_2000_k3 as H

SOURCES_ROOT = Path("/mnt/nvme1/atlas-sources")
ITEMS_DIR = SOURCES_ROOT / "items"
CANON_DIR = SOURCES_ROOT / "canonical_meta"
HEADERS = {"User-Agent": "CloverScienceAtlas/2.4-ProblemDriven (mailto:research@cloverframework.com)"}

# Seed frontier queries mapped directly to our active Open-Problem Arenas & Humanity's Needs
CORE_FRONTIER_TOPICS: list[tuple[str, str]] = [
    ("computer-science", 'all:"flip graph" AND all:"matrix multiplication"'),
    ("computer-science", 'all:"Laderman" AND all:"matrix multiplication"'),
    ("computer-science", 'all:"bilinear complexity" AND all:"3x3"'),
    ("computer-science", 'all:"quasi-cyclic" AND all:"binary linear codes" AND all:"minimum distance"'),
    ("computer-science", 'all:"best known linear codes" OR (all:"linear codes" AND all:"codetables")'),
    ("computer-science", 'all:"disjunct" AND all:"group testing" AND all:"non-adaptive"'),
    ("mathematics",      'all:"Ramsey number" AND (all:"R(3,10)" OR all:"R(4,6)" OR all:"circulant")'),
    ("mathematics",      'all:"cap set" AND all:"finite field"'),
    ("mathematics",      'all:"Sidon" AND all:"dense" AND all:"sumset"'),
    ("mathematics",      'all:"covering system" AND all:"Erdos" AND all:"moduli"'),
    ("mathematics",      'all:"powers of 2" AND all:"primes" AND all:"Romanoff"'),
    ("materials",        'all:"water-in-salt" AND all:"non-fluorinated" AND all:"electrolyte"'),
    ("earth-climate",    'all:"capacitive deionization" OR (all:"faradaic" AND all:"brackish" AND all:"desalination")'),
    ("medicine",         'all:"low-field MRI" AND all:"reconstruction" AND all:"data consistency"'),
]


def _obstacle_to_arxiv_query(arena: str, obs_text: str) -> tuple[str, str]:
    low = obs_text.lower()
    if "3x3x3" in low or "3x3x4" in low or "brent" in low or arena == "matrix_mult_schemes":
        return "computer-science", 'all:"matrix multiplication" AND (all:"tensor rank" OR all:"flip graph" OR all:"Brent equations")'
    if "2disjunct" in low or "pooling" in low:
        return "computer-science", 'all:"non-adaptive group testing" AND all:"disjunct"'
    if "bklc" in low or "codewords" in low or arena == "covering_and_codes":
        return "computer-science", 'all:"binary linear codes" AND (all:"quasi-cyclic" OR all:"minimum weight" OR all:"covering design")'
    if "ramsey" in low:
        return "mathematics", 'all:"Ramsey" AND (all:"triangle-free" OR all:"critical graphs" OR all:"tabu")'
    if "capset" in low or "cap-set" in low:
        return "mathematics", 'all:"cap set" AND all:"affine"'
    if "erdos" in low or arena == "erdos_lean4":
        return "mathematics", 'all:"covering congruences" OR (all:"Erdos" AND all:"covering systems")'
    return "mathematics", 'all:"extremal combinatorics" AND all:"explicit construction"'


def harvest_arxiv_query(stream: str, search_query: str, max_results: int = 8) -> int:
    ITEMS_DIR.mkdir(parents=True, exist_ok=True)
    CANON_DIR.mkdir(parents=True, exist_ok=True)
    url = (
        "http://export.arxiv.org/api/query?search_query="
        + urllib.parse.quote(search_query)
        + f"&start=0&max_results={max_results}&sortBy=relevance"
    )
    try:
        raw = urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=25).read()
        root = ET.fromstring(raw)
    except Exception as exc:
        print(f"[problem-harvester WARN] {search_query}: {exc}", flush=True)
        return 0

    ns = {"a": "http://www.w3.org/2005/Atom"}
    added = 0
    for entry in root.findall("a:entry", ns):
        id_url = (entry.findtext("a:id", "", ns) or "").strip()
        m_id = re.search(r"arxiv\.org/abs/([0-9]{4}\.[0-9]{4,5}|[a-z\-]+/[0-9]{7})", id_url)
        if not m_id:
            continue
        aid_raw = m_id.group(1)
        tid = "ARXIV-" + aid_raw.replace("/", "-")
        title = re.sub(r"\s+", " ", (entry.findtext("a:title", "", ns) or "")).strip()
        abstract = re.sub(r"\s+", " ", (entry.findtext("a:summary", "", ns) or "")).strip()
        pub_str = (entry.findtext("a:published", "", ns) or "2022")[:4]
        pub_year = int(pub_str) if pub_str.isdigit() else 2022

        if any(bad in title.lower() for bad in H.BAD_TITLE_SUBSTRS):
            continue

        with PG.ro_conn() as conn:
            exists = conn.cursor().execute("SELECT 1 FROM tasks WHERE id=%s UNION SELECT 1 FROM nodes WHERE id=%s", (tid, tid)).fetchone()
        if exists:
            continue

        got = H.extract_arxiv_html_spans(aid_raw, pub_year)
        if not got:
            continue
        spans, src_url = got
        if len(spans) < 10:
            continue

        item_obj = {
            "id": tid,
            "stream": stream,
            "title": title,
            "year": pub_year,
            "solved_by": "Human",
            "source_tier": "A",
            "source_url": src_url,
            "spans": spans,
        }
        canon_obj = {
            "fetched": True,
            "id": tid,
            "canonical_title": title,
            "canonical_year": pub_year,
            "canonical_url": f"https://arxiv.org/abs/{aid_raw}",
            "abstract": abstract,
            "is_retracted": False,
            "license": "arXiv-OA",
            "doi": f"10.48550/arXiv.{aid_raw}",
        }
        (ITEMS_DIR / f"{tid}.json").write_text(json.dumps(item_obj, ensure_ascii=False), encoding="utf-8")
        (CANON_DIR / f"{tid}.json").write_text(json.dumps(canon_obj, ensure_ascii=False), encoding="utf-8")

        with PG.rw_conn() as conn:
            conn.cursor().execute("""
                INSERT INTO tasks (id, stream, title, year, solved_by, source_tier, source_url, n_spans, depth, status, attempts, selection_tier, fwci, field_pct, salvage_attempts, updated_at)
                VALUES (%s,%s,%s,%s,'Human','A',%s,%s,0,'ready',0,'problem_driven',5.0,0.99,0,now())
                ON CONFLICT (id) DO UPDATE SET selection_tier='problem_driven', status=CASE WHEN tasks.status='ready' THEN 'ready' ELSE tasks.status END
            """, (tid, stream, title, pub_year, src_url, len(spans)))
            conn.commit()
        added += 1
        print(f"[+PROBLEM_DRIVEN {stream:16s}] {tid:18s} (spans={len(spans):2d}) {title[:62]}", flush=True)
        time.sleep(1.2)
    return added


def main() -> None:
    seeded_core = False
    while True:
        try:
            with PG.ro_conn() as conn:
                rdy_pd = conn.cursor().execute("SELECT COUNT(*) FROM tasks WHERE selection_tier='problem_driven' AND status='ready'").fetchone()[0]
                pend = conn.cursor().execute("""
                    SELECT req_id, arena, obstacle_query FROM harvester_obstacle_requests
                    WHERE status='pending' ORDER BY req_id ASC LIMIT 25
                """).fetchall()

            if not seeded_core and rdy_pd < 25:
                for st, q in CORE_FRONTIER_TOPICS:
                    harvest_arxiv_query(st, q, max_results=6)
                    time.sleep(3.2)
                seeded_core = True

            if pend and rdy_pd < 45:
                seen_queries: set[str] = set()
                req_ids = [int(r[0]) for r in pend]
                for _, arena, obs_q in pend:
                    st, arq = _obstacle_to_arxiv_query(str(arena), str(obs_q))
                    if arq not in seen_queries:
                        seen_queries.add(arq)
                        harvest_arxiv_query(st, arq, max_results=6)
                        time.sleep(3.2)
                with PG.rw_conn() as conn:
                    conn.cursor().execute("UPDATE harvester_obstacle_requests SET status='harvested' WHERE req_id = ANY(%s)", (req_ids,))
                    conn.commit()
                print(f"[problem-harvester] Processed {len(req_ids)} Track-2 obstacle requests ({len(seen_queries)} unique arXiv queries)", flush=True)
        except Exception as exc:
            print(f"[problem-harvester loop err] {exc}", flush=True)
        time.sleep(25)


if __name__ == "__main__":
    main()
