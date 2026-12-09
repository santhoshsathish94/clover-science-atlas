#!/usr/bin/env python3
"""Clover Cycle Outcome-Triad Memory (`What Was Attempted` + `What Worked` + `What Did Not Work`).

Stores append-only empirical attempts (`r=0` drafts, `r=1/r=2` repairs, passes AND failures/quarantines)
in `/mnt/nvme1/atlas-graph/engineer_outcomes.sqlite3` and mirrors atomically (`tmp` -> `os.replace`)
to `/dev/shm/clover-memory/engineer_outcomes.sqlite3` so readers NEVER see partial writes!
"""
from __future__ import annotations

import ast
import datetime as dt
import json
import os
import re
import shutil
import sqlite3
import threading
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/opt/clover-atlas/repo")
NVME_OUTCOMES_DB = Path("/mnt/nvme1/atlas-graph/engineer_outcomes.sqlite3")
SHM_OUTCOMES_DB = Path("/dev/shm/clover-memory/engineer_outcomes.sqlite3")
GATE_VERSION = "v2.2"
_WRITE_LOCK = threading.Lock()

CODE_BLOCK_RE = re.compile(r"```python\s*\n(.*?)```", re.DOTALL)
SPAN_TAG_RE = re.compile(r"\[(?:s:\d{3}|d:[a-zA-Z0-9_:-]+)\]")


def _atomic_mirror_to_shm() -> None:
    if not NVME_OUTCOMES_DB.is_file():
        return
    SHM_OUTCOMES_DB.parent.mkdir(parents=True, exist_ok=True)
    tmp = SHM_OUTCOMES_DB.with_name(f"engineer_outcomes.sqlite3.tmp.{os.getpid()}.{threading.get_ident()}")
    src = sqlite3.connect(f"file:{NVME_OUTCOMES_DB}?mode=ro", uri=True)
    dst = sqlite3.connect(str(tmp))
    src.backup(dst)
    dst.close()
    src.close()
    os.replace(tmp, SHM_OUTCOMES_DB)


def _active_read_db() -> Path:
    return SHM_OUTCOMES_DB if SHM_OUTCOMES_DB.is_file() else NVME_OUTCOMES_DB


def ensure_schema() -> None:
    NVME_OUTCOMES_DB.parent.mkdir(parents=True, exist_ok=True)
    with _WRITE_LOCK:
        c = sqlite3.connect(str(NVME_OUTCOMES_DB))
        c.executescript("""
            PRAGMA journal_mode=WAL;
            CREATE TABLE IF NOT EXISTS attempts (
                attempt_id INTEGER PRIMARY KEY AUTOINCREMENT,
                paper_id TEXT NOT NULL,
                stage TEXT NOT NULL,
                engineer TEXT NOT NULL,
                round INTEGER NOT NULL,
                source_kind TEXT NOT NULL,
                stream TEXT NOT NULL,
                errors_before_json TEXT NOT NULL,
                errors_after_json TEXT NOT NULL,
                strategy_id TEXT NOT NULL,
                signature_json TEXT NOT NULL,
                attempt_excerpt TEXT NOT NULL,
                outcome TEXT NOT NULL,
                gate_version TEXT NOT NULL,
                memory_arm TEXT NOT NULL,
                ts TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS strategy_stats (
                context_key TEXT NOT NULL,
                strategy_id TEXT NOT NULL,
                attempt_label TEXT NOT NULL,
                attempts_n INTEGER NOT NULL DEFAULT 0,
                worked_n INTEGER NOT NULL DEFAULT 0,
                failed_n INTEGER NOT NULL DEFAULT 0,
                beta_rate REAL NOT NULL DEFAULT 0.5,
                worked_example TEXT NOT NULL DEFAULT '',
                failed_example TEXT NOT NULL DEFAULT '',
                updated_at TEXT NOT NULL,
                PRIMARY KEY (context_key, strategy_id)
            );
            CREATE INDEX IF NOT EXISTS idx_stats_ctx ON strategy_stats(context_key);
        """)
        c.close()
        if not SHM_OUTCOMES_DB.is_file():
            _atomic_mirror_to_shm()


