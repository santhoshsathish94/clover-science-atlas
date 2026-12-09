---
schema_version: '2.1'
id: PMC-6487502
kind: solved_problem
title: Signatures of T cell dysfunction and exclusion predict cancer immunotherapy response
year: 2018
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 783dc4d7dd4ff2813a4d3d6749f835446cdfe3605705abdbbd36f08c1634f363
one_sentence_insight: Tumors escape immunity via two distinct routes—T cell dysfunction or T cell exclusion—and
  a genome-wide interaction model trained on untreated tumors predicts immunotherapy response better than
  any single biomarker.
the_trick: TIDE exploits the statistical interaction between CTL marker expression and every other gene's
  expression in a Cox proportional hazards model applied to large treatment-naive tumor cohorts, extracting
  genes whose expression modifies the survival benefit of CTL infiltration. This interaction-based design
  sidesteps the need for immunotherapy-treated patient data by reading resistance biology directly from
  untreated tumors. A second signature captures T cell exclusion via expression profiles of immunosuppressive
  cell types, together covering both escape mechanisms.
counterfactual: Without the interaction-based approach, one would need thousands of immunotherapy-treated
  patients with pre-treatment biopsies and longitudinal outcomes—a dataset that does not exist at scale—making
  robust multi-gene biomarker training impossible from current clinical trial data alone.
enabling_conditions:
- Large treatment-naive tumor cohorts with gene expression and survival data (33,197 samples across 189
  studies from TCGA, PRECOG, METABRIC)
- Two mechanistically distinct immune escape pathways (dysfunction and exclusion) that can be separately
  modeled from untreated tumor profiles
- Genome-wide Cox proportional hazards interaction test capable of detecting genes that modify CTL survival
  benefit across cohorts
- Public GEO expression profiles of immunosuppressive cell types (CAFs, MDSCs, M2 TAMs) to construct the
  exclusion signature
- Benchmarked melanoma ICB clinical cohorts (Hugo, Riaz) with both RNA-Seq and NanoString platforms for
  validation
problem_structure:
  objects: Genome-wide gene expression profiles (RNA-Seq or NanoString) from treatment-naive tumor biopsies;
    CTL marker expression vectors (CD8A, CD8B, GZMA, GZMB, PRF1); Cox proportional hazards interaction
    coefficient vectors; immunosuppressive cell-type expression profiles from GEO.
  unknown: A per-tumor scalar prediction score indicating likelihood of response to immune checkpoint
    blockade, derived from the tumor's gene expression profile relative to dysfunction and exclusion signatures.
  constraints: Training data must come exclusively from treatment-naive cohorts (no ICB-treated patient
    outcomes available at scale). Only cancer types where CTL infiltration shows a statistically significant
    survival benefit (FDR < 0.1 for >1% of genes) qualify for dysfunction signature construction. The
    interaction model must satisfy the algebraic identity that the CTL-hazard slope equals a + d×V for
    each candidate gene V.
  objective: Maximize ROC-AUC for predicting ICB response in held-out clinical cohorts, outperforming
    single-gene biomarkers (mutation load, PD-L1, IFN-γ signature).
  regime: 'High-dimensional transcriptomic regime: ~20,000 genes per sample, hundreds to thousands of
    samples per cohort, with only five of 73 cancer types yielding significant interaction signal. Validation
    cohorts are small (tens to hundreds of patients), typical of early-phase ICB trials.'
  invariants: The interaction coefficient d for each gene is invariant across cohorts when averaged (z-score
    averaging across five qualifying cancer types). The CTL-high vs CTL-low classification threshold is
    dataset-relative (all five markers must exceed their dataset-average expression). The Pearson correlation
    between tumor profile and signature is normalized by the standard deviation of TCGA melanoma correlations.
failed_attempts:
- approach: Single-gene biomarkers (PD-L1 expression, tumor mutation load, interferon-gamma response signature)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Each individual biomarker captured only a partial aspect of immune evasion and consistently
    underperformed as a predictor because multiple independent factors—T cell infiltration, neo-antigen
    load, antigen presentation defects, interferon signaling, mismatch repair deficiency, tumor aneuploidy,
    and microbiota—each confound ICB response, making any single marker insufficient for accurate outcome
    prediction.
  span: s:003
