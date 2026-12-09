---
schema_version: '2.1'
id: PMC-6409418
kind: solved_problem
title: Estimation of clinical trial success rates and related parameters
year: 2018
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 3b169368c2781894486181846cb9436b56090727962ed83db3e16588c36e8921
one_sentence_insight: Tracing complete drug development paths and imputing missing intermediate phases
  recovers a true overall POS of 13.8% instead of the widely cited 1%–3%.
the_trick: The authors reconstruct each drug-indication pair's full development trajectory by identifying
  the maximum observed phase and then imputing successful completion of any unobserved intermediate phases—justified
  by the regulatory requirement that all phases must be completed for approval. POS is then computed as
  the ratio of paths reaching a given phase to paths entering it, rather than multiplying isolated conditional
  transition probabilities that silently drop missing records.
counterfactual: Without path reconstruction and imputation, missing Phase 2 records for approved drugs
  would be invisible, biasing POS estimates downward and producing the colloquial 1%–3% figure instead
  of the corrected 13.8%. The phase-by-phase multiplication of conditional probabilities compounds each
  stage's missing-data bias, yielding systematically pessimistic estimates.
enabling_conditions:
- Large-scale trial database (406,038 entries, 185,994 unique trials, 21,143 compounds) from Citeline
  combining Trialtrove, Pharmaprojects, and ClinicalTrials.gov feeds
- FDA Amendments Act of 2007 mandating registration of all clinical trials, ensuring near-complete observability
  post-2007
- Regulatory requirement that all phases (1, 2, 3) be completed for NDA approval, justifying imputation
  of missing intermediate phases as successful
- Termination heuristic with phase-specific thresholds (360, 540, 900 days) to classify ongoing vs. failed
  trials
- Computational feasibility of processing the full dataset in hours, enabling time-series and disaggregated
  analyses
problem_structure:
  objects: Drug-indication development paths, each characterized by a sequence of clinical phases (Phase
    1, Phase 2, Phase 3, Approval) with observed start/end dates, sponsor type, and biomarker usage flags.
  unknown: The probability of success (POS) at each phase transition and overall from Phase 1 to regulatory
    approval, potentially disaggregated by disease area, sponsor type, biomarker use, and time period.
  constraints: Trial records may have missing end-dates (14.6% of data points), missing intermediate phase
    entries for drugs that ultimately reached approval, and boundary effects in the final observation
    year. Pre-2007 data suffers from incomplete registration. Phase 1/2 and Phase 2/3 combined trials
    must be consolidated into single-phase entries.
  objective: Produce unbiased, large-scale estimates of conditional and overall POS by correctly accounting
    for all observed and imputable phase transitions across complete development paths.
  regime: Large-sample regime (hundreds of thousands of trial records spanning 2000–2015) where path completeness
    is approximately satisfied due to mandatory trial registration, but short rolling windows or biomarker
    subsets require fallback methods.
  invariants: 'Multiplicative decomposition: overall POS from Phase 1 to Approval equals the product of
    phase-specific POS values (POS₁→₂ × POS₂→₃ × POS₃→App). Each drug-indication path must pass through
    all phases sequentially; no phase can be skipped under standard regulatory requirements.'
failed_attempts:
- approach: 'Phase-by-phase POS estimation: computing POS by dividing observed phase transitions by the
    number of observed programs in a given phase, then multiplying individual phase probabilities together'
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: When Phase 2 data were missing for certain approved drugs, those successful transitions
    were simply invisible to the estimator, biasing POS downward at each stage. Multiplying these biased
    conditional probabilities compounded the error, producing the widely cited but overly pessimistic
    1%–3% overall POS figure.
  span: s:011
- approach: Small-sample industry-curated database studies (e.g., 7,372 paths of 4,451 drugs with 5,820
    phase transitions, or 50 companies with 1,316 drugs)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior studies relied on relatively small samples from industry-curated databases subject
    to selection biases, particularly before the FDA Amendments Act of 2007 required registration of all
    clinical trials, making accurate POS estimates unidentifiable from the available data.
  span: s:004
- approach: Direct use of pre-2007 trial data without accounting for incomplete registration
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Organizations had a tendency to report only successful trials, especially before mandatory
    registration requirements took effect in 2007, so pre-2007 data systematically over-represented successes
    while simultaneously under-representing failed intermediate phases, creating contradictory biases.
  span: s:007
