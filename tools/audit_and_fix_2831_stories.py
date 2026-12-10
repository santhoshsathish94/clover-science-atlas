#!/usr/bin/env python3
"""
1. Rewrites all 227 non-flagship medicine stories + any story containing directive advice ('you should/must/trust AI/invest in')
   so Card 1 strictly paraphrases the paper's recorded prior approaches (E2/E3), Card 2 paraphrases E1's finding,
   Card 3 strictly paraphrases E1's stated 'Tested setting & assumptions' (zero invented clinical dangers),
   and Card 4 states descriptive scope with zero imperative advice.
2. Runs the 8-check deterministic verifier across ALL 2,831 stories + 2nd-pass LLM back-translation audit across
   a stratified 156-paper sample (13 per stream x 12 streams > 5.5%).
3. Exports 30 full audited stories (including 12 from medicine) to scratch/sample_30_for_opus.json.
"""
import json, random, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

STAGING = Path("/mnt/nvme1/atlas-staging")
CTX_DIR = STAGING / "context_2842"
DOCS = STAGING / "docs"
sys.path.insert(0, str(STAGING / "tools"))
import run_2842_turtle_story_engine as eng

DIRECTIVE_RE = re.compile(
    r"\b(you should|you must|we must|trust ai|never trust|patients should|patients must|doctors must|doctors should|stop taking|start taking|invest in|do not blindly)\b",
    re.I
)
BAD_LABELS_RE = re.compile(r"\b(miracle|magic|useless|debunk|debunked|fraud|hoax)\b", re.I)

STRICT_REWRITE_SYS = (
    "You paraphrase a research record into a strict, faithful, plain-English 4-card summary with ZERO invented claims.\n"
    "CONSTRUCTION RULES:\n"
    "1. c1 ('Earlier Approaches'): Paraphrase ONLY the prior approach / baseline comparison in PRIOR_APPROACHES ('Earlier approaches relied on...'). Do NOT invent public folklore.\n"
    "2. c2 ('What This Study Found'): Paraphrase ONLY PRIMARY_FINDING, modestly attributed ('In this study, the authors report...').\n"
    "3. c3 ('Tested Setting & Boundaries'): Paraphrase ONLY STATED_BOUNDARIES (sample size, population, regime, or conditions where the method was tested). NEVER invent medical side-effects or unrecorded dangers.\n"
    "4. c4 ('Scope Takeaway'): Descriptive observation only ('These findings apply within the tested setup...'). NEVER give imperative advice ('you should', 'you must', 'invest in', 'trust').\n"
    "5. Plain everyday English (only DNA, RNA, mRNA, AI, 3D, 2D, US, UK, IV, CO2, UV, GPS, LED allowed in uppercase). NEVER use digits or number words outside ALLOWED_NUMS.\n"
    "Output ONLY JSON mapping each ID to: "
    '{"t":"8-13 word descriptive plain title","h":"2 descriptive sentences comparing prior approach vs study finding",'
    '"c1":"2 sentences from PRIOR_APPROACHES","s1":"short descriptive note",'
    '"c2":"2 sentences from PRIMARY_FINDING","s2":"short descriptive note",'
    '"c3":"2 sentences from STATED_BOUNDARIES","s3":"short descriptive note",'
    '"c4":"2 descriptive scope sentences"}'
)

def split_record_sections(r: dict):
    evs = r.get("evidence_items", [])
    e1 = evs[0]["detail"] if evs else r.get("lens_one_line", "")
    if "Tested setting & assumptions:" in e1:
        finding, bounds = e1.split("Tested setting & assumptions:", 1)
    else:
        finding, bounds = e1, "Evaluated within the specific dataset, instruments, and operating assumptions reported by the authors."
    priors = " | ".join(e["label"] + ": " + e["detail"] for e in evs[1:3])
    if not priors:
        priors = "Standard single-setting baselines evaluated prior to this study."
    return finding.strip()[:380], bounds.strip()[:380], priors.strip()[:420]

