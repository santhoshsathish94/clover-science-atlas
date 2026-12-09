#!/usr/bin/env python3
"""Clover Hot-RAM `/dev/shm/clover-memory/science_graph.sqlite3` Recall (`<0.5 ms` FTS5 + Structural RRF).

Used before paper distillation & operator normalization to surface existing solved breakthroughs,
canonical mechanisms, failed dead-ends, and composable interfaces already in the Trusted Atlas.
"""
from __future__ import annotations

import json
import re
import sqlite3
import time
from pathlib import Path
from typing import Any

SHM_DB = Path("/dev/shm/clover-memory/science_graph.sqlite3")
NVME_DB = Path("/mnt/nvme1/atlas-graph/science_graph.sqlite3")


def _active_db() -> Path:
    return SHM_DB if SHM_DB.is_file() else NVME_DB


def recall(query: str, exclude_id: str = "", top_k: int = 5) -> dict[str, Any]:
    t0 = time.perf_counter()
    db_p = _active_db()
    if not db_p.is_file():
        return {"source": "none", "latency_ms": 0.0, "hits": []}

    toks = [w for w in re.findall(r"[a-zA-Z0-9]{4,}", query.lower()) if w not in {
        "that", "this", "with", "from", "using", "based", "model", "models", "method", "methods", "paper", "problem",
    }][:12]
    if not toks:
        return {"source": str(db_p), "latency_ms": 0.0, "hits": []}

    conn = sqlite3.connect(f"file:{db_p}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row

    # Rank 1: SQLite FTS5 BM25 over title + insight + problem_structure + operator + failed_attempts
    fts_ranks: dict[str, int] = {}
    fts_q = " OR ".join(f'"{t}"' for t in toks)
    try:
        for rank_idx, r in enumerate(conn.execute(
            "SELECT id FROM nodes_fts WHERE kind='solved_problem' AND nodes_fts MATCH ? ORDER BY bm25(nodes_fts) LIMIT 20",
            (fts_q,),
        )):
            rid = str(r["id"])
            if rid != exclude_id:
                fts_ranks[rid] = rank_idx + 1
    except Exception:
        pass

    # Rank 2: Structural token overlap on `problem_structures` + `operator_interfaces`
    struct_scores: list[tuple[int, str]] = []
    q_set = set(toks)
    for r in conn.execute("SELECT problem_id, objects, unknown, constraints, objective, invariants FROM problem_structures"):
        pid = str(r["problem_id"])
        if pid == exclude_id:
            continue
        s_words = set(re.findall(r"[a-z0-9]{4,}", f"{r['objects']} {r['unknown']} {r['constraints']} {r['objective']} {r['invariants']}".lower()))
        ov = len(q_set & s_words)
        if ov > 0:
            struct_scores.append((ov, pid))
    struct_scores.sort(reverse=True)
    struct_ranks = {pid: idx + 1 for idx, (_, pid) in enumerate(struct_scores[:20])}

    # Reciprocal Rank Fusion (k=60, matching Clover's RRF memory engine!)
    cand_ids = set(fts_ranks.keys()) | set(struct_ranks.keys())
    rrf_scored: list[tuple[float, str]] = []
    for cid in cand_ids:
        score = 0.0
        if cid in fts_ranks:
            score += 1.0 / (60.0 + fts_ranks[cid])
        if cid in struct_ranks:
            score += 1.0 / (60.0 + struct_ranks[cid])
        rrf_scored.append((round(score, 6), cid))
    rrf_scored.sort(reverse=True)
    top_ids = [cid for _, cid in rrf_scored[:top_k]]

    hits: list[dict[str, Any]] = []
    for score, cid in rrf_scored[:top_k]:
        nr = conn.execute(
            "SELECT id, title, year, streams_json, epistemic_status, one_sentence_insight, operator_json FROM nodes WHERE id=?",
            (cid,),
        ).fetchone()
        if not nr:
            continue
        op = json.loads(nr["operator_json"])
        ir = conn.execute("SELECT requires_json, produces_json FROM operator_interfaces WHERE problem_id=?", (cid,)).fetchone()
        hits.append({
            "id": nr["id"],
            "title": nr["title"],
            "year": nr["year"],
            "streams": json.loads(nr["streams_json"]),
            "epistemic_status": nr["epistemic_status"],
            "one_sentence_insight": nr["one_sentence_insight"],
            "operator_class": op.get("operator_class"),
            "abstract_form": str(op.get("abstract_form") or "")[:180],
            "produces": json.loads(ir["produces_json"])[:2] if ir else [],
            "rrf_score": score,
        })
    conn.close()
    dt_ms = round((time.perf_counter() - t0) * 1000.0, 3)
    return {"source": str(db_p), "latency_ms": dt_ms, "hits": hits}


def format_memory_context_block(recall_res: dict[str, Any]) -> str:
    hits = recall_res.get("hits") or []
    if not hits:
        return ""
    lines = ["Existing Trusted Clover Atlas Nodes Recalled from `/dev/shm` Long-Term Memory:"]
    for h in hits:
        lines.append(
            f"- `{h['id']}` ({','.join(h['streams'])}, {h['year']}, op=`{h['operator_class']}`): {h['title']} — {h['one_sentence_insight']}"
        )
    lines.append(
        "GUARDRAIL: You may reference an existing Atlas node ID in `depends_on` ONLY if the paper's primary `[s:NNN]` spans explicitly cite or build on that method/result (include the `[s:NNN]` reason); "
        "you may list compatible operator node IDs in `combines_with` ONLY when their operator interfaces genuinely compose."
    )
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    q = " ".join(sys.argv[1:]) or "continuous convolution molecular energy forces invariance"
    print(json.dumps(recall(q, top_k=4), indent=2))

import clover_outcome_memory as OUTCOME


def build_shared_engineer_pack(query: str, stream: str, source_kind: str, exclude_id: str = "") -> dict[str, Any]:
    """Build ONE pinned per-paper `/dev/shm` pack with the full Clover Outcome Triad (`Attempted` + `Worked` + `Did Not Work`)!"""
    OUTCOME.ensure_schema()
    rec = recall(query, exclude_id=exclude_id, top_k=4)
    triad_r0 = OUTCOME.format_r0_outcome_triad(stream, source_kind, min_n=5)

    canon_uses, canon_obs, gold_py = [], [], ""
    db_p = _active_db()
    if db_p.is_file():
        c = sqlite3.connect(f"file:{db_p}?mode=ro", uri=True)
        canon_uses = [
            r[0][2:] for r in c.execute("""
                SELECT e.dst, COUNT(*) AS cnt FROM edges e
                JOIN nodes n ON n.id = e.src
                WHERE e.rel = 'USES' AND n.streams_json LIKE ?
                GROUP BY e.dst HAVING cnt >= 2 ORDER BY cnt DESC LIMIT 8
            """, (f'%"{stream}"%',)).fetchall()
        ]
        canon_obs = [
            r[0][2:] for r in c.execute("""
                SELECT e.dst, COUNT(*) AS cnt FROM edges e
                JOIN nodes n ON n.id = e.src
                WHERE e.rel = 'BREAKS_OBSTACLE' AND n.streams_json LIKE ?
                GROUP BY e.dst HAVING cnt >= 2 ORDER BY cnt DESC LIMIT 6
            """, (f'%"{stream}"%',)).fetchall()
        ]
        for h in rec.get("hits", []):
            pr = c.execute("SELECT path FROM nodes WHERE id=?", (h["id"],)).fetchone()
            if pr and pr[0]:
                mp = Path("/opt/clover-atlas/repo") / pr[0]
                if mp.is_file():
                    m_code = re.search(r"```python\s*\n(#\s*\[d:toy_check\].*?)```", mp.read_text(encoding="utf-8", errors="replace"), re.DOTALL)
                    if m_code and len(m_code.group(1)) < 700:
                        gold_py = m_code.group(1).strip()
                        break
        c.close()

    distiller_lines = []
    if triad_r0:
        distiller_lines.append(triad_r0)
    if gold_py:
        distiller_lines.append(
            "\nEXAMPLE DETERMINISTIC `# [d:toy_check]` STYLE FROM A PASSED PAPER (copy ONLY the short closed-form Python structure — NEVER copy facts/equations!):\n"
            f"```python\n{gold_py}\n```"
        )

    op_lines = []
    fb = format_memory_context_block(rec)
    if fb:
        op_lines.append(fb)
    if canon_uses:
        op_lines.append(f"EXISTING CANONICAL `uses` SLUGS IN `{stream}` (reuse exact slug ONLY when mechanism matches, else coin crisp slug): {', '.join(canon_uses)}")
    if canon_obs:
        op_lines.append(f"EXISTING CANONICAL `breaks_obstacle` SLUGS IN `{stream}`: {', '.join(canon_obs)}")

    return {
        "hits": rec.get("hits", []),
        "distiller_block": "\n".join(distiller_lines),
        "op_block": "\n".join(op_lines),
        "canon_uses": canon_uses,
    }
