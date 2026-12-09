---
schema_version: '2.1'
id: W2134222252
kind: solved_problem
title: Job protection legislation and productivity growth in OECD countries
year: 2009
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f6b54a9d0293239918378f6d91d2dc7b5b65630393caf7d609fee266923ecc57
raw_observation:
  what_was_getting_in_the_way: Prior cross-country regressions of EPL on productivity were confounded
    by unobserved country-level factors — aggregate institutions, macro shocks, and policy bundles — that
    affect productivity in all industries simultaneously and cannot be separated from the EPL effect itself
    [s:004].
  what_changed: 'The authors exploited the fact that EPL binds more in some industries than others (those
    with high layoff propensity) and ran a difference-in-differences design: comparing TFP growth in EPL-binding
    vs. non-binding industries within the same country-year, using country-by-time dummies to absorb all
    aggregate confounders [s:009].'
  what_moved: A 1-point reduction in the EPLR index is associated with 0.32–0.37 percentage-point greater
    TFP growth in EPL-binding industries relative to other industries, with coefficients of −0.346** (qualitative,
    11-country) and −0.174*** (quantitative, 11-country) [s:041].
one_sentence_insight: Employment protection legislation depresses productivity growth specifically in
  industries where firms would otherwise rely on layoffs to adjust their workforce, not uniformly across
  the economy.
the_trick: Use industry-level layoff propensity (from US data) as a treatment-intensity classifier and
  country-by-time fixed effects to purge all aggregate confounders, isolating the within-country, cross-industry
  differential effect of EPL on TFP growth [s:028]. The key move is recognizing that EPL does not bind
  equally across industries — it bites hard where firms would frequently lay off workers and barely at
  all where they adjust through voluntary turnover — so the interaction of country-level EPL stringency
  with industry-level layoff propensity creates a natural experiment that aggregate approaches miss entirely.
counterfactual: Without the industry-difference-in-differences design, the negative EPL-productivity link
  would remain statistically invisible because aggregate cross-country regressions conflate EPL with every
  other unobserved country-level institution and macro condition [s:032]. Any estimated coefficient would
  simply reflect the bundle of all country-level confounders, and the direction of bias would be unclear.
enabling_conditions:
- Industry-level layoff propensity can be measured from US CPS data (2001–2003) where dismissal regulations
  are weak enough that layoff rates reflect technological and production characteristics rather than institutional
  constraints [s:035].
- UK layoff rates show a Spearman rank correlation of 0.8 with US rates across industries, confirming
  that layoff propensity is a robust industry characteristic rather than a US-specific artifact [s:036].
- Country-by-time fixed effects can absorb all aggregate confounders (macro shocks, institutional bundles,
  policy reforms) so identification comes purely from within-country, cross-industry variation [s:032].
- Industry-by-time fixed effects can absorb global demand shocks and industry-specific productivity frontier
  growth, preventing these from contaminating the EPL coefficient [s:030].
problem_structure:
  objects: Industry-level total factor productivity (TFP) growth rates indexed by industry j, country
    i, and time t; country-level EPL stringency index (EPLR); industry-level layoff propensity indicator
    (qualitative binary or continuous rate).
  unknown: The causal differential effect of EPL stringency on TFP growth in high-layoff-propensity industries
    relative to low-layoff-propensity industries, identified as the coefficient β on the interaction term
    EPLR × Layoff.
  constraints: EPL is endogenous to country-level unobservables (wage bargaining institutions, macro policy
    regimes, cultural attitudes) that also drive productivity [s:004]. Country-by-time dummies absorb
    all aggregate effects including the average effect of EPL and any unobserved country-level confounders
    [s:028]. Industry-by-time dummies absorb global demand dynamics and frontier productivity growth [s:030].
  objective: Identify and estimate the causal differential effect of employment protection legislation
    on productivity growth, isolating it from all aggregate country-level confounders via within-country,
    cross-industry variation.
  regime: Cross-country, cross-industry panel of OECD countries (11- and 16-country samples) over multi-year
    periods, with industry-level TFP data from the non-agricultural business sector excluding financial
    intermediation [s:037].
  invariants: Industry layoff propensity rankings are stable across countries (US-UK Spearman correlation
    of 0.8), reflecting deep technological and production characteristics rather than institutional variation
    [s:036]. The EPLR index captures only legislation, not collective agreements or judicial interpretation,
    reducing endogeneity risk since collective bargaining is more responsive to economic conditions than
    legislation [s:014].
failed_attempts:
- approach: Standard cross-country growth regressions treating EPL as a country-level variable and identifying
    its effect on aggregate productivity growth.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: EPL is bundled with every other country-level institution and policy — tax systems, product
    market regulation, wage bargaining structures, macroeconomic conditions — and all of these are unobserved
    or poorly measured, so any aggregate regression attributes to EPL whatever effect these confounders
    have, and the direction of bias is unclear [s:032].
  span: s:004
