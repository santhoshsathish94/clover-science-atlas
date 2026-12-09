#!/usr/bin/env python3
"""Clover Cycle Outcome-Triad Memory (`What Was Attempted` x `What Worked` x `What Did Not Work`) on PostgreSQL 16 MVCC."""
from __future__ import annotations

import ast
import datetime as dt
import json
import re
from pathlib import Path
from typing import Any

import pg_atlas as PG

REPO_ROOT = Path("/opt/clover-atlas/repo")
GATE_VERSION = "v2.3-pg"
CODE_BLOCK_RE = re.compile(r"```python\s*\n(.*?)```", re.DOTALL)
SPAN_TAG_RE = re.compile(r"\[(?:s:\d{3}|d:[a-zA-Z0-9_:-]+)\]")


def ensure_schema() -> None:
    return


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



def _upsert_stat_pg(cur: Any, ctx: str, sid: str, label: str, worked: bool, excerpt: str) -> None:
    w_inc = 1 if worked else 0
    f_inc = 0 if worked else 1
    wex = excerpt[:180] if worked else ""
    fex = "" if worked else excerpt[:180]
    cur.execute("""
        INSERT INTO strategy_stats (context_key, strategy_id, attempt_label, attempts_n, worked_n, failed_n, beta_rate, worked_example, failed_example, updated_at)
        VALUES (%s, %s, %s, 1, %s, %s, (%s + 1.0) / 3.0, %s, %s, now())
        ON CONFLICT (context_key, strategy_id) DO UPDATE SET
            attempt_label = EXCLUDED.attempt_label,
            attempts_n = strategy_stats.attempts_n + 1,
            worked_n = strategy_stats.worked_n + %s,
            failed_n = strategy_stats.failed_n + %s,
            beta_rate = ROUND(((strategy_stats.worked_n + %s + 1.0) / (strategy_stats.attempts_n + 3.0))::numeric, 4)::double precision,
            worked_example = CASE WHEN strategy_stats.worked_example = '' THEN EXCLUDED.worked_example ELSE strategy_stats.worked_example END,
            failed_example = CASE WHEN strategy_stats.failed_example = '' THEN EXCLUDED.failed_example ELSE strategy_stats.failed_example END,
            updated_at = now()
    """, (ctx, sid, label, w_inc, f_inc, w_inc, wex, fex, w_inc, f_inc, w_inc))


def record_round_outcome(
    paper_id: str, stage: str, engineer: str, round_idx: int, source_kind: str, stream: str,
    md_body: str, op_obj: dict[str, Any], errors_before: list[str], errors_after: list[str],
    passed: bool, memory_arm: str, prev_body: str = "",
) -> None:
    op_card = (op_obj or {}).get("operator_card") or {}
    op_cls = str(op_card.get("operator_class") or "")
    aspects = inspect_prose_and_operator(md_body, op_cls, op_card.get("dimension_preserving"), op_card.get("bijective"), errors_after)
    repairs = inspect_repair_transition(prev_body, md_body, errors_before, errors_after) if (round_idx > 0 and prev_body) else []
    primary_sid = aspects[0][1] if aspects else "draft_attempt"
    primary_ex = aspects[0][4] if aspects else ""

    with PG.rw_conn() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO attempts (paper_id, stage, engineer, round, source_kind, stream, errors_before_json, errors_after_json,
                                  strategy_id, signature_json, attempt_excerpt, outcome, gate_version, memory_arm, ts)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,now())
        """, (
            paper_id, stage, engineer, round_idx, source_kind, stream,
            json.dumps(errors_before[:5]), json.dumps(errors_after[:5]),
            primary_sid, json.dumps({a[0]: a[3] for a in aspects}),
            primary_ex[:260], "WORKED" if passed else "DID_NOT_WORK",
            GATE_VERSION, memory_arm,
        ))
        if round_idx == 0:
            for asp, sid, lbl, _, ex, asp_ok in aspects:
                ctx = f"{asp}:{source_kind}" if asp != "op" else f"op:{stream}"
                _upsert_stat_pg(cur, ctx, sid, lbl, asp_ok, ex)
        for r_ctx, r_sid, r_lbl, r_ex, r_ok in repairs:
            _upsert_stat_pg(cur, r_ctx, r_sid, r_lbl, r_ok, r_ex)
        conn.commit()


def format_r0_outcome_triad(stream: str, source_kind: str, min_n: int = 5) -> str:
    ctxs = [f"py:{source_kind}", f"cite:{source_kind}", f"num:{source_kind}", f"op:{stream}"]
    worked_lines, failed_lines = [], []
    with PG.ro_conn() as conn:
        cur = conn.cursor()
        for ctx in ctxs:
            cur.execute("""
                SELECT attempt_label, attempts_n, worked_n, failed_n, beta_rate, failed_example
                FROM strategy_stats WHERE context_key = %s AND attempts_n >= %s
                ORDER BY beta_rate DESC
            """, (ctx, min_n))
            rows = cur.fetchall()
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
    if not worked_lines and not failed_lines:
        return ""
    out = [f"EMPIRICAL TEAM OUTCOME MEMORY (`{source_kind}` / `{stream}`, min n>={min_n}):"]
    out.extend(worked_lines[:3])
    out.extend(failed_lines[:3])
    return "\n".join(out)


def format_repair_outcome_triad(current_errors: list[str], min_n: int = 2) -> str:
    if not current_errors:
        return ""
    lines, seen = [], set()
    with PG.ro_conn() as conn:
        cur = conn.cursor()
        for raw_e in current_errors[:3]:
            eb = raw_e.split(":")[0]
            if eb in seen:
                continue
            seen.add(eb)
            cur.execute("""
                SELECT attempt_label, attempts_n, worked_n, failed_n, beta_rate
                FROM strategy_stats WHERE context_key = %s AND attempts_n >= %s
                ORDER BY beta_rate DESC LIMIT 2
            """, (f"repair:{eb}", min_n))
            for lbl, an, wn, fn, br in cur.fetchall():
                tag = "WORKED" if br >= 0.6 else "DID NOT WORK"
                lines.append(f"  * [{eb}] {tag} ({wn}/{an} passed, {fn}/{an} failed): {lbl}")
    return ("EMPIRICAL STAGE-5B REPAIR OUTCOMES FROM PRIOR ATTEMPTS:\n" + "\n".join(lines)) if lines else ""
