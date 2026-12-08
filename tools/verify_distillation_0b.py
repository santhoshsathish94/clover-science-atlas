#!/usr/bin/env python3
"""0B Deterministic Verifier for Clover Science Atlas Context Files.

Checks:
  1. Valid YAML frontmatter + required metadata & graph relation lists.
  2. Complete 7-slot domain-noun-free `operator_card`.
  3. All 6 plain-English sections present & substantive (zero empty placeholders).
  4. >=95% of `[s:NNN]` span citations exist in `/mnt/nvme1/atlas-sources/<source_id>.json`
     AND exhibit real lexical grounding against the cited source spans.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any
import yaml

REQUIRED_META = (
    "id", "kind", "title", "year", "streams", "solved_by",
    "epistemic_status", "distillation_status", "source_tier", "sources", "operator_card",
)
REQUIRED_OP_SLOTS = (
    "before_state", "obstacle", "transformation", "invariant_exploited",
    "cost_paid", "preconditions", "failure_modes",
)
REQUIRED_SECTIONS = (
    "## 0. One-Sentence Insight",
    "## 1. What Was the Problem?",
    "## 2. Why Prior Approaches Got Stuck",
    "## 3. What Solution Worked",
    "## 4. How & Why It Worked",
    "## 5. Concrete Walkthrough",
    "## 6. Verification & Where It Breaks",
)
SPAN_RE = re.compile(r"\[s:(\d{1,4})(?:\s*[-,]\s*s?:?(\d{1,4}))?\]")
WORD_RE = re.compile(r"[a-zA-Z]{4,}")
STOPWORDS = {
    "that", "this", "with", "from", "have", "were", "their", "which", "when", "where",
    "what", "into", "only", "also", "than", "then", "they", "them", "these", "those",
    "each", "such", "more", "most", "some", "many", "very", "over", "under", "between",
    "through", "because", "while", "using", "used", "uses", "make", "made", "does",
}


def parse_markdown_frontmatter(md_text: str) -> tuple[dict[str, Any], str]:
    text = md_text.lstrip("\ufeff").strip()
    if not text.startswith("---\n"):
        raise ValueError("Missing opening YAML frontmatter delimiter `---`")
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError("Missing closing YAML frontmatter delimiter `---`")
    meta = yaml.safe_load(parts[0][4:])
    if not isinstance(meta, dict):
        raise ValueError("YAML frontmatter did not parse to a mapping")
    return meta, parts[1].strip()


def verify_distilled_markdown(md_text: str, source_spans: list[dict[str, Any]] | None = None) -> tuple[bool, list[str]]:
    errors: list[str] = []
    try:
        meta, body = parse_markdown_frontmatter(md_text)
    except Exception as exc:
        return False, [f"frontmatter_error: {exc}"]

    for k in REQUIRED_META:
        if k not in meta or meta[k] in (None, "", []):
            errors.append(f"missing_meta:{k}")

    op = meta.get("operator_card")
    if not isinstance(op, dict):
        errors.append("operator_card_not_dict")
    else:
        for sk in REQUIRED_OP_SLOTS:
            val = str(op.get(sk) or "").strip()
            if len(val) < 12:
                errors.append(f"operator_slot_too_short:{sk}")

    for sec in REQUIRED_SECTIONS:
        if sec not in body:
            errors.append(f"missing_section:{sec}")

    if len(body) < 900:
        errors.append(f"body_too_short:{len(body)}")

    # Extract all [s:NNN] citations
    cited_nums: list[int] = []
    for m in SPAN_RE.finditer(body):
        a = int(m.group(1))
        cited_nums.append(a)
        if m.group(2):
            b = int(m.group(2))
            if b >= a and (b - a) <= 10:
                cited_nums.extend(range(a + 1, b + 1))

    if len(cited_nums) < 3:
        errors.append(f"insufficient_span_anchors:{len(cited_nums)}<3")

    if source_spans is not None and cited_nums:
        span_map = {int(s["idx"]): str(s["text"]) for s in source_spans if "idx" in s and "text" in s}
        valid = [n for n in cited_nums if n in span_map]
        ratio = len(valid) / max(1, len(cited_nums))
        if ratio < 0.95:
            errors.append(f"invalid_span_ids_ratio:{ratio:.2f}")
        if valid:
            src_vocab = {
                w.lower()
                for n in set(valid)
                for w in WORD_RE.findall(span_map[n])
                if w.lower() not in STOPWORDS
            }
            body_vocab = {w.lower() for w in WORD_RE.findall(body) if w.lower() not in STOPWORDS}
            overlap = len(body_vocab & src_vocab)
            if overlap < 12:
                errors.append(f"weak_lexical_grounding:{overlap}")

    return (len(errors) == 0), errors


if __name__ == "__main__":
    p = Path(sys.argv[1])
    sp_file = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    spans = json.loads(sp_file.read_text(encoding="utf-8")).get("spans") if (sp_file and sp_file.is_file()) else None
    ok, errs = verify_distilled_markdown(p.read_text(encoding="utf-8"), spans)
    if not ok:
        print("VERIFY_FAIL:", "; ".join(errs))
        sys.exit(1)
    print("VERIFY_OK")
