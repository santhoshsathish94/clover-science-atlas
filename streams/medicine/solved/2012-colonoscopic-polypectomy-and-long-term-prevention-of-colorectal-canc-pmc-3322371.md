---
schema_version: '2.1'
id: PMC-3322371
kind: solved_problem
title: Colonoscopic Polypectomy and Long-Term Prevention of Colorectal-Cancer Deaths
year: 2012
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 41c7eb854c34e34715f39e88fc08ddd68e2b46e410ce16f7ba1bfda9c34c3f35
one_sentence_insight: Colonoscopic removal of adenomatous polyps reduces death from colorectal cancer
  by approximately 53%, as shown by comparing observed mortality against SEER-based expected mortality
  over up to 23 years.
the_trick: Use incidence-based mortality rates from SEER registries—stratified by age, sex, race, calendar
  year, and a 3-year cancer sojourn lag—to compute an expected death count for the polypectomy cohort,
  then divide observed deaths by expected to yield a standardized mortality ratio (SMR) that isolates
  the polypectomy effect from population-level confounders. A parallel internal comparison against a nonadenoma
  control group and a CISNET microsimulation model provided convergent validation.
counterfactual: Without the SEER incidence-based mortality framework, the only available comparison was
  a tiny internal control group (773 patients, 1 death) whose confidence interval (0.1–10.6) could not
  distinguish any meaningful effect from zero. Without the sojourn-time lag, cancers already present at
  enrollment would inflate the expected count, biasing the SMR toward 1 and masking the true polypectomy
  benefit.
enabling_conditions:
- Large prospective cohort (2602 adenoma patients, 37073 person-years) providing sufficient statistical
  power for rare mortality events
- High-quality polypectomy performed by trained endoscopists to cecum with complete polyp removal, ensuring
  the intervention was delivered at near-optimal fidelity
- National Death Index matching with 97.5% sensitivity and 99.4% overall accuracy, enabling reliable long-term
  mortality ascertainment
- SEER9 incidence-based mortality rates partitioned by diagnosis date, allowing stratum-specific expected-death
  computation
- 3-year cancer sojourn lag excluding prevalent cancers, cleanly separating polypectomy-preventable deaths
  from pre-existing disease
problem_structure:
  objects: A cohort of patients with adenomatous polyps (all removed), person-years at risk partitioned
    into demographic strata (age, sex, race, calendar year, enrollment year), SEER9 incidence-based mortality
    rates per stratum, observed colorectal-cancer death counts, and an internal nonadenoma control cohort.
  unknown: The causal mortality reduction attributable to polypectomy, operationalized as the standardized
    mortality ratio (observed deaths / expected deaths) and its confidence interval under a Poisson model.
  constraints: No randomized trial of polypectomy versus no polypectomy is ethically feasible. The NPS
    cohort is healthier than the general population (all-cause SMR 0.85), introducing a healthy-user confound.
    Death-certificate data cannot distinguish proximal from distal colorectal cancers. The internal control
    group is severely underpowered (773 patients, 1 death).
  objective: Demonstrate that the observed colorectal-cancer mortality in the polypectomy cohort is significantly
    lower than expected based on population reference rates, thereby establishing a mortality benefit
    of polypectomy.
  regime: Long-term follow-up (up to 23 years) with rare-event mortality (12 observed deaths), requiring
    Poisson-based inference and registry-linked epidemiological methods rather than individual-level randomized
    comparison.
  invariants: All adenomatous polyps were removed (no residual adenoma in the intervention group). Polypectomy
    quality was held constant by a small number of trained endoscopists. The SEER reference rates are
    fixed external quantities independent of the NPS cohort. The sojourn-time lag is applied uniformly
    across all strata.
failed_attempts:
- approach: Randomized trial of polypectomy versus no polypectomy in patients with adenomas
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A direct randomized trial was ethically and clinically impossible because the progression
    of adenomas to carcinoma was already well established, making it unacceptable to withhold polypectomy
    from the control arm.
  span: s:024
- approach: Comparison against the general population without adjustment for cohort health differences
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The NPS cohort had lower all-cause mortality (SMR 0.85) than the general population,
    indicating a healthier, more medically engaged group whose colorectal-cancer mortality would be lower
    even without polypectomy, confounding any naive population comparison.
  span: s:017
- approach: Internal comparison against a concurrent control group of patients with only nonadenomatous
    polyps
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The nonadenoma control group was much smaller (773 patients) and yielded only 1 colorectal-cancer
    death, producing a relative risk of 1.2 with a 95% confidence interval of 0.1–10.6 that could not
    distinguish any meaningful mortality difference from zero.
  span: s:020
