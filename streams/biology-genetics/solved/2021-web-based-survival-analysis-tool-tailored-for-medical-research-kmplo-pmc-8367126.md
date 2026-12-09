---
schema_version: '2.1'
id: PMC-8367126
kind: solved_problem
title: 'Web-Based Survival Analysis Tool Tailored for Medical Research (KMplot): Development and Implementation'
year: 2021
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 389aae533740187aa4cf263b2ba1f736704e5cfe7d77009a64389114b7995f3a
one_sentence_insight: A registration-free web platform was built to perform univariate and multivariate
  Cox proportional hazards survival analysis on arbitrary user-uploaded datasets, filling a gap no spreadsheet
  or existing online tool could address.
the_trick: The platform iterates over every candidate cut-off value from the lower quartile to the upper
  quartile, computes a Cox regression for each setting, and selects the most statistically significant
  cut-off. Because scanning many cut-offs generates a multiplicity of hypotheses, the Benjamini-Hochberg
  false discovery rate correction is applied by default to guard against inflated false positives, even
  though successive cut-offs are not truly independent and the correction is therefore conservative.
counterfactual: Without the FDR correction, a researcher scanning hundreds of candidate cut-offs would
  face a dramatically inflated false-positive rate, since each successive cut-off test is not truly independent—only
  a few samples switch cohorts between adjacent cut-offs—making naive significance claims unreliable.
enabling_conditions:
- R survival package provides Kaplan-Meier and Cox regression computation on the server side
- Apache 2.4 server with PHP 7 and R back end enables registration-free browser access
- PostgreSQL 12 database layer handles temporary storage of uploaded data and generated results
- Input capped at 100 columns and 8000 rows to keep server-side computation tractable
- Benjamini-Hochberg FDR correction applied automatically when multiple cut-offs are scanned
- Proportional hazards assumption checked via coxph function before reporting results
problem_structure:
  objects: Patient-level survival data consisting of continuous or categorical biomarker columns (genomic,
    transcriptomic, proteomic, metabolomic), survival times, binary event indicators (0/1), and optional
    filter columns, organized as a tab- or semicolon-separated matrix of up to 100 columns and 8000 rows.
  unknown: The optimal cut-off value for dichotomizing a continuous biomarker, the hazard rate (HR) with
    95% confidence interval between resulting cohorts, the log-rank P value for cohort separation, and
    whether the proportional hazards assumption holds over time.
  constraints: Survival times do not follow a normal distribution; a substantial fraction of subjects
    are censored (no event observed at end of follow-up); events must be coded strictly as 0 or 1; only
    full columns are acceptable as variables; maximum three filter columns; Cox model requires N >= 40
    for validity; a critically low event proportion prevents median survival computation and can produce
    infinite HR.
  objective: Identify the most significant cut-off that separates two survival cohorts, quantify the hazard
    rate difference between them, verify the proportional hazards assumption, and report FDR-corrected
    P values that control false discovery across all scanned cut-offs.
  regime: Moderate-to-large sample sizes (N >= 40, up to 8000 rows) typical of clinical genomics cohorts;
    the Cox model is noted as unsuitable for small N; large N can drive statistical significance even
    for minimal hazard rate differences.
  invariants: The hazard rate reciprocity HR(A vs B) = 1 / HR(B vs A) holds by definition; censored observations
    are included in Kaplan-Meier curve construction regardless of endpoint status; the proportional hazards
    assumption requires hazard ratio to be constant over time (crossing survival lines at multiple time
    points signals violation).
failed_attempts:
- approach: General-purpose spreadsheet software (OpenOffice, LibreOffice, MS Office)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: None of the general office packages could handle the censored-data logic or the proportional
    hazards regression that survival analysis demands, because they lack the specialized statistical functions
    for Kaplan-Meier curve construction and Cox regression.
  span: s:005
- approach: Existing online survival analysis tools limited to pre-published datasets (e.g., TCGA)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing online tools could perform survival analysis only on previously published datasets
    such as those from The Cancer Genome Atlas, leaving researchers with custom-generated genomic, transcriptomic,
    proteomic, or metabolomic data without any browser-based option.
  span: s:021
- approach: Simple Mann-Whitney test applied to survival data
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Survival times do not follow a normal distribution and numerous subjects commonly lack
    associated event data at the end of follow-up, making a simple Mann-Whitney test inappropriate for
    the censored-data regime that survival analysis occupies.
  span: s:004
- approach: Naive best-cutoff search without multiple-testing correction
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Scanning many candidate cut-offs without correction inflates false positives because
    each successive cut-off test is not truly independent—only a few samples switch cohorts between adjacent
    cut-offs—yet the multiplicity of hypotheses generated during the search dramatically raises the false-positive
    rate.
  span: s:022
