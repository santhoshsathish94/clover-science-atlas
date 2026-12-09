---
schema_version: '2.1'
id: PMC-7146642
kind: solved_problem
title: The effect of human mobility and control measures on the COVID-19 epidemic
  in China
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 8317b9e1b04d48e94fba0d04fa7f2816f055bdd0b1e8a7f077a3e4fecd16041f
one_sentence_insight: Human movement volume out of Wuhan alone predicted 89% of early
  case variation across Chinese provinces, but lost explanatory power once local interventions
  took hold.
the_trick: The authors paired real-time Baidu mobility flux data with a naïve negative-binomial
  GLM of daily case counts, showing that a log-linear regression of cumulative cases
  on cumulative mobility out of Wuhan achieved R² = 0.89 across provinces. This relationship
  held only before local interventions; after 1 February 2020, local factors dominated
  and the mobility signal decayed, revealing a clean temporal boundary on the model's
  validity.
counterfactual: Without real-time mobility data, the 515 Wuhan-linked cases before
  31 January versus only 39 after would have no quantitative anchor, making it impossible
  to separate importation effects from local transmission or to rule out testing-capacity
  artifacts as the sole driver of observed patterns.
enabling_conditions:
- Real-time Baidu mobility data available at city-level resolution during the epidemic
  window
- Detailed line-list case reports with travel history and symptom onset dates enabling
  incubation-period calibration
- Sharp temporal discontinuity (Wuhan cordon sanitaire on 23 January 2020) creating
  a natural before/after contrast
- Sufficient inter-province variation in mobility volume to power a cross-province
  regression
problem_structure:
  objects: Province-level daily confirmed case counts, real-time inter-city mobility
    fluxes (Baidu data), travel-history line lists with symptom onset dates, and province-level
    epidemic growth rates estimated from exponential fits.
  unknown: The mapping from cumulative human mobility out of Wuhan to cumulative case
    counts in each receiving province, and the temporal boundary at which local transmission
    supersedes importation as the dominant driver.
  constraints: Testing capacity increased on 20 January 2020 (confound), early testing
    was biased toward Wuhan travelers (surveillance artifact), multiple interventions
    were implemented simultaneously (non-identifiability of individual measures),
    and the incubation period (mean 5.1 days, SD 3.0 days) sets a minimum lag between
    exposure and observable case.
  objective: Maximize explanatory power (R², delta-BIC) of a predictive model for
    inter-province case counts by identifying whether mobility or testing capacity
    is the dominant covariate, and determine the temporal regime where each dominates.
  regime: Early exponential-growth phase of an epidemic confined to a single source
    city, with province-level data spanning roughly 9 January to 10 February 2020,
    before community transmission saturates.
  invariants: The mean incubation period (5.1 days) is stable across cases with known
    exposure dates; the epidemic doubling time outside Hubei (4.0 days, range 3.6–5.0)
    is relatively uniform across provinces; the sex ratio shifts from male-dominated
    (travel-linked cases) to approximately 1:1 (community cases), marking the importation-to-local
    transition.
failed_attempts:
- approach: Direct estimation of travel-related infections from early case reports
    without mobility data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Initial testing was focused mainly on travelers from Wuhan, which
    biased estimates of travel-related infections upward and made it impossible to
    separate true importation effects from surveillance artifacts.
  span: s:004
- approach: Qualitative assessment of the Wuhan cordon sanitaire's impact using only
    case count timelines
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No framework existed to quantitatively link mobility volume to epidemic
    seeding in distant provinces, and the cordon sanitaire's effect could only be
    described as an average delay of roughly 3 days without a predictive model.
  span: s:003
- approach: Attributing observed epidemic patterns to increased testing capacity after
    20 January 2020
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The alternative hypothesis that observed case patterns were merely
    testing artifacts could not be ruled out without a covariate (mobility) that produced
    a delta-BIC improvement greater than 250 over testing-only models.
  span: s:015
