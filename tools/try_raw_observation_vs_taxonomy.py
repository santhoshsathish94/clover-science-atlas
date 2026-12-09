#!/usr/bin/env python3
"""Try Santhosh's Raw-Observation Lens vs Pre-Fixed 30-Box Taxonomy on 30 Post-Cutoff (`ARXIV-25/26`) Problems.

Zero pre-fixed outcome expected:
  - Arm 1 (`taxonomy_boxes`): Predicts by picking from our 30 pre-defined `operator_class` boxes + proposing a trick.
  - Arm 2 (`raw_observation`): Strips ALL taxonomy labels away. Simply observes:
      1. Walk step-by-step through what is physically/mathematically happening right now: where is signal leaking, two things getting mixed/summed together, or the ruler bending?
      2. What ordinary assumption is everyone taking for granted?
      3. What stays constant no matter what?
      4. What single plain change (taking away the leak/mixing or leaning on what stays constant) directly resolves it?
  - Blind A/B Judge (`T=0`, coin-flipped order, blind to arm): Scores both against the hidden ground-truth `the_trick` AND records head-to-head preference (`raw_observation` vs `taxonomy_boxes` vs `tie`)!
"""
from __future__ import annotations

import concurrent.futures
import hashlib
import json
import re
import sys
import yaml
from pathlib import Path
from typing import Any
import requests as _rq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pg_atlas as PG
import run_specialized_5squad_pipeline as _P

REPO_ROOT = Path("/opt/clover-atlas/repo")
SCHEMA = json.loads((REPO_ROOT / "schema.json").read_text(encoding="utf-8"))
EXCLUDED_OPS = {"unclassified_novel", "problem_reduction_or_unified_interface", "change_of_representation"}
SPECIFIC_OPS = [op for op in SCHEMA["operator_classes"] if op != "unclassified_novel"]

_PORTS = [b["local_port_base"] + g for b in _P.BOXES for g in range(4)]


def _call_one(idx_and_req: tuple[int, dict[str, Any]]) -> str:
    idx, req = idx_and_req
    for attempt in range(5):
        port = _PORTS[(idx + attempt * 5) % len(_PORTS)]
        try:
            r = _rq.post(f"http://127.0.0.1:{port}/v1/chat/completions", json=req, timeout=(3.0, 80.0))
            if r.status_code == 200:
                return ((r.json().get("choices") or [{}])[0].get("message") or {}).get("content") or ""
        except Exception:
            pass
    return ""


def _batch(reqs: list[dict[str, Any]]) -> list[str]:
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        return list(ex.map(_call_one, enumerate(reqs)))


def _parse_json(txt: str) -> dict[str, Any]:
    m = re.search(r"\{.*\}", txt, re.DOTALL)
    if m:
        try:
            return json.loads(m.group(0))
        except Exception:
            pass
    return {}