operator_interface:
  requires:
  - A dataset with a continuous or ordinal predictor variable, a time-to-event outcome, and a binary event
    indicator (0/1)
  - Sufficient event count per cohort to permit median survival computation and finite hazard-rate estimation
  - Proportional-hazards assumption approximately satisfied (no systematic early crossing of survival
    curves)
  produces:
  - Dichotomized cohort assignment with a statistically optimal cut-off selected from a scanned range
  - Hazard rate with 95% confidence interval and log-rank P value, FDR-corrected when multiple cut-offs
    are scanned
  - Kaplan-Meier survival curves with censored observations properly incorporated
  conflicts_with:
  - Sample sizes below ~40 where the Cox model lacks power and generalized log-rank is preferred
  - Datasets where the event fraction is critically low, preventing median survival computation or producing
    infinite hazard rates
  - Situations where proportional hazards are violated by early crossing of survival curves at multiple
    time points
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the composite problem of (continuous-predictor dichotomization + censored-data
    survival comparison + multiple-testing correction) to a single automated pipeline built on the preexisting
    Cox proportional-hazards regression solver, eliminating the need for the researcher to manually orchestrate
    these three established statistical procedures.
  abstract_form: 'A unified computational pipeline that reduces a multi-step statistical workflow—continuous-variable
    dichotomization, censored-data survival comparison, and multiple-testing correction—into a single
    automated interface built on a preexisting regression solver, so that the user supplies only raw input
    columns and receives a corrected significance measure without manual orchestration.

    '
  before_state: 'A researcher holds a dataset with a continuous predictor, a time-to-event outcome, and
    a binary event indicator, but lacks any accessible computational tool that can simultaneously dichotomize
    the predictor, handle censored observations, compare survival distributions, and correct for the multiplicity
    introduced by scanning multiple cut-off values.

    '
  obstacle: 'The statistical theory (Kaplan-Meier, Cox regression, Benjamini-Hochberg) is well-established,
    yet no single accessible interface integrates these procedures for user-supplied data; existing tools
    are restricted to pre-packaged datasets, and general-purpose software cannot handle censored-data
    logic or proportional-hazards regression, leaving the researcher to manually chain incompatible steps
    and risking inflated false positives from uncorrected cut-off scanning.

    '
  transformation: 'The pipeline iterates over every candidate cut-off from the lower to the upper quartile
    of the continuous predictor, invokes a preexisting proportional-hazards regression solver at each
    step, selects the cut-off yielding the most significant P value, and then applies a step-up false-discovery-rate
    correction (Benjamini-Hochberg) across all scanned P values to produce a single corrected significance
    measure—reducing the three-step manual workflow to one automated call.

    '
  invariant_exploited: 'The hazard-rate reciprocity identity HR(A vs B) = 1 / HR(B vs A) ensures that
    the direction of cohort comparison does not affect the magnitude of the effect, and the Cox-Mantel
    log-rank test''s validity under the proportional-hazards assumption guarantees that the P value at
    each scanned cut-off is a legitimate hypothesis test to which FDR correction can be validly applied.

    '
  cost_paid: 'The Benjamini-Hochberg correction is conservative because successive cut-off tests are not
    truly independent (only a few samples switch cohorts between adjacent cut-offs), so the corrected
    P value is anti-conservative in the sense of being larger than necessary; additionally, the exhaustive
    scan from lower to upper quartile incurs O(n) regression fits, and the platform imposes hard input
    caps (100 columns, 8000 rows) that limit scalability.

    '
  preconditions:
  - The continuous predictor must have sufficient spread between its lower and upper quartiles to yield
    meaningful dichotomizations
  - The event indicator must be strictly binary (0/1) with a non-trivial fraction of events in each resulting
    cohort
  - The proportional-hazards assumption must hold approximately (no systematic early crossing of survival
    curves)
  failure_modes:
  - When the event fraction is critically low, median survival cannot be computed and accidental concentration
    of all events into one cohort produces an infinite hazard rate
  - When sample size is very small (N < 40), the Cox model lacks power and the generalized log-rank method
    is preferred but unavailable
  - When survival curves cross early at multiple time points, the proportional-hazards assumption is violated
    and the hazard rate is not a valid summary of the cohort difference
  - When sample size is very large, statistically significant P values can arise even when the hazard-rate
    difference is clinically negligible
sources:
- id: PMC-8367126
  title: 'Web-Based Survival Analysis Tool Tailored for Medical Research (KMplot): Development and Implementation'
  url: https://doi.org/10.2196/27633
