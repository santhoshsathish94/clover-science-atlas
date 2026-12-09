---
schema_version: '2.1'
id: PMC-9103713
kind: solved_problem
title: Stromal Gene Signatures in Large-B-Cell Lymphomas
year: 2008
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5d5546eb2a29a743ddf8410db052d61bea8f19109750dc7812339c62449f0e5e
raw_observation:
  what_was_getting_in_the_way: Diffuse large-B-cell lymphoma was treated as a disease of the malignant
    B cell alone, so gene-expression signatures built from tumor-cell biology left a large fraction of
    survival variance unexplained, and it was unclear whether the survival benefit of adding rituximab
    to CHOP differed by molecular subtype. [s:003][s:005]
  what_changed: The authors flow-sorted each biopsy into CD19+ malignant and CD19− nonmalignant fractions
    and profiled both separately, discovering that two powerful prognostic signatures — stromal-1 (extracellular-matrix
    deposition, monocytic infiltration) and stromal-2 (endothelial/angiogenic genes) — came almost entirely
    from the nonmalignant host compartment, not the tumor. [s:008][s:014]
  what_moved: Adding stromal-1 and stromal-2 to the germinal-center B-cell signature produced a trivariate
    model whose survival-predictor score carried a relative risk of death of 2.76 (95% CI, 1.90 to 3.90)
    per unit increment in the R-CHOP validation cohort, and the model added predictive power beyond the
    International Prognostic Index (P<0.001). [s:012][s:013]
one_sentence_insight: Survival in diffuse large-B-cell lymphoma is governed not only by the malignant
  clone but by the host microenvironment — specifically the balance between fibrotic/monocytic stromal
  reaction (favorable) and tumor angiogenesis (unfavorable). [s:002][s:014]
the_trick: Separate the tumor cells from the tissue they live in at the RNA level by flow-sorting biopsies
  into CD19+ and CD19− fractions before profiling, then build a survival model from both compartments.
  The difference between two stromal scores (stromal-2 minus stromal-1) captures a biologic tug-of-war
  — angiogenesis versus fibrosis — that is invisible when you profile only the cancer cells. [s:014][s:030]
counterfactual: Had the authors profiled only CD19+ malignant cells, the stromal-1 and stromal-2 signatures
  would have been absent, the trivariate model would have collapsed to a bivariate germinal-center/proliferation
  model, and the independent prognostic contribution of the tumor microenvironment — worth a 2.76-fold
  relative risk per score unit — would have remained undiscovered. [s:012][s:014]
enabling_conditions:
- Flow-sorting capability to physically separate CD19+ malignant from CD19− nonmalignant cell fractions
  before RNA profiling
- Two independent validation cohorts (R-CHOP n=233, MMMLNP CHOP n=177) with fixed training-group model
  coefficients
- Affymetrix U133 plus 2.0 arrays providing genome-wide coverage sufficient to detect both tumor-intrinsic
  and stromal gene programs
- Immunohistochemistry (CD34, CD68, fibronectin) available to biologically validate that stromal signatures
  map to real tissue structures
- Cox proportional-hazards framework allowing multivariate combination of continuous signature scores
  with clinical variables (IPI)
problem_structure:
  objects: Gene-expression profiles from pretreatment tumor biopsies, partitioned into CD19+ (malignant
    B-cell) and CD19− (stromal/immune/endothelial) compartments; multivariate Cox proportional-hazards
    survival model with continuous signature-average covariates.
  unknown: The set of gene-expression signatures that independently predict overall survival, and the
    relative risk of death per unit increment of a combined survival-predictor score.
  constraints: Signatures must be derived from a fixed training cohort (CHOP, n=181) and validated on
    independent cohorts with model coefficients frozen; signatures must add predictive power beyond the
    International Prognostic Index; compartment assignment (malignant vs. nonmalignant) must be empirically
    verified by flow sorting.
  objective: Maximize the prognostic discrimination (likelihood-ratio improvement in Cox model) of a gene-expression
    survival-predictor score, validated across independent treatment cohorts.
  regime: Retrospective cohort study with 414 total patients across three independent cohorts; median
    follow-up 2.1 years in the R-CHOP validation group; standard microarray transcriptomics (Affymetrix
    U133 Plus 2.0).
  invariants: The germinal-center B-cell signature is favorable and tumor-intrinsic; stromal-1 (fibrotic/monocytic)
    is favorable and host-derived; stromal-2 (angiogenic) is unfavorable and host-derived; these three
    axes are orthogonal to tumor-cell-of-origin classification (GCB vs. ABC).
