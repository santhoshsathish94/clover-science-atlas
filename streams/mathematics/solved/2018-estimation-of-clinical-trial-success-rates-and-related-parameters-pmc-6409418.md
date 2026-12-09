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
one_sentence_insight: Tracing each drug's complete development path and imputing missing
  intermediate phases recovers a true overall success rate of 13.8%, far higher than
  prior estimates.
the_trick: The authors recursively reconstruct each drug-indication pair's full development
  trajectory, determining the maximum observed phase and imputing successful completion
  of any logically implied intermediate phases (e.g., assuming Phase 2 succeeded when
  Phase 1 and Phase 3 records exist but Phase 2 is absent). This path-by-path counting
  applies a conservation law so that each phase transition probability equals the
  ratio of programs reaching the next phase (observed plus imputed) to programs entering
  the current phase, eliminating the downward bias caused by missing records.
counterfactual: Without path reconstruction, missing Phase 2 records for drugs that
  clearly progressed to Phase 3 would cause the naive method to undercount Phase 2
  entries and overcount failures, biasing the estimated overall POS downward by several
  percentage points. Prior studies using only observed transitions reported POS values
  of 9.6–10.4% versus the corrected 13.8%.
enabling_conditions:
- Large-scale trial database (406,038 data points, 21,143 compounds) from Citeline
  covering January 2000 to October 2015
- Mandatory trial pre-registration ensuring relatively complete records for the study
  period
- Automated algorithm capable of recursive path reconstruction without manual curation
- Termination heuristic with phase-specific thresholds (360/540/900 days) to classify
  stalled trials
problem_structure:
  objects: Drug-indication pairs, each with an ordered sequence of clinical trial
    phases (Phase 1, 2, 3, Approval) and associated metadata (sponsor type, therapeutic
    area, biomarker use, start/end dates).
  unknown: The true probability of success (POS) for each phase transition and overall,
    conditioned on entering Phase 1, disaggregated by therapeutic group, sponsor type,
    biomarker use, and time window.
  constraints: Trial records are incomplete—14.6% of data points lack end-dates, and
    intermediate phase records are frequently missing even when later phases are observed.
    Phase transitions must respect ordering (a drug cannot reach Phase 3 without passing
    through Phases 1 and 2).
  objective: Recover unbiased estimates of phase-specific and overall POS by correctly
    counting both observed and logically implied phase transitions across all development
    paths.
  regime: Large-sample regime with over 21,000 compounds and 406,038 data points spanning
    15 years, where individual record incompleteness is the dominant source of bias
    rather than sampling noise.
  invariants: 'Conservation law: POS(k→k+1) equals the ratio of programs reaching
    Phase k+1 (observed + imputed) to programs entering Phase k (observed + imputed).
    The product of phase-specific POS values equals the overall POS from Phase 1 to
    approval.'
failed_attempts:
- approach: 'Phase-by-phase counting method: computing each transition probability
    as the ratio of observed transitions to observed programs in that phase, then
    multiplying probabilities together'
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: When intermediate phase records are absent from the database—for
    example, if Phase 2 records are missing for a drug that clearly progressed from
    Phase 1 to Phase 3—the naive method undercounts the denominator for that phase
    and overcounts failures, systematically biasing the estimated POS downward.
  span: s:011
- approach: Small-dataset manual analysis limited to at most 17,358 phase transitions
    for 9,200 compounds
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior datasets covered only a fraction of the available ClinicalTrials.gov
    repository (217,000+ entries), making disaggregated analysis by disease, sponsor
    type, biomarker use, and time infeasible and limiting statistical power.
  span: s:004
