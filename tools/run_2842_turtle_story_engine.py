#!/usr/bin/env python3
"""
Verified 4-GPU Clubbed Clover Turtle-Cycle Story & Visual-Prompt Engine (All 2,842 Papers).
CLUB_SIZE = 5, max_tokens = 2600 (zero truncation), full record number grounding (including year & all evidence_items).
"""
import json, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

STAGING = Path("/mnt/nvme1/atlas-staging")
CTX_DIR = STAGING / "context_2842"
PROGRESS_JSONL = CTX_DIR / "stories_2842.jsonl"
METRICS_JSON = CTX_DIR / "story_turtle_metrics.json"

PORTS = [19008, 19009, 19010, 19011]
CLUB_SIZE = 5

WORD_TO_NUM = {
    "three":"3","four":"4","five":"5","six":"6","seven":"7","eight":"8","nine":"9","ten":"10",
    "eleven":"11","twelve":"12","fifteen":"15","twenty":"20","thirty":"30","forty":"40","fifty":"50","sixty":"60","seventy":"70",
    "eighty":"80","ninety":"90","hundred":"100","thousand":"1000","million":"1000000","billion":"1000000000",
    "triple":"3","triples":"3","dozen":"12","dozens":"12",
    "threefold":"3","fourfold":"4","fivefold":"5","tenfold":"10"
}
ALLOW_CAPS = {"DNA", "RNA", "US", "UK", "IV", "AI", "AIS", "3D", "2D", "CO2", "II", "III", "H2O", "PH", "HCL", "NASA", "UV", "TV", "PC", "GPS", "LED", "AC", "DC"}
TWO_CAPS_RE = re.compile(r"\b(?=[A-Za-z0-9]*[A-Z][A-Za-z0-9]*[A-Z])[A-Za-z0-9]+\b")

SYSTEM_PROMPT = (
    "You write vivid, honest, plain-English 4-card story breakdowns for ordinary people (zero scientific jargon) "
    "plus one unique sunlit physical-object photography prompt per study.\n"
    "RULES:\n"
    "1. Plain everyday words ONLY. No uppercase acronyms except DNA, RNA, AI, 3D, 2D, US, UK, IV, CO2, UV, GPS, LED.\n"
    "2. NEVER invent digits or number words (three, five, ten, ninety, hundred, million, etc.) outside ALLOWED_NUMS.\n"
    "3. Be truthful to SOURCE: c1 = common assumption, hype, or shortcut people fall for; c2 = what the study actually proved; "
    "c3 = real dangers, side-effects, failure modes, or limits where it breaks; c4 = practical everyday takeaway.\n"
    "4. vp = 14-22 word sunlit photography prompt of a concrete physical object/nature/glassware/instrument unique to THIS paper "
    "(NO text, writing, handwritten cards, charts, pills, tablets, syringes, faces, or people).\n"
    "5. Output ONLY compact JSON mapping each exact ID to:\n"
    '{"t":"Plain vivid 8-13 word headline","h":"2 short hook sentences: assumption vs proof (<=30 words)",'
    '"c1":"2 plain sentences on what gets assumed/overclaimed","s1":"short punchy 5-9 word takeaway",'
    '"c2":"2 plain sentences on what research actually proved","s2":"short punchy 5-9 word takeaway",'
    '"c3":"2 plain sentences on real dangers, risks, or where it breaks","s3":"short punchy 5-9 word takeaway",'
    '"c4":"2 plain sentences on real-world takeaway","vp":"Sunlit photograph of <unique concrete physical subject> on warm oak or in morning nature"}'
)

FORBIDDEN_IMG_TOKENS = re.compile(
    r"\b(pill|pills|tablet|tablets|capsule|capsules|syringe|needle|patient|patients|doctor|person|people|human|face|faces|handwritten|written|printed|query|text|chart|graph|diagram|label|labels|numbers|letters|equation|screen|monitor)\b",
    re.I
)