- approach: Training multi-gene biomarkers directly on ICB-treated patient cohorts
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Current ICB clinical trials have gene expression profiles on only a small number of pre-treatment
    samples, which are insufficient to train robust multi-gene prognostic biomarkers; the required large-scale
    ICB-treated patient data with longitudinal outcomes simply did not exist.
  span: s:004
- approach: Direct application of untreated tumor profiling data as ICB response predictors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Public tumor profiling datasets from human and mouse models without immunotherapy contained
    rich information about tumor immune escape biology but could not be directly used as ICB response
    predictors without a principled method to bridge the gap between untreated tumor biology and treatment-specific
    response.
  span: s:005
operator_interface:
  requires:
  - A known protective marker whose interaction with each candidate variable can be tested in a survival
    or outcome model
  - A large treatment-naive cohort with genome-wide expression profiles and survival outcomes (n >> number
    of candidate genes)
  - A secondary orthogonal signature capturing a complementary resistance mechanism (e.g., immunosuppressive
    cell-type profiles)
  - Test samples classified into high-marker vs low-marker strata by a threshold on the protective marker
  produces:
  - A genome-wide interaction z-score vector (dysfunction signature) ranking each gene by how strongly
    it modifies the protective marker's outcome benefit
  - A per-sample prediction score (correlation with the relevant signature) stratified by marker level,
    yielding a continuous response predictor
  - A ranked list of candidate resistance regulators discoverable by differential expression in orthogonal
    resistance models
  conflicts_with:
  - Cancer types where the protective marker shows no survival benefit in treatment-naive data (interaction
    signal absent)
  - Resistance mechanisms driven by post-treatment somatic mutations not reflected in pre-treatment transcriptomes
  - Cohorts with heterogeneous clinical endpoint definitions that degrade cross-cohort signature averaging
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the unsolved problem of predicting response to a novel intervention (for
    which treated-patient training data is scarce) to the solved problem of genome-wide interaction testing
    in a Cox proportional hazards model on abundant untreated observational data, unifying two distinct
    resistance mechanisms (dysfunction and exclusion) into a single stratified scoring interface.
  abstract_form: 'Reduce an unsupervised prediction problem (no labeled training data for the target intervention)
    to a supervised interaction-detection problem on abundant untreated data by testing, for each of N
    candidate variables, whether its level statistically modifies the outcome benefit of a known protective
    marker via a product-term coefficient in a proportional-hazards model, then stratify new samples by
    marker level and score each against the corresponding interaction signature.

    '
  before_state: 'A target intervention with known mechanism but no large-scale treated-outcome training
    data; abundant untreated observational data with genome-wide measurements and survival outcomes; a
    known protective marker whose high level correlates with better outcomes but whose benefit is heterogeneous
    across samples.

    '
  obstacle: 'The target intervention lacks sufficient treated-patient data to train a robust multi-variable
    predictive model, and individual candidate biomarkers each capture only a partial aspect of the outcome
    heterogeneity, yielding insufficient predictive power.

    '
  transformation: '(1) For each candidate gene g, fit Hazard = a·CTL + b·g + d·CTL·g + c on untreated
    cohort data; the interaction coefficient d captures whether g modifies the protective marker''s survival
    benefit. (2) Convert d to a z-score (d / SE(d)), average z-score vectors across qualifying cohorts
    to form a robust genome-wide interaction signature. (3) Independently construct a complementary signature
    from an orthogonal resistance mechanism (e.g., immunosuppressive cell-type expression profiles). (4)
    At prediction time, classify each test sample as high-marker or low-marker, then compute its score
    as the Pearson correlation with the corresponding signature.

    '
  invariant_exploited: 'The algebraic identity that in a multiplicative interaction model, the slope of
    the protective marker''s effect on hazard equals a + d·V — a linear function of the candidate variable
    — so a single product-term coefficient fully parameterizes how each candidate gene modulates the protective
    marker''s benefit, enabling genome-wide screening via standard regression.

    '
  cost_paid: 'Requires a large untreated cohort (tens of thousands of samples) with genome-wide expression
    and survival data; only cancer types where the protective marker shows a significant survival benefit
    yield usable interaction signal (5 of 73 datasets qualified); the interaction test is statistically
    underpowered for genes with low variance or low expression; the resulting signature captures only
    pre-treatment transcriptomic state and cannot model acquired resistance arising during treatment.

    '
  preconditions:
  - A known protective marker with measurable expression and a demonstrated average protective association
    with the outcome in untreated data
  - Untreated cohort data with sufficient sample size (n >> p) for stable interaction coefficient estimation
    after multiple-testing correction
  - At least a subset of cohorts where the protective marker shows a statistically significant survival
    benefit (interaction signal detectable)
  - An orthogonal data source for the complementary resistance mechanism signature
  failure_modes:
  - In cancer types where the protective marker has no survival benefit in untreated data, the interaction
    test yields no signal and the dysfunction signature cannot be constructed
  - Post-treatment resistance mechanisms (e.g., loss-of-function mutations in antigen presentation or
    signaling genes) are invisible to pre-treatment transcriptomic interaction signatures
  - Cross-cohort averaging of z-score vectors assumes homogeneous interaction effects; cohort heterogeneity
    in clinical endpoints or tumor biology degrades the averaged signature
  - The stratification threshold (high vs low marker) is a hard cut that loses information near the boundary
    and may misclassify samples with intermediate marker levels