failed_attempts:
- approach: Bulk tumor profiling mixing malignant and nonmalignant cells into a single transcriptome measurement
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard microarray profiling of whole biopsy specimens averaged the transcriptomes of
    malignant B cells together with stromal fibroblasts, endothelial cells, and infiltrating immune cells
    into a single signal, making it impossible to tell whether a prognostic signature reflected tumor-cell
    intrinsic biology or the host microenvironment. [s:008]
  span: s:008
- approach: MHC class II gene-expression signature as a prognostic marker
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The MHC class II signature, which was prognostic in the CHOP training group, lost its
    association with survival in the R-CHOP cohort, indicating it was confounded by treatment effects
    on the immune compartment and did not transfer across regimens. [s:011]
  span: s:011
- approach: Tumor-cell-intrinsic molecular subtyping (GCB vs. ABC) as sole prognostic framework
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior gene-expression profiling identified two major molecular subtypes and four prognostic
    signatures, but all were derived from bulk tumor profiling that mixed malignant and nonmalignant cells
    together, leaving a large fraction of survival variance unexplained and failing to capture the independent
    prognostic contribution of the tumor microenvironment. [s:004][s:005]
  span: s:005
operator_interface:
  requires:
  - A composite signal formed by superposition of at least two mechanistically distinct sub-populations
    within a single measurement channel
  - A physical or molecular marker that partitions the composite signal into separable sub-populations
    without destroying the signal of interest
  - At least two sub-population-specific gene (or feature) signatures that can be independently quantified
    after partitioning
  produces:
  - A set of sub-population-resolved signature scores, each attributable to a distinct source compartment
  - A composite predictive score formed as a weighted linear combination of sub-population scores, with
    each sub-score carrying an interpretable sign (favorable vs. unfavorable)
  - A differential score (difference of two opposing sub-population signatures) that captures a biologic
    tug-of-war invisible in the unpartitioned composite
  conflicts_with:
  - When sub-populations cannot be physically or molecularly separated (e.g., no discriminating surface
    marker), the partition step fails and signatures remain confounded
  - When the sub-population-specific signal is too weak relative to the dominant compartment, flow-sorting
    or equivalent partitioning yields insufficient material for reliable profiling
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: compartmental_signal_partitioning
  abstract_form: 'Partition a composite measurement into physically separable sub-population fractions,
    profile each fraction independently, then reconstruct a composite predictive score as a signed linear
    combination of sub-population-specific signature scores — revealing a differential axis (difference
    of two opposing sub-signatures) that is invisible in the unpartitioned composite.

    '
  before_state: 'A single composite measurement (e.g., bulk tissue profile) in which signals from multiple
    mechanistically distinct sub-populations are superimposed and indistinguishable, leaving a large fraction
    of outcome variance unexplained by any single sub-population''s signature.

    '
  obstacle: 'Compartmental blindness — the composite measurement averages sub-population signals into
    a single channel, so genes or features originating from a minor or mechanistically distinct sub-population
    are drowned out by the dominant sub-population, making it impossible to attribute prognostic or predictive
    power to any specific source.

    '
  transformation: '(1) Physically or molecularly partition the composite sample into separable sub-population
    fractions using a discriminating marker. (2) Profile each fraction independently to obtain sub-population-specific
    feature signatures. (3) Identify which sub-population each previously discovered signature actually
    originates from. (4) Discover new signatures from the previously hidden sub-population. (5) Construct
    a composite predictive score as a weighted linear combination of sub-population signature scores,
    where a differential score (difference of two opposing sub-signatures) captures a biologic axis orthogonal
    to the dominant sub-population''s classification.

    '
  invariant_exploited: 'The sub-populations are physically disjoint (non-overlapping in the discriminating
    marker), so their molecular signatures are linearly separable in the partitioned measurement space
    even though they are confounded in the composite. The differential score (sub-signature B minus sub-signature
    A) exploits the fact that two opposing biological processes (e.g., fibrosis vs. angiogenesis) can
    be independently quantified once the compartments are separated, and their difference carries prognostic
    information that neither alone nor their sum captures.

    '
  cost_paid: 'Additional experimental cost of physical partitioning (e.g., flow sorting, laser-capture
    microdissection) and separate profiling of each fraction, requiring sufficient starting material and
    a validated discriminating marker. The composite score requires fitting and validating a multivariate
    model with fixed coefficients from a training cohort before deployment, adding a statistical calibration
    step.

    '
  preconditions:
  - At least two sub-populations within the composite sample are mechanistically distinct and contribute
    independently to the outcome
  - A discriminating marker exists that cleanly separates the sub-populations without cross-contamination
  - Sufficient material remains after partitioning for reliable molecular profiling of each fraction
  - A training cohort with outcome data is available to fit and fix model coefficients before validation
  failure_modes:
  - If the discriminating marker is not cleanly expressed (e.g., the malignant sub-population downregulates
    the marker), partitioning is incomplete and signatures remain confounded
  - If one sub-population's signal is too weak relative to the other, the partitioned profile of the minor
    sub-population may be dominated by noise or contamination
  - Signatures derived from one sub-population may be treatment-context-dependent and lose predictive
    power under a different intervention (as observed when the MHC class II signature failed in the R-CHOP
    cohort)
  - The model is static (derived from a single time-point measurement) and cannot capture dynamic changes
    in sub-population composition during treatment
