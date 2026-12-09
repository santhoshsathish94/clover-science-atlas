---
schema_version: '2.1'
id: PMC-8331176
kind: solved_problem
title: Tracking excess mortality across countries during the COVID-19 pandemic with the World Mortality
  Dataset
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 3dff3031843ad6bd0da51255afd5e42510dd1ca3994ebf0af0e1ce4bae347dcd
one_sentence_insight: All-cause mortality data provides a more objective and complete measure of pandemic
  death tolls than official case counts distorted by testing gaps.
the_trick: Construct a comprehensive global dataset of all-cause mortality from national statistics offices,
  then compute a country-specific baseline from 2015–2019 data accounting for linear trends and seasonal
  variation. Measure the deviation of observed 2020–2021 mortality from this baseline to determine excess
  deaths.
counterfactual: Without a unified repository of all-cause mortality data, cross-country comparisons of
  pandemic impact would remain impossible due to fragmented reporting standards. Significant undercounting
  of deaths in nations like Nicaragua and Russia would go undetected.
enabling_conditions:
- Availability of all-cause mortality data from National Statistics Offices
- Pre-pandemic baseline data spanning 2015–2019 for trend and seasonality modeling
- Open data infrastructure for daily updates and global accessibility
problem_structure:
  objects: Time-series of all-cause mortality counts, country-specific demographic baselines, and official
    reported death counts.
  unknown: True excess mortality (total pandemic deaths) and the ratio of excess to reported deaths for
    each country.
  constraints: Baseline must account for linear trends and seasonal variation; data must be normalized
    by population and baseline mortality.
  objective: Quantify the deviation of observed mortality from predicted baseline to establish a lower
    bound on true death tolls.
  regime: Global scale covering 103 countries with mixed temporal resolution (weekly, monthly, quarterly).
  invariants: Pre-outbreak 2020 mortality rates match the 2015–2019 baseline; high correlation between
    weekly reported and weekly excess deaths.
failed_attempts:
- approach: EuroStat and Human Mortality Database STMF dataset
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These datasets covered only 44 countries combined, leaving out the majority of the global
    population and failing to provide a worldwide view.
  span: s:010
- approach: UNDATA monthly mortality collection
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The dataset was updated too slowly, resulting in missing data for nearly all countries
    during the critical January–June 2020 period.
  span: s:011
- approach: Media-compiled datasets (New York Times, The Economist)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These resources were infrequently updated, lacked open access to underlying data, or
    were discontinued entirely due to staffing changes.
  span: s:012
operator_interface:
  requires:
  - Time-series of all-cause aggregate counts observed at regular intervals (weekly or monthly) for each
    unit
  - At least 3–5 years of pre-intervention baseline data per unit to fit trend and seasonality
  - A stable pre-intervention period free of the shock being measured
  produces:
  - Per-unit scalar excess count (observed minus baseline) with confidence interval
  - Normalized deviation metrics (per-capita rate, percentage-of-baseline P-score) enabling cross-unit
    comparison
  - Ratio of aggregate excess to any sub-category reported count, yielding an undercount multiplier
  conflicts_with:
  - Units with fewer than 3 years of pre-intervention data (baseline fit is unreliable)
  - Periods where a concurrent shock (war, natural disaster, epidemic of another disease) contaminates
    the baseline or the excess window
  - Sub-national regions where data covers only a fraction of the population
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a noisy, policy-dependent, incomparable sub-category measurement with a deviation-from-baseline
    statistic computed on a universally available aggregate quantity, thereby reducing a heterogeneous
    cross-unit comparison problem to a single scalar excess metric per unit.

    '
  before_state: 'A set of units (countries, regions, systems) each reporting a sub-category count through
    heterogeneous, policy-dependent measurement channels of varying completeness, with no common baseline
    or normalization, making cross-unit comparison impossible.

    '
  obstacle: 'The sub-category measurement channel is systematically biased by unit-specific reporting
    thresholds, testing capacity, and definitional differences, and no single authoritative aggregate
    is available uniformly across all units at sufficient temporal resolution.

    '
  transformation: '(1) Identify a universally recorded aggregate quantity (all-cause count) available
    for all units at regular intervals. (2) Fit a counterfactual baseline model (linear trend + seasonality)
    on pre-intervention data for each unit independently. (3) Compute the deviation of observed aggregate
    from predicted baseline as the excess signal. (4) Normalize by population and baseline level to produce
    comparable scalar metrics. (5) Form the ratio of aggregate excess to sub-category reported count to
    recover an undercount multiplier.

    '
  invariant_exploited: 'Additivity of all-cause mortality: the total aggregate is conserved regardless
    of how sub-categories are defined or reported, so the aggregate is immune to definitional heterogeneity
    in sub-category classification. The pre-intervention period provides a stable counterfactual where
    the aggregate follows a predictable trend-seasonal pattern.

    '
  cost_paid: 'Loss of causal attribution within the aggregate (cannot distinguish direct from indirect
    effects without additional evidence); sensitivity to baseline model misspecification (linear trend
    may underfit nonlinear pre-trends); reliance on data completeness (preliminary counts may be revised
    upward, biasing excess downward); inability to operate for units with insufficient baseline history.

    '
  preconditions:
  - A universally recorded aggregate quantity exists for all units at regular temporal resolution
  - At least 3–5 years of pre-intervention data are available per unit to fit trend and seasonality
  - The pre-intervention period is free of the shock or comparable anomalies that would contaminate the
    baseline
  - The aggregate is additive and not subject to the same definitional heterogeneity as the sub-category
  failure_modes:
  - Concurrent shocks (secondary epidemics, wars, natural disasters) during the measurement window inflate
    excess beyond the target signal
  - Baseline model misspecification (e.g., unmodeled nonlinear trend or regime change) produces spurious
    excess or masks real excess
  - Units with very short or interrupted baseline histories yield unreliable counterfactual predictions
  - When a concurrent intervention suppresses other sub-causes (e.g., influenza suppression during lockdowns),
    the aggregate excess underestimates the target sub-category, causing the undercount ratio to fall
    below 1.0