sources:
- id: PMC-6487502
  title: Signatures of T cell dysfunction and exclusion predict cancer immunotherapy response
  url: https://doi.org/10.1038/s41591-018-0136-1
solves:
- P-signatures-of-t-cell-dysfunction-and-exclusion-predict-c
uses:
- immune-checkpoint-blockade
- pd-l1-expression-as-adaptive-resistance-biomarker
breaks_obstacle:
- immune-refractory-solid-tumor-microenvironment
- tumor-exploitation-of-endogenous-inhibitory-checkpoint-pathway
depends_on: []
combines_with:
- PMC-6028240
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 60.29
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Tumors escape immune attack through two distinct mechanisms—T cell dysfunction in CTL-infiltrated tumors and T cell exclusion in CTL-desert tumors—and a computational model (TIDE) that captures both via genome-wide interaction signatures from treatment-naive tumor data can predict immunotherapy response more accurately than mutation load, PD-L1 level, or interferon-gamma response [s:002][s:005].
- **The Trick:** Instead of requiring ICB-treated patient data for training, TIDE leverages the statistical interaction between cytotoxic T lymphocyte (CTL) marker expression and every other gene's expression in a Cox proportional hazards model applied to large treatment-naive tumor cohorts (33,197 samples across 189 studies), extracting genes whose expression modifies the survival benefit of CTL infiltration [s:005][s:008][s:009].
- **Counterfactual:** Without this interaction-based approach, one would need thousands of ICB-treated patients with pre-treatment biopsies and longitudinal outcomes—a dataset that does not yet exist at scale—making robust multi-gene biomarker training impossible from current clinical trial data alone [s:004].

## 1. What Was the Problem?

