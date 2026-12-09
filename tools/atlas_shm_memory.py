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

LESSONS_DB = Path("/mnt/nvme1/atlas-graph/engineer_lessons.sqlite3")
SHM_LESSONS_DB = Path("/dev/shm/clover-memory/engineer_lessons.sqlite3")
_LESSON_LOCK = __import__("threading").Lock()


def init_lessons_db() -> None:
    LESSONS_DB.parent.mkdir(parents=True, exist_ok=True)
    SHM_LESSONS_DB.parent.mkdir(parents=True, exist_ok=True)
    with _LESSON_LOCK:
        c = sqlite3.connect(str(LESSONS_DB))
        c.executescript("""
            CREATE TABLE IF NOT EXISTS lessons (
                key TEXT PRIMARY KEY,
                source_kind TEXT NOT NULL,
                stream TEXT NOT NULL,
                error_code TEXT NOT NULL,
                rule_text TEXT NOT NULL,
                times_recorded INTEGER DEFAULT 1,
                times_shown INTEGER DEFAULT 0,
                times_passed_rev0 INTEGER DEFAULT 0,
                updated_at TEXT NOT NULL
            );
        """)
        # Seed initial empirically verified error->accepted_fix rules from our 1,099-paper run!
        seeds = [
            ("pdf:any:ungrounded_number", "oa_pdf", "*", "ungrounded_number_in_claim",
             "OA PDF spans sometimes split digits or units across lines; copy numbers EXACTLY as written in the cited `[s:NNN]` span and tag any calculated ratio in Section 5 with `[d:toy_check]`."),
            ("bioc:any:untagged_para", "ncbi_bioc", "*", "untagged_explanation_paragraphs",
             "Every standalone paragraph or bullet (>=45 chars) in Sections 0-6 MUST end with `[s:NNN]` (or `[d:toy_check]` in Section 5); never leave a summary paragraph without a span tag."),
            ("html:any:derived_py", "arxiv_html", "*", "derived_python_check_failed",
             "In `# [d:toy_check]`, verify ONE closed-form algebraic equation from the paper on small fixed numbers (`atol=1e-6`); avoid multi-step ODE/optimization loops whose convergence thresholds can fail."),
            ("any:any:op_bijective", "*", "*", "change_of_representation",
             "Never pick `change_of_representation` unless `dimension_preserving: true` and `bijective: true` strictly hold; use specific classes (`partialling_out`, `symmetry_annihilation`, `density_increment`, `amortized_neural_inference`) or `unclassified_novel`."),
        ]
        now_s = __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat()
        for k, sk, st, ec, rt in seeds:
            c.execute("INSERT OR IGNORE INTO lessons VALUES (?, ?, ?, ?, ?, 1, 0, 0, ?)", (k, sk, st, ec, rt, now_s))
        c.commit()
        c.close()
        __import__("shutil").copy2(LESSONS_DB, SHM_LESSONS_DB)


def record_verified_fix_lesson(source_kind: str, stream: str, fixed_errors: list[str]) -> None:
    """Record a lesson ONLY when a gate error was followed by an accepted fix that PASSED all 4 Pillars!"""
    if not fixed_errors:
        return
    init_lessons_db()
    code_map = {
        "untagged_explanation_paragraphs": "Every prose paragraph and bullet (>=45 chars) in Sections 0-6 MUST carry an explicit `[s:NNN]` citation (or `[d:toy_check]` in Section 5).",
        "ungrounded_number_in_claim": "Never round, convert, or extrapolate numbers beyond what appears verbatim in `[s:NNN]`; mark any arithmetic step in Section 5 with `[d:toy_check]`.",
        "derived_python_check_failed": "Keep `# [d:toy_check]` to ~10 deterministic lines checking ONE algebraic formula with fixed inputs (zero random sampling or iterative solver assertions).",
        "change_of_representation_requires_dimension_preserving_and_bijective_true": "Only use `change_of_representation` with explicit `dimension_preserving: true` and `bijective: true`; otherwise select the exact specific operator or `unclassified_novel`.",
    }
    now_s = __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat()
    with _LESSON_LOCK:
        c = sqlite3.connect(str(LESSONS_DB))
        for raw_e in fixed_errors[:2]:
            ec = raw_e.split(":")[0]
            if ec not in code_map:
                continue
            key = f"{source_kind}:{stream}:{ec}"
            c.execute("""
                INSERT INTO lessons VALUES (?, ?, ?, ?, ?, 1, 0, 0, ?)
                ON CONFLICT(key) DO UPDATE SET times_recorded = times_recorded + 1, updated_at = excluded.updated_at
            """, (key, source_kind, stream, ec, code_map[ec], now_s))
        c.commit()
        c.close()
        __import__("shutil").copy2(LESSONS_DB, SHM_LESSONS_DB)