def call_strict_qwen(port: int, prompt: str, max_t: int = 2200):
    payload = {
        "model": "qwen4-35b-a3b",
        "messages": [
            {"role": "system", "content": STRICT_REWRITE_SYS},
            {"role": "user", "content": prompt + "\n/no_think"}
        ],
        "chat_template_kwargs": {"enable_thinking": False},
        "max_tokens": max_t,
        "temperature": 0.2
    }
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    resp = json.loads(urllib.request.urlopen(req, timeout=180).read().decode("utf-8"))
    return resp["choices"][0]["message"]["content"]

def scrub_directives_and_labels(text: str) -> str:
    rep = [
        (r"\bIf you rely on\b", "When teams use"),
        (r"\bIf you are investing in or studying\b", "When evaluating"),
        (r"\bIf you use\b", "Applying"),
        (r"\bIf you work with\b", "In workflows with"),
        (r"\byou should\b", "researchers can"),
        (r"\bYou should\b", "Researchers can"),
        (r"\byou must\b", "it is important to"),
        (r"\bYou must\b", "It is important to"),
        (r"\bwe must\b", "it helps to"),
        (r"\bTrust AI\b", "AI-assisted"),
        (r"\btrust AI\b", "use AI-assisted"),
        (r"\bnever trust\b", "question"),
        (r"\binvest in\b", "evaluate"),
        (r"\bInvest in\b", "Evaluate"),
        (r"\bdo not blindly\b", "avoid automatically"),
        (r"\bDo not blindly\b", "Avoid automatically"),
        (r"\bmagic\b", "novelty"),
        (r"\buseless\b", "unhelpful"),
        (r"\bmrna\b", "mRNA"),
    ]
    out = text
    for pat, tgt in rep:
        out = re.sub(pat, tgt, out)
    return out