operator_interface:
  requires:
  - A sequential multi-stage pipeline where each stage has a well-defined entry and exit observable
  - A monotonicity guarantee that reaching stage k+1 implies successful completion of all stages ≤ k
  - Sufficient temporal coverage so that terminal states (success or failure) are observable for most
    entries
  produces:
  - Unbiased per-stage transition probabilities computed as ratios of path counts rather than event counts
  - A multiplicative decomposition identity (product of per-stage POS equals overall POS) as a consistency
    check
  conflicts_with:
  - When intermediate stages can be legitimately skipped (breaking the monotonicity assumption)
  - When the observation window is too short for terminal states to be determined, causing right-censoring
    inflation
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reconstruct complete sequential paths from partial observations by exploiting a monotonicity
    constraint (reaching stage k+1 implies passing stage k), then compute transition probabilities as
    path-count ratios rather than event-count ratios, reducing a biased phase-by-phase estimation problem
    to an unbiased path-by-path counting problem.

    '
  before_state: 'A set of entities each observed at various stages of a multi-stage sequential pipeline,
    with missing records at intermediate stages; naive per-stage transition counts are downward-biased
    because successful transitions through unobserved intermediate stages are invisible.

    '
  obstacle: 'Missing intermediate-stage records for entities that demonstrably reached later stages create
    a survivorship-bias trap: the naive ratio of observed transitions to observed entries underestimates
    true transition probabilities, and multiplying these biased per-stage ratios compounds the downward
    bias, yielding an overall estimate far below the true value.

    '
  transformation: 'For each entity, determine the maximum observed stage; impute successful completion
    of all unobserved stages below the maximum (justified by a monotonicity constraint: the pipeline requires
    passing each stage to reach the next); then compute per-stage transition probability as (number of
    paths reaching stage k+1) / (number of paths entering stage k), where both numerator and denominator
    include imputed paths.

    '
  invariant_exploited: 'Monotonicity of the sequential pipeline: reaching stage k+1 necessarily implies
    successful completion of all stages ≤ k, which licenses the imputation of unobserved intermediate
    stages as successful and makes path-count ratios a consistent estimator of transition probabilities.

    '
  cost_paid: 'Imputation introduces approximation error when the monotonicity assumption is violated (e.g.,
    stages legitimately skipped); termination heuristics with fixed thresholds introduce boundary-effect
    bias in short observation windows; the method requires sufficiently long temporal coverage to observe
    terminal outcomes, making it inapplicable to recent or short-window analyses without reverting to
    the biased naive method.

    '
  preconditions:
  - A well-defined sequential pipeline with ordered stages where each stage has a clear entry and exit
    criterion
  - A monotonicity guarantee (or near-guarantee) that reaching a later stage implies passing all earlier
    stages
  - Sufficient temporal coverage so that most entities have reached a terminal state (success or confirmed
    failure) within the observation window
  - Ability to identify unique entity-pipeline pairs and their maximum observed stage
  failure_modes:
  - When stages can be legitimately skipped (violating monotonicity), imputed intermediate successes are
    incorrect and inflate POS estimates
  - When the observation window is too short, right-censoring causes ongoing trials to be misclassified
    as successes, inflating POS estimates
  - When intermediate-stage data is systematically missing for reasons unrelated to the monotonicity assumption
    (e.g., reporting bias), the imputation amplifies rather than corrects the bias
  - When entity-pipeline pairs are ambiguous (e.g., one entity entering multiple parallel pipelines),
    path reconstruction becomes ill-defined
sources:
- id: PMC-6409418
  title: Estimation of clinical trial success rates and related parameters
  url: https://doi.org/10.1093/biostatistics/kxx069
solves:
- P-estimation-of-clinical-trial-success-rates-and-related-p
uses:
- monotone-path-imputation
- conditional-probability-chain-decomposition
- threshold-based-state-classification
breaks_obstacle:
- survivorship-bias-from-missing-intermediate-states
- compounding-downward-bias-from-phase-by-phase-multiplication
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 54.76
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By tracing complete drug development paths rather than counting isolated phase transitions, the authors recover substantially higher and more accurate clinical trial success rates—13.8% overall POS versus the widely cited 1%–3%—because they impute missing intermediate phases instead of discarding incomplete records [s:019][s:013].
- **The Trick:** The "path-by-path" method reconstructs each drug-indication pair's full development trajectory, imputing successful completion of any unobserved intermediate phase (e.g., assuming Phase 2 succeeded if Phase 1 and Phase 3 are both observed), then computes POS as the ratio of paths reaching a given phase to paths entering it [s:012][s:013][s:014].
- **Counterfactual:** Without path reconstruction, missing Phase 2 records for approved drugs would bias POS estimates downward, producing the colloquial 1%–3% figure instead of the corrected 13.8% [s:011][s:019].