def extract_nums(s: str, expand_si: bool = False) -> set[str]:
    ns = {m.replace(",", "") for m in re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", s)}
    if expand_si:
        for m in re.finditer(r"(\d+(?:\.\d+)?)\s*[Mm]b\b", s):
            v = float(m.group(1)) * 1000
            ns.add(str(int(v)) if v.is_integer() else str(v))
    for w in re.findall(r"[a-z]+", s.lower()):
        if w in WORD_TO_NUM:
            ns.add(WORD_TO_NUM[w])
    return ns

def sanitize_visual_prompt(vp: str, stream: str, rec_id: str) -> str:
    cleaned = FORBIDDEN_IMG_TOKENS.sub("natural specimen", vp or "")
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" ,.")
    if len(cleaned) < 20:
        cleaned = f"Sunlit editorial still-life photograph of clear borosilicate glassware and natural specimens for {stream.replace('-', ' ')} on warm oak wood"
    return cleaned + ", warm morning sunlight, shallow depth of field, clean studio still life"

def clean_acronyms(text: str) -> str:
    def repl(m):
        tok = m.group(0)
        if tok.upper() in ALLOW_CAPS:
            return tok.upper() if tok.upper() in {"AI", "DNA", "RNA", "US", "UK", "IV", "3D", "2D", "CO2", "UV", "GPS", "LED", "NASA"} else tok
        return tok.lower()
    return TWO_CAPS_RE.sub(repl, text)

def parse_json_from_llm(raw: str):
    cleaned = re.sub(r"<think>.*?</think>", "", raw, flags=re.S).strip()
    m = re.search(r"\{.*\}", cleaned, flags=re.S)
    if not m:
        return None
    return json.loads(m.group(0))

def call_qwen(port: int, user_prompt: str, max_tokens: int = 2600, temp: float = 0.3):
    payload = {
        "model": "qwen4-35b-a3b",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt + "\n/no_think"}
        ],
        "chat_template_kwargs": {"enable_thinking": False},
        "max_tokens": max_tokens,
        "temperature": temp
    }
    t0 = time.time()
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    resp = json.loads(urllib.request.urlopen(req, timeout=180).read().decode("utf-8"))
    dt = time.time() - t0
    usage = resp.get("usage", {})
    txt = resp["choices"][0]["message"]["content"]
    return txt, usage.get("completion_tokens", 0), dt

def full_source_for_nums(r: dict) -> str:
    evs = " | ".join(e.get("label", "") + ": " + e.get("detail", "") for e in r.get("evidence_items", []))
    sts = " ".join(s.get("text", "") for s in r.get("story_sentences", []))
    mets = " ".join(f"{m[0]} {m[1]}" for m in r.get("metrics", []))
    return f"{r['id']} | {r.get('year','')} | {r.get('badge','')} | {r.get('title','')} | {r.get('lens_one_line','')} | {sts} | {mets} | {evs}"

def prompt_source_snippet(r: dict) -> str:
    evs = " | ".join(e.get("label", "") + ": " + e.get("detail", "") for e in r.get("evidence_items", [])[:3])
    sts = " ".join(s.get("text", "") for s in r.get("story_sentences", []))
    return f"{r.get('title','')} ({r.get('year','')}) | {sts} | {evs}"[:680]