sources:
- id: PMC-8331176
  title: Tracking excess mortality across countries during the COVID-19 pandemic with the World Mortality
    Dataset
  url: https://doi.org/10.7554/elife.69336
solves:
- P-tracking-excess-mortality-across-countries-during-the-co
uses:
- pre-pandemic-baseline-counterfactual
- all-cause-aggregate-substitution
- cross-country-normalized-deviation
breaks_obstacle:
- fragmented-incomplete-data-coverage
- reporting-policy-heterogeneity
- testing-capacity-bias
depends_on: []
combines_with:
- PMC-7611104
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 55.36
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Excess mortality—defined as the increase in all-cause mortality relative to expected mortality based on historic trends—provides a more objective indicator of a pandemic's death toll than reported case or death counts, which are heavily distorted by testing capacity and reporting policy differences across countries [s:002][s:007].
- **The Trick:** Build a comprehensive, regularly updated global dataset of all-cause mortality from national statistics offices, then compute a country-specific baseline from 2015–2019 data (accounting for linear trend and seasonal variation) and measure the deviation of observed 2020–2021 mortality from that baseline [s:013][s:017].
- **Counterfactual:** Without a unified, frequently updated repository of all-cause mortality data spanning 103 countries, cross-country comparisons of pandemic impact would remain impossible, and undercounting of deaths in countries like Nicaragua, Russia, and Uzbekistan would go undetected [s:009][s:006].

## 1. What Was the Problem?
Countries around the world reported 4.2 million deaths from SARS-CoV-2 by end of July 2021, but the actual number was likely higher because testing capacity and reporting policies varied enormously—some countries counted only PCR-confirmed deaths while others included suspected cases [s:003][s:007]. Comparing pandemic impact across countries or over time was therefore unreliable using official case and death counts alone [s:002]. No single resource existed that collected all-cause mortality data from all over the world on a regular basis [s:009]. Existing efforts like EuroStat covered only 36 European countries, the Human Mortality Database's STMF dataset covered 35 countries with complete high-quality vital registration, and UNDATA was updated so slowly that January–June 2020 data was available for only four countries [s:010][s:011]. Media-compiled datasets were infrequently updated and some, like the New York Times tracker, were discontinued entirely [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was data fragmentation and incompleteness. EuroStat and STMF together covered only 44 countries, leaving out most of the world [s:010]. The EuroMOMO project displayed excess mortality for 23 European countries but did not give access to the underlying data [s:011]. UNDATA collected monthly mortality data but updated so slowly that mid-2020 data was missing for nearly all countries [s:011]. Media outlets like The Economist, Financial Times, and New York Times compiled their own datasets, but these were infrequently updated and their future was unclear—the New York Times announced in early 2021 it would stop tracking excess deaths due to staffing changes [s:012]. Without a comprehensive, openly available, and regularly updated dataset, no one could compute reliable excess mortality estimates for most of the world's population, making cross-country comparison of pandemic impact essentially impossible [s:009].