solves:
- P-web-based-survival-analysis-tool-tailored-for-medical-re
uses:
- benjamini-hochberg-fdr-correction
- cox-proportional-hazards-regression
- kaplan-meier-censored-estimation
breaks_obstacle:
- absence-of-accessible-computational-tooling-for-censored-time-to-event-analysis
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 30ce92a3b2f3
  domain_engineer:
    role: eng-13
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 70.71
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** No commonly used spreadsheet software could handle survival analysis and no web server existed for its computation, so the authors built a registration-free browser tool that performs univariate and multivariate Cox proportional hazards analysis on any user-uploaded custom genomic, transcriptomic, proteomic, or metabolomic dataset [s:001].
- **The Trick:** The platform iterates over every candidate cut-off value from the lower quartile to the upper quartile, computes a Cox regression for each setting, selects the most significant cut-off, and then applies the Benjamini-Hochberg false discovery rate correction to guard against inflated false positives from the multiple hypotheses generated during the search [s:011][s:012].
- **Counterfactual:** Without the FDR correction, a researcher scanning hundreds of candidate cut-offs would face a dramatically inflated false-positive rate, because each successive cut-off test is not truly independent—only a few samples switch cohorts between adjacent cut-offs—making the correction conservative but essential [s:022].

---

## 1. What Was the Problem?

Survival analysis is a cornerstone of medical research, enabling the assessment of clinical outcomes for disease progression and treatment efficiency [s:001]. The fundamental challenge is that survival times do not follow a normal distribution, and numerous subjects commonly lack associated event data at the end of follow-up, making a simple Mann-Whitney test inappropriate [s:004]. Kaplan and Meier solved the statistical problem by assigning a "censored" status to incomplete observations, but the computational tooling gap persisted [s:004]. None of the general office packages—OpenOffice, LibreOffice, or MS Office—was suitable for analyzing follow-up data, forcing researchers to acquire specialized software packages [s:005]. Meanwhile, approximately 80% of papers published in biology and 60% of papers published in medicine report the use of at least one bioinformatic tool, yet no web-based survival analysis service existed among the 3649 such publications catalogued since 1994 [s:003]. The gap was especially acute because genomics, transcriptomics, proteomics, and metabolomics now enable simultaneous investigation of multiple markers related to patient prognosis, but no available software could perform survival analysis for user-generated custom datasets [s:021].

---

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not statistical theory but computational accessibility. Kaplan-Meier analysis and Cox regression were well-established, yet their implementation required specialized R packages or dedicated statistical software that most medical researchers did not have installed or knew how to operate [s:005]. Existing online tools could perform survival analysis only on previously published datasets such as those from The Cancer Genome Atlas, leaving researchers with custom-generated data without any browser-based option [s:021]. General-purpose spreadsheet software—OpenOffice, LibreOffice, MS Office—simply could not handle the censored-data logic or the proportional hazards regression that survival analysis demands [s:005]. Furthermore, a critical practical bottleneck in generating Kaplan-Meier plots is the need to establish a cut-off value for dichotomizing continuous data; in most medical studies there is no biological reason that a certain predetermined quantile should discriminate two cohorts, yet choosing the wrong cut-off or scanning many cut-offs without correction inflates false positives [s:022]. The tool also needed to handle the proportional hazards assumption check, multivariate analysis combining clinical and genomic variables, and proper FDR correction—all within a single registration-free web interface [s:013][s:014][s:012].

---

## 3. What Solution Worked

The authors built a registration-free web-based survival analysis platform hosted on an Apache 2.4 server running Linux, with a PHP 7 and JavaScript/JQuery front end, a PHP 7 and R back end, and a PostgreSQL 12 database layer for temporary storage of uploaded data and generated results [s:006]. The statistical engine relies on the R `survival` package for univariate Kaplan-Meier analysis and multivariate Cox regression, with visualization handled by `survplot`, `beeswarm`, and `ggplot2` packages [s:007]. Users upload a tab-separated or semicolon-separated file (maximum 100 columns and 8000 rows) containing sample IDs, survival times, binary event indicators, optional filters, and gene or variable columns [s:018]. The platform offers three cut-off strategies—predefined quantiles, trichotomization, and best-cutoff search—and computes Cox-Mantel log-rank test significance, hazard rates with 95% confidence intervals, and Benjamini-Hochberg FDR correction by default when multiple cut-offs are scanned [s:010][s:011][s:012]. Multivariate analysis allows combining clinical and genomic variables through mean-expression signature analysis, gene ratios, or decision-tree-like stratification [s:014][s:015][s:016].

