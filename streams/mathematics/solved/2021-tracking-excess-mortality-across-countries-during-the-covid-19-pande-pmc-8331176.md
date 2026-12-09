---
schema_version: '2.1'
id: PMC-8331176
kind: solved_problem
title: Tracking excess mortality across countries during the COVID-19 pandemic with
  the World Mortality Dataset
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 3dff3031843ad6bd0da51255afd5e42510dd1ca3994ebf0af0e1ce4bae347dcd
one_sentence_insight: Excess mortality—measuring all-cause deaths above a pre-pandemic
  baseline—reveals the true pandemic death toll far more objectively than official
  counts distorted by testing gaps and reporting policies.
the_trick: Build a comprehensive, openly available, frequently updated global dataset
  of all-cause mortality from 103 countries, then fit a country-specific baseline
  from 2015–2019 data that accounts for linear trend and seasonal variation, and measure
  the deviation of actual 2020–2021 mortality from that baseline. The key mechanism
  is replacing fragmented, slow, and policy-dependent official death counts with a
  single consistent all-cause metric whose baseline is empirically derived from each
  country's own pre-pandemic history.
counterfactual: 'Without this approach, the true death toll remains obscured: official
  counts reported 4.2 million SARS-CoV-2 deaths globally by July 2021, but excess
  mortality analysis revealed at least 1.4 times more deaths in several countries,
  adding over 1 million extra deaths, with the actual number likely much higher because
  data from more than 100 countries were unavailable.'
enabling_conditions:
- Availability of all-cause mortality data from national statistics offices in at
  least 103 countries from 2015 onward
- Pre-pandemic baseline period (2015–2019) long enough to capture both linear trend
  and seasonal variation in mortality
- Open-access data distribution model enabling near-daily updates and adoption by
  major trackers (Our World in Data, The Economist, Financial Times)
- Sufficient temporal resolution (weekly for 50 countries, monthly for 51) to detect
  deviations from baseline within the pandemic window
problem_structure:
  objects: Country-level all-cause mortality time series (weekly, monthly, or quarterly),
    pre-pandemic baseline functions fitted from 2015–2019 data, official reported
    SARS-CoV-2 death counts, and population denominators for normalization.
  unknown: The true excess death toll per country during 2020–2021, defined as the
    deviation of observed all-cause mortality from a counterfactual baseline, and
    the undercount ratio relative to officially reported deaths.
  constraints: Baseline must account for both linear demographic trend and seasonal
    variation; data availability is heterogeneous (103 of 200+ countries); recent
    data are preliminary and subject to upward revision; confounders such as wars
    and heat waves must be explicitly identified and corrected; influenza suppression
    can cause downward bias in lockdown-heavy countries.
  objective: Produce a consistent, cross-country comparable estimate of excess mortality
    and undercount ratios, validated by self-consistency checks and correlation with
    reported deaths where available.
  regime: Global cross-country panel with heterogeneous temporal resolution, spanning
    2015–2021, where pre-pandemic baselines are estimated from 5 years of data and
    pandemic deviations are measured over 1–2 years.
  invariants: Early pre-outbreak 2020 data must match the 2015–2019 baseline (self-consistency
    check); the undercount ratio identity (excess / official) must hold; when a country
    revises its reporting definition to be more inclusive, the undercount ratio should
    converge toward 1.0.
failed_attempts:
- approach: EuroStat regional coverage (36 European countries only)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: EuroStat covered only 36 European countries, leaving the vast majority
    of the world's population unobserved and making systematic cross-country comparison
    impossible.
  span: s:010
- approach: Human Mortality Database STMF dataset (35 countries with complete vital
    registration)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The STMF dataset covered only 35 countries with complete high-quality
    vital registration, and combined with EuroStat still covered only 44 countries
    globally.
  span: s:010
- approach: UNDATA initiative for global mortality data
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: UNDATA updated very slowly, with January–June 2020 data available
    for only four countries, making timely pandemic-era comparison infeasible.
  span: s:011
- approach: EuroMOMO weekly excess mortality display for 23 European countries
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: EuroMOMO displayed weekly excess mortality for 23 European countries
    but did not provide access to the underlying data, preventing independent analysis
    or extension.
  span: s:011