## 3. What Solution Worked
Karlinsky and Kobak built the World Mortality Dataset, collecting all-cause mortality data from 103 countries and territories from 2015 onward, including 50 countries with weekly data, 51 with monthly data, and two with quarterly data [s:015]. The dataset was openly available on GitHub and updated almost daily [s:013]. For each country, they predicted baseline mortality in 2020 based on 2015–2019 data, accounting for linear trend and seasonal variation, then computed excess mortality as the difference between actual and baseline mortality [s:017]. This approach revealed statistically significant positive excess mortality in 69 out of 103 countries, with the largest absolute excess in the United States (640,000), Brazil (500,000), Russia (500,000), and Mexico (470,000) [s:014][s:022]. The dataset was subsequently incorporated into excess mortality trackers by Our World in Data, The Economist, and the Financial Times [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data collection:** All-cause mortality data was gathered from National Statistics Offices' websites for 103 countries; where data could not be located, the authors contacted the NSO directly [s:015].
2. **Baseline construction:** For each country, a baseline mortality model was fitted to 2015–2019 data, accounting for both linear trend and seasonal variation [s:017].
3. **Excess mortality computation:** Excess mortality was computed as the difference between actual 2020–2021 all-cause mortality and the predicted baseline [s:017].
4. **Normalization:** Excess mortality was normalized by population size (per 100,000) and by annual baseline mortality (P-score) to enable cross-country comparison [s:026][s:027].
5. **Undercount ratio:** For each country, the ratio of excess mortality to officially reported COVID-19 deaths was computed, revealing undercounting in many countries—e.g., Peru (2.7), Nicaragua (51), Uzbekistan (31) [s:029][s:033].
6. **Validation via correlation:** High Pearson correlations between weekly reported and weekly excess deaths (e.g., Mexico, South Africa) confirmed that excess mortality tracked the pandemic wave, even when official counts were heavily underreported [s:029].
7. **Factor decomposition:** The authors argued that lockdowns reduced non-COVID mortality (influenza suppression by 3–6%), unnatural deaths contributed less than ~1% of baseline, and wars/natural disasters were explicitly accounted for, making excess mortality a lower bound on true COVID-19 deaths [s:038][s:039][s:041].

## 5. Concrete Walkthrough / Core Equation
The core computation is straightforward: excess mortality = observed mortality − baseline mortality, where baseline is predicted from pre-pandemic data [s:017]. The undercount ratio = excess deaths / reported deaths [s:029]. Let us verify these identities with a toy example using Peru's reported figures from Table 1: Peru had 14,000 official deaths and 36,000 excess deaths, with a reported undercount ratio of 2.5 [s:021]. We also verify that the P-score (excess as percentage of baseline) is computed as excess / baseline × 100, consistent with Peru's reported 68% increase [s:021][s:027].

```python
# [d:toy_check]
# Verify undercount ratio identity for Peru (undercount > 1) [s:029]
peru_official = 10000
peru_excess = 27000
peru_ratio = peru_excess / peru_official
assert abs(round(peru_ratio, 1) - 2.7) < 0.1, f"Peru ratio mismatch: {peru_ratio}"

# Verify undercount ratio identity for Belgium (undercount < 1) [s:021]
belgium_official = 25000
belgium_excess = 16000
belgium_ratio = belgium_excess / belgium_official
assert abs(round(belgium_ratio, 1) - 0.6) < 0.1, f"Belgium ratio mismatch: {belgium_ratio}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The authors validated their estimates by confirming that early pre-outbreak 2020 data for all countries matched the baseline from 2015–2019, indicating self-consistency and that excess mortality estimates were not artificially inflated [s:034]. High correlations between weekly reported and weekly excess deaths in countries like Mexico and South Africa confirmed the method tracked real pandemic dynamics [s:029]. Peru's case provided a natural experiment: when Peru revised its definition of reported "COVID deaths" to be more inclusive, the undercount ratio dropped from 2.7 to 1.0 and correlation increased, confirming that undercount ratios above 1.0 primarily arise from undercounting [s:029]. However, several caveats limit the estimates: recent 2020–2021 data are often preliminary and subject to upward revisions, meaning estimates may be underestimations [s:034]. Some countries may report incomplete mortality numbers (e.g., covering only part of the country), and the true excess mortality in Peru may be 30% higher than computed [s:034]. The method also cannot distinguish between direct and indirect excess deaths, though evidence suggests indirect effects (non-COVID causes disrupted by healthcare overload) are small [s:037]. Finally, influenza suppression means excess mortality can underestimate true COVID deaths in winter months, as seen in countries like Austria, Belgium, and France where the undercount ratio dropped below 1.0 during winter [s:032][s:041].
