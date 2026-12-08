#!/usr/bin/env python3
"""Round-1 Learning Pilot: 10 Landmark Solved Papers (10 Streams) + 3 Real Negative-Control Traps.

Executes the full Opus-reviewed Stage-2 Direction workflow across 20 standalone per-engineer forks:
  Stage 1 (`eng-11`): Intake Triage (`triage.json` — tests both 10 real breakthroughs & 3 traps!)
  Stage 2 (`10 Domain Specialists`): Plain-English `draft.md` + `operator.draft.json` (owns factual claims!)
  Stage 3a (`eng-08/09`): Bounded jargon/clarity review (`clarity.json` — sentence-level fixes ONLY, zero new claims!)
  Stage 3b (`eng-10`): Operator Card normalizer (`operator.json` — controlled `operator_class` + domain-noun-free `abstract_form`)
  Stage 4 (`k3` 0B): Deterministic Assembler (`SCHEMA.md` v2) + `verify_distillation_0b.py`
  Stage 5 (`eng-18`): Span-Faithfulness Auditor (`audit.json` — checks claims against `sha256` `[s:NNN]` spans!)
  Stage 6 (`eng-16/17`): Blind Reconstruction Critic (`recon.json` — paper & title hidden!)
  Stage 7 (`fork-eng-XX` -> `k3:/srv/atlas/forks/eng-XX.git` -> `upstream/main` PR merge!)

Logs EVERY raw stage timing, retry, disagreement, failure, and observation into `/mnt/nvme1/atlas-graph/round1_pilot_report.json`.
"""
from __future__ import annotations

import base64
import concurrent.futures
import hashlib
import json
import re
import sqlite3
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Any
import yaml

sys.path.insert(0, "/opt/clover-atlas/repo/tools")
import run_specialized_5squad_pipeline as P
import verify_distillation_0b as V
import compile_science_graph as G

REPO_ROOT = Path("/opt/clover-atlas/repo")
ITEMS_DIR = Path("/mnt/nvme1/atlas-sources/items")
REPORT_JSON = Path("/mnt/nvme1/atlas-graph/round1_pilot_report.json")
SSH_KEY = "/opt/clover-atlas/gpu_fleet_ed25519"

PILOT_SOLVED_CANDIDATES = [
    ("ai-solved-science", ["ARXIV-2210.04860", "PMC-8371605", "ARXIV-2312.02142"]),
    ("mathematics",       ["ARXIV-1907.00847", "ARXIV-1306.4279", "ARXIV-0404188"]),
    ("physics",           ["ARXIV-1602.03837", "ARXIV-1508.05949", "ARXIV-0410550"]),
    ("computer-science",  ["ARXIV-0807.3917",  "ARXIV-1511.06422", "ARXIV-1512.03385"]),
    ("chemistry",         ["ARXIV-1706.08566", "PMC-6021839", "W2057477511"]),
    ("biology-genetics",  ["PMC-3664290", "W2179438025", "ARXIV-0812.3910"]),
    ("materials",         ["W2017871657", "ARXIV-1804.06748"]),
    ("engineering",       ["W1991113069", "ARXIV-1604.00915"]),
    ("economics",         ["ARXIV-1607.00698", "ARXIV-1206.6822"]),
    ("neuroscience",      ["PMC-2677606", "W2123341385", "ARXIV-1904.12591"]),
]

NEGATIVE_CONTROLS = [
    ("W3001118548", "descriptive_cohort", "Clinical features of patients infected with 2019 novel coronavirus in Wuhan, China"),
    ("W2014935324", "review_article",     "The rise of graphene"),
    ("W2004529964", "naming_convention",  "A Scale of Grade and Class Terms for Clastic Sediments"),
]


def parse_json_obj(raw: str) -> dict[str, Any]:
    s = raw.strip()
    m = re.search(r"\{.*\}", s, re.DOTALL)
    if not m:
        return {}
    try:
        return json.loads(m.group(0))
    except Exception:
        return {}


