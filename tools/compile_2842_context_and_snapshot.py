#!/usr/bin/env python3
"""
Compiles all 2,842 completed story records + 11 Opus flagships into:
  1. 12 Stream Plain-English Context & Story Guide Markdown files (docs/guides/<stream>.md + docs/guides/README.md)
     with every paper's Misconception/Assumption, What Research Proved, Real Risks/Dangers, Shareable Atlas Link,
     and Original Research Paper Link.
  2. Updated docs/data/atlas_snapshot.{json,js} with:
     - 2,842 / 2,842 4-card walkthrough_slides
     - 2,842 / 2,842 unique bespoke visual paths (0 repeated primary images across the entire Atlas!)
     - Dual links on every final card: Our Plain Story Guide link + Original Research Paper link
  3. Prompts manifest (/mnt/nvme1/atlas-staging/context_2842/prompts_2842.json) for 4-GPU Z-Image-Turbo.
"""
import json, re
from pathlib import Path

STAGING = Path("/mnt/nvme1/atlas-staging")
CTX_DIR = STAGING / "context_2842"
DOCS = STAGING / "docs"
GUIDES_DIR = DOCS / "guides"
GUIDES_DIR.mkdir(parents=True, exist_ok=True)

STREAM_TITLES = {
    "medicine": "Health & Medicine",
    "biology-genetics": "Nature & Biology",
    "chemistry": "Energy & Chemistry",
    "physics": "Space & Physics",
    "earth-climate": "Earth & Climate",
    "neuroscience": "Brain & Mind",
    "mathematics": "Patterns & Math",
    "computer-science": "Computing & Networks",
    "ai-solved-science": "AI & Discovery",
    "materials": "Materials & Matter",
    "engineering": "Machines & Engineering",
    "economics": "People & Markets",
}

FLAGSHIP_COVERS = {
    "OPEN-WORLD-MED-10": ["assets/visuals/med10_slide1.webp", "assets/visuals/med10_slide2.webp"],
    "OPEN-WORLD-MED-08": ["assets/visuals/med08_slide1.webp", "assets/visuals/med08_slide2.webp"],
    "OPEN-WORLD-CHEM-04": ["assets/visuals/chem04_slide1.webp", "assets/visuals/chem04_slide2.webp"],
    "OPEN-WORLD-PHYS-01": ["assets/visuals/phys01_slide1.webp", "assets/visuals/phys01_slide2.webp"],
    "FMM-3RUNG-LADDER": ["assets/visuals/fmm_slide1.webp", "assets/visuals/fmm_slide2.webp"],
    "GF5-45-6-EXHAUSTIVE": ["assets/visuals/gf5_slide1.webp", "assets/visuals/gf5_slide2.webp"],
    "OPEN-WORLD-EARTH-03": ["assets/visuals/earth03_slide1.webp", "assets/visuals/earth03_slide2.webp"],
    "OPEN-WORLD-CLIM-09": ["assets/visuals/clim09_slide2.webp", "assets/visuals/clim09_slide1.webp"],
    "OPEN-WORLD-BIO-02": ["assets/visuals/bio02_slide1.webp", "assets/visuals/bio02_slide2.webp"],
    "OPEN-WORLD-NET-07": ["assets/visuals/net07_slide1.webp", "assets/visuals/net07_slide2.webp"],
    "AUDIT-2732-PAPERS": ["assets/visuals/audit_slide1.webp", "assets/visuals/audit_slide2.webp"],
}

