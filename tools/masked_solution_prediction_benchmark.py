#!/usr/bin/env python3
"""Post-Cutoff (`2025-2026`) Masked-Solution Prediction Benchmark (`WITH` vs `WITHOUT` Clover Science Atlas).

Evaluates whether Clover's distilled knowledge graph enables *prediction* on unseen post-cutoff problems
(not merely retrospective explanation):
  - Targets: Sealed breakthroughs with `year >= 2025` and specific `operator_class` (zero title/author/solution shown).
  - Input shown to solver: ONLY `problem_structure` (`objects`, `unknown`, `constraints`, `objective`, `regime`) + `failed_attempts`.
  - Arm A (`no_atlas`): Solver predicts `(top1_operator, top3_operators, proposed_mechanism)` from scratch (`T=0`).
  - Arm B (`with_atlas`): Solver receives top-5 structurally analogous *other* solved problems (`id != target_id`) recalled from PostgreSQL `problem_structures` + `failed_attempts` (`T=0`).
  - Scoring: (1) Exact Top-1 and Top-3 ground-truth `operator_class` hit rate, and (2) Blind A/B-randomized judge score (`0-5`) against the hidden ground-truth `the_trick`.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import urllib.request
import yaml
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pg_atlas as PG

REPO_ROOT = Path("/opt/clover-atlas/repo")
SCHEMA = json.loads((REPO_ROOT / "schema.json").read_text(encoding="utf-8"))
EXCLUDED_OPS = {"unclassified_novel", "problem_reduction_or_unified_interface", "change_of_representation"}
SPECIFIC_OPS = [op for op in SCHEMA["operator_classes"] if op not in {"unclassified_novel"}]


import concurrent.futures
import requests as _rq
import run_specialized_5squad_pipeline as _P

_FLEET = None

def _call_one(idx_and_req: tuple[int, dict[str, Any]]) -> str:
    idx, req = idx_and_req
    global _FLEET
    eids = sorted(_FLEET.eng_info.keys())
    for attempt in range(4):
        info = _FLEET.eng_info[eids[(idx + attempt * 5) % len(eids)]]
        hdrs = {"Content-Type": "application/json"}
        if info.get("gw_key"):
            hdrs["Authorization"] = f"Bearer {info['gw_key']}"
        try:
            r = _rq.post(f"{info['local_url']}/v1/chat/completions", headers=hdrs, json=req, timeout=(4.0, 75.0))
            if r.status_code == 200:
                return ((r.json().get("choices") or [{}])[0].get("message") or {}).get("content") or ""
        except Exception:
            pass
    return ""

def _batch_chat(reqs: list[dict[str, Any]]) -> list[str]:
    global _FLEET
    if _FLEET is None:
        _FLEET = _P.FleetManager()
        for b in _P.BOXES:
            for g in range(4):
                eid = f"eng-{b['base_eng'] + g:02d}"
                _FLEET.eng_info[eid] = {"local_url": f"http://127.0.0.1:{b['local_port_base'] + g}", "gw_key": ""}
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        return list(ex.map(_call_one, enumerate(reqs)))


def _parse_json_obj(txt: str) -> dict[str, Any]:
    m = re.search(r"\{.*\}", txt, re.DOTALL)
    if m:
        try:
            return json.loads(m.group(0))
        except Exception:
            pass
    return {}


def _recall_structural_analogs(ps_text: str, exclude_id: str, top_k: int = 5) -> str:
    words = [w for w in re.findall(r"[a-zA-Z]{4,}", ps_text.lower()) if w not in {"that","with","from","this","into","over","under","problem","target","given"}][:14]
    if not words:
        return ""
    tsq = " | ".join(words)
    with PG.ro_conn() as conn:
        rows = conn.cursor().execute("""
            SELECT ps.problem_id, (n.streams_json::jsonb)->>0, (n.operator_json::jsonb)->>'operator_class',
                   n.one_sentence_insight, (n.operator_json::jsonb)->>'transformation',
                   ts_rank_cd(ps.fts_struct, to_tsquery('english', %s)) AS rnk
            FROM problem_structures ps
            JOIN nodes n ON n.id = ps.problem_id
            WHERE ps.problem_id != %s
              AND (n.operator_json::jsonb)->>'operator_class' != 'unclassified_novel'
              AND ps.fts_struct @@ to_tsquery('english', %s)
            ORDER BY rnk DESC LIMIT %s
        """, (tsq, exclude_id, tsq, top_k)).fetchall()
    if not rows:
        return ""
    lines = ["STRUCTURALLY ANALOGOUS SOLVED PROBLEMS FROM CLOVER SCIENCE ATLAS (different problems across streams):"]
    for pid, st, op, ins, trf, _ in rows:
        lines.append(f"- [{st} | operator=`{op}`]: {str(ins or '')[:140]} | Move: {str(trf or '')[:140]}")
    return "\n".join(lines)


def run_benchmark(max_items: int = 30) -> dict[str, Any]:
    with PG.ro_conn() as conn:
        rows = conn.cursor().execute("""
            SELECT n.id, n.year, (n.streams_json::jsonb)->>0 AS stream,
                   (n.operator_json::jsonb)->>'operator_class' AS gt_op,
                   n.path
            FROM nodes n
            WHERE n.kind = 'solved_problem' AND (n.id LIKE 'ARXIV-25%' OR n.id LIKE 'ARXIV-26%')
            ORDER BY n.id
        """).fetchall()

    items = []
    for pid, yr, st, gt_op, rel_p in rows:
        if not gt_op or gt_op in EXCLUDED_OPS or not rel_p:
            continue
        mp = REPO_ROOT / rel_p
        if not mp.is_file():
            continue
        raw = mp.read_text(encoding="utf-8")
        fm = yaml.safe_load(raw.split("\n---\n", 1)[0][4:]) or {}
        ps = fm.get("problem_structure") or {}
        fas = fm.get("failed_attempts") or []
        gt_trick = str(fm.get("the_trick") or "")
        if not ps or not fas or len(gt_trick) < 30:
            continue
        items.append({
            "id": pid, "year": yr, "stream": st, "gt_op": gt_op, "gt_trick": gt_trick,
            "ps": {k: ps.get(k, "") for k in ("objects", "unknown", "constraints", "objective", "regime")},
            "fas": [{"failure_class": f.get("failure_class"), "why_it_failed": f.get("why_it_failed")} for f in fas[:3] if isinstance(f, dict)],
        })
        if len(items) >= max_items:
            break

    ops_str = " | ".join(SPECIFIC_OPS)
    no_atlas_reqs, with_atlas_reqs = [], []
    sys_msg = (
        "You are solving a blind scientific mechanism prediction task. Given ONLY a problem's mathematical/physical structure "
        "and why prior approaches failed (with title, authors, and solution masked), predict the winning operator_class and mechanism. "
        f"Allowed `operator_class` values: {ops_str}\n"
        'Output ONLY valid JSON: {"top1_operator": "...", "top3_operators": ["...", "...", "..."], "predicted_mechanism": "2-3 sentences proposing the concrete mathematical/physical trick."}'
    )

    for it in items:
        prob_desc = (
            f"Discipline: {it['stream']} (Publication Year: {it['year']} — post-cutoff)\n"
            f"Problem Structure:\n{json.dumps(it['ps'], indent=2)}\n\n"
            f"Failed Prior Approaches:\n{json.dumps(it['fas'], indent=2)}\n"
        )
        ps_flat = " ".join(str(v) for v in it["ps"].values()) + " " + " ".join(str(f.get("why_it_failed","")) for f in it["fas"])
        analog_block = _recall_structural_analogs(ps_flat, exclude_id=it["id"], top_k=5)
        no_atlas_reqs.append({"model": "qwen4-35b-a3b", "temperature": 0.0, "max_tokens": 350, "reasoning_effort": "off", "messages": [{"role": "system", "content": sys_msg}, {"role": "user", "content": prob_desc}]})
        with_atlas_reqs.append({"model": "qwen4-35b-a3b", "temperature": 0.0, "max_tokens": 350, "reasoning_effort": "off", "messages": [{"role": "system", "content": sys_msg}, {"role": "user", "content": (analog_block + "\n\n" if analog_block else "") + prob_desc}]})

    no_outs = _batch_chat(no_atlas_reqs)
    wi_outs = _batch_chat(with_atlas_reqs)

    # Blind A/B randomized judge on `predicted_mechanism` vs `gt_trick`!
    judge_reqs = []
    flip_coins = []
    for idx, it in enumerate(items):
        p_no = _parse_json_obj(no_outs[idx]).get("predicted_mechanism", "")
        p_wi = _parse_json_obj(wi_outs[idx]).get("predicted_mechanism", "")
        coin = int(hashlib.sha256(it["id"].encode()).hexdigest()[:2], 16) % 2 == 0
        flip_coins.append(coin)
        cand_a, cand_b = (p_wi, p_no) if coin else (p_no, p_wi)
        j_prompt = (
            f"Ground-Truth Mechanism That Actually Solved the Problem:\n{it['gt_trick']}\n\n"
            f"Candidate Prediction A:\n{cand_a}\n\n"
            f"Candidate Prediction B:\n{cand_b}\n\n"
            "Score each candidate 0-5 on mechanistic structural match to the ground-truth trick (blind to identity). "
            'Output ONLY JSON: {"score_a": 0-5, "score_b": 0-5}'
        )
        judge_reqs.append({"model": "qwen4-35b-a3b", "temperature": 0.0, "max_tokens": 120, "reasoning_effort": "off", "messages": [{"role": "user", "content": j_prompt}]})

    j_outs = _batch_chat(judge_reqs)

    n = len(items)
    no_t1 = no_t3 = wi_t1 = wi_t3 = 0
    no_j_sum = wi_j_sum = 0.0
    rows_md = []
    for idx, it in enumerate(items):
        o_no = _parse_json_obj(no_outs[idx])
        o_wi = _parse_json_obj(wi_outs[idx])
        gt = it["gt_op"]
        n1 = str(o_no.get("top1_operator") or "")
        n3 = ([n1] + [str(x) for x in (o_no.get("top3_operators") or []) if str(x) != n1])[:3]
        w1 = str(o_wi.get("top1_operator") or "")
        w3 = ([w1] + [str(x) for x in (o_wi.get("top3_operators") or []) if str(x) != w1])[:3]
        no_t1 += int(n1 == gt)
        no_t3 += int(gt in n3[:3])
        wi_t1 += int(w1 == gt)
        wi_t3 += int(gt in w3[:3])

        jo = _parse_json_obj(j_outs[idx])
        sa, sb = float(jo.get("score_a") or 0), float(jo.get("score_b") or 0)
        s_wi, s_no = (sa, sb) if flip_coins[idx] else (sb, sa)
        no_j_sum += s_no
        wi_j_sum += s_wi
        rows_md.append(f"| `{it['id']}` ({it['year']}, `{it['stream']}`) | `{gt}` | `{n1}` ({'HIT' if n1==gt else 'miss'}) | `{w1}` ({'HIT' if w1==gt else 'miss'}) | {s_no:.0f}/5 | {s_wi:.0f}/5 |")

    summary = {
        "n_post_cutoff_2025_2026": n,
        "no_atlas_top1": f"{no_t1}/{n} ({100*no_t1/max(1,n):.1f}%)",
        "with_atlas_top1": f"{wi_t1}/{n} ({100*wi_t1/max(1,n):.1f}%)",
        "no_atlas_top3": f"{no_t3}/{n} ({100*no_t3/max(1,n):.1f}%)",
        "with_atlas_top3": f"{wi_t3}/{n} ({100*wi_t3/max(1,n):.1f}%)",
        "no_atlas_blind_mech_score": round(no_j_sum / max(1, n), 2),
        "with_atlas_blind_mech_score": round(wi_j_sum / max(1, n), 2),
    }

    bdir = REPO_ROOT / "benchmarks"
    bdir.mkdir(parents=True, exist_ok=True)
    md_out = [
        "# Post-Cutoff (`2025–2026`) Masked-Solution Prediction Benchmark (`v1`)\n",
        "- **Methodological Caveat (v1):** `problem_structure` was read from the record's domain-light problem slots (with title, authors, `the_trick`, and `operator_card` masked); `v2` will extract `problem_structure` strictly from pre-method introduction spans only.",
        "- **Purpose:** Evaluates predictive utility (not retrospective explanation) on **post-cutoff `2025–2026` breakthroughs** with title, authors, solution, and operator card completely masked.",
        "- **Input Shown:** Only `problem_structure` (`objects`, `unknown`, `constraints`, `objective`, `regime`) + `failed_attempts`.",
        "- **Arms Compared (Paired Within-Problem, `T = 0`):** `no_atlas` (zero retrieval) vs `with_atlas` (top-5 structurally analogous *other* solved problems retrieved from PostgreSQL `problem_structures` `GIN(fts_struct)`, excluding target).\n",
        "## Aggregate Results\n",
        "| Metric | `no_atlas` (Scratch) | `with_atlas` (5-Slot Structural Retrieval) |",
        "|---|---|---|",
        f"| **Post-Cutoff Problems (`2025–2026`)** | `{n}` | `{n}` |",
        f"| **Exact Top-1 Operator Prediction** | `{summary['no_atlas_top1']}` | **`{summary['with_atlas_top1']}`** |",
        f"| **Top-3 Operator Recall** | `{summary['no_atlas_top3']}` | **`{summary['with_atlas_top3']}`** |",
        f"| **Blind Order-Randomized Mechanism Score (`0–5`)** | `{summary['no_atlas_blind_mech_score']} / 5.0` | **`{summary['with_atlas_blind_mech_score']} / 5.0`** |\n",
        "## Per-Paper Audit Trail\n",
        "| Post-Cutoff Paper | Ground-Truth Operator | `no_atlas` Top-1 | `with_atlas` Top-1 | `no_atlas` Mech | `with_atlas` Mech |",
        "|---|---|---|---|---:|---:|",
    ] + rows_md + [""]
    (bdir / "MASKED-SOLUTION-PREDICTION-V1.md").write_text("\n".join(md_out), encoding="utf-8")
    return summary


if __name__ == "__main__":
    print(json.dumps(run_benchmark(30), indent=2))