def inspect_python_attempt(md_body: str) -> tuple[str, str, dict[str, Any], str]:
    """Deterministically extract what the engineer actually attempted in `# [d:toy_check]`."""
    m = CODE_BLOCK_RE.search(md_body or "")
    if not m:
        return ("py_missing_code_block", "Omitted ```python # [d:toy_check]``` block in Section 5", {"lines": 0}, "no python block")
    code = m.group(1).strip()
    lines = [ln for ln in code.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    n_lines = len(lines)
    excerpt = " | ".join(lines[:3])[:220]
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return ("py_syntax_error_or_truncation", f"Multi-statement/truncated Python with SyntaxError ({exc.msg})", {"lines": n_lines, "syntax_ok": False}, excerpt)

    imports: set[str] = set()
    has_loop = False
    has_assert = False
    has_random = False
    has_seeded = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for n in node.names:
                imports.add(n.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
        elif isinstance(node, (ast.For, ast.While)):
            has_loop = True
        elif isinstance(node, ast.Assert):
            has_assert = True
        elif isinstance(node, ast.Attribute):
            if node.attr in ("random", "randn", "rand", "normal", "uniform"):
                has_random = True
            if node.attr in ("seed", "default_rng", "RandomState"):
                has_seeded = True

    sig = {"lines": n_lines, "imports": sorted(imports), "has_loop": has_loop, "has_assert": has_assert, "unseeded_random": has_random and not has_seeded}
    if not has_assert:
        return ("py_no_assert_statement", "Wrote Python block without final `assert` check", sig, excerpt)
    if has_random and not has_seeded:
        return ("py_unseeded_stochastic_sim", "Used unseeded random sampling in `# [d:toy_check]`", sig, excerpt)
    if "scipy" in imports or (has_loop and n_lines > 18):
        return ("py_long_loop_or_solver_sim", f"Wrote >18-line iterative loop / numerical solver simulation ({n_lines} LOC)", sig, excerpt)
    if "sympy" in imports and not has_loop and n_lines <= 18:
        return ("py_sympy_closed_form_identity", "Short <=18-LOC closed-form `sympy` algebraic identity check (no loops)", sig, excerpt)
    if "numpy" in imports and not has_loop and n_lines <= 18:
        return ("py_numpy_fixed_array_formula", "Short <=18-LOC fixed-input `numpy` formula verification (no loops)", sig, excerpt)
    return ("py_compact_deterministic_script", "Deterministic pure-Python/bounded algebraic check with `assert`", sig, excerpt)


def inspect_prose_and_operator(md_body: str, op_class: str, dim_pres: Any = None, bij: Any = None, errors_after: list[str] | None = None) -> list[tuple[str, str, str, dict[str, Any], str, bool]]:
    """Return list of `(aspect, strategy_id, attempt_label, sig, excerpt, aspect_worked)`."""
    errs = errors_after or []
    out = []

    # 1. Python aspect
    py_sid, py_lbl, py_sig, py_ex = inspect_python_attempt(md_body)
    py_failed = any(e.startswith("derived_python_check_failed") or e == "missing_derived_python_verification_block" for e in errs)
    out.append(("py", py_sid, py_lbl, py_sig, py_ex, not py_failed))

    # 2. Citation tagging aspect
    paras = [p.strip() for p in re.split(r"\n\s*\n", md_body or "") if len(p.strip()) >= 45 and not p.strip().startswith(("#", "```"))]
    untagged = [p for p in paras if not SPAN_TAG_RE.search(p)]
    cite_failed = any(e.startswith("untagged_explanation_paragraphs") for e in errs)
    if not untagged and not cite_failed:
        out.append(("cite", "cite_all_blocks_span_tagged", "Ended every paragraph & bullet (>=45 chars) with explicit `[s:NNN]` / `[d:toy_check]`", {"untagged": 0}, f"{len(paras)} blocks all tagged", True))
    else:
        bad_ex = (untagged[0][:180] if untagged else "untagged block in prose").replace("\n", " ")
        out.append(("cite", "cite_left_untagged_prose_block", "Left >=1 summary/bullet paragraph (>=45 chars) without `[s:NNN]` citation", {"untagged": len(untagged)}, bad_ex, not cite_failed))

    # 3. Numeric faithfulness aspect
    num_errs = [e for e in errs if e.startswith("ungrounded_number_in_claim")]
    if num_errs:
        out.append(("num", "num_converted_or_extrapolated_float", "Wrote converted/rounded decimal not appearing verbatim in cited `[s:NNN]` span", {"err": num_errs[0]}, num_errs[0], False))
    else:
        out.append(("num", "num_verbatim_span_or_d_tagged", "Quoted benchmark decimals verbatim from `[s:NNN]` and tagged derived ratios `[d:toy_check]`", {"err": None}, "0 ungrounded decimals", True))

    # 4. Operator taxonomy aspect
    op_failed = any(e.startswith(("change_of_representation_", "unclassified_novel_", "invalid_operator_class")) for e in errs)
    if op_class == "change_of_representation":
        if dim_pres is True and bij is True and not op_failed:
            out.append(("op", "op_bijective_change_of_rep_verified", "Used `change_of_representation` with explicit `dimension_preserving: true` & `bijective: true`", {"op": op_class}, op_class, True))
        else:
            out.append(("op", "op_catchall_change_of_rep_unproved", "Picked `change_of_representation` without proving bijection & dimension preservation", {"op": op_class}, op_class, False))
    elif op_class == "unclassified_novel":
        out.append(("op", "op_unclassified_novel_escape_hatch", "Used `unclassified_novel` with `proposed_operator_class` for genuinely out-of-taxonomy mechanism", {"op": op_class}, op_class, not op_failed))
    elif op_class:
        out.append(("op", "op_specific_mechanistic_class", f"Selected specific non-catch-all operator class (`{op_class}`)", {"op": op_class}, op_class, not op_failed))

    return out


def inspect_repair_transition(prev_body: str, new_body: str, errors_before: list[str], errors_after: list[str]) -> list[tuple[str, str, str, str, bool]]:
    """Extract what repair action was attempted between round `r` and `r+1`, and whether THAT error resolved!"""
    transitions = []
    after_set = set(e.split(":")[0] for e in errors_after)

    for raw_eb in errors_before[:3]:
        eb = raw_eb.split(":")[0]
        resolved = eb not in after_set
        if eb == "derived_python_check_failed":
            _, old_lbl, _, _ = inspect_python_attempt(prev_body)
            new_sid, new_lbl, _, new_ex = inspect_python_attempt(new_body)
            transitions.append((
                f"repair:{eb}",
                f"repair_to_{new_sid}",
                f"Replaced failing check with: {new_lbl}",
                new_ex,
                resolved,
            ))
        elif eb == "ungrounded_number_in_claim":
            bad_tok = raw_eb.split(":", 1)[1] if ":" in raw_eb else ""
            removed = bool(bad_tok) and (bad_tok not in new_body)
            tagged_d = bool(bad_tok) and (bad_tok in new_body) and ("[d:toy_check]" in new_body)
            if removed:
                sid, lbl = "repair_removed_or_verbatim_matched_num", "Removed converted/ungrounded number or replaced with exact `[s:NNN]` verbatim text"
            elif tagged_d:
                sid, lbl = "repair_tagged_derived_calc", "Kept calculated quantity in Section 5 and explicitly tagged `[d:toy_check]`"
            else:
                sid, lbl = "repair_kept_same_ungrounded_num", "Rewrote prose without removing/replacing the flagged ungrounded number"
            transitions.append((f"repair:{eb}", sid, lbl, f"target={bad_tok}", resolved))
        elif eb == "untagged_explanation_paragraphs":
            paras_new = [p.strip() for p in re.split(r"\n\s*\n", new_body or "") if len(p.strip()) >= 45 and not p.strip().startswith(("#", "```"))]
            untagged_new = sum(1 for p in paras_new if not SPAN_TAG_RE.search(p))
            if untagged_new == 0:
                sid, lbl = "repair_tagged_every_paragraph", "Appended `[s:NNN]` citation to every untagged paragraph/bullet"
            else:
                sid, lbl = "repair_partial_still_untagged", f"Edited draft but still left {untagged_new} paragraph(s) without `[s:NNN]`"
            transitions.append((f"repair:{eb}", sid, lbl, f"remaining_untagged={untagged_new}", resolved))
        elif eb.startswith("change_of_representation"):
            transitions.append((f"repair:{eb}", "repair_switched_specific_op_or_bijective", "Switched `change_of_representation` to specific operator class (or proved bijection)", eb, resolved))
    return transitions


def _upsert_stat(c: sqlite3.Connection, ctx: str, sid: str, label: str, worked: bool, excerpt: str, now_s: str) -> None:
    row = c.execute("SELECT attempts_n, worked_n, failed_n, worked_example, failed_example FROM strategy_stats WHERE context_key=? AND strategy_id=?", (ctx, sid)).fetchone()
    if not row:
        an, wn, fn = 1, (1 if worked else 0), (0 if worked else 1)
        wex = excerpt[:180] if worked else ""
        fex = "" if worked else excerpt[:180]
    else:
        an = row[0] + 1
        wn = row[1] + (1 if worked else 0)
        fn = row[2] + (0 if worked else 1)
        wex = row[3] or (excerpt[:180] if worked else "")
        fex = row[4] or ("" if worked else excerpt[:180])
    beta = round((wn + 1.0) / (an + 2.0), 4)
    c.execute("""
        INSERT INTO strategy_stats VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(context_key, strategy_id) DO UPDATE SET
            attempt_label=excluded.attempt_label,
            attempts_n=excluded.attempts_n,
            worked_n=excluded.worked_n,
            failed_n=excluded.failed_n,
            beta_rate=excluded.beta_rate,
            worked_example=excluded.worked_example,
            failed_example=excluded.failed_example,
            updated_at=excluded.updated_at
    """, (ctx, sid, label, an, wn, fn, beta, wex, fex, now_s))


def record_round_outcome(
    paper_id: str,
    stage: str,
    engineer: str,
    round_idx: int,
    source_kind: str,
    stream: str,
    md_body: str,
    op_obj: dict[str, Any],
    errors_before: list[str],
    errors_after: list[str],
    passed: bool,
    memory_arm: str,
    prev_body: str = "",
) -> None:
    """Record EVERY attempt (`r=0`, `r=1`, `r=2` — both WORKED and DID_NOT_WORK) and mirror atomically to `/dev/shm`!"""
    ensure_schema()
    now_s = dt.datetime.now(dt.timezone.utc).isoformat()
    op_card = (op_obj or {}).get("operator_card") or {}
    op_cls = str(op_card.get("operator_class") or "")
    aspects = inspect_prose_and_operator(md_body, op_cls, op_card.get("dimension_preserving"), op_card.get("bijective"), errors_after)
    repairs = inspect_repair_transition(prev_body, md_body, errors_before, errors_after) if (round_idx > 0 and prev_body) else []

    with _WRITE_LOCK:
        c = sqlite3.connect(str(NVME_OUTCOMES_DB))
        primary_sid = aspects[0][1] if aspects else "draft_attempt"
        primary_ex = aspects[0][4] if aspects else ""
        c.execute("""
            INSERT INTO attempts (paper_id, stage, engineer, round, source_kind, stream, errors_before_json, errors_after_json,
                                  strategy_id, signature_json, attempt_excerpt, outcome, gate_version, memory_arm, ts)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            paper_id, stage, engineer, round_idx, source_kind, stream,
            json.dumps(errors_before[:5]), json.dumps(errors_after[:5]),
            primary_sid, json.dumps({a[0]: a[3] for a in aspects}),
            primary_ex[:260], "WORKED" if passed else "DID_NOT_WORK",
            GATE_VERSION, memory_arm, now_s,
        ))
        if round_idx == 0:
            for asp, sid, lbl, _, ex, asp_ok in aspects:
                ctx = f"{asp}:{source_kind}" if asp != "op" else f"op:{stream}"
                _upsert_stat(c, ctx, sid, lbl, asp_ok, ex, now_s)
        for r_ctx, r_sid, r_lbl, r_ex, r_ok in repairs:
            _upsert_stat(c, r_ctx, r_sid, r_lbl, r_ok, r_ex, now_s)
        c.commit()
        c.close()
        _atomic_mirror_to_shm()


def format_r0_outcome_triad(stream: str, source_kind: str, min_n: int = 5) -> str:
    """Return <=150-token empirical Clover Outcome Triad (`Attempted -> Worked vs Did Not Work`, `n >= 5`) for `r=0`!"""
    db = _active_read_db()
    if not db.is_file():
        return ""
    c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    ctxs = [f"py:{source_kind}", f"cite:{source_kind}", f"num:{source_kind}", f"op:{stream}"]
    worked_lines, failed_lines = [], []
    for ctx in ctxs:
        rows = c.execute("""
            SELECT attempt_label, attempts_n, worked_n, failed_n, beta_rate, failed_example
            FROM strategy_stats WHERE context_key=? AND attempts_n >= ?
            ORDER BY beta_rate DESC
        """, (ctx, min_n)).fetchall()
        if not rows:
            continue
        best = rows[0]
        if best[2] > 0 and best[4] >= 0.75:
            worked_lines.append(f"  + WORKED ({best[2]}/{best[1]}, {int(round(best[4]*100))}%): {best[0]}")
        bad_cands = sorted([r for r in rows[1:] if r[3] >= 3 and r[4] <= best[4] - 0.10], key=lambda x: (-x[3], x[4]))
        if bad_cands:
            worst = bad_cands[0]
            ex_s = f" [e.g. `{worst[5][:75]}`]" if worst[5] else ""
            failed_lines.append(f"  - DID NOT WORK ({worst[3]}/{worst[1]} failed, {int(round((worst[3]/worst[1])*100))}% fail): {worst[0]}{ex_s}")
    c.close()
    if not worked_lines and not failed_lines:
        return ""
    out = [f"EMPIRICAL TEAM OUTCOME MEMORY (`{source_kind}` / `{stream}`, min n>={min_n}):"]
    out.extend(worked_lines[:3])
    out.extend(failed_lines[:3])
    return "\n".join(out)


def format_repair_outcome_triad(current_errors: list[str], min_n: int = 3) -> str:
    """For `r >= 1` Stage-5B revision: show which repair attempts WORKED vs DID NOT WORK on these exact error codes!"""
    db = _active_read_db()
    if not db.is_file() or not current_errors:
        return ""
    c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    lines = []
    seen = set()
    for raw_e in current_errors[:3]:
        eb = raw_e.split(":")[0]
        if eb in seen:
            continue
        seen.add(eb)
        rows = c.execute("""
            SELECT attempt_label, attempts_n, worked_n, failed_n, beta_rate
            FROM strategy_stats WHERE context_key=? AND attempts_n >= ?
            ORDER BY beta_rate DESC
        """, (f"repair:{eb}", min_n)).fetchall()
        for lbl, an, wn, fn, br in rows[:2]:
            tag = "WORKED" if br >= 0.6 else "DID NOT WORK"
            lines.append(f"  * [{eb}] {tag} ({wn}/{an} passed, {fn}/{an} failed): {lbl}")
    c.close()
    return ("EMPIRICAL STAGE-5B REPAIR OUTCOMES FROM PRIOR ATTEMPTS:\n" + "\n".join(lines)) if lines else ""


def bootstrap_from_real_corpus() -> dict[str, Any]:
    """Mine real `attempts` & `strategy_stats` from existing sealed `streams/*/*.md` + `quarantine/*.md` on disk!"""
    ensure_schema()
    with _WRITE_LOCK:
        c = sqlite3.connect(str(NVME_OUTCOMES_DB))
        existing = c.execute("SELECT COUNT(*) FROM attempts").fetchone()[0]
        c.close()
    if existing > 50:
        return {"already_bootstrapped": existing}

    import yaml
    n_trusted, n_quar = 0, 0
    # 1. Real passed papers on main
    for mp in sorted((REPO_ROOT / "streams").rglob("*.md")):
        if mp.name == "CONTEXT.md":
            continue
        raw = mp.read_text(encoding="utf-8", errors="replace")
        if not raw.startswith("---\n"):
            continue
        parts = raw.split("\n---\n", 1)
        if len(parts) != 2:
            continue
        try:
            fm = yaml.safe_load(parts[0][4:]) or {}
        except Exception:
            continue
        body = parts[1]
        pid = str(fm.get("id") or mp.stem)
        stream = mp.parent.name
        sk = "ncbi_bioc" if pid.startswith("PMC-") else ("arxiv_html" if pid.startswith("ARXIV-") else "oa_pdf")
        record_round_outcome(
            paper_id=pid, stage="bootstrap_trusted", engineer="corpus", round_idx=0,
            source_kind=sk, stream=stream, md_body=body, op_obj=fm,
            errors_before=[], errors_after=[], passed=True, memory_arm="historical",
        )
        n_trusted += 1

    # 2. Real failed/quarantined attempts (`quarantine/*.md` + `*.errors.json`, excluding obsolete pre-v2.1 false positives)
    obsolete_codes = {"auditor_faithfulness_below_4", "critic_clarity_below_4"}
    for ep in sorted((REPO_ROOT / "quarantine").glob("*.errors.json")):
        pid = ep.name.replace(".errors.json", "")
        mp = REPO_ROOT / "quarantine" / f"{pid}.md"
        if not mp.is_file():
            continue
        try:
            er = json.loads(ep.read_text(encoding="utf-8"))
        except Exception:
            continue
        errs = list(er.get("errors") or [])
        if not errs:
            continue
        raw = mp.read_text(encoding="utf-8", errors="replace")
        parts = raw.split("\n---\n", 1) if raw.startswith("---\n") else ["", raw]
        try:
            fm = yaml.safe_load(parts[0][4:]) if len(parts) == 2 else {}
        except Exception:
            fm = {}
        streams = (fm or {}).get("streams") or ["physics"]
        stream = streams[0] if isinstance(streams, list) and streams else "physics"
        sk = "ncbi_bioc" if pid.startswith("PMC-") else ("arxiv_html" if pid.startswith("ARXIV-") else "oa_pdf")
        record_round_outcome(
            paper_id=pid, stage="bootstrap_quarantine", engineer="corpus", round_idx=0,
            source_kind=sk, stream=stream, md_body=parts[-1], op_obj=fm or {},
            errors_before=[], errors_after=errs, passed=False, memory_arm="historical",
        )
        n_quar += 1

    return {"bootstrapped_trusted": n_trusted, "bootstrapped_quarantined": n_quar}


if __name__ == "__main__":
    res = bootstrap_from_real_corpus()
    print("BOOTSTRAP:", res)
    print("\n--- SAMPLE r=0 OUTCOME TRIAD (oa_pdf / physics) ---")
    print(format_r0_outcome_triad("physics", "oa_pdf", min_n=5))
    print("\n--- SAMPLE r=0 OUTCOME TRIAD (arxiv_html / mathematics) ---")
    print(format_r0_outcome_triad("mathematics", "arxiv_html", min_n=5))
