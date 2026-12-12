#!/usr/bin/env python3
"""
add_paper_to_atlas.py — Open Contributor CLI for Clover Science Atlas
Repository: https://github.com/santhoshsathish94/clover-science-atlas

Fetches and verifies a primary peer-reviewed paper from PubMed (PMID), PubMed Central
(PMCID), or arXiv, generates a plain-English Clover Science Atlas entry using either
a local Clover Qwen4-HG4 server or any OpenAI-compatible endpoint, runs all 7
deterministic 0B verification gates (zero unexpanded card acronyms, inline glossary
definitions, zero story gimmicks or 'good/bad' bias, valid evidence table), and
writes a ready-to-submit JSON file.

Usage Examples:
  python add_paper_to_atlas.py --id PMC11446842 --stream neuroscience
  python add_paper_to_atlas.py --id 2506.08945 --stream computer-science
  python add_paper_to_atlas.py --id 26436473 --stream medicine --endpoint http://127.0.0.1:8791/v1/chat/completions
  python add_paper_to_atlas.py --self-test
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

STREAMS = {
    "medicine": "Medicine & Clinical Care",
    "biology-genetics": "Biology & Living Systems",
    "neuroscience": "Brain & Neuroscience",
    "earth-climate": "Earth, Quakes & Climate",
    "physics": "Physics & Space",
    "chemistry": "Chemistry & Clean Energy",
    "computer-science": "Computing & Codes",
    "materials": "Materials & Devices",
    "mathematics": "Mathematics",
    "economics": "Economics & Networks",
    "ai-solved-science": "AI & Research Methods",
    "engineering": "Engineering & Sensors",
}

ALLOWED_CARD_CAPS = {
    "US", "UK", "EU", "UN", "AI", "IV", "DNA", "RNA", "MRI", "ICU",
    "3D", "2D", "CO2", "NASA", "USGS", "NIH", "FDA", "II", "III",
}

BANNED_PATTERNS = [
    r"\bimagine\s+[a-z]+\b",
    r"\bonce upon a time\b",
    r"\bmeet\s+[A-Z][a-z]+\b",
    r"\bsugar pill\b",
    r"\bmagic bullet\b",
    r"\bmiracle\b",
    r"\bdebunk(?:ed|s)?\b",
    r"\bdramatically\b",
    r"\bremarkably\b",
    r"\bcrucially\b",
    r"\bgold[- ]standard\b",
    r"probability that .{0,35} by chance",
]

JARGON_HEADLINE_RE = re.compile(
    r"\b(cohomology|kähler|kahler|étale|etale|equivariant|heteroskedastic\w*|cdvae|diffcsp)\b",
    re.I,
)

CARD_GLOSSARY_RULES = [
    (r"\bmatroids?\b", r"(rulebook|independen|arrows|points|network|loop)"),
    (r"\bunit cells?\b", r"(repeating|block|tile)"),
    (r"\belectron[- ]volts?\b", r"(energy unit|single[- ]molecule|tiny energy)"),
]

SYSTEM_PROMPT = """You are a Clover Science Atlas Scientific Contributor operating under Clover's Golden Rule:
"Look before you name. Don't stand between reality and your observation with an answer already prepared."

Rules:
1. Read and write without 'good vs. bad' bias — things are neither good nor bad; context, dose, and setting decide.
2. Write in plain everyday English that a non-scientist understands on the first read — ZERO fictional stories, ZERO weird metaphors. Define any unavoidable technical term inline in 4–6 plain words.
3. Ground every number, sample size, and claim strictly in the provided Primary Paper metadata and abstract. Never invent statistics.
4. Return ONLY a single valid JSON object with keys:
   - "metaSecondary": concise plain-language scope tag (max 52 chars)
   - "title": Title-Case plain-English headline stating what was tested and where the boundary lies (60–105 chars)
   - "brief": 1 crisp introductory sentence for the browse card (20–34 words; zero unexpanded acronyms)
   - "points": array of EXACTLY 3 concise factual bullets (16–28 words each; zero unexpanded acronyms)
   - "dek": 2-sentence plain-English overview at the top of the full article
   - "heroCaption": 1 factual sentence under the article image stating the scale or boundary
   - "articleHtml": HTML body containing <h2>At a Glance: What Was Measured</h2> + <div class="evidence-table-wrap"><table class="evidence-table">...</table></div> + 3 numbered <h2> sections + <div class="callout-safety"><strong>Scope &amp; Boundary to Keep in Mind:</strong> ...</div>
   - "chart": optional chart object ({"kind": "bars"|"paired-bars"|"line", ...}) when a graph clarifies the numbers, or null
   - "searchText": lowercase space-separated search keywords
