---
schema_version: '2.1'
id: PMC-4984254
kind: solved_problem
title: Clonal neoantigens elicit T cell immunoreactivity and sensitivity to immune checkpoint blockade
year: 2016
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0b4a1e82201960e1e91e2b6fbc308c1cc8a9df3c590a0c98978e33d6c4963801
raw_observation:
  what_was_getting_in_the_way: Tumors accumulate mutations over time, producing a mix of neoantigens present
    in every cancer cell (clonal) and neoantigens present only in subsets (subclonal), but prior work
    treated total neoantigen burden as a single undifferentiated number, ignoring that subclonal neoantigens
    cannot drive immune attack on all tumor cells [s:002][s:003].
  what_changed: The authors separated each predicted neoantigen into clonal versus subclonal by computing
    cancer cell fraction from sequencing data, then tested whether clonal neoantigen burden—rather than
    total burden—predicted survival and checkpoint-blockade response [s:005][s:006].
  what_moved: In NSCLC treated with pembrolizumab, 12 of 13 tumors with low subclonal fraction (<5%) and
    high mutation burden showed durable clinical benefit, versus only 2 of 18 tumors with high subclonal
    fraction or low clonal burden [s:013].
one_sentence_insight: Clonal neoantigen burden, not total neoantigen burden, is the decisive predictor
  of checkpoint-blockade efficacy because only clonal neoantigens are present on every tumor cell.
the_trick: Combine a clonality threshold (cancer cell fraction) with a neoantigen burden quartile to create
  a two-dimensional stratification that outperforms either metric alone, robust across multiple ITH thresholds
  [s:006][s:014]. The key mechanism is decomposing a single scalar (total neoantigen count) into two biologically
  distinct components—clonal and subclonal—so that each can be tested for independent contribution to
  immune response.
counterfactual: Had the authors used only total neoantigen count, heavily pretreated melanoma patients
  with therapy-induced subclonal mutations would have appeared to have high neoantigen burden yet poor
  response, obscuring the real driver of immune recognition [s:016][s:019].
enabling_conditions:
- Cancer cell fraction estimation from sequencing data to assign clonality to each neoantigen
- Multiregion sequencing of primary NSCLCs to quantify spatial heterogeneity of neoantigen distribution
- MHC multimer technology to directly detect T cells reactive to specific clonal neoantigens
- Independent validation cohorts treated with checkpoint inhibitors (pembrolizumab, anti-CTLA-4)
problem_structure:
  objects: Predicted neoantigens per tumor, each labeled clonal or subclonal via cancer cell fraction;
    tumor-level aggregates (clonal burden, subclonal fraction, total burden); patient-level survival and
    clinical response outcomes.
  unknown: Whether clonal neoantigen burden independently predicts checkpoint-blockade response and survival
    after controlling for total burden and intratumor heterogeneity.
  constraints: Subclonal neoantigens are present in only a fraction of tumor cells, so T cells targeting
    them cannot eliminate the entire tumor; single-site biopsy sampling may overestimate clonal mutations;
    HLA class I expression levels gate whether any neoantigen is presented at all.
  objective: Identify a stratification of tumors by clonal architecture that maximally separates durable
    clinical benefit from non-response, validated across independent cohorts and multiple ITH thresholds.
  regime: Advanced NSCLC and melanoma with high mutational burden; cohorts of 31–110 tumors with clonal
    architecture data; survival analysis with multivariate adjustment for tumor stage.
  invariants: Clonal neoantigens are present in 100% of cancer cells by definition; T cells reactive to
    clonal neoantigens were detected exclusively against clonal (not subclonal) targets across all screened
    peptides; the clonal/subclonal distinction holds regardless of tumor type or treatment modality.
