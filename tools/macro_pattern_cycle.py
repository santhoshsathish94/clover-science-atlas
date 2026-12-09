#!/usr/bin/env python3
"""Macro-Scale Clover Cycle (`Context -> Direction -> Execution -> Outcome -> Growth`) on PostgreSQL 16 MVCC."""
from __future__ import annotations

import ast
import datetime as dt
import math
import re
import subprocess
import tempfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import pg_atlas as PG

REPO_ROOT = Path("/opt/clover-atlas/repo")
PY_FENCE_RE = re.compile(r"```python\s*\n(.*?)```", re.DOTALL)
TITLE_RE = re.compile(r"^#{1,3}\s+(.+)$", re.MULTILINE)


def _is_nontrivial_python_test(code: str) -> tuple[bool, str]:
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return False, f"SyntaxError: {exc.msg}"
    asserts = [n for n in ast.walk(tree) if isinstance(n, ast.Assert)]
    if not asserts:
        return False, "no_assert_statement"
    non_vacuous = sum(1 for a in asserts if not (isinstance(a.test, ast.Constant) and bool(a.test.value) is True))
    if non_vacuous == 0:
        return False, "vacuous_assert_true"
    return True, f"{non_vacuous}_nontrivial_asserts"


def _run_sandboxed_python(code: str) -> tuple[bool, str]:
    wrapper = (
        "import resource\n"
        "resource.setrlimit(resource.RLIMIT_CPU, (4, 4))\n"
        "resource.setrlimit(resource.RLIMIT_AS, (4*1024*1024*1024, 4*1024*1024*1024))\n"
        + code
    )
    with tempfile.TemporaryDirectory(prefix="clover_macro_sbx_") as td:
        sp = Path(td) / "check.py"
        sp.write_text(wrapper, encoding="utf-8")
        try:
            r = subprocess.run(
                ["/opt/clover-atlas/venv/bin/python", "-I", str(sp)],
                cwd=td, capture_output=True, text=True, timeout=6.0,
                env={"PATH": "/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE": "1", "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"},
            )
            if r.returncode == 0:
                return True, "exit_0_all_assertions_held"
            err_tail = (r.stderr or r.stdout or "nonzero_exit").strip().splitlines()[-1][:220]
            return False, err_tail
        except subprocess.TimeoutExpired:
            return False, "TimeoutExpired_6s"