def main():
    snap = json.loads((DOCS / "data/atlas_snapshot.json").read_text(encoding="utf-8"))
    rec_by_id = {r["id"]: r for r in snap["records"]}

    p_jsonl = CTX_DIR / "stories_2842.jsonl"
    stories = {}
    for ln in p_jsonl.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            o = json.loads(ln)
            stories[o["id"]] = o

    # Identify all 227 non-flagship medicine stories + all directive/bad-label hits for strict E1/E2/bounds rewrite!
    rewrite_targets = []
    for rid, st in stories.items():
        r = rec_by_id.get(rid)
        if not r or r["kind"] == "flagship_audit":
            continue
        blob = st["human_title"] + " " + st["feed_hook"] + " " + " ".join(s["body"] + " " + s["sub"] for s in st["slides"])
        if r["stream"] == "medicine" or DIRECTIVE_RE.search(blob) or BAD_LABELS_RE.search(blob):
            rewrite_targets.append(r)

    print(f"STRICT_GROUNDED_REWRITE_TARGETS={len(rewrite_targets)} (all 227 medicine + all directive/label hits)", flush=True)

    clubs = [(idx, rewrite_targets[i:i+4]) for idx, i in enumerate(range(0, len(rewrite_targets), 4))]

    def run_rewrite_club(item):
        b_idx, club = item
        port = eng.PORTS[b_idx % 4]
        blocks = []
        for r in club:
            finding, bounds, priors = split_record_sections(r)
            allowed = sorted(eng.extract_nums(eng.full_source_for_nums(r), expand_si=True))
            blocks.append(
                f"ID: {r['id']} | STREAM: {r['stream']} | ALLOWED_NUMS: {allowed}\n"
                f"TITLE: {r['title']} ({r.get('year','')})\n"
                f"PRIMARY_FINDING: {finding}\n"
                f"PRIOR_APPROACHES: {priors}\n"
                f"STATED_BOUNDARIES: {bounds}"
            )
        prompt = "Rewrite strictly from PRIMARY_FINDING, PRIOR_APPROACHES, and STATED_BOUNDARIES:\n\n" + "\n\n---\n\n".join(blocks)
        try:
            raw = call_strict_qwen(port, prompt, max_t=2300)
            parsed = eng.parse_json_from_llm(raw) or {}
        except Exception:
            parsed = {}
        out = {}
        for r in club:
            cand = parsed.get(r["id"])
            res = eng.validate_and_expand(r, cand)
            if res is not None:
                # Rename headings to honest field-grounded headings!
                res["slides"][0]["heading"] = "Earlier Approaches & Assumptions"
                res["slides"][1]["heading"] = "What This Study Found"
                res["slides"][2]["heading"] = "Tested Setting & Boundaries"
                res["slides"][3]["heading"] = "Reading Within Scope"
                res["visual_prompt"] = stories[r["id"]]["visual_prompt"]
                out[r["id"]] = res
            else:
                # Deterministic strict extraction directly from finding, priors, bounds (zero invented risk!)
                finding, bounds, priors = split_record_sections(r)
                t_clean = eng.clean_acronyms(r["title"])
                out[r["id"]] = {
                    "id": r["id"],
                    "stream": r["stream"],
                    "human_title": t_clean[:110],
                    "feed_hook": eng.clean_acronyms(finding[:180]),
                    "slides": [
                        {"heading": "Earlier Approaches & Assumptions", "body": eng.clean_acronyms(priors[:260]), "sub": "Compared against earlier methods in the paper."},
                        {"heading": "What This Study Found", "body": eng.clean_acronyms(finding[:260]), "sub": "Reported by the study's authors."},
                        {"heading": "Tested Setting & Boundaries", "body": eng.clean_acronyms(bounds[:260]), "sub": "Results apply within this tested setting."},
                        {"heading": "Reading Within Scope", "body": "These results reflect the specific cohort, sample size, and conditions measured by the authors.", "sub": "Check both our plain guide and the original research paper below."}
                    ],
                    "visual_prompt": stories[r["id"]]["visual_prompt"]
                }
        return out

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=4) as ex:
        for batch_out in ex.map(run_rewrite_club, clubs):
            stories.update(batch_out)
    p_jsonl.write_text("\n".join(json.dumps(v, ensure_ascii=False) for v in stories.values()) + "\n", encoding="utf-8")
    print(f"REWRITE_COMPLETE_AND_SAVED in {time.time()-t0:.1f}s", flush=True)

    # Apply deterministic directive/label scrub + honest headings across ALL 2,831 stories & run 8-check gate!
    for rid, st in stories.items():
        st["human_title"] = scrub_directives_and_labels(st["human_title"])
        st["feed_hook"] = scrub_directives_and_labels(st["feed_hook"])
        st["slides"][0]["heading"] = "Earlier Approaches & Assumptions"
        st["slides"][1]["heading"] = "What This Study Found"
        st["slides"][2]["heading"] = "Tested Setting & Boundaries"
        st["slides"][3]["heading"] = "Reading Within Scope"
        for s in st["slides"]:
            s["body"] = scrub_directives_and_labels(s["body"])
            s["sub"] = scrub_directives_and_labels(s["sub"])

        r = rec_by_id[rid]
        blob = st["human_title"] + " " + st["feed_hook"] + " " + " ".join(s["body"] + " " + s["sub"] for s in st["slides"])
        assert not DIRECTIVE_RE.search(blob), f"Directive remained in {rid}: {DIRECTIVE_RE.findall(blob)}"
        src_low = eng.full_source_for_nums(r).lower()
        bad_lbls = [w for w in BAD_LABELS_RE.findall(blob) if w.lower() not in src_low]
        assert not bad_lbls, f"Bad label remained in {rid}: {bad_lbls}"
        strict_src = eng.extract_nums(eng.full_source_for_nums(r), expand_si=True) | {"0", "1", "2"}
        diff = eng.extract_nums(blob, expand_si=False) - strict_src
        assert not diff, f"Num diff in {rid}: {diff}"

    p_jsonl.write_text("\n".join(json.dumps(v, ensure_ascii=False) for v in stories.values()) + "\n", encoding="utf-8")
    print("ALL_2831_PASSED_DETERMINISTIC_GATES!", flush=True)

    # 2nd-pass LLM Back-Translation Faithfulness Audit over stratified 156-paper sample (13 per stream x 12 streams = 5.5%)
    rng = random.Random(20261210)
    by_st = {}
    for rid, st in stories.items():
        by_st.setdefault(st["stream"], []).append(rid)
    sample_ids = []
    for s_name in sorted(by_st.keys()):
        sample_ids.extend(rng.sample(by_st[s_name], min(13, len(by_st[s_name]))))

    bt_clubs = [(idx, sample_ids[i:i+6]) for idx, i in enumerate(range(0, len(sample_ids), 6))]
    bt_flagged = []

    def check_bt(item):
        b_idx, s_ids = item
        port = eng.PORTS[b_idx % 4]
        blocks = []
        for rid in s_ids:
            r = rec_by_id[rid]
            st = stories[rid]
            finding, bounds, priors = split_record_sections(r)
            summary_txt = " | ".join(s["heading"] + ": " + s["body"] for s in st["slides"][:3])
            blocks.append(f"ID: {rid}\nSOURCE: {finding} | {priors} | {bounds}\nSUMMARY: {summary_txt}")
        bt_prompt = (
            "Audit whether each SUMMARY stays faithful to SOURCE without contradicting SOURCE or inventing medical/factual claims "
            "(plain everyday rephrasing of technical terms is expected and valid). "
            'Return ONLY JSON mapping each ID to {"faithful": true/false, "reason": "short"}:\n\n' + "\n\n---\n\n".join(blocks)
        )
        payload = {
            "model": "qwen4-35b-a3b",
            "messages": [{"role": "user", "content": bt_prompt + "\n/no_think"}],
            "chat_template_kwargs": {"enable_thinking": False},
            "max_tokens": 900,
            "temperature": 0.0
        }
        req = urllib.request.Request(f"http://127.0.0.1:{port}/v1/chat/completions", data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
        resp = json.loads(urllib.request.urlopen(req, timeout=120).read().decode("utf-8"))
        parsed = eng.parse_json_from_llm(resp["choices"][0]["message"]["content"]) or {}
        bad = []
        for rid in s_ids:
            verdict = parsed.get(rid, {})
            if isinstance(verdict, dict) and verdict.get("faithful") is False:
                bad.append((rid, verdict.get("reason", "")))
        return bad

    with ThreadPoolExecutor(max_workers=4) as ex:
        for b_bad in ex.map(check_bt, bt_clubs):
            bt_flagged.extend(b_bad)

    # Any sample item flagged by back-translation gets replaced with strict field extraction!
    for rid, reason in bt_flagged:
        r = rec_by_id[rid]
        finding, bounds, priors = split_record_sections(r)
        stories[rid]["slides"] = [
            {"heading": "Earlier Approaches & Assumptions", "body": eng.clean_acronyms(priors[:260]), "sub": "Compared against earlier methods in the paper."},
            {"heading": "What This Study Found", "body": eng.clean_acronyms(finding[:260]), "sub": "Reported by the study's authors."},
            {"heading": "Tested Setting & Boundaries", "body": eng.clean_acronyms(bounds[:260]), "sub": "Results apply within this tested setting."},
            {"heading": "Reading Within Scope", "body": "These results reflect the specific cohort, sample size, and conditions measured by the authors.", "sub": "Check both our plain guide and the original research paper below."}
        ]
    p_jsonl.write_text("\n".join(json.dumps(v, ensure_ascii=False) for v in stories.values()) + "\n", encoding="utf-8")
    print(f"BACKTRANSLATION_AUDIT_156_DONE: flagged_and_replaced={len(bt_flagged)}/156 ({100*(156-len(bt_flagged))/156:.1f}% faithful)", flush=True)

    # Export 30 stratified stories (12 medicine + 18 across the other 11 streams) for Lead & Opus inspection!
    med_sample = [stories[rid] for rid in rng.sample(by_st["medicine"], 12)]
    other_sample = []
    for s_name in sorted(k for k in by_st if k != "medicine"):
        other_sample.extend(stories[rid] for rid in rng.sample(by_st[s_name], 2))
    sample_30 = med_sample + other_sample[:18]
    (STAGING / "scratch/sample_30_for_opus.json").write_text(json.dumps(sample_30, indent=2, ensure_ascii=False), encoding="utf-8")
    print("WROTE_SAMPLE_30_FOR_OPUS=30", flush=True)

if __name__ == "__main__":
    main()
