#!/usr/bin/env python3
"""Sub-5ms PostgreSQL 16 RAM-Resident (`16GB shared_buffers`) Graph + Multi-Scale Clover Memory Recall."""
from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Any

import pg_atlas as PG
import clover_outcome_memory as OUTCOME

REPO_ROOT = Path("/opt/clover-atlas/repo")
_OP_CLASS_SLUGS = {s.replace("_", "-") for s in json.loads((REPO_ROOT / "schema.json").read_text())["operator_classes"]}


def recall(query: str, exclude_id: str = "", top_k: int = 5) -> dict[str, Any]:
    """GIN `tsvector` + Problem-Structure RRF recall directly from PostgreSQL 16 `shared_buffers` (<4 ms)."""
    t0 = time.perf_counter()
    _generic_stop = {
        "the","and","for","with","from","that","this","into","using","via","open","need","human","humanity",
        "clinical","problem","problems","world","record","bounds","bound","best","known","target","minimize",
        "maximize","exact","valid","single","round","patients","patient","size","vertices","zero","proving",
        "prove","sub","theorem","status","source","stuck","words","rows","cols","supported","attempt","violated",
        "equations","over","expected","coeff","script","error","check","study","based","novel","model","models",
        "data","method","methods","system","systems","analysis","high","low","fast","large","small","new",
    }
    words = []
    for w in re.findall(r"[a-zA-Z]{4,}", (query or "").lower()):
        if w not in _generic_stop and w not in words:
            words.append(w)
        if len(words) >= 14:
            break
    if len(words) < 2:
        return {"hits": [], "latency_ms": 0.0, "backend": "postgresql-16-gin"}
    or_tsq = " | ".join(words)

    rrf: dict[str, float] = {}
    meta_by_id: dict[str, dict[str, Any]] = {}
    with PG.ro_conn() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT id, title, streams_json, one_sentence_insight, operator_json, path,
                   ts_rank_cd(fts_doc, to_tsquery('english', %s)) AS rnk
            FROM nodes
            WHERE kind = 'solved_problem' AND id != %s AND fts_doc @@ to_tsquery('english', %s)
            ORDER BY rnk DESC LIMIT 15
        """, (or_tsq, exclude_id, or_tsq))
        for rank_i, row in enumerate(cur.fetchall()):
            nid = row[0]
            rrf[nid] = rrf.get(nid, 0.0) + 1.0 / (60.0 + rank_i)
            meta_by_id[nid] = {
                "id": nid, "title": row[1], "streams": json.loads(row[2] or "[]"),
                "one_sentence_insight": row[3], "operator": json.loads(row[4] or "{}"), "path": row[5],
            }

        cur.execute("""
            SELECT ps.problem_id, n.title, n.streams_json, n.one_sentence_insight, n.operator_json, n.path,
                   ts_rank_cd(ps.fts_struct, to_tsquery('english', %s)) AS rnk
            FROM problem_structures ps
            JOIN nodes n ON n.id = ps.problem_id
            WHERE ps.problem_id != %s AND ps.fts_struct @@ to_tsquery('english', %s)
            ORDER BY rnk DESC LIMIT 15
        """, (or_tsq, exclude_id, or_tsq))
        for rank_i, row in enumerate(cur.fetchall()):
            nid = row[0]
            rrf[nid] = rrf.get(nid, 0.0) + 1.0 / (60.0 + rank_i)
            if nid not in meta_by_id:
                meta_by_id[nid] = {
                    "id": nid, "title": row[1], "streams": json.loads(row[2] or "[]"),
                    "one_sentence_insight": row[3], "operator": json.loads(row[4] or "{}"), "path": row[5],
                }

    ranked_ids = sorted(rrf.keys(), key=lambda k: rrf[k], reverse=True)
    q_stem_set = {w[:6] for w in words}
    hits = []
    for nid in ranked_ids:
        m = dict(meta_by_id[nid])
        doc_blob = f"{m.get('title','')} {m.get('one_sentence_insight','')} {json.dumps(m.get('operator') or {})}".lower()
        doc_stems = {w[:6] for w in re.findall(r"[a-zA-Z]{4,}", doc_blob) if w not in _generic_stop}
        shared_specific = len(q_stem_set & doc_stems)
        # Strict Relevance Gate (Opus Condition #2): require >= 2 distinct domain-specific stem matches!
        if shared_specific < 2:
            continue
        m["rrf_score"] = round(rrf[nid], 5)
        m["shared_specific_stems"] = shared_specific
        hits.append(m)
        if len(hits) >= top_k:
            break
    return {"hits": hits, "latency_ms": round((time.perf_counter() - t0) * 1000.0, 2), "backend": "postgresql-16-gin"}


def format_memory_context_block(rec: dict[str, Any]) -> str:
    hits = rec.get("hits") or []
    if not hits:
        return ""
    lines = ["TRUSTED ATLAS MEMORY RECALL (cite `depends_on` ONLY if `[s:NNN]` explicitly cites that paper; propose `combines_with` ONLY on genuine interface match):"]
    for h in hits[:4]:
        op_cls = (h.get("operator") or {}).get("operator_class", "unknown")
        lines.append(f"- `{h['id']}` ({','.join(h.get('streams') or [])} | op=`{op_cls}`): {h.get('title','')[:90]} — {str(h.get('one_sentence_insight') or '')[:130]}")
    return "\n".join(lines)


def build_shared_engineer_pack(query: str, stream: str, source_kind: str, exclude_id: str = "") -> dict[str, Any]:
    """Build ONE pinned per-paper Multi-Scale Clover Memory Pack from PostgreSQL 16 (`Micro` + `Meso` + `Macro`)!"""
    rec = recall(query, exclude_id=exclude_id, top_k=4)
    triad_r0 = OUTCOME.format_r0_outcome_triad(stream, source_kind, min_n=5)

    canon_uses, canon_obs, gold_py, macro_refuted_warn = [], [], "", ""
    with PG.ro_conn() as conn:
        cur = conn.cursor()
        hit_ids = [str(h["id"]) for h in (rec.get("hits") or [])]
        q_toks = {w for w in re.findall(r"[a-z]{5,}", (query or "").lower())}
        if hit_ids:
            cur.execute("""
                SELECT e.dst, COUNT(*) AS cnt FROM edges e
                WHERE e.rel = 'USES' AND e.src = ANY(%s)
                GROUP BY e.dst ORDER BY cnt DESC LIMIT 8
            """, (hit_ids,))
            canon_uses = [
                r[0][2:] for r in cur.fetchall()
                if r[0][2:] not in _OP_CLASS_SLUGS and (set(r[0][2:].split("-")) & q_toks)
            ]
            cur.execute("""
                SELECT e.dst, COUNT(*) AS cnt FROM edges e
                WHERE e.rel = 'BREAKS_OBSTACLE' AND e.src = ANY(%s)
                GROUP BY e.dst ORDER BY cnt DESC LIMIT 6
            """, (hit_ids,))
            canon_obs = [r[0][2:] for r in cur.fetchall() if (set(r[0][2:].split("-")) & q_toks)]

        # Macro refuted conflation warning (prevents surface-keyword operator conflation!)
        cur.execute("""
            SELECT hypothesis_title FROM macro_pattern_outcomes
            WHERE epistemic_rung = 'falsified' AND novelty_status = 'known_false_analogy' LIMIT 2
        """)
        ref_rows = cur.fetchall()
        if ref_rows:
            macro_refuted_warn = "REFUTED CROSS-STREAM CONFLATIONS (DO NOT CONFLATE): " + "; ".join(r[0] for r in ref_rows)

    for h in rec.get("hits", []):
        if h.get("path"):
            mp = REPO_ROOT / h["path"]
            if mp.is_file():
                m_code = re.search(r"```python\s*\n(#\s*\[d:toy_check\].*?)```", mp.read_text(encoding="utf-8", errors="replace"), re.DOTALL)
                if m_code and len(m_code.group(1)) < 700:
                    gold_py = m_code.group(1).strip()
                    break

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
    if macro_refuted_warn:
        op_lines.append(macro_refuted_warn)

    return {
        "hits": rec.get("hits", []),
        "distiller_block": "",
        "op_block": "\n".join(op_lines),
        "canon_uses": canon_uses,
    }