def evaluate_scout_snapshot(mp: Path) -> tuple[str, str, str]:
    """Evaluate ONE `patterns/candidates/scout-snapshot-*.md` and upsert into PostgreSQL `macro_pattern_outcomes`!"""
    ver_dir = REPO_ROOT / "patterns" / "verified"
    fals_dir = REPO_ROOT / "patterns" / "falsified"
    ver_dir.mkdir(parents=True, exist_ok=True)
    fals_dir.mkdir(parents=True, exist_ok=True)

    txt = mp.read_text(encoding="utf-8", errors="replace")
    titles = [t.strip("*# `") for t in TITLE_RE.findall(txt) if len(t.strip()) > 8]
    h_title = titles[0][:180] if titles else mp.stem
    blocks = PY_FENCE_RE.findall(txt)
    pid = mp.stem

    if not blocks:
        if "```python" in txt:
            rung, outc, ev = "truncated_test", "DID_NOT_WORK", "Unclosed ```python fence (script hit max_tokens before closing fence)"
        else:
            rung, outc, ev = "unverified_no_test", "DID_NOT_WORK", "Proposed prose analogy without executable Python falsification script"
    else:
        block_results = []
        for idx_b, b_code in enumerate(blocks):
            nt_ok, nt_msg = _is_nontrivial_python_test(b_code)
            if not nt_ok:
                block_results.append((False, "invalid_script", f"block{idx_b}:{nt_msg}"))
                continue
            ok_run, run_msg = _run_sandboxed_python(b_code)
            kind = "ok" if ok_run else ("math_falsified" if "AssertionError" in run_msg else "invalid_script")
            block_results.append((ok_run, kind, f"block{idx_b}:{run_msg}"))

        if all(x[0] for x in block_results):
            rung, outc = "sandbox_consistent", "WORKED_SANDBOX_CONSISTENT"
            ev = "; ".join(x[2] for x in block_results)[:240]
        elif any(x[1] == "math_falsified" for x in block_results):
            rung, outc = "falsified", "DID_NOT_WORK"
            ev = "; ".join(x[2] for x in block_results if not x[0])[:240]
            dst_f = fals_dir / mp.name
            hdr = f"<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION ({ev}) -->\n"
            dst_f.write_text(hdr + txt, encoding="utf-8")
        else:
            rung, outc = "invalid_test_script", "DID_NOT_WORK"
            ev = "; ".join(x[2] for x in block_results if not x[0])[:240]

    mech_snip = re.sub(r"\s+", " ", txt[:260]).strip()
    with PG.rw_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO macro_pattern_outcomes (pattern_id, source_file, hypothesis_title, attempted_mechanism, epistemic_rung, novelty_status, outcome, evidence_summary, updated_at)
                VALUES (%s,%s,%s,%s,%s,'candidate_unchecked',%s,%s,now())
                ON CONFLICT (pattern_id) DO UPDATE SET
                    epistemic_rung=EXCLUDED.epistemic_rung, outcome=EXCLUDED.outcome, evidence_summary=EXCLUDED.evidence_summary, updated_at=now()
            """, (pid, f"patterns/candidates/{mp.name}", h_title, mech_snip, rung, outc, ev))
        conn.commit()
    return pid, rung, ev


def evaluate_all_scout_candidates() -> dict[str, int]:
    rm_old = REPO_ROOT / "patterns" / "falsified"
    if rm_old.is_dir():
        for f in rm_old.glob("scout-snapshot-*.md"):
            f.unlink()
    counts: Counter[str] = Counter()
    for mp in sorted((REPO_ROOT / "patterns" / "candidates").glob("*.md")):
        _, rung, _ = evaluate_scout_snapshot(mp)
        counts[rung] += 1
    return dict(counts)


def compute_blind_bh_fdr_and_loso_laws(law_version: str = "macro_v1_blind") -> list[dict[str, Any]]:
    """Compute cross-stream `(failure_class -> operator_class)` laws on distinct blind-labelled papers
    and validate out-of-discipline generalizability via Leave-One-Stream-Out (`11 -> 1`)!"""
    excluded_ops = {"unclassified_novel", "problem_reduction_or_unified_interface", "change_of_representation", "unknown"}
    with PG.ro_conn() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT n.id,
                   (n.streams_json::jsonb)->>0 AS stream,
                   (n.operator_json::jsonb)->>'operator_class' AS win_op,
                   ARRAY_AGG(DISTINCT f.failure_class) FILTER (WHERE f.failure_class IS NOT NULL AND f.failure_class != '') AS fcs
            FROM nodes n
            JOIN failed_attempts f ON f.problem_id = n.id
            WHERE n.kind = 'solved_problem'
            GROUP BY n.id, n.streams_json, n.operator_json
        """)
        paper_rows = cur.fetchall()

    papers = [(pid, st, op, set(fcs or [])) for (pid, st, op, fcs) in paper_rows if op and op not in excluded_ops and st and fcs]
    total_papers = len(papers)
    op_paper_cnt = Counter(op for (_, _, op, _) in papers)
    fc_paper_cnt = Counter()
    pair_papers = defaultdict(set)
    pair_streams = defaultdict(set)
    for pid, st, op, fcs in papers:
        for fc in fcs:
            fc_paper_cnt[fc] += 1
            pair_papers[(fc, op)].add(pid)
            pair_streams[(fc, op)].add(st)

    tested_pairs = []
    for fc in sorted(fc_paper_cnt.keys()):
        for op in sorted(op_paper_cnt.keys()):
            k = len(pair_papers[(fc, op)])
            n_fc = fc_paper_cnt[fc]
            p0 = op_paper_cnt[op] / max(1, total_papers)
            expected = n_fc * p0
            lift = (k / max(1e-9, expected)) if k > 0 else 0.0
            pval = 1.0 if k == 0 else sum(math.comb(n_fc, j) * (p0 ** j) * ((1.0 - p0) ** (n_fc - j)) for j in range(k, n_fc + 1))
            tested_pairs.append({
                "fc": fc, "op": op, "k": k, "n_fc": n_fc, "streams_n": len(pair_streams[(fc, op)]),
                "lift": round(lift, 3), "pval": min(1.0, max(1e-16, pval)),
            })

    M = len(tested_pairs)
    tested_pairs.sort(key=lambda x: x["pval"])
    running_min = 1.0
    for rank_idx in range(M - 1, -1, -1):
        running_min = min(running_min, tested_pairs[rank_idx]["pval"] * M / (rank_idx + 1))
        tested_pairs[rank_idx]["bh_q"] = round(running_min, 6)

    all_streams = sorted({st for (_, st, _, _) in papers})
    promoted_laws = []
    for item in tested_pairs:
        if item["bh_q"] >= 0.05 or item["lift"] < 1.8 or item["streams_n"] < 3 or item["k"] < 6:
            continue
        fc, op = item["fc"], item["op"]
        heldout_tested, heldout_hits, heldout_expected = 0, 0, 0.0
        for held_st in all_streams:
            train = [p for p in papers if p[1] != held_st]
            test_fc = [p for p in papers if p[1] == held_st and fc in p[3]]
            if not test_fc:
                continue
            tr_N = len(train)
            tr_fc = sum(1 for p in train if fc in p[3])
            tr_op = sum(1 for p in train if p[2] == op)
            tr_k  = sum(1 for p in train if fc in p[3] and p[2] == op)
            tr_lift = tr_k / max(1e-9, tr_fc * (tr_op / max(1, tr_N)))
            if tr_lift < 1.6:
                continue
            heldout_tested += len(test_fc)
            heldout_hits += sum(1 for p in test_fc if p[2] == op)
            test_all = [p for p in papers if p[1] == held_st]
            stream_base = sum(1 for p in test_all if p[2] == op) / max(1, len(test_all))
            heldout_expected += len(test_fc) * max(stream_base, op_paper_cnt[op] / max(1, total_papers))

        loso_lift = round(heldout_hits / max(1e-9, heldout_expected), 2) if heldout_tested >= 5 else 0.0
        rung = "predictively_supported" if (heldout_tested >= 6 and loso_lift >= 1.6) else "statistically_associated_only"
        item.update({"loso_tested": heldout_tested, "loso_hits": heldout_hits, "loso_lift": loso_lift, "epistemic_rung": rung})
        promoted_laws.append(item)

    with PG.rw_conn() as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM frozen_macro_laws WHERE law_version=%s", (law_version,))
        for lw in promoted_laws:
            cur.execute("""
                INSERT INTO frozen_macro_laws VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (law_version, lw["fc"], lw["op"], lw["k"], lw["streams_n"], lw["lift"], lw["bh_q"], lw["loso_tested"], lw["loso_hits"], lw["loso_lift"], lw["epistemic_rung"]))
        conn.commit()

    ver_dir = REPO_ROOT / "patterns" / "verified"
    ver_dir.mkdir(parents=True, exist_ok=True)
    pred_laws = [x for x in promoted_laws if x["epistemic_rung"] == "predictively_supported"]
    lines_md = [
        "# Predictively Supported Cross-Stream `(Bottleneck -> Operator)` Laws (`macro_v1_blind`)\n",
        f"- **Total Pairs Tested (BH-FDR Controlled):** `{M}` across `{total_papers}` distinct blind-labelled solved problems",
        "- **Out-of-Discipline Validation:** Leave-One-Stream-Out (`11` streams train -> `1` held-out unseen stream test)\n",
        "| Bottleneck (`failure_class`) | Winning Operator (`operator_class`) | Papers (`k`) | Streams | In-Sample Lift | BH-FDR `q` | Held-Out Hits / Tested | Held-Out Predictive Lift |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for lw in sorted(pred_laws, key=lambda z: -z["loso_lift"]):
        lines_md.append(f"| `{lw['fc']}` | `{lw['op']}` | {lw['k']} | {lw['streams_n']}/12 | {lw['lift']}x | {lw['bh_q']} | {lw['loso_hits']}/{lw['loso_tested']} | **{lw['loso_lift']}x** |")
    (ver_dir / "LOSO-PREDICTIVE-CROSS-STREAM-LAWS-V1.md").write_text("\n".join(lines_md) + "\n", encoding="utf-8")
    return promoted_laws


def format_scout_macro_context() -> str:
    """Closed-loop Macro `Context` for `eng-19`: shows BOTH what WORKED (`structurally_verified` / `sandbox_consistent`) AND what DID NOT WORK (`falsified` / `invalid_test_script`)!"""
    with PG.ro_conn() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT pattern_id, epistemic_rung, hypothesis_title, evidence_summary
            FROM macro_pattern_outcomes
            WHERE epistemic_rung IN ('structurally_verified', 'sandbox_consistent')
            ORDER BY CASE WHEN epistemic_rung='structurally_verified' THEN 0 ELSE 1 END, updated_at DESC LIMIT 4
        """)
        worked = cur.fetchall()
        cur.execute("""
            SELECT pattern_id, hypothesis_title, evidence_summary
            FROM macro_pattern_outcomes
            WHERE epistemic_rung IN ('falsified', 'rejected_trivial_generality')
            ORDER BY updated_at DESC LIMIT 5
        """)
        failed = cur.fetchall()
        cur.execute("SELECT epistemic_rung, COUNT(*) FROM macro_pattern_outcomes GROUP BY epistemic_rung")
        r_counts = dict(cur.fetchall())
        cur.execute("""
            SELECT failure_class, operator_class, blind_papers_n, streams_n, loso_predictive_lift
            FROM frozen_macro_laws WHERE epistemic_rung = 'predictively_supported' ORDER BY loso_predictive_lift DESC LIMIT 4
        """)
        laws = cur.fetchall()

    out = ["MACRO CLOVER OUTCOME MEMORY (FROM PRIOR CROSS-STREAM ATTEMPTS):"]
    for fc, op, kn, sn, ll in laws:
        out.append(f"  + PREDICTIVELY SUPPORTED LAW ({kn} papers across {sn} streams, {ll}x held-out lift): bottleneck `{fc}` -> operator `{op}`")
    for pid, rung, tit, ev in worked:
        out.append(f"  + WORKED [{rung}] `{pid}`: {tit[:105]} ({ev[:85]})")
    for pid, tit, ev in failed:
        out.append(f"  - DID NOT WORK [math_falsified] `{pid}`: {tit[:90]} -> DISPROVED BY OWN ASSERTION: {ev[:115]}")
    inv_n = r_counts.get("invalid_test_script", 0) + r_counts.get("unverified_no_test", 0)
    if inv_n:
        out.append(f"  - DID NOT WORK [invalid_or_missing_test]: {inv_n} snapshots failed due to missing `assert`, mixing `sympy.Symbol` with `numpy`, or importing `scipy` (use ONLY `numpy`/`sympy`/stdlib with explicit `assert`!).")
    return "\n".join(out)


if __name__ == "__main__":
    cnts = evaluate_all_scout_candidates()
    print("MACRO_89_SNAPSHOT_OUTCOMES:", cnts)
    laws = compute_blind_bh_fdr_and_loso_laws()
    print(f"BH_FDR_LAWS_TOTAL={len(laws)} | PREDICTIVELY_SUPPORTED={sum(1 for x in laws if x['epistemic_rung']=='predictively_supported')}")
    for lw in sorted(laws, key=lambda z: -z["loso_lift"]):
        print(" ", lw)
    print("\n" + format_scout_macro_context())