sources:
- id: PMC-9103713
  title: Stromal Gene Signatures in Large-B-Cell Lymphomas
  url: https://doi.org/10.1056/nejmoa0802885
solves:
- P-stromal-gene-signatures-in-large-b-cell-lymphomas
uses:
- chromatin-signature-based-element-classification
breaks_obstacle:
- compartment-blind-signature-averaging
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: cb7de29eec41
  domain_engineer:
    role: eng-14
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 64.35
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Diffuse large-B-cell lymphoma was treated as a disease of the malignant B cell alone, so gene-expression signatures built from tumor-cell biology (germinal-center B-cell, proliferation, MHC class II) left a large fraction of survival variance unexplained, and it was unclear whether the survival benefit of adding rituximab to CHOP differed by molecular subtype. [s:003][s:005]
- **What Changed:** The authors flow-sorted each biopsy into CD19+ malignant and CD19− nonmalignant fractions and profiled both, discovering that two powerful prognostic signatures — stromal-1 (extracellular-matrix deposition, monocytic infiltration) and stromal-2 (endothelial/angiogenic genes) — came almost entirely from the nonmalignant host compartment, not the tumor. [s:008][s:014]
- **What Moved:** Adding stromal-1 and stromal-2 to the germinal-center B-cell signature produced a trivariate model whose survival-predictor score carried a relative risk of death of 2.76 (95% CI, 1.90 to 3.90) per unit increment in the R-CHOP validation cohort, and the model added predictive power beyond the International Prognostic Index (P<0.001). [s:012][s:013]
- **One-Sentence Insight:** Survival in diffuse large-B-cell lymphoma is governed not only by the malignant clone but by the host microenvironment — specifically the balance between fibrotic/monocytic stromal reaction (favorable) and tumor angiogenesis (unfavorable). [s:002][s:014]
- **The Trick:** Separate the tumor cells from the tissue they live in at the RNA level, then build a survival model from both compartments; the difference between two stromal scores (stromal-2 minus stromal-1) captures a biologic tug-of-war — angiogenesis versus fibrosis — that is invisible when you profile only the cancer cells. [s:014][s:030]
- **Counterfactual:** Had the authors profiled only CD19+ malignant cells, the stromal-1 and stromal-2 signatures would have been absent, the trivariate model would have collapsed to a bivariate germinal-center/proliferation model, and the independent prognostic contribution of the tumor microenvironment — worth a 2.76-fold relative risk per score unit — would have remained undiscovered. [s:012][s:014]