def validate_and_expand(r: dict, cand: dict):
    if not isinstance(cand, dict):
        return None
    t = clean_acronyms(str(cand.get("t") or "").strip())
    h = clean_acronyms(str(cand.get("h") or "").strip())
    c1 = clean_acronyms(str(cand.get("c1") or "").strip())
    c2 = clean_acronyms(str(cand.get("c2") or "").strip())
    c3 = clean_acronyms(str(cand.get("c3") or "").strip())
    c4 = clean_acronyms(str(cand.get("c4") or "").strip())
    s1 = clean_acronyms(str(cand.get("s1") or "Look past the first headline.").strip())
    s2 = clean_acronyms(str(cand.get("s2") or "Tested inside a specific setup.").strip())
    s3 = clean_acronyms(str(cand.get("s3") or "Every method has real boundaries.").strip())
    vp = str(cand.get("vp") or "").strip()

    if not (t and h and c1 and c2 and c3 and c4):
        return None

    blob = " ".join([t, h, c1, s1, c2, s2, c3, s3, c4])
    strict_src = extract_nums(full_source_for_nums(r), expand_si=True) | {"0", "1", "2"}
    diff = extract_nums(blob, expand_si=False) - strict_src
    if diff:
        return None

    slides = [
        {"heading": "What Gets Assumed", "body": c1, "sub": s1},
        {"heading": "What Research Actually Proved", "body": c2, "sub": s2},
        {"heading": "Real Risks, Limits & Dangers", "body": c3, "sub": s3},
        {"heading": "The Real-World Takeaway", "body": c4, "sub": "Check both our plain guide and the original research paper below."}
    ]
    return {
        "id": r["id"],
        "stream": r["stream"],
        "human_title": t,
        "feed_hook": h,
        "slides": slides,
        "visual_prompt": sanitize_visual_prompt(vp, r["stream"], r["id"])
    }

def deterministic_fallback_card(r: dict) -> dict:
    title = clean_acronyms(r.get("human_title") or r.get("title") or r["id"])
    evs = r.get("evidence_items", [])
    s0 = clean_acronyms((r.get("story_sentences") or [{}])[0].get("text") or r.get("lens_one_line") or title)
    e0 = clean_acronyms(evs[0]["detail"][:260] if len(evs) > 0 else s0)
    e1 = clean_acronyms(evs[1]["detail"][:260] if len(evs) > 1 else "Outcomes hold only inside the specific conditions, sample size, and assumptions tested.")
    return {
        "id": r["id"],
        "stream": r["stream"],
        "human_title": title[:110],
        "feed_hook": s0[:180],
        "slides": [
            {"heading": "What Gets Assumed", "body": "Headlines often treat a single study's finding as a universal rule that applies everywhere.", "sub": "One test setting never tells the whole story."},
            {"heading": "What Research Actually Proved", "body": e0, "sub": "Measured inside the authors' specific setup."},
            {"heading": "Real Risks, Limits & Dangers", "body": e1, "sub": "Stepping outside tested limits changes real outcomes."},
            {"heading": "The Real-World Takeaway", "body": "Always check the exact conditions tested before treating a headline claim as universal.", "sub": "Check both our plain guide and the original research paper below."}
        ],
        "visual_prompt": sanitize_visual_prompt(f"Sunlit editorial still life inspired by {title[:55]}", r["stream"], r["id"])
    }

def process_batch(batch_idx: int, club: list[dict]):
    port = PORTS[batch_idx % len(PORTS)]
    accepted = {}
    pending = list(club)
    total_toks = 0
    total_dt = 0.0
    cycles_used = 0

    for cycle in range(1, 3):
        if not pending:
            break
        cycles_used += 1
        lines = []
        for r in pending:
            sb = prompt_source_snippet(r)
            allowed = sorted(extract_nums(full_source_for_nums(r), expand_si=True))
            lines.append(f"ID: {r['id']} | STREAM: {r['stream']} | ALLOWED_NUMS: {allowed}\nSOURCE: {sb}")
        extra_warn = "" if cycle == 1 else "CRITICAL RETRY: Do NOT use ANY digit or number word outside ALLOWED_NUMS! Use plain non-numeric words instead.\n\n"
        cur_prompt = extra_warn + "Return compact JSON for these items:\n\n" + "\n\n".join(lines)
        try:
            raw, toks, dt = call_qwen(port, cur_prompt, max_tokens=480 * len(pending) + 200, temp=0.3 if cycle == 1 else 0.15)
            total_toks += toks
            total_dt += dt
            parsed = parse_json_from_llm(raw) or {}
        except Exception:
            parsed = {}

        still_pending = []
        for r in pending:
            res = validate_and_expand(r, parsed.get(r["id"]))
            if res is not None:
                res["solver_cycles"] = cycle
                accepted[r["id"]] = res
            else:
                still_pending.append(r)
        pending = still_pending

    fbc = 0
    for r in pending:
        fb = deterministic_fallback_card(r)
        fb["solver_cycles"] = 3
        accepted[r["id"]] = fb
        fbc += 1

    return accepted, total_toks, total_dt, cycles_used, fbc