"""


def fetch_primary_paper(raw_id: str) -> dict:
    """Resolve PMID, PMCID, or arXiv ID deterministically via official public APIs."""
    ident = raw_id.strip()
    if re.match(r"^\d{4}\.\d{4,5}(v\d+)?$", ident) or ident.lower().startswith("arxiv:"):
        aid = re.sub(r"^arxiv:", "", ident, flags=re.I)
        url = f"http://export.arxiv.org/api/query?id_list={urllib.parse.quote(aid)}"
        root = ET.fromstring(urllib.request.urlopen(url, timeout=15).read())
        ns = {"a": "http://www.w3.org/2005/Atom"}
        entry = root.find("a:entry", ns)
        if entry is None:
            raise ValueError(f"arXiv ID not found: {aid}")
        title = re.sub(r"\s+", " ", entry.findtext("a:title", "", ns)).strip()
        summary = re.sub(r"\s+", " ", entry.findtext("a:summary", "", ns)).strip()
        authors = [el.findtext("a:name", "", ns) for el in entry.findall("a:author", ns)[:5]]
        year = (entry.findtext("a:published", "", ns) or "2026")[:4]
        first_author = authors[0].split()[-1] if authors else "Authors"
        return {
            "record_id": f"ARXIV-{aid}",
            "title": title,
            "authors": authors,
            "year": int(year),
            "abstract": summary,
            "originalPapers": [
                {"label": f"Original Paper: {first_author} et al. (arXiv:{aid})", "url": f"https://arxiv.org/abs/{aid}"},
                {"label": f"arXiv PDF Full Text ({aid})", "url": f"https://arxiv.org/pdf/{aid}"},
            ],
        }

    pmid = ident
    pmcid = ""
    if ident.upper().startswith("PMC"):
        pmcid = ident.upper()
        conv_url = f"https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?ids={pmcid}&format=json"
        conv = json.loads(urllib.request.urlopen(conv_url, timeout=15).read().decode("utf-8"))
        recs = conv.get("records") or []
        if not recs or not recs[0].get("pmid"):
            raise ValueError(f"Could not resolve {pmcid} via NCBI idconv")
        pmid = str(recs[0]["pmid"])

    efetch_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"
    root = ET.fromstring(urllib.request.urlopen(efetch_url, timeout=15).read())
    art_title_el = root.find(".//ArticleTitle")
    if art_title_el is None:
        raise ValueError(f"PubMed ID not found: {pmid}")
    title = "".join(art_title_el.itertext()).strip()
    authors = [f"{a.findtext('LastName','')} {a.findtext('Initials','')}".strip() for a in root.findall(".//Author")[:5]]
    journal = root.findtext(".//Journal/Title", "Journal")
    year = root.findtext(".//JournalIssue/PubDate/Year", "2026")
    abstract = " ".join("".join(ab.itertext()) for ab in root.findall(".//AbstractText")).strip()
    first_author = authors[0].split()[0] if authors else "Authors"

    links = []
    if pmcid:
        links.append({"label": f"Original Paper: {first_author} et al., {journal} {year} ({pmcid})", "url": f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/"})
    links.append({"label": f"PubMed Record (PMID {pmid})", "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"})

    return {
        "record_id": pmcid or f"PMID-{pmid}",
        "title": title,
        "authors": authors,
        "year": int(year) if year.isdigit() else 2026,
        "abstract": abstract,
        "originalPapers": links,
    }


def verify_0b_gate(obj: dict, original_papers: list[dict]) -> list[str]:
    """Run Clover's 7 deterministic 0B quality checks on a generated entry."""
    errs: list[str] = []
    req = ["metaSecondary", "title", "brief", "points", "dek", "heroCaption", "articleHtml", "searchText"]
    for k in req:
        if k not in obj or not obj[k]:
            errs.append(f"missing_key:{k}")
    if errs:
        return errs

    pts = obj["points"]
    if not isinstance(pts, list) or len(pts) != 3:
        errs.append("points_must_have_3_items")
    else:
        for i, pt in enumerate(pts):
            wc = len(str(pt).split())
            if wc < 10 or wc > 40:
                errs.append(f"point_{i}_word_count_{wc}_outside_10_40")

    title_str = str(obj["title"]).strip()
    if title_str and title_str[0].islower():
        errs.append("title_must_start_uppercase")
    if JARGON_HEADLINE_RE.search(title_str):
        errs.append("specialist_jargon_in_title")

    card_surface = " ".join([str(obj["metaSecondary"]), title_str, str(obj["brief"]), " ".join(map(str, pts))])
    bad_caps = [tok for tok in re.findall(r"\b[A-Z]{2,}[0-9]*\b", card_surface) if tok not in ALLOWED_CARD_CAPS]
    if bad_caps:
        errs.append("unexpanded_card_acronyms:" + ",".join(sorted(set(bad_caps))))

    for term_pat, def_pat in CARD_GLOSSARY_RULES:
        if re.search(term_pat, card_surface, flags=re.I) and not re.search(def_pat, card_surface, flags=re.I):
            errs.append(f"undefined_card_term:{term_pat}")

    full_txt = card_surface + " " + str(obj["dek"]) + " " + str(obj["articleHtml"])
    for pat in BANNED_PATTERNS:
        if re.search(pat, full_txt, flags=re.I):
            errs.append(f"banned_phrase:{pat}")

    html = str(obj["articleHtml"])
    if "evidence-table" not in html:
        errs.append("missing_evidence_table")
    if len(re.findall(r"<h2\b", html, flags=re.I)) < 4:
        errs.append("fewer_than_4_h2_sections")
    if "callout-safety" not in html:
        errs.append("missing_scope_boundary_box")

    url_to_lbl = {p["url"]: p["label"].lower() for p in original_papers}
    for m in re.finditer(r'<a\b[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', html, flags=re.I | re.S):
        href, anchor = m.group(1), re.sub(r"<[^>]+>", "", m.group(2)).strip()
        et_al = re.match(r"^([A-ZÀ-ÖØ-Þ][a-zà-öø-ÿ]+)\s+(?:et\s+al\.|\(\d{4}\))", anchor)
        if et_al and href in url_to_lbl and et_al.group(1).lower() not in url_to_lbl[href]:
            errs.append(f"anchor_author_mismatch:{et_al.group(1)}")

    return errs