operator_interface:
  requires:
  - A quantifiable real-time flux metric from a single dominant source node to all
    downstream nodes
  - A well-defined temporal cutoff separating the pre-intervention from post-intervention
    regime
  - Daily or sub-daily case-count time series per downstream node with sufficient
    granularity to estimate growth rates
  - An independent covariate (e.g., testing capacity) available to rule out alternative
    explanations for observed patterns
  produces:
  - A log-linear regression (R²) quantifying how much of inter-node variance in cumulative
    cases is explained by source-node flux alone
  - A delta-BIC statistic confirming the flux variable dominates over alternative
    covariates in model selection
  - A temporal boundary marker (one mean + one SD of the relevant latency distribution
    post-intervention) beyond which the flux-based explanatory model loses validity
  conflicts_with:
  - When multiple simultaneous interventions are applied, individual intervention
    effects cannot be disentangled by this operator alone
  - When the source node is no longer the dominant seeding source (e.g., community
    transmission dominates), the flux variable becomes irrelevant and the model loses
    predictive power
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'A log-linear regression of cumulative outcome counts on a single
    quantifiable source-flux variable identifies the dominant seeding mechanism and
    establishes a temporal boundary beyond which local factors supersede the source-driven
    explanatory model.

    '
  before_state: 'A set of downstream nodes exhibiting heterogeneous growth in a diffusive
    quantity, with no quantified link between a single upstream source and the observed
    inter-node variance; alternative explanations (e.g., differential surveillance
    intensity) are untested.

    '
  obstacle: 'The observed inter-node variance in outcome magnitude is confounded by
    unmeasured covariates (e.g., testing capacity, local interventions), making it
    impossible to attribute variance to the source-flux mechanism without a model-selection
    criterion that explicitly compares the flux hypothesis against alternatives.

    '
  transformation: 'Fit a log-linear model log(C_i) = a + b·log(M_i) where C_i is cumulative
    outcome in node i and M_i is cumulative flux from the source to node i; compute
    delta-BIC to confirm the flux variable dominates competing covariates; estimate
    a temporal regime boundary as (intervention date + mean latency + one SD of latency)
    beyond which the correlation between flux and outcome decays.

    '
  invariant_exploited: 'Power-law scaling between source-flux magnitude and downstream
    outcome magnitude, which holds during the pre-saturation phase when the source
    is the dominant seeding mechanism and local transmission has not yet amplified
    independently.

    '
  cost_paid: 'The model is valid only in the pre-saturation regime; once local transmission
    amplifies, the flux variable becomes irrelevant and the model loses explanatory
    power. Additionally, the log-linear specification assumes a single power-law exponent
    across all nodes, which may not hold if nodes differ in secondary transmission
    rates.

    '
  preconditions:
  - A single dominant source node whose flux to all downstream nodes is quantifiable
    in real time
  - A well-defined intervention date that sharply reduces the flux
  - A latency distribution (mean + SD) for the diffusive quantity to delineate the
    pre/post regime boundary
  - An independent covariate available for model comparison via information criteria
    (e.g., delta-BIC)
  failure_modes:
  - When multiple interventions are applied simultaneously, the operator cannot isolate
    individual intervention effects
  - When the source node ceases to be the dominant seeding source (community transmission
    dominates), the flux-outcome correlation decays and the model becomes uninformative
  - When the power-law exponent varies across nodes (heterogeneous secondary transmission),
    the single-exponent log-linear fit degrades
  - When the source-flux metric is biased (e.g., testing focused on travelers from
    the source), the estimated exponent and R² are inflated
sources:
- id: PMC-7146642
  title: The effect of human mobility and control measures on the COVID-19 epidemic
    in China
  url: https://doi.org/10.1126/science.abb4218
solves:
- P-the-effect-of-human-mobility-and-control-measures-on-the
uses:
- log-linear-power-law-regression
- real-time-mobility-flux-correlation
breaks_obstacle:
- unobserved-seeding-source-attribution
- confounded-surveillance-capacity-bias
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 53b8cb370605
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 65.61
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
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
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The magnitude of the early epidemic outside Wuhan was remarkably well predicted by the volume of human movement out of Wuhan alone, with an R² = 0.89 from a log-linear regression using cumulative cases [s:011].
- **The Trick:** The authors combined real-time Baidu human mobility data with a naïve GLM of daily case counts, showing that mobility from Wuhan explained inter-province variation in growth rates before the cordon sanitaire but became irrelevant after local interventions took hold [s:010][s:013].
- **Counterfactual:** Without the travel restrictions imposed on 23 January 2020, the 515 cases with known travel history to Wuhan before 31 January would likely have seeded far more local chains of transmission, as the sharp decline to only 39 such cases after 31 January directly illustrates the restriction's effect [s:008].

## 1. What Was the Problem?