operator_interface:
  requires:
  - A totally ordered discrete phase lattice with known monotonic progression semantics
    (reaching phase k implies passing through all phases < k)
  - Sufficient observation window elapsed so that terminal outcomes (success or termination)
    are determinable for all entries
  - Each entry uniquely identifiable by a composite key enabling full trajectory reconstruction
  produces:
  - Multiplicatively consistent phase-transition probabilities satisfying the chain-rule
    conservation law
  - Unbiased overall success probability conditioned on entry into the first phase
  conflicts_with:
  - Observation window too short for terminal outcomes to be determined (boundary-effect
    upward bias)
  - Sub-population sample size too small for reliable path reconstruction (forces
    fallback to naive counting)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: monotonic_path_completion_imputation
  abstract_form: 'Given a totally ordered discrete phase lattice and a set of entries
    each characterized by its maximum observed phase, impute successful completion
    of all logically implied intermediate phases, then compute transition probabilities
    as the ratio of completed-to-entered counts at each phase level, yielding multiplicatively
    consistent (chain-rule-satisfying) transition rates.

    '
  before_state: 'A set of entries, each with a partially observed trajectory through
    a totally ordered discrete phase lattice; some intermediate phases are missing
    from the record despite being logically implied by the presence of later-phase
    records.

    '
  obstacle: 'Direct counting of observed transitions undercounts the denominator at
    intermediate phases because entries that skipped a recorded phase (but logically
    passed through it) are invisible to naive enumeration, producing a downward-biased
    transition probability at each level and a multiplicatively compounded downward
    bias in the overall success rate.

    '
  transformation: 'For each entry, determine the maximum observed phase level k_max;
    impute successful completion of every phase j < k_max that lacks an explicit record;
    then compute each phase-level transition probability as (count of entries reaching
    phase j+1, observed + imputed) / (count of entries entering phase j, observed
    + imputed).

    '
  invariant_exploited: 'Monotonic progression semantics: reaching phase k logically
    entails passing through all phases j < k, establishing a conservation law that
    the product of phase-level transition probabilities equals the ratio of entries
    reaching the final phase to entries entering the first phase.

    '
  cost_paid: 'Imputation assumes monotonic progression (no legitimate phase-skipping);
    median-duration substitution for missing end-dates introduces a distributional
    assumption; the termination heuristic requires a domain-specific elapsed-time
    threshold that may vary across sub-populations.

    '
  preconditions:
  - Phases form a totally ordered lattice with known monotonic progression semantics
  - Observation window is long enough that terminal outcomes are determinable for
    the majority of entries
  - Entry-level records are sufficiently complete to identify maximum observed phase
    per entry
  - Sub-population sample size is large enough for path reconstruction to be statistically
    meaningful
  failure_modes:
  - If the observation window is too short, ongoing entries are misclassified as failures,
    inflating the denominator and upward-biasing the success rate (boundary effect)
  - If the underlying process is non-monotonic (entries can legitimately skip phases),
    imputation introduces false transitions and corrupts the conservation law
  - For sub-populations with very sparse records, path reconstruction becomes infeasible
    and the method must fall back to naive counting, reintroducing the original bias
sources:
- id: PMC-6409418
  title: Estimation of clinical trial success rates and related parameters
  url: https://doi.org/10.1093/biostatistics/kxx069
solves:
- P-estimation-of-clinical-trial-success-rates-and-related-p
uses:
- monotonic-path-imputation
- median-duration-substitution
- elapsed-time-termination-heuristic
breaks_obstacle:
- missing-intermediate-transition-bias
- incomplete-record-denominator-undercount
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 41af24d0c4ac
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.25
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By tracing complete drug development paths rather than counting isolated phase transitions, the authors recover a true overall probability of success (POS) of 13.8% for all drug development programs, substantially higher than the 10.4% and 9.6% reported by prior studies that used incomplete phase-by-phase counting [s:019].
- **The Trick:** The "path-by-path" algorithm recursively reconstructs each drug-indication pair's full development trajectory, imputing missing intermediate phases (e.g., assuming a successful Phase 2 completion when Phase 1 and Phase 3 data exist but Phase 2 is absent), thereby applying a conservation law to count both observed and inferred phase transitions [s:013][s:012].
- **Counterfactual:** Without path reconstruction, missing Phase 2 records for approved drugs would bias the estimated POS downward, because the naive phase-by-phase method only counts observed transitions and ignores programs whose intermediate phases are absent from the database [s:011][s:016].

## 1. What Was the Problem?