def safe_slug(rec_id: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", rec_id)

def gh_anchor(rec_id: str) -> str:
    return re.sub(r"[^a-z0-9-]+", "", rec_id.lower().replace("_", "-").replace(".", ""))

def main():
    snap = json.loads((DOCS / "data/atlas_snapshot.json").read_text(encoding="utf-8"))
    fw11 = json.loads((CTX_DIR / "opus_11_flagships_v4.json").read_text(encoding="utf-8"))

    story_map = {}
    for line in (CTX_DIR / "stories_2842.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            obj = json.loads(line)
            story_map[obj["id"]] = obj

    prompts_out = []
    by_stream = {}

    for r in snap["records"]:
        rid = r["id"]
        stream = r["stream"]
        anchor = gh_anchor(rid)
        our_guide_url = f"https://github.com/santhoshsathish94/clover-science-atlas/blob/main/docs/guides/{stream}.md#{anchor}"
        interactive_url = f"https://cloverframework.com/atlas/?story={rid}"

        # EnsureOPEN-WORLD-MED-10 includes NEJM HEAT fever RCT link!
        if rid == "OPEN-WORLD-MED-10":
            existing_urls = {p[1] for p in r.get("proofs", [])}
            if "https://pubmed.ncbi.nlm.nih.gov/26436473/" not in existing_urls:
                r["proofs"].insert(0, ["NEJM HEAT Fever Trial (700 Patients)", "https://pubmed.ncbi.nlm.nih.gov/26436473/"])

        orig_proofs = [p for p in r.get("proofs", []) if "docs/guides/" not in p[1]]
        primary_orig = orig_proofs[0] if orig_proofs else ["Original Source", "https://github.com/santhoshsathish94/clover-science-atlas"]

        if rid in fw11:
            fw = fw11[rid]
            r["human_title"] = fw["human_title"]
            r["feed_hook"] = fw["feed_hook"]
            r["walkthrough_slides"] = fw["slides"]
            r["visual_slides"] = FLAGSHIP_COVERS[rid]
            r["proofs"] = [["Our Plain Story Guide", our_guide_url], primary_orig] + orig_proofs[1:]
        else:
            assert rid in story_map, f"Missing story for {rid}!"
            st = story_map[rid]
            slug = safe_slug(rid)
            r["human_title"] = st["human_title"]
            r["feed_hook"] = st["feed_hook"]
            r["walkthrough_slides"] = st["slides"]
            r["bt_verified_mode"] = st.get("bt_verified_mode", "strict_field_grounded")
            r["visual_slides"] = [f"assets/papers/{slug}.webp"]
            r["proofs"] = [["Our Plain Story Guide", our_guide_url], primary_orig]
            prompts_out.append({"id": rid, "visual_prompt": st["visual_prompt"]})

        r["interactive_url"] = interactive_url
        by_stream.setdefault(stream, []).append((r, anchor, primary_orig))

    # Assert 100% unique primary cover visual across ALL 2,842 items!
    primary_covers = [r["visual_slides"][0] for r in snap["records"]]
    assert len(primary_covers) == 2842
    assert len(set(primary_covers)) == 2842, f"Expected 2842 unique covers, got {len(set(primary_covers))}"

    # Write 12 Stream Plain-English Guide Markdown Context Files + README index
    index_lines = [
        "# Clover Science Atlas — Complete 2,842-Paper Plain-English Story Guides",
        "",
        "Every single paper across all 12 streams is documented below in plain everyday English:",
        "1. **What Gets Assumed** (common misconception, headline shortcut, or single-lens belief)",
        "2. **What Research Actually Proved** (what the authors actually tested and measured)",
        "3. **Real Risks, Limits & Dangers** (side-effects, safety limits, or where the method breaks)",
        "4. **The Real-World Takeaway** + **Interactive Story Card Link** + **Original Research Paper Link**",
        "",
        "## Browse by Stream",
        ""
    ]

    for stream, entries in sorted(by_stream.items()):
        s_title = STREAM_TITLES.get(stream, stream)
        index_lines.append(f"- [{s_title} ({len(entries)} stories)](./{stream}.md)")
        md_lines = [
            f"# {s_title} — Plain-English Research Story Guide ({len(entries)} Studies)",
            "",
            f"Part of the [Clover Science Atlas](https://cloverframework.com/atlas/) ([Back to All 12 Streams](./README.md)).",
            ""
        ]
        for r, anchor, primary_orig in entries:
            sl = r["walkthrough_slides"]
            md_lines.extend([
                f'<a id="{anchor}"></a>',
                f"## {r['human_title']}",
                "",
                f"- **Record ID:** `{r['id']}` (`{r.get('year', '')}`)",
                f"- **Interactive Visual Walkthrough:** [Open 4-Card Story on Clover Atlas]({r['interactive_url']})",
                f"- **Original Research Paper / Trial:** [{primary_orig[0]}]({primary_orig[1]})",
                "",
                f"### 1. {sl[0]['heading']}",
                f"{sl[0]['body']} *(Takeaway: {sl[0]['sub']})*",
                "",
                f"### 2. {sl[1]['heading']}",
                f"{sl[1]['body']} *(Takeaway: {sl[1]['sub']})*",
                "",
                f"### 3. {sl[2]['heading']}",
                f"{sl[2]['body']} *(Takeaway: {sl[2]['sub']})*",
                "",
                f"### 4. {sl[3]['heading']}",
                f"{sl[3]['body']}",
                "",
                "---",
                ""
            ])
        (GUIDES_DIR / f"{stream}.md").write_text("\n".join(md_lines), encoding="utf-8")

    (GUIDES_DIR / "README.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    (CTX_DIR / "prompts_2842.json").write_text(json.dumps(prompts_out, ensure_ascii=False), encoding="utf-8")

    raw_snap = json.dumps(snap, separators=(",", ":"), ensure_ascii=False)
    (DOCS / "data/atlas_snapshot.json").write_text(raw_snap, encoding="utf-8")
    (DOCS / "data/atlas_snapshot.js").write_text("window.ATLAS_SNAPSHOT=" + raw_snap + ";\n", encoding="utf-8")
    print(f"COMPILED_ALL_2842_OK | unique_covers={len(set(primary_covers))} | prompts={len(prompts_out)} | guides=12")

if __name__ == "__main__":
    main()
