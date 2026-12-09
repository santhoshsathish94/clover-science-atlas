# Clover Cycle Empirical Growth & Controlled Experiments Ledger

Synchronized automatically from PostgreSQL (`attempts`, `strategy_stats`, `macro_pattern_outcomes`) so the public GitHub repository always reflects internal system evidence, including **null and negative findings**.

## 1. Epistemic Precision Breakdown (`human_clinical` vs `preclinical_in_vivo`)

| Epistemic Status | Sealed Papers |
|---|---:|
| `replicated` | 1249 |
| `benchmark` | 212 |
| `proved` | 208 |
| `theoretical` | 112 |
| `clinical_consensus` | 18 |
| `trial_evidence` | 18 |
| `claimed_preprint` | 1 |
| `preclinical_in_vivo` | 1 |

## 2. Pre-Registered Controlled A/B Trial (`v3_confirmatory_200`, `N = 417` Unpooled)

Stratified Permuted-Block-4 (`209` `treatment_shm` vs `208` `control_no_mem` across `(stream, source_kind)`):

| Endpoint | `treatment_shm` (`n = 209`) | `control_no_mem` (`n = 208`) | Statistical Result & Action Taken |
|---|---|---|---|
| **Primary: 1st-Try (`r = 0`) Pass** | `145 / 209` (`69.4%`) | `155 / 208` (`74.5%`) | **NULL** (`CMH MH_OR = 0.80, two-sided p = 0.3711`) -> **DROPPED** Stage-2 `r=0` distiller memory block! |
| **Stage-5B Repair Recovery (`r >= 1`)** | `46 / 64` (`71.9%`) | `33 / 53` (`62.3%`) | Provisional `+9.6 pp` lift -> **KEPT** under `10%` permanent holdout canary (`v4_surgical_prod`) |
| **Final Pass Rate** | `191 / 209` (`91.4%`) | `188 / 208` (`90.4%`) | Equal ceiling (`~91%`) |
| **Canonical `USES` Slug Reuse** | `39 / 191` (`20.4%`) | `0 / 188` (`0.0%`) | **POSITIVE** (+ scoped to topically recalled neighbors in `b443e316` after 12-edge precision audit) |
| **Verified `DEPENDS_ON` Links** | `15 / 191` (`7.9%`) | `4 / 188` (`2.1%`) | **POSITIVE (`3.7x` lift)** -> **KEPT** on `eng-10` |

## 3. Empirical Strategy Outcome Triad (`Attempted x Worked x Did Not Work`, `n >= 5`)

| Context | Strategy Signature | Attempts (`n`) | Worked | Did Not Work | Beta Win Rate |
|---|---|---:|---:|---:|---:|
| `num:arxiv_html` | `num_verbatim_span_or_d_tagged` (Quoted benchmark decimals verbatim from `[s:NNN]` and tagg) | 1065 | 1065 | 0 | 0.999 |
| `op:solved` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`problem_r) | 1017 | 1017 | 0 | 0.999 |
| `num:ncbi_bioc` | `num_verbatim_span_or_d_tagged` (Quoted benchmark decimals verbatim from `[s:NNN]` and tagg) | 947 | 947 | 0 | 0.999 |
| `py:ncbi_bioc` | `py_numpy_fixed_array_formula` (Short <=18-LOC fixed-input `numpy` formula verification (n) | 773 | 746 | 27 | 0.964 |
| `cite:arxiv_html` | `cite_left_untagged_prose_block` (Left >=1 summary/bullet paragraph (>=45 chars) without `[s) | 656 | 612 | 44 | 0.932 |
| `py:arxiv_html` | `py_numpy_fixed_array_formula` (Short <=18-LOC fixed-input `numpy` formula verification (n) | 647 | 604 | 43 | 0.932 |
| `cite:ncbi_bioc` | `cite_all_blocks_span_tagged` (Ended every paragraph & bullet (>=45 chars) with explicit ) | 584 | 584 | 0 | 0.998 |
| `cite:arxiv_html` | `cite_all_blocks_span_tagged` (Ended every paragraph & bullet (>=45 chars) with explicit ) | 471 | 471 | 0 | 0.998 |
| `cite:ncbi_bioc` | `cite_left_untagged_prose_block` (Left >=1 summary/bullet paragraph (>=45 chars) without `[s) | 431 | 380 | 51 | 0.880 |
| `num:oa_pdf` | `num_verbatim_span_or_d_tagged` (Quoted benchmark decimals verbatim from `[s:NNN]` and tagg) | 400 | 400 | 0 | 0.998 |
| `py:oa_pdf` | `py_numpy_fixed_array_formula` (Short <=18-LOC fixed-input `numpy` formula verification (n) | 319 | 295 | 24 | 0.922 |
| `py:arxiv_html` | `py_compact_deterministic_script` (Deterministic pure-Python/bounded algebraic check with `as) | 283 | 241 | 42 | 0.849 |
| `cite:oa_pdf` | `cite_all_blocks_span_tagged` (Ended every paragraph & bullet (>=45 chars) with explicit ) | 222 | 222 | 0 | 0.996 |
| `cite:oa_pdf` | `cite_left_untagged_prose_block` (Left >=1 summary/bullet paragraph (>=45 chars) without `[s) | 205 | 182 | 23 | 0.884 |
| `py:ncbi_bioc` | `py_compact_deterministic_script` (Deterministic pure-Python/bounded algebraic check with `as) | 175 | 163 | 12 | 0.927 |
| `py:arxiv_html` | `py_long_loop_or_solver_sim` (Wrote >18-line iterative loop / numerical solver simulatio) | 167 | 131 | 36 | 0.781 |
| `repair:ungrounded_number_in_claim` | `repair_tagged_derived_calc` (Kept calculated quantity in Section 5 and explicitly tagge) | 149 | 27 | 122 | 0.185 |
| `op:solved` | `op_unclassified_novel_escape_hatch` (Used `unclassified_novel` with `proposed_operator_class` f) | 137 | 137 | 0 | 0.993 |
| `repair:derived_python_check_failed` | `repair_to_py_numpy_fixed_array_formula` (Replaced failing check with: Short <=18-LOC fixed-input `n) | 122 | 57 | 65 | 0.468 |
| `repair:ungrounded_number_in_claim` | `repair_removed_or_verbatim_matched_num` (Removed converted/ungrounded number or replaced with exact) | 115 | 96 | 19 | 0.829 |
| `op:mathematics` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`problem_r) | 106 | 106 | 0 | 0.991 |
| `op:earth-climate` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`targeted_) | 96 | 96 | 0 | 0.990 |
| `op:economics` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`causal_id) | 95 | 95 | 0 | 0.990 |
| `op:engineering` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`dimension) | 93 | 93 | 0 | 0.990 |
| `op:computer-science` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`problem_r) | 91 | 91 | 0 | 0.989 |
| `op:medicine` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`targeted_) | 91 | 91 | 0 | 0.989 |
| `op:physics` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`divide_an) | 91 | 91 | 0 | 0.989 |
| `op:biology-genetics` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`interfero) | 90 | 90 | 0 | 0.989 |
| `op:ai-solved-science` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`divide_an) | 89 | 89 | 0 | 0.989 |
| `op:chemistry` | `op_specific_mechanistic_class` (Selected specific non-catch-all operator class (`problem_r) | 82 | 82 | 0 | 0.988 |