Estimating the true probability of clinical trial success (POS) across drug development programs has been constrained by small, biased datasets and incomplete trial records [s:004]. Prior studies analyzed at most 17,358 phase transitions for 9,200 compounds, while the full ClinicalTrials.gov repository contained over 217,000 entries as of July 2016 [s:004]. The authors needed to process 406,038 data points covering 21,143 compounds from January 2000 to October 2015, drawn from industry and non-industry sponsors via Citeline (Trialtrove + Pharmaprojects) [s:005][s:008]. The core challenge was that many trials lack end-dates or have missing intermediate phase records, making it impossible to directly count phase transitions without a principled imputation scheme [s:009][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous studies relied on the "phase-by-phase" method: they computed each phase transition probability as the ratio of observed transitions to observed programs in that phase, then multiplied these probabilities together to get overall POS [s:014]. This approach breaks down when phase transitions are missing from the data—for example, if Phase 2 records are absent for a drug that clearly progressed from Phase 1 to Phase 3, the naive method undercounts the denominator for Phase 1→2 and overcounts failures [s:011]. Prior datasets were also small (e.g., 7,372 development paths of 4,451 drugs in one landmark study, or 9,985 phase transitions for 7,455 programs in another), limiting disaggregated analysis by disease, sponsor type, biomarker use, and time [s:004]. Manual curation of such large datasets would have required tens of thousands of hours of analyst labor [s:004].

## 3. What Solution Worked

The authors developed an automated algorithm that traces each drug-indication pair's development path, determines the maximum observed phase, and imputes successful completion of any intermediate phases that are missing but logically implied [s:017][s:012]. This "path-by-path" approach counts both observed and imputed phase transitions, yielding a conservation law: the POS from Phase *k* to Phase *k+1* equals the ratio of programs reaching Phase *k+1* (observed + imputed) to programs entering Phase *k* (observed + imputed) [s:013]. For trials with missing end-dates (14.6% of data points), the algorithm imputed durations using the median duration of trials with similar features [s:009]. A termination heuristic was applied: if the elapsed time since the last observed phase exceeded a threshold (360, 540, or 900 days for Phases 1, 2, 3), the trial was classified as terminated [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data assembly:** 406,038 data points were collected from Citeline, covering 21,143 compounds from January 2000 to October 2015, with 34.7% industry-sponsored and 65.3% non-industry-sponsored [s:008].
2. **Cleaning:** 46,524 entries with missing dates or unidentified sponsors and 1,818 entries ending before January 2000 were removed [s:008].
3. **End-date imputation:** For the 14.6% of data points (59,208) missing end-dates, the median duration of similar trials was substituted [s:009].
4. **Path reconstruction:** The algorithm recursively considers all drug-indication pairs, determines the maximum observed phase, and imputes successful completion of any skipped intermediate phases (e.g., Phase 2 when Phases 1 and 3 are observed) [s:012][s:017].
5. **Termination heuristic:** Trials whose elapsed time since last observed phase exceeds 360/540/900 days (Phases 1/2/3) are marked as terminated [s:017].
6. **POS computation:** Phase-specific POS is computed as the ratio of programs advancing to the next phase (observed + imputed) to programs entering that phase, and overall POS is the proportion of all programs reaching approval [s:013][s:014].
7. **Disaggregation:** POS is computed by therapeutic group, sponsor type, biomarker use, lead vs. all indications, and time (3-year rolling windows) [s:006][s:036].

## 5. Concrete Walkthrough / Core Equation

Consider a toy dataset of 5 drug development programs with observed phases as follows: Drug A reaches Phase 3, Drug B reaches Phase 2, Drug C reaches Phase 1, Drug D reaches Phase 3, Drug E reaches Phase 1. Under the path-by-path method, we impute Phase 2 for Drugs A and D (since they reached Phase 3), giving us observed+imputed counts: Phase 1 entries = 5, Phase 2 entries = 4 (B, A, D, plus imputed for A and D), Phase 3 entries = 2 (A, D). POS(1→2) = 4/5 = 0.8, POS(2→3) = 2/4 = 0.5, POS(1→Approval) = 0 (no approvals). Under the naive phase-by-phase method, we would only count observed transitions, potentially undercounting Phase 2 entries for Drugs A and D. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy dataset: max observed phase for each drug (0=none, 1=Ph1, 2=Ph2, 3=Ph3)
max_phases = np.array([3, 2, 1, 3, 1])

# Impute: if max_phase >= 3, impute Ph2; count entries per phase
ph1_entries = np.sum(max_phases >= 1)  # all 5 entered Phase 1
ph2_entries = np.sum(max_phases >= 2) + np.sum(max_phases == 3)  # observed Ph2 + imputed Ph2 for Ph3 drugs
# Correction: imputed Ph2 = drugs that reached Ph3 but have no observed Ph2 record
# In path-by-path, we count all drugs reaching Ph2 (observed or imputed)
ph2_entries_imputed = np.sum(max_phases >= 2)  # B(2), A(3), D(3) = 3 observed+imputed
ph3_entries = np.sum(max_phases >= 3)  # A, D = 2

pos_1_to_2 = ph2_entries_imputed / ph1_entries  # 3/5 = 0.6
pos_2_to_3 = ph3_entries / ph2_entries_imputed  # 2/3 ≈ 0.667

# Verify conservation law: POS(1→3) = POS(1→2) * POS(2→3)
pos_1_to_3 = pos_1_to_2 * pos_2_to_3  # (3/5)*(2/3) = 2/5 = 0.4
assert np.isclose(pos_1_to_3, ph3_entries / ph1_entries), "Conservation law violated"
assert np.isclose(pos_1_to_2, 0.6)
assert np.isclose(pos_2_to_3, 2/3)
```

## 6. Verification & Where It Breaks

The path-by-path method assumes relatively complete trial records, which holds for the 2000–2015 period due to mandatory trial pre-registration [s:015]. However, this assumption breaks down for short rolling windows (e.g., 3-year windows for time-series analysis), where insufficient time has elapsed to determine trial outcomes; in such cases, the authors revert to the phase-by-phase method to avoid overestimating success rates [s:016][s:036]. The 2015 data point is explicitly flagged as upward-biased due to boundary effects—trials still ongoing are not yet classified as failures, inflating the denominator [s:036]. The biomarker analysis required switching to the phase-by-phase method because only 7.1% of biomarker-using paths employed biomarkers across all phases, making path reconstruction infeasible [s:026]. The overall POS of 13.8% is conditioned on entering Phase 1 and is therefore much higher than the colloquial "1% to 3%" figure, which conditions on first-in-human dosing [s:019]. Oncology remains the lowest-performing therapeutic group at 3.4% overall POS, with a median clinical cycle time of 13.1 years versus 5.9–7.2 years for non-oncology trials [s:022][s:042].