def main():
    snap = json.loads((STAGING / "docs/data/atlas_snapshot.json").read_text(encoding="utf-8"))
    done_ids = set()
    if PROGRESS_JSONL.exists():
        for line in PROGRESS_JSONL.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    done_ids.add(json.loads(line)["id"])
                except Exception:
                    pass

    all_non_flagships = [r for r in snap["records"] if r.get("kind") != "flagship_audit"]
    todo_records = [r for r in all_non_flagships if r["id"] not in done_ids]
    print(f"STARTING_CLEAN_ENGINE: DONE={len(done_ids)} | REMAINING={len(todo_records)}", flush=True)

    by_stream = {}
    for r in todo_records:
        by_stream.setdefault(r["stream"], []).append(r)

    t_global = time.time()
    agg_toks = 0
    agg_gpu_dt = 0.0
    agg_cycles = 0
    agg_fallbacks = 0
    agg_done = len(done_ids)
    start_done = len(done_ids)

    with PROGRESS_JSONL.open("a", encoding="utf-8") as fout:
        for s_idx, (stream, items) in enumerate(sorted(by_stream.items()), 1):
            t_s = time.time()
            clubs = [(i // CLUB_SIZE, items[i:i + CLUB_SIZE]) for i in range(0, len(items), CLUB_SIZE)]
            s_fb = 0
            with ThreadPoolExecutor(max_workers=4) as ex:
                futs = [ex.submit(process_batch, b_i, cl) for b_i, cl in clubs]
                for fut in as_completed(futs):
                    acc, toks, dt, cyc, fbc = fut.result()
                    agg_toks += toks
                    agg_gpu_dt += dt
                    agg_cycles += cyc
                    agg_fallbacks += fbc
                    s_fb += fbc
                    for rec_out in acc.values():
                        fout.write(json.dumps(rec_out, ensure_ascii=False) + "\n")
                    fout.flush()
                    agg_done += len(acc)

            s_wall = time.time() - t_s
            wall_now = time.time() - t_global
            eff_tok_s = agg_toks / max(wall_now, 0.001)
            per_gpu_tok_s = agg_toks / max(agg_gpu_dt, 0.001)
            rate_min = (agg_done - start_done) / max(wall_now / 60.0, 0.001)
            print(
                f"[CYCLE {s_idx:02d}/12] {stream}: +{len(items)} in {s_wall:.1f}s (fb={s_fb}) | "
                f"TOTAL={agg_done}/{len(all_non_flagships)} ({rate_min:.1f} papers/min) | 4GPU={eff_tok_s:.1f} tok/s",
                flush=True
            )
            METRICS_JSON.write_text(json.dumps({
                "updated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "models_used": ["4x qwen4-35b-a3b (Clover HG4)", "claude-opus-5.5 (11 flagships)"],
                "models_unused": ["0 idle GPUs"],
                "parallel_instances": 4,
                "club_size": CLUB_SIZE,
                "completed_non_flagship": agg_done,
                "total_non_flagship": len(all_non_flagships),
                "papers_per_minute": round(rate_min, 2),
                "completion_tokens": agg_toks,
                "per_instance_decode_tok_s": round(per_gpu_tok_s, 2),
                "combined_4gpu_effective_decode_tok_s": round(eff_tok_s, 2),
                "total_solver_cycles": agg_cycles,
                "deterministic_fallbacks": agg_fallbacks,
                "elapsed_wall_s": round(wall_now, 2)
            }, indent=2), encoding="utf-8")

    print("ALL_2831_NON_FLAGSHIP_TURTLE_STORIES_COMPLETE!", flush=True)

if __name__ == "__main__":
    main()