def call_llm(endpoint: str, model: str, api_key: str, messages: list[dict]) -> dict:
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    payload = json.dumps({
        "model": model,
        "messages": messages,
        "max_tokens": 4200,
        "temperature": 0.15,
    }).encode("utf-8")
    req = urllib.request.Request(endpoint, data=payload, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=300) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    raw = body["choices"][0]["message"].get("content") or ""
    cleaned = re.sub(r"<think>.*?</think>", "", raw, flags=re.S).strip()
    s, e = cleaned.find("{"), cleaned.rfind("}")
    if s == -1 or e <= s:
        raise ValueError("Model response did not contain a JSON object")
    return json.loads(cleaned[s : e + 1])


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:56]


def run_self_test() -> int:
    sample_valid = {
        "metaSecondary": "700 ICU Patients · New England Journal Randomized Trial",
        "title": "Acetaminophen Lowers Fever in ICU Infections Without Changing Survival Time",
        "brief": "In 700 Intensive Care Unit adults with fever and suspected infection, intravenous acetaminophen lowered peak daily body temperature without changing recovery or 90-day survival.",
        "points": [
            "Mean daily peak temperature dropped by 0.27 °C compared with identical placebo infusions across 700 adults.",
            "Days alive and free of intensive care to day 28 were 23 on acetaminophen versus 22 on placebo.",
            "Ninety-day mortality was 15.9% on acetaminophen versus 16.6% on placebo, showing fever control acts mainly for comfort."
        ],
        "dek": "A 700-patient randomized trial tested whether lowering fever during suspected infection changes intensive-care recovery. Temperature fell modestly while ICU-free days and survival stayed virtually unchanged.",
        "heroCaption": "Across 700 ICU patients, fever reduction eased temperature without altering 28-day ICU-free days or 90-day survival.",
        "articleHtml": (
            '<h2>At a Glance: What Was Measured</h2><p>Summary.</p>'
            '<div class="evidence-table-wrap"><table class="evidence-table"><thead><tr><th>Test</th><th>Sample</th><th>Result</th><th>Source</th></tr></thead>'
            '<tbody><tr><td>ICU-free days</td><td>700 adults</td><td>23 vs. 22 days</td><td><a href="https://pubmed.ncbi.nlm.nih.gov/26436473/">Young et al. (2015)</a></td></tr></tbody></table></div>'
            '<h2>1. Question</h2><p>Text.</p><h2>2. Findings</h2><p>Text.</p><h2>3. Boundaries</h2><p>Text.</p>'
            '<div class="callout-safety"><strong>Scope &amp; Boundary to Keep in Mind:</strong> Tested in adult ICU patients.</div>'
        ),
        "searchText": "acetaminophen paracetamol fever icu infection survival nejm",
    }
    errs = verify_0b_gate(sample_valid, [{"label": "Original Paper: Young et al. (PMID 26436473)", "url": "https://pubmed.ncbi.nlm.nih.gov/26436473/"}])
    assert errs == [], f"Expected valid sample to pass, got: {errs}"

    sample_bad = dict(sample_valid, title="Intersection Cohomology Is a Miracle", points=["ROC AUC was 0.96 in LOO-CV."])
    bad_errs = verify_0b_gate(sample_bad, [])
    assert any("specialist_jargon" in e for e in bad_errs)
    assert any("banned_phrase" in e for e in bad_errs)
    print("SELF_TEST_OK: All 7 deterministic 0B verification checks passed.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate and verify a Clover Science Atlas paper entry.")
    ap.add_argument("--id", help="PubMed ID (e.g. 26436473), PMCID (e.g. PMC11446842), or arXiv ID (e.g. 2506.08945)")
    ap.add_argument("--stream", choices=sorted(STREAMS.keys()), default="medicine", help="Target research stream")
    ap.add_argument("--endpoint", default=os.environ.get("CLOVER_LLM_ENDPOINT", "http://127.0.0.1:8791/v1/chat/completions"), help="OpenAI-compatible /v1/chat/completions URL (Clover Qwen4-HG4, Ollama, or API)")
    ap.add_argument("--model", default=os.environ.get("CLOVER_LLM_MODEL", "qwen4-35b-a3b"), help="Model ID served at --endpoint")
    ap.add_argument("--api-key", default=os.environ.get("OPENAI_API_KEY", ""), help="Optional Bearer token if using a hosted endpoint")
    ap.add_argument("--image", default="assets/visuals/paracetamol_hero.webp", help="Relative path to clean EXIF-stripped 4:3 WebP visual")
    ap.add_argument("--out", default="", help="Output JSON file path (defaults to ./<slug>.json)")
    ap.add_argument("--self-test", action="store_true", help="Run built-in deterministic 0B gate self-tests and exit")
    args = ap.parse_args()

    if args.self_test:
        return run_self_test()
    if not args.id:
        ap.error("--id is required unless running --self-test")

    print(f"[1/3] Fetching & verifying primary metadata for '{args.id}' ...")
    paper_meta = fetch_primary_paper(args.id)
    print(f"      Verified: {paper_meta['title']} ({paper_meta['record_id']})")

    repair_feedback: list[str] = []
    draft: dict | None = None
    for attempt in range(1, 4):
        print(f"[2/3] Generating plain-English Atlas entry (cycle {attempt}/3 via {args.model}) ...")
        prompt = (
            "Generate a Clover Science Atlas entry from this verified primary paper:\n"
            + json.dumps(paper_meta, indent=2, ensure_ascii=False)
        )
        if repair_feedback:
            prompt += "\n\nFIX THESE 0B VERIFIER ERRORS FROM PREVIOUS ATTEMPT:\n- " + "\n- ".join(repair_feedback)
        cand = call_llm(
            args.endpoint,
            args.model,
            args.api_key,
            [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": prompt}],
        )
        errs = verify_0b_gate(cand, paper_meta["originalPapers"])
        if not errs:
            draft = cand
            break
        print(f"      0B verifier caught {len(errs)} issue(s): {errs}")
        repair_feedback = errs

    if draft is None:
        print("ERROR: Entry did not pass all 0B verification gates after 3 cycles.", file=sys.stderr)
        return 1

    slug = slugify(f"{args.stream}-{paper_meta['record_id']}-{draft['title'][:32]}")
    final_entry = {
        "id": slug,
        "record_id": paper_meta["record_id"],
        "stream": args.stream,
        "streamLabel": STREAMS[args.stream],
        "metaSecondary": draft["metaSecondary"],
        "image": args.image,
        "imageAlt": f"Illustration for {draft['title']}",
        "heroCaption": draft["heroCaption"],
        "title": draft["title"],
        "brief": draft["brief"],
        "points": draft["points"],
        "dek": draft["dek"],
        "articleHtml": draft["articleHtml"],
        "chart": draft.get("chart"),
        "originalPapers": paper_meta["originalPapers"],
        "searchText": draft["searchText"],
    }
    out_file = Path(args.out or f"{slug}.json")
    out_file.write_text(json.dumps(final_entry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[3/3] PASSED all 0B gates! Saved ready-to-PR Atlas entry -> {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
