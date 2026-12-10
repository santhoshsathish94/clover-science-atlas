#!/usr/bin/env python3
"""
Runs 2nd-pass LLM Back-Translation & Faithfulness Verification across ALL 2,831 non-flagship stories (100% coverage).
Any story where Card 1, Card 2, or Card 3 drifts from or overstates SOURCE (PRIMARY_FINDING, PRIOR_APPROACHES, STATED_BOUNDARIES)
is deterministically replaced by clean acronym-expanded field extraction from those exact 3 verified record sections.
"""
import json, random, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

STAGING = Path("/mnt/nvme1/atlas-staging")
CTX_DIR = STAGING / "context_2842"
DOCS = STAGING / "docs"
sys.path.insert(0, str(STAGING / "tools"))
import run_2842_turtle_story_engine as eng
import audit_and_fix_2831_stories as af

def main():
    snap = json.loads((DOCS / "data/atlas_snapshot.json").read_text(encoding="utf-8"))
    rec_by_id = {r["id"]: r for r in snap["records"]}
    p_jsonl = CTX_DIR / "stories_2842.jsonl"
    stories = {json.loads(ln)["id"]: json.loads(ln) for ln in p_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()}

    all_ids = sorted(stories.keys())
    clubs = [(idx, all_ids[i:i+8]) for idx, i in enumerate(range(0, len(all_ids), 8))]
    print(f"RUNNING_100PCT_BACKTRANSLATION_OVER_{len(all_ids)}_STORIES ({len(clubs)} batches across 4 GPUs)...", flush=True)

    def audit_club(item):
        b_idx, s_ids = item
        port = eng.PORTS[b_idx % 4]
        blocks = []
        for rid in s_ids:
            r = rec_by_id[rid]
            st = stories[rid]
            finding, bounds, priors = af.split_record_sections(r)
            s_txt = f"C1: {st['slides'][0]['body']} | C2: {st['slides'][1]['body']} | C3: {st['slides'][2]['body']}"
            blocks.append(f"ID: {rid}\nSRC: {finding[:260]} || {priors[:240]} || {bounds[:240]}\nSUM: {s_txt[:460]}")
        prompt = (
            "Strict faithfulness check: Return JSON mapping each ID to true ONLY if SUM stays faithful to SRC "
            "without inventing unstated misconceptions, side-effects, clinical dangers, or claims absent from SRC "
            "(plain everyday synonyms for technical terms are fine). Return false if ANY claim in C1, C2, or C3 is invented beyond SRC.\n"
            'Format: {"ID1": true, "ID2": false}\n\n' + "\n\n".join(blocks)
        )
        payload = {
            "model": "qwen4-35b-a3b",
            "messages": [{"role": "user", "content": prompt + "\n/no_think"}],
            "chat_template_kwargs": {"enable_thinking": False},
            "max_tokens": 360,
            "temperature": 0.0
        }
        try:
            req = urllib.request.Request(f"http://127.0.0.1:{port}/v1/chat/completions", data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
            resp = json.loads(urllib.request.urlopen(req, timeout=120).read().decode("utf-8"))
            parsed = eng.parse_json_from_llm(resp["choices"][0]["message"]["content"]) or {}
        except Exception:
            parsed = {}
        flagged_local = []
        for rid in s_ids:
            v = parsed.get(rid)
            is_ok = (v is True) or (isinstance(v, dict) and v.get("faithful") is True)
            if not is_ok:
                flagged_local.append(rid)
        return flagged_local

    t0 = time.time()
    all_flagged = []
    done_b = 0
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(audit_club, cl) for cl in clubs]
        for fut in as_completed(futs):
            fl = fut.result()
            all_flagged.extend(fl)
            done_b += 1
            if done_b % 60 == 0:
                print(f"  audited_batches={done_b}/{len(clubs)} | flagged_so_far={len(all_flagged)}", flush=True)

    # Replace every flagged story with strict, clean field-grounded extraction from E1/E2/bounds!
    for rid in all_flagged:
        r = rec_by_id[rid]
        finding, bounds, priors = af.split_record_sections(r)
        stories[rid]["human_title"] = af.scrub_directives_and_labels(eng.clean_acronyms(r["title"]))[:115]
        stories[rid]["feed_hook"] = af.scrub_directives_and_labels(eng.clean_acronyms(finding))[:185]
        stories[rid]["slides"] = [
            {"heading": "Earlier Approaches & Assumptions", "body": af.scrub_directives_and_labels(eng.clean_acronyms(priors[:270])), "sub": "Compared against earlier methods recorded in the paper."},
            {"heading": "What This Study Found", "body": af.scrub_directives_and_labels(eng.clean_acronyms(finding[:270])), "sub": "Reported by the study's authors."},
            {"heading": "Tested Setting & Boundaries", "body": af.scrub_directives_and_labels(eng.clean_acronyms(bounds[:270])), "sub": "Applies within this tested regime and sample."},
            {"heading": "Reading Within Scope", "body": "These findings apply to the specific conditions, dataset, and assumptions evaluated by the authors.", "sub": "Check both our plain guide and the original research paper below."}
        ]
        stories[rid]["bt_verified_mode"] = "strict_field_grounded"
    for rid in set(all_ids) - set(all_flagged):
        stories[rid]["bt_verified_mode"] = "llm_paraphrase_bt_passed"

    p_jsonl.write_text("\n".join(json.dumps(v, ensure_ascii=False) for v in stories.values()) + "\n", encoding="utf-8")
    dt = time.time() - t0
    kept_llm = len(all_ids) - len(all_flagged)
    print(f"FULL_2831_BT_COMPLETE in {dt:.1f}s | llm_paraphrase_bt_passed={kept_llm}/{len(all_ids)} ({100*kept_llm/len(all_ids):.1f}%) | replaced_with_strict_field_grounded={len(all_flagged)}", flush=True)

    # Export fresh 30 stratified stories (12 medicine + 18 across other 11 streams) + 144 Lead review log!
    rng = random.Random(20261211)
    by_st = {}
    for rid, st in stories.items():
        by_st.setdefault(st["stream"], []).append(rid)
    lead_144 = []
    for s_name in sorted(by_st.keys()):
        lead_144.extend(stories[rid] for rid in rng.sample(by_st[s_name], 12))
    (STAGING / "scratch/lead_144_stratified_review.json").write_text(json.dumps(lead_144, indent=2, ensure_ascii=False), encoding="utf-8")

    med_12 = [stories[rid] for rid in rng.sample(by_st["medicine"], 12)]
    other_18 = []
    for s_name in sorted(k for k in by_st if k != "medicine"):
        other_18.extend(stories[rid] for rid in rng.sample(by_st[s_name], 2))
    (STAGING / "scratch/sample_30_for_opus.json").write_text(json.dumps(med_12 + other_18[:18], indent=2, ensure_ascii=False), encoding="utf-8")

if __name__ == "__main__":
    main()