def record_lesson_outcome(lesson_keys: list[str], passed_rev0: bool) -> None:
    if not lesson_keys or not LESSONS_DB.is_file():
        return
    with _LESSON_LOCK:
        c = sqlite3.connect(str(LESSONS_DB))
        for lk in lesson_keys:
            c.execute(
                "UPDATE lessons SET times_shown = times_shown + 1, times_passed_rev0 = times_passed_rev0 + ? WHERE key = ?",
                (1 if passed_rev0 else 0, lk),
            )
        c.commit()
        c.close()
        __import__("shutil").copy2(LESSONS_DB, SHM_LESSONS_DB)


def build_shared_engineer_pack(query: str, stream: str, source_kind: str, exclude_id: str = "") -> dict[str, Any]:
    """Build ONE pinned per-paper `/dev/shm` pack shared across Distiller (`eng-XX`), Clarity (`eng-08/09`), and Operator (`eng-10`)!"""
    init_lessons_db()
    rec = recall(query, exclude_id=exclude_id, top_k=4)

    # 1. Top-3 applicable verified lessons for `(source_kind, stream)`
    lessons_out, lesson_keys = [], []
    ldb = SHM_LESSONS_DB if SHM_LESSONS_DB.is_file() else LESSONS_DB
    if ldb.is_file():
        c = sqlite3.connect(f"file:{ldb}?mode=ro", uri=True)
        rows = c.execute("""
            SELECT key, rule_text FROM lessons
            WHERE source_kind IN (?, '*') AND stream IN (?, '*')
            ORDER BY CASE WHEN stream=? THEN 0 ELSE 1 END, times_recorded DESC LIMIT 3
        """, (source_kind, stream, stream)).fetchall()
        c.close()
        for k, rt in rows:
            lesson_keys.append(k)
            lessons_out.append(rt)

    # 2. Top canonical reused `uses` & `breaks_obstacle` slugs in this stream/topic so graph converges!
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
        # 3. Extract 1 verified `# [d:toy_check]` code skeleton from top recalled paper in same stream (structure reference ONLY!)
        for h in rec.get("hits", []):
            pr = c.execute("SELECT path FROM nodes WHERE id=?", (h["id"],)).fetchone()
            if pr and pr[0]:
                mp = Path("/opt/clover-atlas/repo") / pr[0]
                if mp.is_file():
                    m_code = re.search(r"```python\s*\n(#\s*\[d:toy_check\].*?)```", mp.read_text(encoding="utf-8", errors="replace"), re.DOTALL)
                    if m_code and len(m_code.group(1)) < 750:
                        gold_py = m_code.group(1).strip()
                        break
        c.close()

    distiller_block_lines = []
    if lessons_out:
        distiller_block_lines.append("SHARED TEAM LESSONS FROM PRIOR PAPERS (avoid repeating these mistakes):")
        for l_txt in lessons_out:
            distiller_block_lines.append(f"- {l_txt}")
    if gold_py:
        distiller_block_lines.append(
            "\nEXAMPLE DETERMINISTIC `# [d:toy_check]` CODE STYLE FROM A PRIOR VERIFIED PAPER (copy ONLY the clean ~10-line deterministic style — NEVER copy facts or equations from this example!):"
        )
        distiller_block_lines.append(f"```python\n{gold_py}\n```")

    op_block_lines = []
    fb = format_memory_context_block(rec)
    if fb:
        op_block_lines.append(fb)
    if canon_uses:
        op_block_lines.append(f"EXISTING CANONICAL `uses` SLUGS IN `{stream}` (reuse exact slug ONLY when mechanism genuinely matches, else coin a crisp new slug): {', '.join(canon_uses)}")
    if canon_obs:
        op_block_lines.append(f"EXISTING CANONICAL `breaks_obstacle` SLUGS IN `{stream}`: {', '.join(canon_obs)}")

    return {
        "hits": rec.get("hits", []),
        "lesson_keys": lesson_keys,
        "distiller_block": "\n".join(distiller_block_lines),
        "op_block": "\n".join(op_block_lines),
        "canon_uses": canon_uses,
    }
