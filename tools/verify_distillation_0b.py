#!/usr/bin/env python3
"""Fast 0B Structural Verifier driven directly by `schema.json` (v2.1)."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((REPO_ROOT / "schema.json").read_text(encoding="utf-8"))

SPAN_RE = re.compile(r"\[s:(\d{1,4})(?:\s*[-,]\s*s?:?(\d{1,4}))?\]")
DERIVED_RE = re.compile(r"\[d:([a-zA-Z0-9_-]+)\]")
WORD_RE = re.compile(r"[a-zA-Z]{4,}")
BANNED_PLACEHOLDERS = (
    "structured before_state extracted",
    "structured obstacle extracted",
    "structured transformation extracted",
    "core-mechanism",
    "core-bottleneck",
)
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
        return False, [f"frontmatter_error:{exc}"]

    low_all = md_text.lower()
    for bp in BANNED_PLACEHOLDERS:
        if bp in low_all:
            errors.append(f"banned_placeholder:{bp}")

    if str(meta.get("schema_version")) != SCHEMA["schema_version"]:
        errors.append(f"schema_version_mismatch:{meta.get('schema_version')}!={SCHEMA['schema_version']}")

    for k in SCHEMA["required_meta"]:
        if k not in meta or meta[k] in (None, ""):
            errors.append(f"missing_meta:{k}")

    if meta.get("epistemic_status") not in SCHEMA["epistemic_statuses"]:
        errors.append(f"invalid_epistemic_status:{meta.get('epistemic_status')}")
    if meta.get("distillation_status") not in SCHEMA["distillation_statuses"]:
        errors.append(f"invalid_distillation_status:{meta.get('distillation_status')}")

    osi = str(meta.get("one_sentence_insight") or "").strip()
    if len(osi.split()) > 40 or (osi and osi[-1] not in ".!?)]\"'"):
        errors.append("one_sentence_insight_truncated_or_too_long")

    for str_key in ("the_trick", "counterfactual"):
        sv = str(meta.get(str_key) or "").strip()
        if len(sv) < 25 or sv[-1] not in ".!?)]\"'":
            errors.append(f"{str_key}_truncated_or_incomplete")

    ps = meta.get("problem_structure")
    if not isinstance(ps, dict):
        errors.append("problem_structure_not_dict")
    else:
        for sk in SCHEMA["problem_structure_slots"]:
            if len(str(ps.get(sk) or "").strip()) < 6:
                errors.append(f"problem_structure_slot_too_short:{sk}")

    op = meta.get("operator_card")
    if not isinstance(op, dict):
        errors.append("operator_card_not_dict")
    else:
        if op.get("operator_class") not in SCHEMA["operator_classes"]:
            errors.append(f"invalid_operator_class:{op.get('operator_class')}")
        if op.get("operator_class") == "change_of_representation":
            if not (op.get("dimension_preserving") is True and op.get("bijective") is True):
                errors.append("change_of_representation_requires_dimension_preserving_and_bijective_true")
        if meta.get("distillation_status") != "trusted":
            sec3_m = re.search(r"## 3\..*?(?=## 4\.)", body, re.DOTALL)
            if sec3_m:
                s3_nums = [int(x) for x in re.findall(r"\[s:(\d{3})\]", sec3_m.group(0))]
                if s3_nums and max(s3_nums) <= 2:
                    errors.append("findings_rely_only_on_intro_spans_s001_s002")
            if op.get("operator_class") == "problem_reduction_or_unified_interface":
                if not (op.get("formal_reduction_or_ir") is True and len(str(op.get("target_problem_or_ir") or "").strip()) >= 6):
                    errors.append("problem_reduction_requires_formal_reduction_or_ir_true_and_target")
            if op.get("operator_class") == "divide_and_conquer_or_multiscale":
                if len(str(op.get("scale_hierarchy_or_partition") or "").strip()) < 6:
                    errors.append("divide_and_conquer_requires_explicit_scale_hierarchy_or_partition")
        if op.get("operator_class") == "unclassified_novel":
            if len(str(op.get("proposed_operator_class") or "").strip()) < 4:
                errors.append("unclassified_novel_requires_proposed_operator_class")
        for sk in SCHEMA["operator_card_slots"]:
            val = op.get(sk)
            sval = json.dumps(val) if isinstance(val, list) else str(val or "").strip()
            if len(sval) < 12:
                errors.append(f"operator_slot_too_short:{sk}")

    oi = meta.get("operator_interface")
    if not isinstance(oi, dict):
        errors.append("operator_interface_not_dict")
    else:
        for sk in SCHEMA["operator_interface_slots"]:
            if not isinstance(oi.get(sk), list):
                errors.append(f"operator_interface_slot_not_list:{sk}")

    fa = meta.get("failed_attempts")
    if not isinstance(fa, list) or len(fa) < 1:
        errors.append("failed_attempts_empty_or_not_list")
    else:
        for idx, item in enumerate(fa):
            if not isinstance(item, dict):
                errors.append(f"failed_attempt_not_dict:{idx}")
                continue
            if item.get("failure_class") not in SCHEMA["failure_classes"]:
                errors.append(f"invalid_failure_class:{item.get('failure_class')}")
            if len(str(item.get("approach") or "").strip()) < 5 or len(str(item.get("why_it_failed") or "").strip()) < 10:
                errors.append(f"failed_attempt_incomplete:{idx}")

    for sec in SCHEMA["required_sections"]:
        # Match section prefix up to "(" if parenthetical subtitle varies slightly, no - require exact prefix before "("
        sec_prefix = sec.split(" (")[0]
        if sec_prefix not in body:
            errors.append(f"missing_section:{sec_prefix}")

    if len(body) < 1000:
        errors.append(f"body_too_short:{len(body)}")

    cited_nums: list[int] = []
    for m in SPAN_RE.finditer(md_text):
        a = int(m.group(1))
        cited_nums.append(a)
        if m.group(2):
            b = int(m.group(2))
            if b >= a and (b - a) <= 10:
                cited_nums.extend(range(a + 1, b + 1))

    if len(cited_nums) < 5:
        errors.append(f"insufficient_span_anchors:{len(cited_nums)}<5")

    if source_spans is not None and cited_nums:
        span_map = {int(s["idx"]): str(s["text"]) for s in source_spans if "idx" in s and "text" in s}
        invalid = [n for n in cited_nums if n not in span_map]
        if invalid:
            errors.append(f"unresolved_span_ids:{sorted(set(invalid))[:8]}")
        valid = [n for n in cited_nums if n in span_map]
        if valid:
            src_vocab = {
                w.lower()
                for n in set(valid)
                for w in WORD_RE.findall(span_map[n])
                if w.lower() not in STOPWORDS
            }
            body_vocab = {w.lower() for w in WORD_RE.findall(body) if w.lower() not in STOPWORDS}
            overlap = len(body_vocab & src_vocab)
            if overlap < 15:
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