- approach: Using National Death Index death-certificate data to distinguish cancer subsites
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Death-certificate data from the National Death Index could not distinguish proximal from
    distal colorectal cancers, limiting anatomical insight into which cancers were prevented by polypectomy.
  span: s:029
operator_interface:
  requires:
  - A large cohort with well-characterized person-years at risk stratified by demographic covariates
  - An external population-level registry providing incidence-based outcome rates matched on the same
    stratification variables
  - A lag or exclusion window to remove pre-existing conditions from the expected-outcome baseline
  - Outcome ascertainment with validated sensitivity and specificity (e.g., national death index)
  produces:
  - A standardized mortality ratio (SMR) quantifying the proportional reduction in outcome rate relative
    to the matched external baseline
  - Exact Poisson confidence intervals on the SMR reflecting the observed event count
  - A robustness envelope via sensitivity analysis on the lag parameter
  conflicts_with:
  - When the cohort's health-seeking behavior systematically differs from the reference population (healthy-user
    bias), the SMR is biased and may under- or over-estimate the true intervention effect
  - When the expected event count is very small, Poisson confidence intervals become uninformative
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Estimate the causal effect of an intervention on a rare outcome by comparing observed
    event counts in a treated cohort against expected counts derived from an external population registry,
    stratified on demographic covariates and adjusted for pre-existing conditions via a temporal exclusion
    lag, yielding a standardized ratio that isolates the intervention effect from confounding by population
    composition.

    '
  before_state: 'A cohort of patients who received a known intervention, with person-years at risk accrued
    and demographic covariates recorded, but no randomized control arm; the counterfactual outcome rate
    under non-intervention is unknown and cannot be ethically observed.

    '
  obstacle: 'The intervention cannot be randomized (withholding it is unethical or clinically contraindicated),
    and the natural comparison cohort (the general population) differs systematically from the treated
    cohort in unmeasured health behaviors and risk factors, producing confounding that invalidates naive
    rate comparisons.

    '
  transformation: 'Partition the treated cohort''s person-years into demographic strata; apply external
    registry incidence-based outcome rates (matched on the same strata) to compute expected deaths per
    stratum; sum to obtain total expected deaths; divide observed deaths by expected deaths to yield a
    standardized mortality ratio; apply a temporal lag to exclude outcomes attributable to pre-existing
    conditions; validate with sensitivity analysis on the lag parameter.

    '
  invariant_exploited: 'Additivity of expected counts across mutually exclusive demographic strata under
    a Poisson model, combined with the assumption that the external registry''s age-, sex-, race-, and
    calendar-year-specific incidence-based mortality rates are exchangeable with the untreated counterfactual
    of the treated cohort after conditioning on the stratification variables and the temporal exclusion
    window.

    '
  cost_paid: 'Residual confounding by unmeasured post-enrollment behavioral changes (e.g., smoking cessation,
    diet improvement) that differ between the treated cohort and the reference population; the temporal
    lag parameter introduces a sensitivity dimension (shorter lag inflates expected deaths, longer lag
    deflates them); the external registry may not capture all relevant risk-factor heterogeneity, so the
    SMR is an approximation of the true causal effect rather than an exact estimate.

    '
  preconditions:
  - A sufficiently large cohort to accumulate enough person-years for stable stratum-specific expected
    counts
  - An external population registry with incidence-based (not prevalence-based) outcome rates stratified
    on the same demographic variables as the cohort
  - Validated outcome ascertainment with high sensitivity (e.g., national death index match)
  - A biologically plausible minimum lag (sojourn time) to exclude outcomes from pre-existing disease
    already present at enrollment
  failure_modes:
  - When the treated cohort's unmeasured risk profile diverges strongly from the reference population
    (e.g., all-cause mortality SMR far from 1.0), the demographic stratification is insufficient and the
    SMR is biased
  - When the observed event count is very small (e.g., fewer than 5), Poisson confidence intervals are
    too wide to distinguish meaningful from null effects
  - When the intervention's effect is confounded with a co-intervention (e.g., post-intervention surveillance)
    that the external registry does not capture, the SMR conflates the two effects
  - When the temporal lag is misspecified (too short or too long), the expected count is systematically
    biased, though sensitivity analysis across lag values can bound the bias
sources:
- id: PMC-3322371
  title: Colonoscopic Polypectomy and Long-Term Prevention of Colorectal-Cancer Deaths
  url: https://doi.org/10.1056/nejmoa1100370