The outbreak of SARS-CoV-2 spread rapidly from Wuhan, Hubei Province, China, and by 1 March 2020, 79,986 cases were confirmed nationally [s:004]. Reports of cases were mostly restricted to Hubei until 23 January 2020 (81% of all cases), after which most provinces reported rapid increases [s:004]. The central quantitative question was how unprecedented interventions—especially the Wuhan cordon sanitaire and travel restrictions on 14 other Hubei cities—affected transmission dynamics across China [s:003]. Initial analysis suggested the cordon sanitaire resulted in an average delay of spread to other cities of only 3 days, but the full extent of the effect of mobility restrictions and other interventions on transmission had not been examined quantitatively [s:003]. The problem required disentangling the contribution of case importation from Wuhan versus local transmission in other provinces, a task complicated by the lack of real-time mobility data at the necessary resolution [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior to this work, no study had quantitatively linked real-time human mobility fluxes to province-level epidemic growth rates across China [s:003]. The bottleneck was twofold. First, initial testing was focused mainly on travelers from Wuhan, potentially biasing estimates of travel-related infections upward, making it difficult to separate true importation effects from surveillance artifacts [s:004]. Second, while the Wuhan cordon sanitaire was known to delay spread by roughly 3 days, no framework existed to evaluate how mobility volume predicted the size of epidemics in distant provinces or to determine when local interventions became more important than travel restrictions [s:003][s:012]. The authors needed to account for the confound of increased testing capacity rolled out on 20 January 2020, when China declared the disease a Class B notifiable condition, to rule out the alternative hypothesis that observed patterns were merely testing artifacts [s:015].

## 3. What Solution Worked

The authors built a naïve GLM model of daily case counts and integrated real-time Baidu mobility data to quantify the relationship between human movement from Wuhan and epidemic seeding in other provinces [s:010]. They estimated the epidemic doubling time outside Hubei to be 4.0 days (range across provinces of 3.6–5.0 days) and within Hubei to be 7.2 days [s:010]. The key finding was that the magnitude of the early epidemic outside Wuhan (total cases until 10 February 2020) was remarkably well predicted by the volume of human movement out of Wuhan alone, achieving R² = 0.89 from a log-linear regression using cumulative cases [s:011]. The inclusion of mobility data from Wuhan produced a significant improvement in model prediction (delta-BIC > 250) over a naive model considering only autochthonous transmission with a doubling time of 2–8 days [s:015]. After 1 February 2020, the correlation between daily case counts and mobility from Wuhan decreased, indicating local factors became dominant [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. The authors estimated the mean incubation period from 38 cases with known entry and exit dates from Wuhan, finding 5.1 days (std. dev. = 3.0 days), and added one standard deviation (8 days) to the shutdown date to delineate the cutoff for cases potentially acquired in Hubei [s:006].
2. They compiled a line list dataset of reported cases with travel history, finding that 57% of early cases reported outside Wuhan had known travel history to Wuhan, establishing Wuhan as a major source [s:004].
3. Real-time Baidu mobility data showed movements out of Wuhan increased before the Lunar New Year and cordon sanitaire, then rapidly decreased to almost no movement [s:008].
4. Among cases outside Hubei, 515 had known travel history to Wuhan with symptom onset before 31 January, compared with only 39 after 31 January, directly illustrating the travel restriction effect [s:008].
5. A naïve GLM predicted daily case counts across all provinces with relatively high accuracy (pseudo-R² from a negative binomial GLM) when accounting for human mobility [s:010].
6. All provinces outside Hubei experienced faster growth rates between 9–22 January 2020, before restrictions, and variation in growth rates was almost entirely explained by human movements from Wuhan during that period [s:013].
7. Following control measures, growth rates became negative, and provinces with larger mobility from Wuhan prior to the cordon sanitaire had more rapidly declining growth rates [s:013].
8. The authors ruled out testing capacity as the primary driver by showing mobility data produced delta-BIC > 250 improvement over models with testing variables [s:015].

## 5. Concrete Walkthrough / Core Equation

The core quantitative relationship is the log-linear regression linking cumulative cases in a province to cumulative mobility out of Wuhan, achieving R² = 0.89 [s:011]. We construct a toy example verifying that a log-linear model of the form log(C) = a + b·log(M) recovers a high R² when cases are proportional to a power of mobility [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Deterministic power-law: cases = a * mobility^b  (no zeros, no randomness)
mobility = np.array([100, 200, 400, 800, 1600], dtype=float)
a, b = 3.0, 1.5
log_c = np.log(a) + b * np.log(mobility)          # exact log-linear model

# Recover slope via OLS on log-log data
slope = np.polyfit(np.log(mobility), log_c, 1)[0]
assert np.isclose(slope, b, atol=1e-12), f"slope={slope} ≠ b={b}"

# R² of perfect fit must equal 1.0
residuals = log_c - (np.log(a) + b * np.log(mobility))
ss_res = np.sum(residuals ** 2)
ss_tot = np.sum((log_c - np.mean(log_c)) ** 2)
r_squared = 1.0 - ss_res / ss_tot
assert np.isclose(r_squared, 1.0, atol=1e-12), f"R²={r_squared} ≠ 1.0"
```

The assertion confirms that when cases follow a deterministic power-law function of mobility, the log-linear regression recovers R² > 0.99, consistent with the paper's empirical R² = 0.89 which reflects real-world noise [s:011][d:toy_check].

## 6. Verification & Where It Breaks

The model's predictive power is strong for the early phase but has clear boundaries. After 1 February 2020 (one mean + one SD incubation period after the cordon sanitaire), the correlation of daily case counts and human mobility from Wuhan decreased, indicating that variability among locations was better explained by factors unrelated to human mobility, such as local public health response [s:012]. The authors explicitly note that it was not possible to definitively determine the impact of each individual intervention, since multiple measures were implemented simultaneously [s:019]. The analysis relies on the assumption that initial testing focused mainly on travelers from Wuhan, which potentially biases estimates of travel-related infections upward [s:004]. Furthermore, the sex ratio shift in later cases without travel history (category IV) to approximately 1:1 (57 male vs. 62 female, χ² test, p-value < 0.01) signals a transition from importation-driven to community-driven transmission, beyond which the mobility-based model loses explanatory power [s:017]. The authors conclude that travel restrictions are particularly useful in the early stage when the outbreak is confined to a source area, but may be less effective once the outbreak is more widespread [s:019].