failed_attempts:
- approach: Total neoantigen burden as a single scalar count correlated with outcome
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Total neoantigen burden conflates clonal and subclonal neoantigens into one number, so
    a tumor with many subclonal mutations (e.g., from chemotherapy) appears to have high burden yet responds
    poorly, making the scalar uninformative about the actual driver of immune recognition [s:018][s:016].
  span: s:018
- approach: Ignoring intratumor heterogeneity and treating all predicted neoantigens as equally effective
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without decomposing neoantigen burden into clonal and subclonal components, the field
    lacked any method to test whether a neoantigen present in every cell drives a fundamentally different
    immune response than one present only in a subset, leaving treatment failures unexplained [s:003].
  span: s:003
- approach: Relying on total mutation burden in heavily pretreated melanoma cohorts
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Cytotoxic chemotherapy and alkylating agents induce new subclonal mutations that inflate
    total neoantigen count without contributing to effective antitumor immunity, creating a confound where
    pretreated patients appeared to have high burden yet poor checkpoint-blockade response [s:016][s:019].
  span: s:016
operator_interface:
  requires:
  - A heterogeneous population of measurable items, each tagged with a coverage fraction indicating what
    proportion of the target population it is present in
  - A binary or graded classification threshold on coverage fraction to partition items into universal
    vs. partial categories
  - A downstream scalar metric (burden, count, or score) that is currently computed over the undifferentiated
    aggregate
  produces:
  - A decomposed metric where the universal-coverage component is isolated from the partial-coverage component,
    enabling independent evaluation of each
  - A two-dimensional stratification (coverage-fraction threshold × burden quartile) that discriminates
    responders from non-responders more powerfully than either axis alone
  conflicts_with:
  - When the downstream presentation or recognition machinery is itself downregulated, decomposing the
    input metric into clonal vs. subclonal components cannot restore function
  - When the aggregate metric is inflated by exogenous perturbations that selectively add partial-coverage
    items, the decomposition may lack statistical power if the universal-coverage subset is too small
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a scalar aggregate metric into universal-coverage and partial-coverage sub-components
    via a coverage-fraction threshold, then use the two-dimensional stratification (coverage fraction
    × burden) to predict system-level response, outperforming the undifferentiated aggregate.

    '
  before_state: 'A heterogeneous population of items contributing to a single scalar burden metric, where
    items vary in the fraction of the target population they are present in, and the aggregate metric
    conflates universally-present items with partially-present items.

    '
  obstacle: 'The scalar aggregate conflates two functionally distinct categories—items present in all
    target units versus items present in only a subset—so that a high aggregate value driven by partial-coverage
    items does not produce a system-wide response, creating a regime where high aggregate metric coexists
    with treatment failure.

    '
  transformation: 'Partition each item by its coverage fraction (the proportion of target units bearing
    that item) using a threshold; compute separate burden counts for the universal-coverage and partial-coverage
    subsets; construct a two-dimensional stratification grid (coverage-fraction threshold × burden quartile)
    to classify system-level outcomes.

    '
  invariant_exploited: 'Only items with universal coverage (present in 100% of target units) can drive
    a system-wide response; partial-coverage items can only eliminate the fraction of units they are present
    in, so the effective response is bounded by the universal-coverage sub-metric regardless of total
    aggregate.

    '
  cost_paid: 'Requires per-item coverage-fraction estimation (computationally non-trivial from noisy observational
    data); single-site sampling may overestimate universal-coverage fraction due to sampling bias; the
    two-dimensional stratification introduces a threshold parameter whose choice affects statistical power.

    '
  preconditions:
  - Each item in the aggregate must have an estimable coverage fraction (proportion of target units bearing
    that item)
  - The downstream response mechanism must be capable of acting on all target units when a universal-coverage
    item is recognized
  - The aggregate metric must not be dominated by exogenously inflated partial-coverage items that mask
    the true universal-coverage signal
  failure_modes:
  - When the downstream recognition or presentation machinery is itself downregulated or absent, decomposing
    the input metric into coverage-stratified components cannot restore function
  - When exogenous perturbations selectively inflate partial-coverage items, the universal-coverage subset
    may be too small to reach statistical significance even if the biological signal is real
  - When the total item count is intrinsically low (e.g., low-mutational-burden contexts), even perfect
    clonal architecture may not prime a sufficient response
  - Single-site sampling of a heterogeneous population may overestimate the universal-coverage fraction,
    misclassifying truly subclonal items as clonal