solves:
- P-colonoscopic-polypectomy-and-long-term-prevention-of-col
uses:
- registry-based-expected-outcome-estimation
- demographic-stratified-person-years-accounting
- incidence-based-mortality-partitioning
- sojourn-time-lag-exclusion
- poisson-smr-ratio-estimation
breaks_obstacle:
- unrandomizable-intervention-no-ethically-possible-control
- healthy-cohort-selection-confounding
- internal-control-underpowered-by-rare-outcome
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 56.75
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Colonoscopic removal of adenomatous polyps reduces death from colorectal cancer by approximately 53%, as demonstrated by comparing observed mortality in a large polypectomy cohort against expected mortality in the general population over up to 23 years of follow-up [s:003][s:004].
- **The Trick:** Use incidence-based mortality from SEER registries—adjusted for age, sex, race, calendar year, and a 3-year cancer sojourn lag—to compute an expected death count, then divide observed deaths by expected to yield a standardized mortality ratio (SMR) that isolates the polypectomy effect from confounding by population demographics [s:009][s:013][s:014].
- **Counterfactual:** Without polypectomy, the adenoma cohort would have experienced approximately 25.4 colorectal-cancer deaths (the SEER-based expectation) rather than the observed 12; a CISNET microsimulation model confirmed an even larger reduction would have occurred had adenomas been left in place [s:018][s:024].

## 1. What Was the Problem?