## 1. What Was the Problem?
Estimating the probability of success (POS) of clinical drug development is critical for researchers and biopharma investors evaluating risk and allocating resources [s:003]. Prior studies were constrained by small, potentially biased samples: one landmark study analyzed 7372 development paths of 4451 drugs using 5820 phase transitions, while others used 17,358 phase transitions for 9200 compounds or 9985 phase transitions for 7455 programs [s:004]. These databases curated by the pharmaceutical industry were subject to selection biases, particularly before the FDA Amendments Act of 2007 required registration of all clinical trials [s:007]. The challenge was compounded by missing end-dates (14.6% of data points required estimation) and missing intermediate phase records for drugs that ultimately reached approval [s:009][s:011]. Without accurate, large-scale POS estimates, investors could misjudge the risk and value of drug development, leading to lost opportunities for both investors and patients [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant "phase-by-phase" approach computed POS by dividing observed phase transitions by the number of observed programs in a given phase, then multiplying individual phase probabilities together [s:014]. This method suffered from a critical bias: if Phase 2 data were missing for certain approved drugs, the estimated POS would be biased downward because those successful transitions were simply invisible [s:011]. Prior studies also relied on relatively small samples from industry-curated databases—for example, one study covered just 50 companies with 1316 drugs, while another used 5820 phase transitions from 4451 drugs [s:004]. Gathering accurate trial data was expensive, time-consuming, and susceptible to error [s:004]. Organizations had a tendency to report only successful trials, especially before mandatory registration requirements took effect in 2007 [s:007]. The phase-by-phase multiplication of conditional probabilities compounded these biases at each stage, producing the widely cited but overly pessimistic 1%–3% overall POS figure [s:019].

## 3. What Solution Worked
The authors constructed a "path-by-path" approach using 406,038 data entries covering 185,994 unique trials over 21,143 compounds from January 1, 2000 to October 31, 2015, sourced from Citeline (Informa Pharma Intelligence), which combines Trialtrove and Pharmaprojects data with feeds from ClinicalTrials.gov, press releases, financial reports, and analyst reports [s:005][s:007]. The key algorithmic innovation is an automated procedure that recursively considers all drug-indication pairs, determines the maximum observed phase, and imputes successful completion of any unobserved intermediate phases [s:017]. For example, if Phase 1 and Phase 3 trials are observed but Phase 2 is missing, the algorithm imputes successful Phase 2 completion, justified by the fact that each phase involves distinct predefined tests required by regulators [s:012]. A termination heuristic uses thresholds of 360, 540, and 900 days for Phases 1, 2, and 3 respectively to determine whether a trial has terminated or is still ongoing [s:017]. This algorithm processes the full dataset in hours, enabling previously infeasible computations such as time-series estimates and disaggregated analyses by disease, sponsor type, and biomarker use [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data assembly:** 406,038 data points were retained after deleting 46,524 entries with missing dates and unidentified sponsors, and 1,818 entries ending before January 1, 2000; 34.7% were industry-sponsored and 65.3% non-industry-sponsored [s:008].
2. **Missing end-date imputation:** For the 14.6% of data points (59,208) missing end-dates, the authors assumed trials lasted the median duration of all other trials with similar features [s:009].
3. **Path reconstruction:** Each drug-indication pair is traced to its maximum observed phase; if Phase 1 and Phase 3 are observed but Phase 2 is missing, Phase 2 is imputed as successfully completed, since regulators require all phases for NDA approval [s:012].
4. **Phase 1/2 and Phase 2/3 consolidation:** Phase 1/2 trials are treated as Phase 2, and Phase 2/3 trials as Phase 3, following standard convention [s:012].
5. **Termination heuristic:** If the elapsed time since the most recent phase end exceeds 360, 540, or 900 days for Phases 1, 2, and 3 respectively, the trial is classified as terminated [s:017].
6. **POS computation:** The path-by-path POS from phase $k$ to $k+1$ is the ratio of paths reaching phase $k+1$ (observed plus imputed) to paths entering phase $k$ (observed plus imputed), yielding the conservation law for drug development paths [s:013].
7. **Fallback to phase-by-phase for rolling windows:** When analyzing short time windows where path completeness breaks down, the method reverts to phase-by-phase estimation to capture trends [s:016].
8. **Results:** The overall POS is 13.8%, with phase-specific rates of 66.4% (Phase 1→2), 58.3% (Phase 2→3), and 59.0% (Phase 3→Approval), all higher than prior estimates [s:019][s:021].

## 5. Concrete Walkthrough / Core Equation
Consider a toy dataset of 5 drug development paths to illustrate the path-by-path POS calculation [d:toy_check]. Suppose we observe the following maximum phases for each drug-indication pair: Drug A reached Phase 3, Drug B reached Phase 2, Drug C reached Approval, Drug D reached Phase 1, and Drug E reached Phase 2 but Phase 1 data is missing—so we impute Phase 1 as successful [d:toy_check]. The path-by-path POS from Phase 1 to Phase 2 is the number of paths that reached Phase 2 or beyond divided by the number that entered Phase 1 or beyond [d:toy_check]. All 5 drugs entered Phase 1 (Drug E by imputation), and 4 reached Phase 2 or beyond (A, B, C, E), giving POS₁→₂ = 4/5 = 0.8 [d:toy_check]. The POS from Phase 2 to Phase 3 is 2/4 = 0.5 (Drugs A and C reached Phase 3 or Approval out of 4 that reached Phase 2) [d:toy_check]. The overall POS from Phase 1 to Approval is 1/5 = 0.2 (only Drug C reached Approval) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy dataset: max observed phase for each drug path
# Phase numbering: 1=Phase1, 2=Phase2, 3=Phase3, 4=Approval
# Drug A: max=3, Drug B: max=2, Drug C: max=4, Drug D: max=1, Drug E: max=2 (Phase1 imputed)
max_phases = np.array([3, 2, 4, 1, 2])

# Path-by-path POS: proportion entering phase k+1 among those entering phase k
# Entering phase k means max_phase >= k
def path_by_path_pos(max_phases, phase_from, phase_to):
    entered_from = np.sum(max_phases >= phase_from)
    reached_to = np.sum(max_phases >= phase_to)
    return reached_to / entered_from

# POS Phase 1 -> Phase 2
pos_1_2 = path_by_path_pos(max_phases, 1, 2)
assert np.isclose(pos_1_2, 0.8), f"Expected 0.8, got {pos_1_2}"

# POS Phase 2 -> Phase 3
pos_2_3 = path_by_path_pos(max_phases, 2, 3)
assert np.isclose(pos_2_3, 0.5), f"Expected 0.5, got {pos_2_3}"

# Overall POS Phase 1 -> Approval
pos_1_app = path_by_path_pos(max_phases, 1, 4)
assert np.isclose(pos_1_app, 0.2), f"Expected 0.2, got {pos_1_app}"

# Verify multiplicative decomposition: POS_1->2 * POS_2->3 * POS_3->App = POS_1->App
pos_3_app = path_by_path_pos(max_phases, 3, 4)
assert np.isclose(pos_1_2 * pos_2_3 * pos_3_app, pos_1_app), "Multiplicative decomposition failed"
```

## 6. Verification & Where It Breaks
The path-by-path method assumes relatively complete information about trials in drug development programs, which holds for the 2000–2015 dataset because trial pre-registration became a prerequisite for publication and regulatory submission [s:015]. However, this assumption breaks down when analyzing short time windows, such as rolling-window analyses to estimate POS trends over time; in those cases the authors revert to the phase-by-phase method, which does not require full path completeness but may underestimate POS if phase transitions are missing [s:016]. The imputation of missing Phase 2 trials as successful is justified by the regulatory requirement that all phases be completed for NDA approval, but some drugs (e.g., Aducanumab/BIIB037) have actually skipped Phase 2 based on compelling Phase 1 data, making this approximation imperfect [s:012]. The termination heuristic thresholds (360, 540, 900 days) are set by practical considerations including FDA review timelines, but boundary effects in the final year (2015) artificially inflate success rates because insufficient time has passed to classify ongoing trials as failures [s:017][s:036]. For biomarker analyses, only 7.1% of drug development paths use biomarkers at all stages, forcing a fallback to the phase-by-phase approach and restricting the analysis to post-2005 data where 92.3% of biomarker trials are observed [s:026]. The method also cannot directly account for the practice of initiating trials for multiple indications using the same drug, which can distort lead-indication POS estimates in complex ways [s:024].