## 1. What Was the Problem?

Diffuse large-B-cell lymphoma is curable with anthracycline-based chemotherapy, and adding the anti-CD20 antibody rituximab (R-CHOP) improved overall survival by 10 to 15%, but the disease is molecularly heterogeneous and it was unclear whether rituximab preferentially helped certain subgroups. [s:003] Prior gene-expression profiling had identified two major molecular subtypes — germinal-center B-cell-like (5-year overall survival ~60% with CHOP) and activated B-cell-like (~30% with CHOP) — and four prognostic signatures (germinal-center B-cell, proliferation, MHC class II, and a "lymph node" signature reflecting extracellular-matrix components), but these signatures were derived from bulk tumor profiling that mixed malignant and nonmalignant cells together. [s:004][s:005] The critical gap was that no one had systematically asked whether the host tissue reaction — fibrosis, immune infiltration, blood-vessel formation — carried independent prognostic information, or whether the benefit of rituximab was uniform across molecular subtypes. [s:006][s:020]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was compartmental blindness: standard microarray profiling of whole biopsy specimens averaged the transcriptomes of malignant B cells together with stromal fibroblasts, endothelial cells, and infiltrating immune cells into a single signal. [s:008] This meant that genes encoding extracellular-matrix proteins, angiogenic factors, and myeloid markers were drowned out by the dominant malignant-cell signal, making it impossible to tell whether a prognostic signature reflected tumor-cell intrinsic biology or the host microenvironment. [s:014] The four previously identified signatures — germinal-center B-cell, proliferation, MHC class II, and "lymph node" — were all derived from this mixed-compartment approach, and the MHC class II signature, for example, lost its prognostic power in the R-CHOP cohort, suggesting it may have been confounded by treatment effects on the immune compartment. [s:005][s:011] Without physically separating the malignant from the nonmalignant fraction before profiling, the field could not distinguish tumor-intrinsic from microenvironment-driven survival signals, and could not build a model that captured the full biologic landscape governing treatment response. [s:008][s:014]

## 3. What Solution Worked

The authors profiled gene expression in pretreatment biopsies from 414 patients (181 CHOP training, 233 R-CHOP validation) using Affymetrix U133 plus 2.0 arrays, and critically, they flow-sorted three biopsy specimens into CD19+ malignant and CD19− nonmalignant subpopulations to determine which compartment each signature gene came from. [s:007][s:008] From the CHOP training group, they built a Cox proportional-hazards survival model and discovered that a new "stromal-2" signature — enriched for endothelial-cell markers (von Willebrand factor, CD31/PECAM1, KDR/VEGFR2, ERG) and angiogenesis regulators — added significant predictive power (P<0.001 in the R-CHOP cohort) on top of the existing germinal-center B-cell and stromal-1 signatures. [s:010][s:012][s:017] Flow-sorting confirmed that stromal-1 and stromal-2 genes were more highly expressed in the CD19− nonmalignant fraction, while germinal-center B-cell genes were more highly expressed in the CD19+ malignant fraction, proving these signatures captured host-tissue biology rather than tumor-cell intrinsic programs. [s:014] The resulting trivariate model produced a survival-predictor score with a relative risk of death of 2.76 (95% CI, 1.90 to 3.90) per unit increment, and this model added predictive power beyond the International Prognostic Index (P<0.001), while the IPI also added to the gene-expression model (P=0.0033), confirming that clinical and biologic variables are complementary. [s:012][s:013]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Compartment separation by flow sorting.** Three biopsy specimens were dissociated and sorted by flow cytometry into CD19+ (malignant B cells) and CD19− (nonmalignant stroma, immune cells, endothelium) fractions, then profiled separately after two rounds of linear RNA amplification. [s:008] This step was the key methodological unlock: it revealed that stromal-1 and stromal-2 signature genes were preferentially expressed in the nonmalignant compartment, while germinal-center B-cell genes were preferentially expressed in the malignant compartment. [s:014]