It was long believed that screening colonoscopy reduces colorectal-cancer mortality through two mechanisms: early detection of cancers at a curable stage, and detection and removal of adenomatous polyps before they turn malignant [s:005]. Early-stage detection had already been shown to reduce mortality in screening trials, but adenomatous polyps are far more common findings at endoscopy, making the polypectomy pathway the dominant intervention by volume [s:005]. The critical open question was whether the cancers prevented by polypectomy were actually the ones capable of causing death—not merely a statistical reduction in incidence that might miss lethal tumors [s:005]. Prior reports from the National Polyp Study (NPS) had shown that polypectomy reduced colorectal-cancer incidence, but incidence reduction alone does not prove a mortality benefit [s:021][s:030]. The challenge was to track long-term mortality—potentially spanning decades—in a cohort of patients whose polyps had been removed, and to compare that mortality against a properly matched reference population [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

A direct randomized trial comparing polypectomy versus no polypectomy in patients with adenomas was ethically and clinically impossible, because the progression of adenomas to carcinoma was already well established [s:024]. Without such a trial, the only way to estimate the mortality effect was to compare the polypectomy cohort against some external or internal reference [s:024]. Comparing against the general population was straightforward but confounded by differences in risk factors, health behaviors, access to care, and overall health status—the NPS cohort had lower all-cause mortality (SMR 0.85) than the general population, suggesting a healthier, more medically engaged group [s:017][s:027]. Comparing against an internal control group of patients with only nonadenomatous polyps helped control for these confounders, but that group was much smaller (773 patients) and yielded very few colorectal-cancer deaths (only 1), producing extremely wide confidence intervals (relative risk 1.2, 95% CI 0.1–10.6) that could not distinguish meaningful differences [s:020][s:028]. Additionally, death-certificate data from the National Death Index could not distinguish proximal from distal colorectal cancers, limiting anatomical insight [s:029].

## 3. What Solution Worked

The NPS investigators used a dual-comparison strategy: they compared observed colorectal-cancer deaths in the adenoma cohort (2602 patients, 37,073 person-years) against (a) expected deaths from SEER9 incidence-based mortality rates matched on age, sex, race, and calendar year, and (b) observed deaths in an internal concurrent control group of 773 patients with only nonadenomatous polyps [s:002][s:013]. The SEER comparison used incidence-based mortality partitioned by diagnosis date, with a 3-year cancer sojourn lag to exclude cancers already present at enrollment [s:009]. The result was 12 observed deaths versus 25.4 expected, yielding an SMR of 0.47 (95% CI 0.26–0.80, P = 0.008), a 53% reduction in colorectal-cancer mortality [s:018][s:039]. The internal comparison showed similar mortality in both cohorts during the first 10 years, consistent with the adenoma cohort having been brought down to a low-risk level after polypectomy [s:020][s:040]. A CISNET MISCAN-Colon microsimulation model further confirmed that the mortality reduction was even larger than the SEER-based estimate suggested [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Enroll a large, well-characterized cohort.** All patients referred for initial colonoscopy at seven NPS centers between 1980 and 1990 were prospectively evaluated; 2602 with adenomatous polyps (all removed) and 773 with only nonadenomatous polyps were included [s:008][s:031].
2. **Ensure high-quality polypectomy.** A small number of trained endoscopists performed colonoscopies to cecum with adequate preparation and removal of all identified polyps, ensuring the intervention was delivered at high quality [s:026].
3. **Ascertain deaths via the National Death Index.** NPS records were matched against NDI using name, Social Security number, date of birth, sex, marital status, and state of birth/residence; the match had 97.5% sensitivity and 99.4% overall accuracy [s:011][s:017].
4. **Compute person-years at risk** from initial colonoscopy to death or end of follow-up (December 31, 2003), categorized by 5-year age groups, sex, race, calendar year, and enrollment year [s:013].
5. **Derive expected deaths from SEER9 incidence-based mortality**, excluding cancers diagnosed before enrollment year and within 3 years after enrollment (the sojourn-time lag), then apply these rates to the NPS person-years [s:009][s:013].
6. **Calculate the SMR** as observed/expected deaths under a Poisson model, with exact 95% confidence intervals [s:014].
7. **Validate with an internal control.** Compare the adenoma cohort against the nonadenoma cohort in the first 10 years; mortality was similar (0.19% vs. 0.15%, RR 1.2, P = 1.0), supporting the SEER-based finding [s:020][s:040].
8. **Run sensitivity analyses.** Varying the sojourn time to 2 years or 5 years yielded 56% and 44% reductions, respectively, confirming robustness [s:019].

## 5. Concrete Walkthrough / Core Equation

The core formula is the **Standardized Mortality Ratio (SMR)**: SMR = Observed Deaths / Expected Deaths, where Expected Deaths = Σ (SEER rate for stratum *i* × person-years in stratum *i*). The percent reduction is (1 − SMR) × 100 [s:014].

Let us construct a tiny toy example with three demographic strata to verify this identity [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Three strata: (SEER rate per 1000 person-years, person-years in NPS cohort)
seer_rates = np.array([0.5, 1.0, 2.0])   # deaths per 1000 person-years
person_years = np.array([10000, 5000, 2000])  # NPS person-years per stratum

# Expected deaths = sum(rate_i * py_i / 1000)
expected_deaths = np.sum(seer_rates * person_years / 1000.0)
# expected = 0.5*10 + 1.0*5 + 2.0*2 = 5 + 5 + 4 = 14.0

observed_deaths = 7  # toy observed count

# SMR and percent reduction
smr = observed_deaths / expected_deaths
pct_reduction = (1 - smr) * 100

assert np.isclose(expected_deaths, 14.0), f"Expected deaths should be 14.0, got {expected_deaths}"
assert np.isclose(smr, 0.5), f"SMR should be 0.5, got {smr}"
assert np.isclose(pct_reduction, 50.0), f"Percent reduction should be 50%, got {pct_reduction}"
```

In the actual paper, the observed deaths were 12 and expected were 25.4, giving SMR = 12/25.4 ≈ 0.47 and a 53% reduction [s:018][s:039]. The Poisson assumption underlies the exact confidence interval calculation [s:014].

## 6. Verification & Where It Breaks

**Verification.** The NDI match was validated against 1418 patients in the randomized trial subgroup whose deaths were closely monitored, achieving 97.5% sensitivity, 99.7% specificity, and 99.4% overall accuracy [s:017]. Sensitivity analyses varying the cancer sojourn time (2-year: 56% reduction, P = 0.003; 5-year: 44% reduction, P = 0.04) confirmed the result was robust to the lag assumption [s:019]. The internal nonadenoma control group, though small, pointed in the same direction [s:020].

**Where it breaks.** The study cannot account for lifestyle changes after polypectomy—patients may quit smoking, improve diet, or take NSAIDs, all of which could independently reduce colorectal-cancer risk [s:028]. The NPS cohort was healthier than the general population (all-cause SMR 0.85), so the SEER-based comparison may actually *underestimate* the true polypectomy benefit [s:022][s:027]. The high-quality endoscopy performed by trained specialists may not generalize to community practice, where post-polypectomy cancer rates are higher [s:026]. The internal comparison was underpowered due to only 1 death in the nonadenoma group, yielding a confidence interval spanning 0.1 to 10.6 [s:028][s:040]. Finally, 81% of the randomized subgroup received surveillance colonoscopies, so the measured effect conflates polypectomy with follow-up surveillance [s:029].