- approach: Media-compiled excess mortality trackers (Financial Times, The Economist,
    New York Times)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Media datasets were infrequently updated and their future was unclear—the
    New York Times announced in early 2021 it would stop tracking excess deaths due
    to staffing changes, leaving no reliable open-source alternative.
  span: s:012
operator_interface:
  requires:
  - A noisy, biased, or incomplete reporting channel for the target quantity
  - A comprehensive all-cause aggregate signal that is immune to the reporting bias
  - Sufficient pre-event historical data (>=3 periods) to fit a stable baseline with
    trend and seasonality
  - A common temporal grid across units for cross-unit comparability
  produces:
  - A bias-corrected estimate of the true event count via counterfactual baseline
    subtraction
  - A per-unit undercount ratio quantifying the severity of reporting distortion
  - A normalized cross-unit comparable metric (absolute, per-capita, or percentage-of-baseline)
  conflicts_with:
  - When the all-cause aggregate is itself contaminated by a concurrent large-scale
    event (e.g., conflict, natural disaster) that is not separately identified and
    corrected
  - When pre-event historical data is too short or too noisy to establish a reliable
    baseline
  - When the target phenomenon causes a suppression of competing causes, leading to
    underestimation of the true event count
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a biased, incompletely-reported target signal with a comprehensive
    aggregate signal, then subtract a historically-fitted counterfactual baseline
    to recover the true deviation magnitude.

    '
  before_state: 'A target quantity observed through a noisy, biased, or incomplete
    reporting channel whose distortion varies across units (e.g., different testing
    policies, definitional thresholds, or infrastructure gaps), making direct cross-unit
    comparison invalid.

    '
  obstacle: 'The reporting channel systematically undercounts or misclassifies events
    due to heterogeneous thresholds, capacity constraints, or definitional differences
    across units, and no single pre-existing unbiased measurement exists for the target
    quantity.

    '
  transformation: '(1) Substitute the biased target signal with a comprehensive all-cause
    aggregate that is immune to the specific reporting bias. (2) Fit a baseline model
    (linear trend + seasonal harmonics) on pre-event historical data for each unit
    independently. (3) Compute the deviation of observed aggregate from the fitted
    baseline as the bias-corrected estimate. (4) Optionally compute a ratio of corrected
    estimate to originally-reported count to quantify reporting distortion severity.

    '
  invariant_exploited: 'Additive decomposition: the all-cause aggregate equals baseline
    (non-event) mortality plus event-attributable mortality plus confounders; the
    baseline is stable under the null hypothesis of no event, so the residual isolates
    the event signal regardless of how the event was (mis)classified in the biased
    channel.

    '
  cost_paid: 'Requires >=3–5 years of pre-event historical data per unit to fit trend
    and seasonality; confounding concurrent events must be identified and corrected
    separately; suppression of competing causes (e.g., reduced non-event mortality
    during interventions) biases the estimate downward; data availability is limited
    to units with reliable vital registration or equivalent aggregate reporting.

    '
  preconditions:
  - A comprehensive all-cause aggregate signal exists and is reported with sufficient
    temporal resolution (weekly or monthly)
  - Pre-event historical data spans enough cycles (>=3) to identify both trend and
    seasonal components
  - The reporting bias affects only the target-specific channel, not the all-cause
    aggregate
  - Concurrent large-scale confounding events are either absent or separately identifiable
    for correction
  failure_modes:
  - If a concurrent large-scale event inflates the all-cause aggregate and is not
    corrected, the deviation is overestimated (confounding contamination)
  - If the event suppresses competing causes (e.g., lockdowns reduce non-event mortality),
    the deviation underestimates the true event count (suppression bias)
  - If pre-event data is too short, noisy, or structurally unstable, the fitted baseline
    is unreliable and the deviation estimate has high variance
  - If the all-cause aggregate itself suffers from reporting gaps or delays, the bias-corrected
    estimate inherits those gaps
sources:
- id: PMC-8331176
  title: Tracking excess mortality across countries during the COVID-19 pandemic with
    the World Mortality Dataset
  url: https://doi.org/10.7554/elife.69336
solves:
- P-tracking-excess-mortality-across-countries-during-the-co
uses:
- temporal-baseline-counterfactual-estimation
- all-cause-aggregate-signal-substitution
- ratio-based-undercount-quantification
breaks_obstacle:
- biased-or-incomplete-reporting-channel
- fragmented-non-unified-data-sources
depends_on:
- id: W2097673562
  span: s:010