2. **Discovery of the stromal-2 signature.** Starting from a bivariate model (germinal-center B-cell + stromal-1), the authors selected individual genes with significant survival contribution (P<0.01) in the CHOP training group, clustered them hierarchically, and identified five candidate gene clusters (r>0.6). [s:010] One cluster — stromal-2 — was clearly superior and added predictive significance to the bivariate model in both the R-CHOP cohort (P=0.001) and the MMMLNP CHOP cohort (P=0.011). [s:010]

3. **Biologic characterization of stromal-1.** Stromal-1 genes encode extracellular-matrix components (fibronectin, osteonectin, collagens, laminins), matrix-remodeling enzymes (MMP2, MMP9, MMP14, TIMP2), and monocytic-lineage genes (CEBPA, CSF2RA). [s:015] Gene-set enrichment analysis confirmed that stromal-1 was significantly related to mesenchymal-tissue signatures (FDR<0.001) and a monocyte signature (FDR=0.014), but not to a pan–T-cell signature, identifying it as a fibrotic/monocytic-infiltrate phenotype. [s:016] Immunohistochemistry confirmed that fibronectin localized to fibrous strands between malignant cells, while MMP9, SPARC, and CTGF localized to histiocytic infiltrates that colocalized with the myelomonocytic marker CD68. [s:018]

4. **Biologic characterization of stromal-2.** Stromal-2 genes encode endothelial markers (von Willebrand factor, CD31/PECAM1, EGFL7, MMRN2, GPR116, SPARCL1) and key angiogenesis regulators (KDR/VEGFR2, GRB10, integrin alpha 9, TEK/angiopoietin receptor, ROBO4, ERG). [s:017] Quantitative measurement of blood-vessel density (by CD34+ endothelial-cell immunohistochemistry) correlated significantly with the stromal score (r=0.483, P=0.021), confirming that high stromal-2 expression reflects increased tumor angiogenesis. [s:019]

5. **Trivariate model validation.** The final model combined germinal-center B-cell (favorable), stromal-1 (favorable), and stromal-2 (unfavorable) signatures into a continuous survival-predictor score. [s:012] In the R-CHOP cohort, each signature independently added to the model's predictive significance, and the score spanned 3.58 units with a standard deviation of 0.76. [s:012] The stromal score — defined as the difference between stromal-2 and stromal-1 averages — was variably present in both germinal-center B-cell-like and activated B-cell-like subtypes, meaning it captured a microenvironment axis orthogonal to tumor-cell-of-origin classification. [s:014][s:030]

## 5. Concrete Walkthrough / Core Equation

The core prognostic quantity is the **stromal score**, defined as the difference between the stromal-2 and stromal-1 signature averages, which feeds into a multivariate Cox survival-predictor score alongside the germinal-center B-cell signature. [s:030] The survival-predictor score is a linear combination of signature averages weighted by fixed Cox-model coefficients derived from the CHOP training group. [s:009] Below is a deterministic toy check verifying that the stromal score is computed as the difference of two signature averages, and that the full survival-predictor score is a weighted linear combination of three signature components, consistent with the multivariate Cox model described in the paper. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulated signature averages for a hypothetical patient
# (fixed values, no randomness)
gc_bcell_avg = 120.0   # germinal-center B-cell signature average expression
stromal1_avg = 95.0    # stromal-1 (fibrotic/monocytic) signature average
stromal2_avg = 110.0   # stromal-2 (angiogenic) signature average