def main() -> None:
    with PG.ro_conn() as conn:
        rows = conn.cursor().execute("""
            SELECT n.id, n.year, (n.streams_json::jsonb)->>0 AS stream,
                   (n.operator_json::jsonb)->>'operator_class' AS gt_op, n.path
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
        fm = yaml.safe_load(mp.read_text(encoding="utf-8").split("\n---\n", 1)[0][4:]) or {}
        ps = fm.get("problem_structure") or {}
        fas = fm.get("failed_attempts") or []
        gt_trick = str(fm.get("the_trick") or "")
        if not ps or not fas or len(gt_trick) < 30:
            continue
        items.append({
            "id": pid, "year": yr, "stream": st, "gt_trick": gt_trick,
            "ps": {k: ps.get(k, "") for k in ("objects", "unknown", "constraints", "objective", "regime", "invariants")},
            "fas": [f.get("why_it_failed") for f in fas[:3] if isinstance(f, dict)],
        })
        if len(items) >= 30:
            break

    sys_tax = (
        "Classify this masked problem into one of our pre-defined operator_class categories and propose a 3-sentence solution mechanism.\n"
        f"Allowed `operator_class`: {' | '.join(SPECIFIC_OPS)}\n"
        'Output ONLY JSON: {"operator_class": "...", "mechanism": "3 sentences."}'
    )
    sys_obs = (
        "Forget all academic categories and operator labels. Strip this problem down to plain, direct observation:\n"
        "1. Walk step-by-step through what is physically or mathematically happening right now: where is signal leaking, where are distinct things being mixed/averaged together, or where is the measurement bending?\n"
        "2. What hidden assumption are prior attempts taking for granted?\n"
        "3. What stays constant (conserved, symmetric, or fixed) no matter what?\n"
        "4. Without adding complicated machinery, what single direct change stops that leak/mixing or leans on what stays constant?\n"
        'Output ONLY JSON: {"what_is_happening": "...", "hidden_assumption": "...", "what_stays_constant": "...", "mechanism": "3 plain, concrete sentences describing the exact move."}'
    )

    tax_reqs, obs_reqs = [], []
    for it in items:
        u_txt = f"Stream: {it['stream']}\nProblem State:\n{json.dumps(it['ps'], indent=2)}\n\nWhere Prior Attempts Broke:\n" + "\n".join(f"- {w}" for w in it["fas"])
        tax_reqs.append({"model": "qwen4-35b-a3b", "temperature": 0.0, "max_tokens": 380, "reasoning_effort": "off", "messages": [{"role": "system", "content": sys_tax}, {"role": "user", "content": u_txt}]})
        obs_reqs.append({"model": "qwen4-35b-a3b", "temperature": 0.0, "max_tokens": 950, "reasoning_effort": "off", "messages": [{"role": "system", "content": sys_obs}, {"role": "user", "content": u_txt}]})

    tax_outs = _batch(tax_reqs)
    obs_outs = _batch(obs_reqs)

    judge_reqs, coins = [], []
    for i, it in enumerate(items):
        m_tax = str(_parse_json(tax_outs[i]).get("mechanism") or tax_outs[i][:350])
        m_obs = str(_parse_json(obs_outs[i]).get("mechanism") or obs_outs[i][:350])
        coin = int(hashlib.sha256(f"obs_vs_tax:{it['id']}".encode()).hexdigest()[:2], 16) % 2 == 0
        coins.append(coin)
        ca, cb = (m_obs, m_tax) if coin else (m_tax, m_obs)
        jp = (
            f"Actual Ground-Truth Mechanism From the Paper:\n{it['gt_trick']}\n\n"
            f"Candidate A:\n{ca}\n\n"
            f"Candidate B:\n{cb}\n\n"
            "Blindly compare Candidate A and Candidate B against the actual ground-truth mechanism (penalize vague buzzwords; reward capturing the real concrete physical/mathematical move). "
            'Output ONLY JSON: {"score_a": 0-5, "score_b": 0-5, "winner": "A" | "B" | "tie"}'
        )
        judge_reqs.append({"model": "qwen4-35b-a3b", "temperature": 0.0, "max_tokens": 120, "reasoning_effort": "off", "messages": [{"role": "user", "content": jp}]})

    j_outs = _batch(judge_reqs)

    obs_wins = tax_wins = ties = 0
    obs_sum = tax_sum = 0.0
    examples = []
    for i, it in enumerate(items):
        jo = _parse_json(j_outs[i])
        sa, sb = float(jo.get("score_a") or 0), float(jo.get("score_b") or 0)
        w = str(jo.get("winner") or "tie").upper()
        s_obs, s_tax = (sa, sb) if coins[i] else (sb, sa)
        obs_sum += s_obs
        tax_sum += s_tax
        if (w == "A" and coins[i]) or (w == "B" and not coins[i]) or (w not in ("A","B") and s_obs > s_tax):
            obs_wins += 1
            verdict_w = "RAW_OBSERVATION"
        elif (w == "B" and coins[i]) or (w == "A" and not coins[i]) or (w not in ("A","B") and s_tax > s_obs):
            tax_wins += 1
            verdict_w = "TAXONOMY_BOX"
        else:
            ties += 1
            verdict_w = "TIE"
        if s_obs >= s_tax + 1 and len(examples) < 4:
            examples.append({
                "id": it["id"], "stream": it["stream"], "scores": f"obs={s_obs:.0f}/5 vs tax={s_tax:.0f}/5",
                "gt_trick": it["gt_trick"][:200],
                "obs_obj": _parse_json(obs_outs[i]),
                "tax_mech": str(_parse_json(tax_outs[i]).get("mechanism") or "")[:200],
            })

    res = {
        "n_post_cutoff_2025_2026": len(items),
        "raw_observation_mean_score": round(obs_sum / max(1, len(items)), 2),
        "taxonomy_box_mean_score": round(tax_sum / max(1, len(items)), 2),
        "head_to_head": {"raw_observation_wins": obs_wins, "taxonomy_box_wins": tax_wins, "ties": ties},
        "concrete_examples": examples,
    }
    (REPO_ROOT / "benchmarks" / "RAW-OBSERVATION-VS-TAXONOMY-V1.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