- id: W1993405207
  span: s:010
- id: ARXIV-1809.07766
  span: s:010
- id: W2143288831
  span: s:010
combines_with: []
provenance:
  memory_snapshot_sha: a9b37a1c2c03
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 61.66
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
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
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Excess mortality—defined as the increase in all-cause mortality relative to expected mortality based on historic trends—provides a far more objective indicator of a pandemic's true death toll than officially reported case or death counts, which are heavily distorted by testing capacity and reporting policy differences across countries [s:002][s:007].
- **The Trick:** Build a comprehensive, regularly-updated global dataset of all-cause mortality from 103 countries, then compute a country-specific baseline from 2015–2019 data (accounting for linear trend and seasonal variation) and measure the deviation of actual 2020–2021 mortality from that baseline [s:013][s:017].
- **Counterfactual:** Without this approach, the true death toll would remain obscured: official counts reported 4.2 million SARS-CoV-2 deaths globally by July 2021, but excess mortality analysis revealed at least 1.4 times more deaths in several countries, adding over 1 million extra deaths, with the actual number likely much higher because data from more than 100 countries were unavailable [s:003][s:006].

## 1. What Was the Problem?

Comparing the impact of the pandemic across countries or over time was fundamentally difficult because reported case and death numbers were strongly affected by limited testing availability and by different definitions of "COVID-19 death" used by different countries—some counting only PCR-confirmed deaths, others including suspected cases [s:007]. There was no single global, frequently updated repository of all-cause mortality data across countries, despite excess mortality being widely considered the most objective possible indicator of the true death toll [s:002][s:009]. Existing data sources were fragmented: EuroStat covered 36 European countries, the Human Mortality Database's STMF dataset covered 35 countries with complete high-quality vital registration, and together they covered only 44 countries [s:010]. The UNDATA initiative updated very slowly, with January–June 2020 data available for only four countries [s:011]. Media-compiled datasets were infrequently updated, and some, like the New York Times tracker, were discontinued entirely [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was data infrastructure, not methodology. Excess mortality had been used for centuries—from the Great Plague of London in 1665 through the 1918, 1957, 1968, and 2009 influenza pandemics, and even Hurricane Maria in Puerto Rico in 2016—but no comprehensive, regularly-updated global dataset existed [s:008]. Existing institutional efforts were either regionally limited (EuroStat: 36 European countries; STMF: 35 countries with complete vital registration only) or too slow to update (UNDATA had January–June 2020 data for only four countries) [s:010][s:011]. The EuroMOMO project displayed weekly excess mortality for 23 European countries but did not give access to the underlying data [s:011]. Media outlets like the Financial Times, The Economist, and the New York Times compiled their own datasets, but these were infrequently updated and their future was unclear—the New York Times announced in early 2021 it would stop tracking excess deaths due to staffing changes [s:012]. Without a unified, openly available, frequently updated dataset spanning enough countries, systematic cross-country comparison of excess mortality was impossible.

## 3. What Solution Worked