- approach: Semi-aggregate firm-level analyses (Autor et al. 2007) that still identified policy effects
    through cross-country and time-series variation only.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Despite using firm-level data, these analyses identified policy effects through cross-country
    and time-series variation only, leaving the same confounding problem intact — EPL remained entangled
    with all other country-level unobservables [s:008].
  span: s:008
operator_interface:
  requires:
  - A treatment variable that varies at the aggregate (group) level but binds with known intensity variation
    at a finer (sub-group) level within each aggregate unit
  - An exogenous, externally-sourced intensity classifier that is independent of the outcome and of unobserved
    group-level confounders
  - Sufficient within-group cross-sub-group variation in the treatment variable to identify the interaction
    coefficient
  produces:
  - A causal estimate of the treatment effect on the outcome, purged of all aggregate-level confounders,
    identified purely from within-group cross-sub-group differential variation
  conflicts_with:
  - When the treatment binds uniformly across all sub-groups (no intensity variation), the interaction
    term is unidentified
  - When the external intensity classifier is itself contaminated by the same institutional or macro factors
    that confound the aggregate treatment variable
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Interact a group-level treatment variable with an exogenous sub-group-level intensity
    classifier, then absorb all group-level confounders via group-by-time fixed effects, so the interaction
    coefficient identifies the treatment effect purely from within-group, cross-sub-group differential
    variation.

    '
  before_state: 'A treatment variable varies across aggregate units (e.g., countries) and an outcome varies
    across both aggregate and sub-group units (e.g., industries), but the treatment is bundled with unobserved
    aggregate-level factors that also drive the outcome, making the direct treatment–outcome relationship
    confounded.

    '
  obstacle: 'The treatment variable is endogenous to unobserved aggregate-level confounders (institutions,
    macro shocks, policy bundles) that simultaneously affect the outcome in all sub-groups, so standard
    aggregate regressions cannot separate the treatment effect from these confounders.

    '
  transformation: '(1) Classify each sub-group by an externally-sourced, treatment-independent intensity
    score reflecting how strongly the treatment binds in that sub-group. (2) Construct the interaction
    of the group-level treatment with the sub-group intensity indicator. (3) Include group-by-time fixed
    effects to absorb all aggregate-level confounders and sub-group-by-time fixed effects to absorb global
    sub-group trends. (4) Estimate the interaction coefficient, which identifies the differential treatment
    effect on the outcome in high-intensity vs. low-intensity sub-groups within the same aggregate unit
    and time period.

    '
  invariant_exploited: 'The treatment binds differentially across sub-groups (high vs. low intensity)
    while all aggregate-level confounders affect all sub-groups equally within a given aggregate unit
    and time period; therefore, the within-group cross-sub-group difference cancels every aggregate confounder,
    leaving only the treatment effect modulated by sub-group intensity.

    '
  cost_paid: 'Requires a credible external intensity classifier that is exogenous to the outcome and to
    aggregate confounders; the intensity measure may itself carry institutional noise (e.g., from the
    source country''s unique features), requiring robustness checks with alternative sources. The approach
    identifies only the differential effect, not the average treatment effect across all sub-groups, and
    cannot separate level effects from growth-rate effects.

    '
  preconditions:
  - The treatment varies at the aggregate level but has heterogeneous binding intensity across sub-groups
    within each aggregate unit
  - An exogenous sub-group-level intensity classifier exists that is uncorrelated with aggregate-level
    unobserved confounders
  - There is sufficient within-aggregate-unit, cross-sub-group variation in the treatment variable over
    time
  - Aggregate-level confounders are absorbed by group-by-time fixed effects (i.e., they do not vary at
    the sub-group level within a group-time cell)
  failure_modes:
  - If the treatment binds uniformly across all sub-groups (no intensity variation), the interaction term
    is collinear with group fixed effects and the coefficient is unidentified
  - If the external intensity classifier is itself contaminated by the same institutional or macro factors
    that confound the treatment–outcome relationship, the exclusion restriction fails
  - If aggregate-level confounders differentially affect sub-groups within the same aggregate unit and
    time period (e.g., sub-group-specific macro shocks), the group-by-time fixed effects do not fully
    absorb them, reintroducing bias
  - If the treatment intensity is endogenous to the outcome (e.g., sub-groups with declining productivity
    also have higher layoff propensity), the interaction coefficient is biased
sources:
- id: W2134222252
  title: Job protection legislation and productivity growth in OECD countries
  url: https://doi.org/10.1111/j.1468-0327.2009.00221.x