sources:
- id: PMC-4984254
  title: Clonal neoantigens elicit T cell immunoreactivity and sensitivity to immune checkpoint blockade
  url: https://doi.org/10.1126/science.aaf1490
solves:
- P-clonal-neoantigens-elicit-t-cell-immunoreactivity-and-se
uses:
- immune-checkpoint-blockade
breaks_obstacle:
- single-checkpoint-blockade-incomplete-suppression
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 62021e4ff46d
  domain_engineer:
    role: eng-14
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 65.99
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Tumors accumulate mutations over time, producing a mix of neoantigens present in every cancer cell (clonal) and neoantigens present only in subsets (subclonal), but prior work treated total neoantigen burden as a single undifferentiated number, ignoring that subclonal neoantigens cannot drive immune attack on all tumor cells [s:002][s:003].
- **What Changed:** The authors separated each predicted neoantigen into clonal versus subclonal by computing cancer cell fraction from sequencing data, then tested whether clonal neoantigen burden—rather than total burden—predicted survival and checkpoint-blockade response [s:005][s:006].
- **What Moved:** In NSCLC treated with pembrolizumab, 12 of 13 tumors with low subclonal fraction (<5%) and high mutation burden showed durable clinical benefit, versus only 2 of 18 tumors with high subclonal fraction or low clonal burden [s:013].
- **One-Sentence Insight:** Clonal neoantigen burden, not total neoantigen burden, is the decisive predictor of immune checkpoint blockade efficacy because only clonal neoantigens are present on every tumor cell and therefore elicit T cells that can attack the entire tumor [s:018].
- **The Trick:** Combine a clonality threshold (cancer cell fraction) with a neoantigen burden quartile to create a two-dimensional stratification that outperforms either metric alone, robust across multiple ITH thresholds [s:006][s:014].
- **Counterfactual:** Had the authors used only total neoantigen count, heavily pretreated melanoma patients with therapy-induced subclonal mutations would have appeared to have high neoantigen burden yet poor response, obscuring the real driver of immune recognition [s:016][s:019].

## 1. What Was the Problem?