Immune checkpoint blockade (ICB) targeting PD-L1, PD1, and CTLA4 can induce durable responses in metastatic cancer patients, but only about one-third of patients respond across most cancer types tested [s:003]. Combination ICB therapies improve outcomes but introduce more severe side effects than single-agent therapy, making patient selection critical [s:003]. Multiple factors affect ICB effectiveness—including degree of cytotoxic T cell infiltration, mutation or neo-antigen load, PD-L1 level, antigen presentation defects, interferon signaling, mismatch repair deficiency, tumor aneuploidy, and intestinal microbiota—but none of these individual factors is sufficient for accurate outcome prediction [s:003]. The field urgently needed reliable biomarkers to identify which patients would benefit from ICB and to discover new regulators of resistance that could be therapeutically targeted [s:003]. Gene expression biomarkers like Oncotype DX, MammaPrint, and Prosigna had demonstrated clinical utility in breast cancer, suggesting transcriptome signatures could serve the same role for ICB [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was a data scarcity problem: current ICB clinical trials have gene expression profiles on only a small number of pre-treatment samples, which are insufficient to train robust multi-gene prognostic biomarkers [s:004]. Ideally, a large number of tumor molecular profiles together with patient clinical outcomes would be used to train a reliable biomarker, but such data from ICB-treated patients simply did not exist at scale [s:004]. Individual biomarkers like PD-L1 expression, tumor mutation load, and interferon-gamma response signature each captured only partial aspects of immune evasion and consistently underperformed as predictors [s:019]. Moreover, the field recognized two distinct mechanisms of tumor immune evasion—T cell dysfunction in highly infiltrated tumors and T cell exclusion in poorly infiltrated tumors—but no existing method integrated both mechanisms into a unified predictive framework [s:005]. Public tumor profiling datasets from human and mouse models without immunotherapy contained rich information about tumor immune escape biology but could not be directly used as ICB response predictors without a principled method to bridge the gap [s:004][s:005].

## 3. What Solution Worked

TIDE (Tumor Immune Dysfunction and Exclusion) integrates two genome-wide expression signatures derived from treatment-naive tumor cohorts to predict ICB response [s:005]. The T cell dysfunction signature is computed by testing, for each gene, whether its expression level statistically interacts with CTL infiltration level to influence patient survival in a Cox proportional hazards model across 73 qualifying datasets from TCGA, PRECOG, and METABRIC [s:009][s:010]. The T cell exclusion signature is derived from expression profiles of three immunosuppressive cell types—cancer-associated fibroblasts (CAFs), myeloid-derived suppressor cells (MDSCs), and M2 tumor-associated macrophages (TAMs)—obtained from the Gene Expression Omnibus [s:015]. At prediction time, tumors are classified as CTL-high or CTL-low based on average expression of CD8A, CD8B, GZMA, GZMB, and PRF1; CTL-high tumors are scored by correlation with the dysfunction signature, and CTL-low tumors by correlation with the exclusion signature [s:018][s:037]. Using pre-treatment RNA-Seq or NanoString profiles, TIDE predicted melanoma patient outcomes for anti-PD1 and anti-CTLA4 therapies more accurately than mutation load, PD-L1 level, and interferon-gamma response [s:002][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Estimate CTL infiltration level** in each tumor as the average expression of five cytotoxic T lymphocyte markers: CD8A, CD8B, GZMA, GZMB, and PRF1 [s:007][s:034].
2. **Run a genome-wide Cox proportional hazards interaction test** where the hazard model is `Hazard = a×CTL + b×V + d×CTL×V + c`, with V being each candidate gene's expression; the interaction coefficient d captures whether that gene modifies the survival benefit of CTL infiltration [s:008][s:034].
3. **Select datasets with significant interaction signal** by requiring more than 1% of genes to have a false discovery rate below 0.1 (Benjamini-Hochberg correction), yielding five qualifying cancer types: melanoma, neuroblastoma, triple-negative breast cancer, endometrial cancer, and acute myeloid leukemia [s:010][s:035].
4. **Construct the T cell dysfunction signature** as a genome-wide vector of z-scores (interaction coefficient divided by its standard error), then average across the five cohorts for robustness [s:009][s:012].
5. **Construct the T cell exclusion signature** from genome-wide expression profiles of CAFs, MDSCs, and M2 TAMs sourced from GEO, capturing immunosuppressive cells that prevent T cell infiltration [s:015].
6. **Classify each test tumor as CTL-high or CTL-low** based on whether all five CTL markers exceed their dataset-average expression [s:018][s:037].
7. **Compute TIDE prediction score** as the Pearson correlation between the tumor's expression profile and the relevant signature (dysfunction for CTL-high, exclusion for CTL-low), normalized by the standard deviation of correlations from TCGA melanoma data [s:037].
8. **Validate against clinical ICB cohorts:** TIDE outperformed mutation load, PD-L1, and IFN-γ response signatures on both anti-PD1 and anti-CTLA4 melanoma datasets using RNA-Seq and NanoString data, as measured by ROC-AUC [s:019].
9. **Discover novel resistance regulators** by ranking TIDE dysfunction-signature genes by fold-change in an orthogonal mouse model of acquired anti-CTLA4 resistance, identifying SERPINB9 as the top upregulated gene [s:022].
10. **Experimentally validate SERPINB9:** CRISPR-Cas9 knockout of Serpinb9 in B16F10 melanoma cells increased sensitivity to T cell-mediated killing, while overexpression increased resistance, confirming its role in ICB resistance through granzyme B inactivation [s:024][s:023].

## 5. Concrete Walkthrough / Core Equation

Consider a toy scenario with three genes (V₁, V₂, V₃) and a CTL marker, where we want to verify the Cox-PH interaction model's hazard slope formula. The key identity from the paper is that the association slope between CTL and hazard is `a + d×V`, meaning the effect of CTL on hazard depends linearly on the candidate gene's expression level V [s:034]. If d is positive, higher V attenuates the beneficial (negative) effect of CTL on survival; if d is negative, higher V amplifies it [s:034]. We verify this algebraic identity with fixed arrays:

```python
# [d:toy_check]
import numpy as np

# Toy coefficients for Cox-PH interaction model
a = -0.5   # baseline CTL coefficient (negative = protective)
b = 0.3    # baseline gene V coefficient
d = 0.2    # interaction coefficient CTL × V

# Three candidate gene expression levels
V = np.array([0.0, 1.5, 3.0])

# Compute hazard slope between CTL and outcome for each V
slope_formula = a + d * V

# Verify against direct computation: slope = partial derivative of hazard w.r.t. CTL
# Hazard = a*CTL + b*V + d*CTL*V + c => dHazard/dCTL = a + d*V
CTL = np.array([1.0, 1.0, 1.0])
hazard = a * CTL + b * V + d * CTL * V + 0.1  # c = 0.1
# Numerical derivative check
delta = 1e-10
CTL_plus = CTL + delta
hazard_plus = a * CTL_plus + b * V + d * CTL_plus * V + 0.1
numerical_slope = (hazard_plus - hazard) / delta

assert np.allclose(slope_formula, numerical_slope, atol=1e-8), "Slope identity failed"
assert np.isclose(slope_formula[0], -0.5), "V=0 should give slope = a"
assert np.isclose(slope_formula[2], -0.5 + 0.2 * 3.0), "V=3 should give a + 3d"
```

The assertion confirms that the hazard slope between CTL and outcome equals `a + d×V` exactly, which is the core algebraic identity underlying TIDE's interaction test [s:034][d:toy_check].

## 6. Verification & Where It Breaks

TIDE was validated on publicly available melanoma cohorts treated with anti-PD1 (Hugo et al. and Riaz et al.) and anti-CTLA4 therapies, using both RNA-Seq and NanoString gene expression platforms [s:017][s:019][s:036]. The TIDE signature consistently achieved higher ROC-AUC than tumor mutation load, PD-L1 expression, and interferon-gamma response signature across both anti-PD1 and anti-CTLA4 datasets [s:019]. The dysfunction signature was validated against orthogonal data including shRNA screens, exhausted CD8 T cell transcriptomes, activated regulatory T cell profiles, and tumors with acquired ICB resistance, showing that TIDE scores assigned significantly higher values to known positive hits (genes upregulated in T cell dysfunction) compared to negative hits [s:012]. The TIDE dysfunction signature correlated most strongly with late-stage (ICB-resistant) T cell dysfunction profiles rather than early-stage profiles that remain responsive to anti-PD1 [s:013]. However, TIDE has important limitations: it was trained only on treatment-naive tumors and therefore cannot model acquired resistance after initial ICB response [s:020]. It focuses exclusively on gene expression biomarkers and does not capture other resistance mechanisms such as mutations in B2M, IFNGR1/2, or JAK1/2 genes that arise during treatment [s:029]. Only five of 73 analyzed cancer datasets yielded statistically significant T cell dysfunction signatures, partly because some cancer types (e.g., renal cell carcinoma) do not show a survival benefit from higher CTL infiltration [s:027]. The prediction performance varied between cohorts—TIDE performed better on the Hugo study (which used immune-related RECIST criteria) than on the Riaz study (which used standard RECIST v1.1)—suggesting that clinical endpoint definitions matter for biomarker evaluation [s:020]. A focused 770-gene TIDE panel compatible with NanoString was designed for clinical pragmatism, but RNA-Seq has not been widely adopted in routine clinical practice [s:028][s:040].