Karlinsky and Kobak built the World Mortality Dataset, collecting all-cause mortality data from 103 countries and territories from 2015 onward, including 50 countries with weekly data, 51 with monthly data, and two with quarterly data [s:015]. The dataset built upon EuroStat and STMF, adding 59 additional countries—many more than any previous media or academic effort—and was openly available and updated almost daily [s:013]. For each country, they predicted baseline mortality in 2020 based on 2015–2019 data, accounting for linear trend and seasonal variation, then computed excess mortality as the difference between actual 2020–2021 all-cause mortality and the baseline [s:017]. The analysis found statistically significant positive excess mortality in 69 out of 103 countries, negative and significant in seven countries, and not significantly different from zero in 25 countries [s:017]. The dataset was incorporated into excess mortality trackers by Our World in Data, The Economist, and the Financial Times [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Collect all-cause mortality data** from 103 countries from 2015 onward, sourcing from National Statistics Offices and building on EuroStat and STMF datasets, adding 59 additional countries beyond those covered by prior efforts [s:015][s:013].
2. **Predict baseline mortality** for each country using 2015–2019 data, accounting for both linear trend and seasonal variation, to establish what mortality would look like without a pandemic event [s:017].
3. **Compute excess mortality** as the difference between actual 2020–2021 all-cause mortality and the predicted baseline, then compute total excess from March 2020 onward for each country [s:017].
4. **Normalize by multiple metrics:** absolute numbers, per 100,000 population, and as a percentage of annual baseline mortality (P-score) to account for population size and age structure differences [s:026][s:027].
5. **Compute undercount ratios** by dividing excess mortality by officially reported COVID-19 death counts, revealing that many countries underreported by factors of 1.4× to over 100× (e.g., Tajikistan: 100, Nicaragua: 51, Uzbekistan: 31) [s:029][s:033].
6. **Validate self-consistency** by confirming that early pre-outbreak 2020 data matched the baseline from historic 2015–2019 data, indicating estimates were not inflated [s:034].
7. **Account for confounders** explicitly: the Nagorno-Karabakh war (Armenia and Azerbaijan downwards corrected by 4,000) and the August 2020 European heat wave were identified and corrected [s:040][s:023].

## 5. Concrete Walkthrough / Core Equation

The core computation is straightforward: excess mortality = actual observed deaths − baseline predicted deaths, where the baseline is fitted from pre-pandemic data. The undercount ratio is simply excess deaths divided by officially reported deaths. Let's verify these identities with a toy example using fixed numbers inspired by the paper's reported values for Peru, which had an undercount ratio of 2.7 before its reporting revision [s:029].

```python
# [d:toy_check]
import numpy as np

# Toy example: Peru-like scenario from the paper
# Peru had undercount ratio ~2.7 before revision [s:029]
official_covid_deaths = 140000  # hypothetical official count
undercount_ratio = 2.7
excess_mortality = official_covid_deaths * undercount_ratio  # ~378,000

# Verify: undercount_ratio = excess_mortality / official_covid_deaths
assert np.isclose(excess_mortality / official_covid_deaths, undercount_ratio), \
    "Undercount ratio identity failed"

# After Peru revised its reporting, ratio dropped to 1.0 [s:029]
revised_official = 378000
revised_ratio = excess_mortality / revised_official
assert np.isclose(revised_ratio, 1.0), "Revised ratio should be 1.0"

# Baseline computation: excess = actual - baseline
baseline_mortality = 100000  # expected deaths from 2015-2019 trend
actual_mortality = 478000    # observed deaths in 2020-2021
computed_excess = actual_mortality - baseline_mortality
assert np.isclose(computed_excess, 378000), "Excess = actual - baseline failed"

# P-score: excess as percentage of baseline annual mortality
p_score = (computed_excess / baseline_mortality) * 100
assert np.isclose(p_score, 378.0), "P-score computation failed"
```

The three identities verified are: (1) undercount ratio = excess / official, (2) excess = actual − baseline, and (3) P-score = (excess / baseline) × 100 [d:toy_check].

## 6. Verification & Where It Breaks

The dataset's self-consistency was validated by confirming that early pre-outbreak 2020 data for all countries matched the baseline obtained from historic 2015–2019 data, indicating the excess mortality estimates were not artificially inflated [s:034]. The undercount ratio interpretation was validated through high correlations between weekly reported and weekly excess deaths—for example, in Mexico (undercount ratio 2.1) and South Africa (undercount ratio 2.7), correlations were very high, suggesting excess mortality during a pandemic outbreak can be fully explained by SARS-CoV-2 mortality even when strongly underreported [s:029]. Peru provided a natural experiment: when it revised its definition of reported "COVID deaths" to be more inclusive, the undercount ratio dropped from 2.7 to 1.0 and correlation increased, confirming that ratios above 1.0 primarily arise from undercounting [s:029]. However, the estimates have important limitations: recent 2020–2021 data are often preliminary and subject to upwards revisions, meaning some estimates may be underestimations [s:034]. The influenza suppression effect (factor C) means that in countries with stringent lockdowns, excess mortality may underestimate true SARS-CoV-2 deaths because non-COVID mortality decreased by 3–6% of annual baseline [s:038][s:041]. The method also cannot capture data from countries not included in the dataset—more than 100 countries were unavailable—so the true global toll is likely much higher than reported [s:006].