# Stromal score = stromal-2 average minus stromal-1 average (per [s:030])
stromal_score = stromal2_avg - stromal1_avg
assert stromal_score == 15.0, "Stromal score should be stromal2 - stromal1"

# Toy Cox-model coefficients (fixed, illustrative — not from the paper)
# Higher GC-B-cell coefficient is negative (favorable), higher stromal-2 is
# unfavorable (positive coefficient on stromal score)
beta_gc = -0.4
beta_stromal = 0.6

# Survival-predictor score = linear combination (per [s:009][s:012])
survival_score = beta_gc * gc_bcell_avg + beta_stromal * stromal_score
expected = (-0.4 * 120.0) + (0.6 * 15.0)  # = -48.0 + 9.0 = -39.0
assert abs(survival_score - expected) < 1e-10, \
    "Survival score must equal beta_gc*GC + beta_stromal*stromal_score"

# Verify that a patient with higher stromal-2 (more angiogenesis) has a
# higher (worse) survival-predictor score than one with lower stromal-2
stromal2_high = 130.0
stromal2_low = 80.0
score_high = beta_gc * gc_bcell_avg + beta_stromal * (stromal2_high - stromal1_avg)
score_low  = beta_gc * gc_bcell_avg + beta_stromal * (stromal2_low  - stromal1_avg)
assert score_high > score_low, \
    "More angiogenesis (higher stromal-2) should increase risk score"
```

## 6. Verification & Where It Breaks

**Verification.** The trivariate model was validated in two independent cohorts: the R-CHOP cohort (233 patients, median follow-up 2.1 years) and the MMMLNP CHOP cohort (177 patients), with models and scaling coefficients fixed from the CHOP training group before testing. [s:007][s:009] In the R-CHOP cohort, the stromal-2 signature added to the predictive significance of the bivariate model (P<0.001), and the trivariate model was highly associated with both overall and 3-year progression-free survival as a continuous variable (P<0.001). [s:012] The gene-expression model added predictive power beyond the International Prognostic Index (P<0.001), and the IPI also added to the gene-expression model (P=0.0033), confirming independence from standard clinical prognosticators. [s:013] Immunohistochemical validation confirmed that stromal-1 genes (fibronectin, MMP9, SPARC, CTGF) localized to fibrous strands and CD68+ histiocytic infiltrates, and that stromal-2 expression correlated with CD34+ blood-vessel density (r=0.483, P=0.021). [s:018][s:019]

**Where it breaks.** The MHC class II signature, which was prognostic in the CHOP training group, lost its association with survival in the R-CHOP cohort, indicating that some tumor-intrinsic signatures are treatment-context-dependent and may not transfer across regimens. [s:011] The stromal score was variably present in both germinal-center B-cell-like and activated B-cell-like subtypes, but the authors did not establish whether the optimal stromal threshold differs by subtype or whether rituximab's benefit is modulated by stromal composition — they noted that future trials should incorporate these quantitative biologic methods for cohort comparison. [s:014][s:020] The study also noted that the mechanistic link between macrophage infiltration and the angiogenic switch remains hypothetical, awaiting animal models that recapitulate the human stromal biology revealed by these signatures. [s:023] Finally, the model was derived from pretreatment biopsies only; it does not capture dynamic changes in the microenvironment during therapy, and the stromal-2 signature's implication for anti-angiogenic therapy (e.g., bevacizumab) remains a hypothesis for future trial stratification rather than a validated predictive biomarker. [s:024]