solves:
- P-job-protection-legislation-and-productivity-growth-in-oe
uses:
- cross-unit-differential-treatment-intensity
breaks_obstacle:
- aggregate-confounding-in-cross-unit-regression
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: eee500a0fbae
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 57.84
  clarity_editor:
    role: eng-08
    exec_on: eng-02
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
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior cross-country regressions of EPL on productivity were confounded by unobserved country-level factors — aggregate institutions, macro shocks, and policy bundles — that affect productivity in all industries simultaneously and cannot be separated from the EPL effect itself [s:004].
- **What Changed:** The authors exploited the fact that EPL binds more in some industries than others (those with high layoff propensity) and ran a difference-in-differences design: comparing TFP growth in EPL-binding vs. non-binding industries within the same country-year, using country-by-time dummies to absorb all aggregate confounders [s:009].
- **What Moved:** A 1-point reduction in the EPLR index is associated with 0.32–0.37 percentage-point greater TFP growth in EPL-binding industries relative to other industries, with coefficients of −0.346** (qualitative, 11-country) and −0.174*** (quantitative, 11-country) [s:041].
- **One-Sentence Insight:** Employment protection legislation depresses productivity growth specifically in industries where firms would otherwise rely on layoffs to adjust their workforce, not uniformly across the economy [s:004].
- **The Trick:** Use industry-level layoff propensity (from US data) as a treatment-intensity classifier and country-by-time fixed effects to purge all aggregate confounders, isolating the within-country, cross-industry differential effect of EPL on TFP growth [s:028].
- **Counterfactual:** Without the industry-difference-in-differences design, the negative EPL-productivity link would remain statistically invisible because aggregate cross-country regressions conflate EPL with every other unobserved country-level institution and macro condition [s:032].

## 1. What Was the Problem?