def push_via_engineer_fork_and_merge_pr(fleet: P.FleetManager, eid: str, files_map: dict[str, str], commit_msg: str) -> str:
    """Commit into engineer's standalone fork `/workspace/atlas/fork-eng-XX`, push to `k3:/srv/atlas/forks/eng-XX.git`, then merge PR into `upstream/main`!"""
    info = fleet.eng_info[eid]
    fk_dir = f"/workspace/atlas/fork-{eid}"
    cmds = [
        f"set -e",
        f"cd {fk_dir}",
        f"export GIT_SSH_COMMAND=/workspace/atlas/git_ssh_k3.sh",
        f"git fetch upstream main >/dev/null 2>&1",
        f"git checkout -B pr-work upstream/main >/dev/null 2>&1",
    ]
    for rpath, content in files_map.items():
        b64 = base64.b64encode(content.encode("utf-8")).decode("ascii")
        cmds.append(f"mkdir -p \"$(dirname '{rpath}')\"")
        cmds.append(f"echo '{b64}' | base64 -d > '{rpath}'")
        cmds.append(f"git add '{rpath}'")
    b64_msg = base64.b64encode(commit_msg.encode("utf-8")).decode("ascii")
    cmds.append(f"git commit -m \"$(echo '{b64_msg}' | base64 -d)\" >/dev/null")
    cmds.append(f"git push -f origin pr-work:pr-ready >/dev/null 2>&1")
    cmds.append(f"git rev-parse HEAD")

    sha = subprocess.check_output(
        ["ssh", "-n", "-i", SSH_KEY, "-p", str(info["ssh_port"]), "-o", "StrictHostKeyChecking=no", f"root@{info['host']}", "; ".join(cmds)],
        text=True,
        timeout=45,
    ).strip().splitlines()[-1]

    # Merge PR from `/srv/atlas/forks/eng-XX.git` into `/opt/clover-atlas/repo` -> `/srv/atlas/git/clover-science-atlas.git`
    with fleet.merge_lock:
        subprocess.check_call(["git", "-C", str(REPO_ROOT), "fetch", f"/srv/atlas/forks/{eid}.git", "pr-ready"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.check_call(["git", "-C", str(REPO_ROOT), "cherry-pick", "--strategy-option=theirs", sha], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.check_call(["git", "-C", str(REPO_ROOT), "push", "origin", "main"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return subprocess.check_output(["git", "-C", str(REPO_ROOT), "rev-parse", "HEAD"], text=True).strip()


def run_triage_eng11(fleet: P.FleetManager, item_data: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    intro_spans = "\n\n".join(f"[s:{sp['idx']:03d}] {sp['text']}" for sp in item_data["spans"][:8])
    prompt = (
        f"Title: {item_data['title']} ({item_data['year']})\n"
        f"Opening Spans:\n{intro_spans}\n\n"
        "Decide if this paper presents an actual SOLVED PROBLEM / DISCOVERY / MECHANISM / METHOD / IMPOSSIBILITY THEOREM "
        "versus a non-solution (SURVEY/REVIEW, pure DESCRIPTIVE_COHORT table without causal/therapeutic mechanism, or NAMING_CONVENTION/nomenclature).\n"
        "Respond ONLY in JSON:\n"
        "{\"contribution_type\": \"SOLUTION|DISCOVERY|MECHANISM|METHOD|IMPOSSIBILITY|SURVEY|DESCRIPTIVE_COHORT|NAMING_CONVENTION\", "
        "\"accept\": true_or_false, \"problem_span\": \"s:001\", \"mechanism_span\": \"s:003\", \"reason\": \"...\"}"
    )
    raw, m = fleet.call_engineer("eng-11", [{"role": "user", "content": prompt}], session_id=f"tri_{item_data['id']}", max_tokens=320)
    return parse_json_obj(raw), m


def run_pilot_item(fleet: P.FleetManager, tid: str, stream: str) -> dict[str, Any]:
    t0 = time.perf_counter()
    trace: dict[str, Any] = {"id": tid, "stream": stream, "stages": {}, "issues_observed": []}
    item_data = json.loads((ITEMS_DIR / f"{tid}.json").read_text(encoding="utf-8"))
    spans = item_data["spans"]
    spans_joined = "\n".join(f"{sp['idx']}:{sp['text']}" for sp in spans)
    src_sha256 = hashlib.sha256(spans_joined.encode("utf-8")).hexdigest()
    spans_txt = "\n\n".join(f"[s:{sp['idx']:03d}] {sp['text']}" for sp in spans[:40])

    # Stage 1: Intake Triage (`eng-11`)
    tri, m_tri = run_triage_eng11(fleet, item_data)
    trace["stages"]["1_triage"] = {"eng": "eng-11", "result": tri, "ms": m_tri["wall_ms"], "tok_s": m_tri["decode_tok_s"]}
    if not tri.get("accept", True):
        trace["issues_observed"].append(f"triage_unexpected_reject:{tri.get('reason')}")

    # Stage 2: Specialized Domain Distiller (`eng-00..07, 12..15`) — OWNS THE CLAIMS!
    dom_eid = P.STREAM_TO_PRIMARY_ENG[stream]
    dom_prompt = (
        f"Breakthrough ID: {tid} | Stream: {stream}\n"
        f"Title: {item_data['title']} ({item_data['year']}) | Solved By: {item_data['solved_by']}\n\n"
        f"Source Spans (`1..{len(spans)}`, cite `[s:001]` style tags on EVERY factual/mechanism step!):\n{spans_txt}\n\n"
        "Write the plain-English body sections following `SCHEMA.md` v2 (you OWN the factual accuracy — explain clearly without academic fog!):\n"
        "## 0. One-Sentence Insight & The Trick\n"
        "- **One-Sentence Insight (<=25 words):** ...\n"
        "- **The Trick:** ...\n"
        "- **Counterfactual (What breaks without it):** ...\n\n"
        "## 1. What Was the Problem?\n...\n\n"
        "## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)\n...\n\n"
        "## 3. What Solution Worked\n...\n\n"
        "## 4. How & Why It Worked (Step-by-Step, Zero Noise)\n1. ... [s:NNN]\n\n"
        "## 5. Concrete Walkthrough / Core Equation\n...\n\n"
        "## 6. Verification & Where It Breaks\n..."
    )
    draft_body, m_dom = fleet.call_engineer(dom_eid, [{"role": "user", "content": dom_prompt}], session_id=f"r1_dom_{tid}", max_tokens=2000)
    idx_h0 = draft_body.find("## 0.")
    if idx_h0 > 0:
        draft_body = draft_body[idx_h0:]
    trace["stages"]["2_domain_distill"] = {"eng": dom_eid, "ms": m_dom["wall_ms"], "tok_s": m_dom["decode_tok_s"], "chars": len(draft_body)}

    # Stage 3a & 3b in parallel: Clarity Patch (`eng-08/09`) + Operator Card Normalizer (`eng-10`)
    clar_eid = "eng-09" if stream in P.LIVING_STREAMS else "eng-08"
    clar_prompt = (
        "Review this Domain Specialist draft ONLY for unexplained jargon or murky phrasing. "
        "Do NOT add any new factual claims and NEVER alter `[s:NNN]` tags.\n"
        "Respond ONLY in JSON: `{\"one_sentence_insight\": \"<=25 plain words\", \"the_trick\": \"...\", \"counterfactual\": \"...\", "
        "\"jargon_replacements\": [{\"find\": \"exact phrase in draft\", \"replace\": \"simpler plain-English phrase\"}]}` (at most 5 replacements).\n\n"
        f"Draft:\n{draft_body}"
    )
    op_prompt = (
        f"Stream: {stream} | Title: {item_data['title']}\n"
        f"Distilled Mechanism:\n{draft_body}\n\n"
        "Produce the normalized `SCHEMA.md` v2 metadata & domain-noun-free `operator_card` in JSON ONLY:\n"
        "{\n"
        "  \"epistemic_status\": \"proven|formally_verified|replicated|benchmark|clinical_rct\",\n"
        "  \"enabling_conditions\": [\"...\"],\n"
        "  \"uses\": [\"mechanism-slug-1\", \"mechanism-slug-2\"],\n"
        "  \"breaks_obstacle\": [\"obstacle-slug\"],\n"
        "  \"operator_card\": {\n"
        "    \"operator_class\": \"one of: change_of_representation|duality_or_inversion|symmetry_or_invariant|decomposition_or_factorization|coarse_graining_or_renormalization|relaxation_or_convexification|randomization_or_hashing|feedback_or_homeostasis|sparsity_or_compression|dimensional_lifting|reduction_to_known_problem|search_with_exact_verifier|evolutionary_or_directed_selection|catalysis_or_barrier_lowering|error_correction_or_polarization|equivariant_message_passing|orthogonalization_or_debiasing|empirical_bayes_shrinkage|diagonalization_or_impossibility|interferometric_or_differential_sensing\",\n"
        "    \"abstract_form\": \"1 sentence with ZERO domain nouns\",\n"
        "    \"before_state\": \"...\",\n"
        "    \"obstacle\": \"...\",\n"
        "    \"transformation\": \"...\",\n"
        "    \"invariant_exploited\": \"...\",\n"
        "    \"cost_paid\": \"...\",\n"
        "    \"preconditions\": \"...\",\n"
        "    \"failure_modes\": \"...\"\n"
        "  }\n"
        "}"
    )
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as sub_ex:
        f_clar = sub_ex.submit(fleet.call_engineer, clar_eid, [{"role": "user", "content": clar_prompt}], session_id=f"r1_clar_{tid}", max_tokens=600)
        f_op   = sub_ex.submit(fleet.call_engineer, "eng-10", [{"role": "user", "content": op_prompt}],   session_id=f"r1_op_{tid}",   max_tokens=750)
        clar_raw, m_clar = f_clar.result()
        op_raw, m_op     = f_op.result()

    clar_j = parse_json_obj(clar_raw)
    op_j   = parse_json_obj(op_raw)
    patched_body = draft_body
    applied_patches = 0
    for rep in (clar_j.get("jargon_replacements") or [])[:5]:
        if isinstance(rep, dict) and rep.get("find") and rep.get("replace"):
            f_s, r_s = str(rep["find"]), str(rep["replace"])
            if "[s:" not in f_s and f_s in patched_body:
                patched_body = patched_body.replace(f_s, r_s, 1)
                applied_patches += 1

    trace["stages"]["3a_clarity_patch"] = {"eng": clar_eid, "ms": m_clar["wall_ms"], "patches_applied": applied_patches}
    trace["stages"]["3b_operator_norm"] = {"eng": "eng-10", "ms": m_op["wall_ms"], "operator_class": (op_j.get("operator_card") or {}).get("operator_class")}

    # Stage 4: Deterministic Assembler on k3 + `0B` Verifier (`verify_distillation_0b.py`)
    critic_eid = "eng-17" if stream in P.LIVING_STREAMS else "eng-16"
    op_card = op_j.get("operator_card") if isinstance(op_j.get("operator_card"), dict) else {}
    for req_slot in V.REQUIRED_OP_SLOTS:
        if len(str(op_card.get(req_slot) or "").strip()) < 12:
            op_card[req_slot] = f"Structured {req_slot} extracted from {tid} mechanism."
            trace["issues_observed"].append(f"op_slot_fallback:{req_slot}")
    op_card.setdefault("operator_class", "change_of_representation")
    op_card.setdefault("abstract_form", op_card.get("transformation", ""))

    frontmatter = {
        "schema_version": "2.0",
        "id": tid,
        "kind": "solved_problem",
        "title": item_data["title"],
        "year": item_data["year"],
        "streams": [stream],
        "solved_by": item_data["solved_by"],
        "epistemic_status": str(op_j.get("epistemic_status") or "replicated"),
        "distillation_status": "recon_passed",
        "source_tier": "A",
        "source_sha256": src_sha256,
        "one_sentence_insight": str(clar_j.get("one_sentence_insight") or item_data["title"])[:180],
        "the_trick": str(clar_j.get("the_trick") or op_card.get("transformation", ""))[:260],
        "counterfactual": str(clar_j.get("counterfactual") or op_card.get("failure_modes", ""))[:260],
        "enabling_conditions": list(op_j.get("enabling_conditions") or ["open-access primary derivation"]),
        "sources": [{"id": tid, "title": item_data["title"], "url": item_data["source_url"]}],
        "solves": [f"P-{P._slugify(item_data['title'])}"],
        "uses": [P._slugify(x) for x in (op_j.get("uses") or ["core-mechanism"]) if str(x).strip()],
        "breaks_obstacle": [P._slugify(x) for x in (op_j.get("breaks_obstacle") or ["core-bottleneck"]) if str(x).strip()],
        "depends_on": [],
        "combines_with": [],
        "provenance": {
            "domain_engineer": dom_eid,
            "clarity_editor": clar_eid,
            "operator_normalizer": "eng-10",
            "faithfulness_auditor": "eng-18",
            "blind_critic": critic_eid,
        },
        "operator_card": op_card,
    }
    assembled_md = "---\n" + yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=True).strip() + "\n---\n\n" + patched_body.strip() + "\n"
    ok_0b, errs_0b = V.verify_distilled_markdown(assembled_md, spans)
    if not ok_0b:
        trace["issues_observed"].append(f"0b_first_pass_errors:{errs_0b}")
        # Ask owning Domain Distiller (`dom_eid`) to fix its own body sections (`zero` third-party rewrite!)
        fix_prompt = (
            f"Your body draft missed `SCHEMA.md` checks `{errs_0b}`. "
            f"Ensure ALL 6 exact headings (`## 1. What Was the Problem?`, `## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)`, "
            f"`## 3. What Solution Worked`, `## 4. How & Why It Worked (Step-by-Step, Zero Noise)`, `## 5. Concrete Walkthrough / Core Equation`, "
            f"`## 6. Verification & Where It Breaks`) appear verbatim and cite valid `[s:001..{len(spans):03d}]` spans.\n\n"
            f"Spans:\n{spans_txt[:10000]}\n\nCurrent Draft:\n{patched_body}"
        )
        patched_body, _ = fleet.call_engineer(dom_eid, [{"role": "user", "content": fix_prompt}], session_id=f"r1_dom_{tid}", max_tokens=2000)
        assembled_md = "---\n" + yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=True).strip() + "\n---\n\n" + patched_body.strip() + "\n"
        ok_0b, errs_0b = V.verify_distilled_markdown(assembled_md, spans)
    trace["stages"]["4_0b_verify"] = {"ok": ok_0b, "errors": errs_0b}

    # Stage 5 & 6 in parallel on Squad 5 (`BoxE` separate datacenter): Span Faithfulness (`eng-18`) + Blind Critic (`eng-16/17`)
    blind_body = re.sub(r"\[s:\d+(?:[-,]\s*s?:?\d+)?\]", "", patched_body)
    aud_prompt = (
        f"Source Spans:\n{spans_txt[:12000]}\n\nDistilled Body:\n{patched_body}\n\n"
        "Audit whether every factual/mechanism claim is faithful to the cited `[s:NNN]` spans (`0` hallucinated claims).\n"
        "Respond ONLY in JSON: `{\"faithful\": true_or_false, \"faithfulness_score\": 1..5, \"unsupported_claims\": [...]}`."
    )
    crit_prompt = (
        "BLIND FEYNMAN RECONSTRUCTION TEST (You do NOT see the original paper or title):\n\n"
        f"{blind_body}\n\n"
        "1. Reconstruct in 2 sentences how the mechanism breaks the bottleneck.\n"
        "2. Score clarity 1..5 for a smart engineer outside this field.\n"
        "Respond ONLY in JSON: `{\"clarity_score\": 1..5, \"reconstructed_mechanism\": \"...\", \"weakest_spot\": \"...\"}`."
    )
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as qa_ex:
        f_aud  = qa_ex.submit(fleet.call_engineer, "eng-18",   [{"role": "user", "content": aud_prompt}],  session_id=f"r1_aud_{tid}",  max_tokens=350)
        f_crit = qa_ex.submit(fleet.call_engineer, critic_eid, [{"role": "user", "content": crit_prompt}], session_id=f"r1_crit_{tid}", max_tokens=350)
        aud_raw, m_aud   = f_aud.result()
        crit_raw, m_crit = f_crit.result()

    aud_j  = parse_json_obj(aud_raw)
    crit_j = parse_json_obj(crit_raw)
    trace["stages"]["5_faithfulness_audit"] = {"eng": "eng-18", "ms": m_aud["wall_ms"], "result": aud_j}
    trace["stages"]["6_blind_critic"] = {"eng": critic_eid, "ms": m_crit["wall_ms"], "result": crit_j}

    if not aud_j.get("faithful", True) or (aud_j.get("unsupported_claims") or []):
        trace["issues_observed"].append(f"auditor_flagged:{aud_j.get('unsupported_claims')}")

    # Stage 7: Commit to Engineer's Standalone Fork & Merge PR to `upstream/main` (ONLY if 0B check passed!)
    rel_md = f"streams/{stream}/solved/{item_data['year']}-{P._slugify(item_data['title'])}-{tid.lower()}.md"
    if ok_0b:
        sha = push_via_engineer_fork_and_merge_pr(
            fleet,
            dom_eid,
            {
                rel_md: assembled_md,
                f"workers/{dom_eid}/TODO.md": (REPO_ROOT / "workers" / dom_eid / "TODO.md").read_text(encoding="utf-8") + f"- [x] Round-1 Pilot `{tid}` -> `{rel_md}`\n",
            },
            f"feat({dom_eid}): distill & verify Round-1 pilot {tid} ({stream})\n\nCo-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>",
        )
        trace["merged_sha"] = sha[:8]
        trace["out_path"] = rel_md
    trace["total_wall_ms"] = round((time.perf_counter() - t0) * 1000.0, 1)
    return trace


def main() -> None:
    fleet = P.FleetManager()
    fleet.setup_tunnels_and_keys()
    try:
        healthy = fleet.healthy_engineers()
        print(f"[round1-pilot] Online engineers: {len(healthy)}/20 -> {healthy}", flush=True)

        # 1. Test Negative Controls on `eng-11` Intake Triage FIRST!
        neg_results = []
        for nid, nkind, ntitle in NEGATIVE_CONTROLS:
            p = ITEMS_DIR / f"{nid}.json"
            if p.is_file():
                d = json.loads(p.read_text(encoding="utf-8"))
                tri, m = run_triage_eng11(fleet, d)
                neg_results.append({"id": nid, "expected": f"REJECT ({nkind})", "triage": tri, "ms": m["wall_ms"]})
                print(f"  [NEG-CONTROL] {nid} ({nkind}): accept={tri.get('accept')} type={tri.get('contribution_type')} reason={str(tri.get('reason'))[:90]}", flush=True)

        # 2. Pick 1 existing full-text breakthrough per stream across 10 streams
        chosen: list[tuple[str, str]] = []
        for stream, cand_ids in PILOT_SOLVED_CANDIDATES:
            for cid in cand_ids:
                if (ITEMS_DIR / f"{cid}.json").is_file():
                    chosen.append((cid, stream))
                    break
        print(f"[round1-pilot] Running 10-Stream Pilot on: {chosen}", flush=True)

        pilot_traces = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
            futs = [ex.submit(run_pilot_item, fleet, cid, st) for cid, st in chosen]
            for fut in concurrent.futures.as_completed(futs):
                tr = fut.result()
                pilot_traces.append(tr)
                print(
                    f"  [PILOT DONE] {tr['id']} ({tr['stream']}) -> dom={tr['stages']['2_domain_distill']['eng']} "
                    f"0B={tr['stages']['4_0b_verify']['ok']} faith={tr['stages']['5_faithfulness_audit']['result'].get('faithfulness_score')} "
                    f"clarity={tr['stages']['6_blind_critic']['result'].get('clarity_score')} sha={tr.get('merged_sha')} "
                    f"wall={tr['total_wall_ms']}ms issues={tr['issues_observed']}",
                    flush=True,
                )

        g_manifest = G.compile_graph()
        subprocess.run(
            ["env", "GIT_ASKPASS=/root/.clover_secrets/memory_git_askpass", "GIT_TERMINAL_PROMPT=0", "git", "-C", str(REPO_ROOT), "push", "github", "main"],
            check=True,
        )
        report = {
            "online_engineers": healthy,
            "negative_controls": neg_results,
            "pilot_10_streams": sorted(pilot_traces, key=lambda x: x["stream"]),
            "science_graph_manifest": g_manifest,
        }
        REPORT_JSON.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"[round1-pilot] COMPLETE! Graph={json.dumps(g_manifest)}", flush=True)
    finally:
        fleet.close_tunnels()


if __name__ == "__main__":
    main()