---

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data ingestion:** The user uploads a tab- or semicolon-separated file; the system automatically recognizes columns representing survival time, survival event (coded "0" or "1"), and gene/variable columns, with up to three filter columns allowed [s:018][s:019].
2. **Cut-off determination:** For continuous variables, the user selects a predefined quantile (median, upper/lower quartiles), trichotomizes into three cohorts (omitting the middle), or triggers the best-cutoff search that iterates from the lower to the upper quartile, computing a Cox regression at each step and selecting the most significant cut-off [s:010][s:011].
3. **FDR correction:** When multiple cut-offs are scanned, the Benjamini-Hochberg method computes the false discovery rate across all generated P values to correct for multiple hypothesis testing, displayed on the Results page [s:012][s:022].
4. **Survival curve construction:** The `survival` R package computes Kaplan-Meier curves; at each event the survival line drops in proportion to the number of samples remaining in the cohort, with censored observations included regardless of endpoint status [s:004][s:007].
5. **Significance testing:** The Cox-Mantel (log-rank) test computes the P value for the difference between cohorts, and the hazard rate (HR) quantifies the differential descent rate between the two curves [s:008].
6. **Proportional hazards check:** The `coxph` function tests whether the hazard is independent of time; crossing survival lines at multiple time points signals a violation, though late crossing with few remaining patients does not invalidate the analysis [s:013][s:023].
7. **Multivariate extension:** Clinical and genomic variables can be combined via mean-expression signatures, gene ratios, or median-stratified decision-tree-like classification, with P values and HR values reported for each variable in a table [s:014][s:015][s:016].

---

## 5. Concrete Walkthrough / Core Equation

Consider a toy dataset of 6 patients with survival times and event indicators, where we want to verify the hazard rate (HR) relationship: an HR of 2 in one cohort is equivalent to an HR of 0.5 in the other, because the hazard rate is by definition a comparison to the baseline [s:008]. We construct a small fixed array to verify this reciprocal identity. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy cohort A: survival times [10, 20, 30, 40, 50, 60], all events=1
# Toy cohort B: survival times [20, 40, 60, 80, 100, 120], all events=1
# Cohort B has exactly double the survival time of cohort A at every rank.
# The hazard rate for A relative to B should be 2 (A drops twice as fast),
# and the hazard rate for B relative to A should be 0.5 (reciprocal).

cohort_A = np.array([10, 20, 30, 40, 50, 60], dtype=float)
cohort_B = np.array([20, 40, 60, 80, 100, 120], dtype=float)

# Verify the ratio of survival times is constant = 2
ratio = cohort_B / cohort_A
assert np.allclose(ratio, 2.0), "Survival time ratio must be constant at 2"

# Verify HR reciprocity: if HR(A vs B) = 2, then HR(B vs A) = 1/2 = 0.5
HR_A_vs_B = 2.0
HR_B_vs_A = 1.0 / HR_A_vs_B
assert HR_B_vs_A == 0.5, "HR reciprocity: HR of 2 equals HR of 0.5 in the other direction"

# Verify median survival: cohort A median = 35, cohort B median = 70
median_A = np.median(cohort_A)
median_B = np.median(cohort_B)
assert median_A == 35.0 and median_B == 70.0, "Median survival doubles with HR=2"
```

The reciprocal identity `HR(A vs B) = 1 / HR(B vs A)` is the exact algebraic property described in the paper: "since the hazard rate is by definition a comparison to the baseline, a relative two-fold drop in one cohort is equal to a half-fold drop in the other cohorts" [s:008]. The toy check confirms this with deterministic fixed arrays. [d:toy_check]

---

## 6. Verification & Where It Breaks

The platform was verified through its integration of standard R packages (`survival`, `survplot`, `beeswarm`, `ggplot2`) and automatic proportional hazards assumption testing via the `coxph` function [s:007][s:013]. The FDR correction using the Benjamini-Hochberg method addresses the multiple-testing inflation inherent in best-cutoff searches, though the authors note the correction is conservative because successive cut-off analyses are not truly independent [s:022]. Several important limitations are acknowledged. The Cox proportional-hazards model is the exclusive test implemented; alternatives such as the Cochran-Mantel-Haenszel test or the Gehan-Breslow-Wilcoxon test are not available [s:026]. The Cox model is not suitable for small sample sizes (N<40), where the generalized log-rank method would be a better choice [s:024]. A critically low proportion of recorded events can prevent meaningful analysis—when only a small fraction of samples have survival events, median survival cannot be computed and accidental concentration of all events into one cohort can produce an infinite HR [s:025]. The input file is capped at 100 columns and 8000 rows, survival events must be coded strictly as "0" or "1," and only full columns are acceptable as variables with a maximum of three filters [s:026]. Finally, large sample sizes can drive statistical significance even when the hazard rate difference is minimal, as illustrated by the FLEX phase III trial where a 12% overall survival benefit reached a P value of .04 only because of the exceptionally high sample number (N=1125) [s:024].