Labour productivity growth accounted for at least half of GDP per capita growth in most OECD countries over the prior 15 years, making its determinants a first-order policy concern [s:007]. Employment protection legislation (EPL) — rules governing dismissal of regular workers and use of temporary contracts — varied enormously across OECD countries, from near-zero regulation in the US and UK to very strict regimes in France and Spain [s:012]. The theoretical literature suggested multiple channels through which EPL could affect productivity: inhibiting efficient job separations, discouraging risky innovation, reducing worker effort, and slowing reallocation of labour to high-productivity firms [s:022]. Yet the existing empirical evidence, based mainly on aggregate cross-country data, was inconclusive — some studies found negative effects, others found weak positive or null relationships [s:024]. The core problem was identification: EPL is endogenous to country-level unobservables (wage bargaining institutions, macro policy regimes, cultural attitudes) that also drive productivity, making it nearly impossible to isolate a causal EPL effect from standard cross-country regressions [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Standard cross-country growth regressions treat EPL as a country-level variable and try to identify its effect on aggregate productivity growth [s:024]. The bottleneck is that EPL is bundled with every other country-level institution and policy — tax systems, product market regulation, wage bargaining structures, macroeconomic conditions — and all of these are unobserved or poorly measured [s:032]. Any aggregate regression will attribute to EPL whatever effect these confounders have, and the direction of bias is unclear [s:004]. Previous semi-aggregate analyses, such as Autor et al. (2007), used firm-level data but still identified policy effects through cross-country and time-series variation only, leaving the same confounding problem intact [s:008]. The key insight that unblocked the analysis was that EPL does not bind equally across industries: in industries where firms would frequently lay off workers in the absence of regulation (high layoff propensity), EPL has a real bite; in industries where firms adjust through voluntary turnover or internal labour markets, EPL is nearly irrelevant [s:009]. This cross-industry variation in treatment intensity, combined with cross-country variation in EPL stringency, creates a natural experiment that standard aggregate approaches miss entirely [s:027].

## 3. What Solution Worked

The authors adopted a difference-in-differences framework in the spirit of Rajan and Zingales (1998), interacting the country-level EPL stringency index (EPLR) with an industry-level layoff propensity indicator [s:009]. The identifying assumption is that stricter EPL influences productivity more in industries where the policy is likely to be binding — those with high layoff propensity — than in other industries [s:004]. The regression includes country-by-time dummies that absorb all aggregate effects, including the average effect of EPL and any unobserved country-level confounders, so the coefficient on the interaction term identifies the differential EPL effect [s:028]. Industry-by-time dummies further control for global demand shocks and industry-specific productivity frontier growth [s:030]. The layoff propensity indicator is constructed from US Current Population Survey data (2001–2003), exploiting the fact that US layoff rates reflect industry-specific technological and production characteristics rather than institutional constraints, since the US has very weak dismissal regulations [s:035]. The authors also tested robustness using UK layoff rates, which show a Spearman rank correlation of 0.8 with US rates across industries [s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the treatment intensity by industry.** For each industry, compute the average US layoff rate from CPS data (2001–2003). Industries above the US all-industry average are classified as "EPL-binding" (qualitative indicator = 1); the continuous layoff rate serves as the quantitative indicator [s:035].
2. **Construct the EPLR variable.** Use the OECD index of employment protection for regular contracts, lagged one year, which captures the stringency of dismissal regulations for regular (permanent) workers [s:041].
3. **Specify the difference-in-differences regression.** The dependent variable is the change in log TFP (fully-adjusted measure) for industry *j* in country *i* at time *t*. The key regressor is EPLR × Layoff, the interaction of country-level EPL stringency with industry-level layoff propensity [s:028].
4. **Absorb all aggregate confounders.** Country-by-time dummies control for every country-level factor that varies over time — macro shocks, aggregate EPL changes, other institutional reforms — so the EPL effect is identified purely from within-country, cross-industry variation [s:032].
5. **Control for industry-specific global trends.** Industry-by-time dummies absorb global demand dynamics and frontier productivity growth for each industry, preventing these from contaminating the EPL coefficient [s:030].
6. **Estimate and interpret.** The coefficient on EPLR × Layoff is −0.346** (qualitative, 11-country sample) and −0.174*** (quantitative, 11-country sample), meaning stricter EPL reduces TFP growth in high-layoff-propensity industries relative to others [s:040].
7. **Validate robustness.** Results hold across 11- and 16-country samples, qualitative and quantitative indicators, and when using UK layoff rates instead of US rates [s:040].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified version of the paper's core regression: ΔlogTFP_{ijt} = β · (EPLR_{it} × Layoff_j) + country-time FE + industry FE + ε_{ijt} [d:toy_check]. Suppose we have two countries (A with EPLR = 3.0, B with EPLR = 1.0), two industries (High-layoff with propensity = 1, Low-layoff with propensity = 0), and we observe TFP growth over one period. The difference-in-differences estimate of β is the difference between (TFP growth in High-layoff minus TFP growth in Low-layoff) in Country A, and the same difference in Country B. If Country A's high-layoff industry grows 0.2 pp slower than its low-layoff industry, and Country B's high-layoff industry grows 0.0 pp slower, then β = (−0.2 − 0.0) / (3.0 − 1.0) = −0.10, meaning each unit of EPLR reduces TFP growth by 0.10 pp more in binding industries [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two countries, two industries, one time period
# Country A: EPLR = 3.0, Country B: EPLR = 1.0
# Industry H: high layoff propensity (1), Industry L: low (0)
# Observed TFP growth (percentage points)
tfp_growth = {
    ('A', 'H'): 1.0,   # Country A, high-layoff industry
    ('A', 'L'): 1.2,   # Country A, low-layoff industry
    ('B', 'H'): 1.5,   # Country B, high-layoff industry
    ('B', 'L'): 1.5,   # Country B, low-layoff industry
}

# DiD estimate: difference-in-differences of TFP growth
diff_A = tfp_growth[('A', 'H')] - tfp_growth[('A', 'L')]  # -0.2
diff_B = tfp_growth[('B', 'H')] - tfp_growth[('B', 'L')]  #  0.0
eplr_diff = 3.0 - 1.0  # EPLR difference between countries

beta_did = (diff_A - diff_B) / eplr_diff  # (-0.2 - 0.0) / 2.0 = -0.10

# Verify: beta should be -0.10 (EPLR reduces TFP growth in binding industries)
assert np.isclose(beta_did, -0.10), f"Expected -0.10, got {beta_did}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The authors present a large battery of robustness checks, including endogeneity corrections, alternative layoff propensity measures (UK-based instead of US-based), and different industry samples [s:040]. The quantitative indicator (continuous layoff rate) yields more precise estimates (significant at 1%) compared to the qualitative indicator (significant at 5% in the 11-country sample), suggesting the continuous measure captures treatment intensity more faithfully [s:040]. A key limitation is that the layoff propensity indicator is constructed from US data, which itself has unique institutional features — notably experience-rated unemployment insurance that imposes implicit firing costs — potentially contaminating the industry classification [s:035]. The authors mitigate this by showing UK layoff rates correlate at 0.8 (Spearman) with US rates and by re-estimating with UK-based indicators [s:036]. Another limitation is that the EPLR index captures only legislation, not collective agreements or judicial interpretation, though the authors argue this reduces endogeneity risk since collective bargaining is more responsive to economic conditions than legislation [s:014]. The approach also cannot identify effects on TFP levels separate from growth rates, and changes in EPLR (ΔEPLR) are not statistically significant, suggesting the effect operates through the level of regulation rather than its reform trajectory [s:039]. Finally, the exclusion of financial intermediation and certain other industries due to productivity mismeasurement means results apply to the non-agricultural business sector excluding those sectors [s:037].