As tumors grow, they acquire somatic mutations, some of which generate neoantigens—mutant peptides presented on MHC molecules that can be recognized by T cells [s:002]. Prior studies had shown that higher total neoantigen burden correlated with better response to immune checkpoint inhibitors in NSCLC and melanoma [s:018]. However, tumors are not genetically uniform; they contain subpopulations of cells with distinct mutation profiles, a property called intratumor heterogeneity (ITH) [s:003]. The critical question was whether a neoantigen present in every cancer cell (clonal) drives a fundamentally different immune response than one present only in a subset (subclonal), and whether this distinction explains why some patients with high total neoantigen burden still fail checkpoint blockade [s:002][s:003]. Without resolving clonal architecture, the field could not explain treatment failures or design better immunotherapies [s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work measured total neoantigen burden as a single scalar—count all predicted neoantigens, correlate with outcome [s:018]. This approach conflated two biologically distinct categories. A subclonal neoantigen present in only 10% of tumor cells means that even a perfectly effective T cell response against it kills only that fraction, leaving the remaining 90% untouched [s:018]. The authors demonstrated this directly: despite screening more than 250 peptides against putative subclonal neoantigens, they detected T cells reactive only to clonal neoantigens [s:018]. Furthermore, cytotoxic chemotherapy and alkylating agents induce new subclonal mutations that inflate total neoantigen count without contributing to effective antitumor immunity, creating a confound where heavily pretreated patients appeared to have high burden yet poor checkpoint-blockade response [s:016][s:019]. The bottleneck was the absence of any method to decompose neoantigen burden into clonal and subclonal components and test their independent contributions [s:003].

## 3. What Solution Worked

The authors applied a bioinformatics pipeline to classify each predicted neoantigen as clonal or subclonal using cancer cell fraction estimates from sequencing data [s:005]. In multiregion sequencing of seven primary NSCLCs, they found an average of 44% of neoantigens were heterogeneously distributed across tumor regions (range 10–78%) [s:004]. For single-sample cohorts from TCGA, they computed cancer cell fraction for each mutation to assign clonality [s:005]. They then stratified patients by combining an ITH threshold with neoantigen burden quartile, creating a two-dimensional grouping that separated survivors from non-survivors more powerfully than either metric alone [s:006]. In LUAD, high clonal neoantigen burden with low ITH was associated with significantly longer overall survival (P = 0.025 without ITH threshold, improving to P = 0.0096 at ITH threshold = 0.01) [s:006]. This stratification was validated in independent cohorts treated with pembrolizumab (anti-PD-1, NSCLC) and ipilimumab/tremelimumab (anti-CTLA-4, melanoma) [s:012][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Multiregion sequencing revealed neoantigen heterogeneity.** Seven primary NSCLCs were sequenced across multiple tumor regions, yielding 2860 predicted neoantigens (median 326 per tumor, range 80–741), with an average of 44% found heterogeneously across regions [s:004].
2. **Clonality was quantified via cancer cell fraction.** For single-sample TCGA cohorts (106 stage I/II LUAD, 92 stage I/II LUSC, plus advanced cases), cancer cell fraction was computed for each mutation to classify neoantigens as clonal or subclonal [s:005].
3. **Combined ITH + burden stratification outperformed burden alone in LUAD survival.** High clonal neoantigen burden combined with low ITH predicted longer overall survival (P = 0.0096 at ITH threshold 0.01), remaining significant in multivariate analysis including tumor stage [s:006].
4. **LUSC showed no survival association due to HLA class I downregulation.** Despite comparable neoantigen ranges, LUSC expressed HLA class I genes (HLA-A, HLA-B, HLA-C, β2M) at significantly lower levels than LUAD, suggesting immune escape through antigen presentation loss rather than neoantigen architecture [s:007].
5. **Homogeneous high-clonal-burden LUAD tumors showed inflamed microenvironments.** Eight genes were differentially expressed, including PD-L1, IL-6, CD8A, CD8B, TAP-1, TAP-2, STAT-1, CXCL-9, CXCL-10, IFN-γ, and granzyme, indicating activated effector T cell infiltration [s:008].
6. **T cells reactive to clonal neoantigens were detected in early-stage NSCLC.** Using MHC multimers, CD8+ T cells recognizing clonal neoantigens MTFR2D326Y, CHTF18L769V, and MYADMR30W were identified, and these cells expressed high PD-1 (97% of NAR-T cells vs. 49% of multimer-negative CD8+ TILs) and coexpressed granzyme B (74.8%) [s:010][s:011].
7. **Clonal architecture predicted pembrolizumab response in NSCLC.** 12 of 13 tumors with <5% subclonal neoantigen fraction and high mutation burden showed durable clinical benefit; only 2 of 18 tumors with >5% subclonal fraction or low clonal burden responded [s:013].
8. **Clonal architecture predicted anti-CTLA-4 response in melanoma.** In 57 melanoma tumors, low neoantigen ITH combined with high clonal neoantigen burden yielded significantly improved overall survival (ITH threshold 0.01: P = 0.008; threshold 0.02: P = 0.011) [s:015].
9. **Therapy-induced subclonal mutations confounded response in pretreated melanoma.** In a heavily pretreated cohort of 110 melanomas, total neoantigen burden was not significantly associated with checkpoint-blockade efficacy (P = 0.24), and enrichment for high heterogeneity reached borderline significance for poor responders (P = 0.06) [s:016].
10. **T cells against clonal neoantigens were detectable in durable responders.** In a LUAD patient with exceptional pembrolizumab response, a CD8+ T cell population recognized a HERC1P3278S neoantigen present in 100% of cancer cells; similarly, anti-CTLA-4 responders showed T cells against clonal mutations [s:017].

## 5. Concrete Walkthrough / Core Equation

Consider a tumor with 100 predicted neoantigens. The key quantity is the **subclonal fraction**: the proportion of neoantigens that are subclonal (present in only a subset of cancer cells). The paper's stratification rule uses a threshold on this fraction. Let us verify the arithmetic of a two-group classification using fixed arrays. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulated neoantigen counts for two tumors
# Tumor A: 80 clonal, 20 subclonal (low ITH)
# Tumor B: 40 clonal, 60 subclonal (high ITH)
clonal_A, subclonal_A = 80, 20
clonal_B, subclonal_B = 40, 60

# Compute subclonal fraction for each tumor
total_A = clonal_A + subclonal_A
total_B = clonal_B + subclonal_B
subclonal_frac_A = subclonal_A / total_A  # 0.20
subclonal_frac_B = subclonal_B / total_B  # 0.60

# Paper's threshold: subclonal fraction < 0.05 defines "low ITH" group
# (from s:013: "<5% subclonal")
threshold = 0.05
group_A = "low_ITH" if subclonal_frac_A < threshold else "high_ITH"
group_B = "low_ITH" if subclonal_frac_B < threshold else "high_ITH"

# Verify: Tumor A (20% subclonal) is high_ITH, Tumor B (60%) is also high_ITH
# Both exceed 5% threshold. A tumor with 3% subclonal would be low_ITH.
clonal_C, subclonal_C = 97, 3
subclonal_frac_C = subclonal_C / (clonal_C + subclonal_C)  # 0.03
group_C = "low_ITH" if subclonal_frac_C < threshold else "high_ITH"

assert subclonal_frac_A == 0.20
assert subclonal_frac_B == 0.60
assert subclonal_frac_C == 0.03
assert group_A == "high_ITH"
assert group_B == "high_ITH"
assert group_C == "low_ITH"
```

This confirms the classification logic: a tumor with 97 clonal and 3 subclonal neoantigens (3% subclonal fraction) falls below the 5% threshold and is classified as low ITH, the group associated with durable checkpoint-blockade benefit [s:013]. [d:toy_check]

## 6. Verification & Where It Breaks

The clonal neoantigen hypothesis was validated across three independent cohorts: TCGA LUAD survival data, a pembrolizumab-treated NSCLC cohort (31 tumors with clonal architecture), and an anti-CTLA-4 melanoma cohort (57 tumors) [s:006][s:012][s:015]. The relationship held across multiple ITH thresholds (0, 0.01, 0.02, 0.05) and remained significant in multivariate analysis adjusting for tumor stage [s:006][s:014]. However, the approach breaks down in LUSC, where no significant association between neoantigen burden and survival was observed despite comparable neoantigen ranges, likely because HLA class I genes are downregulated in LUSC, preventing effective antigen presentation regardless of neoantigen clonality [s:007]. The authors also acknowledge that single-site biopsy data likely overestimates the number of clonal mutations due to sampling bias [s:018]. In heavily pretreated melanoma cohorts, therapy-induced subclonal mutations from alkylating agents inflate total neoantigen burden without improving response, and the smaller cohort size (78 tumors with clonal analysis) reduced statistical power to borderline significance (P = 0.06) [s:016][s:019]. The framework does not address tumors with low overall mutational burden (e.g., pediatric cancers or melanomas without smoking/mutagen exposure), where clonal neoantigen counts may be too low to prime any meaningful T cell response [s:018].
