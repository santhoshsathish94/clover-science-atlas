---
schema_version: '2.1'
id: W3122665146
kind: solved_problem
title: Capital flows, push versus pull factors and the global financial crisis
year: 2012
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4832ecaeef2dcd1969bbff8cb5eba529562af561e392c4a1dfdce37ef1c7bd8f
one_sentence_insight: Global push factors dominated capital flows during the 2007–08
  crisis, but country-specific pull factors became dominant in the post-crisis recovery,
  with effect signs reversing between regimes.
the_trick: Estimate a factor model where all coefficients on common global factors
  are allowed to differ between a non-crisis regime and a crisis regime via a crisis-dummy
  interaction term, then decompose the variance of capital flows into push versus
  pull contributions. This cleanly identifies which set of drivers dominates in each
  period and captures the systematic sign reversals—such as risk shocks triggering
  inflows pre-crisis but outflows during the crisis—that static models miss entirely.
counterfactual: Without the regime-switching factor model, one would conflate the
  flight-to-safety reversal with a single static relationship, missing that countries
  with large negative risk coefficients pre-crisis had the most positive coefficients
  during the crisis. The dominant drivers of capital flows would be misattributed,
  and the critical role of domestic institutions in mediating global shocks during
  recovery would remain invisible.
enabling_conditions:
- High-frequency weekly portfolio capital flow data for 50 economies assembled from
  fund-level records with outlier cleaning rules
- A rich set of country-level determinants (trade openness, financial openness, institutional
  quality, macro fundamentals) interacted with common shocks
- A clearly defined crisis dummy period (August 2007–March 2009) enabling regime-specific
  coefficient estimation
- Seven common factors with generally small cross-correlations, allowing clean identification
  of push versus pull contributions
problem_structure:
  objects: Weekly net portfolio capital flows to 50 economies, a vector of common
    global factors (liquidity, risk, equity returns, macro news, crisis-event dummies),
    and a matrix of country-specific determinants (institutional quality, trade/financial
    openness, macro fundamentals).
  unknown: The regime-varying coefficients on each common factor (non-crisis baseline
    and crisis increment) and the relative variance contributions of push versus pull
    factors in each regime.
  constraints: Coefficients must be allowed to differ between crisis and non-crisis
    regimes; country-level determinants interact multiplicatively with common shocks;
    the US is excluded from estimation because most common shocks are US variables;
    fund-level data must exclude small funds and extreme weekly flows to avoid outlier
    distortion.
  objective: Identify and quantify the relative importance of push versus pull factors
    in explaining cross-country capital flow dynamics across two distinct regimes,
    capturing sign reversals and heterogeneity.
  regime: Weekly-frequency panel data spanning 2005–2010 across 50 economies, with
    a binary regime split at the 2007–08 financial crisis window.
  invariants: The strong negative correlation between non-crisis and crisis parameters
    across all common and idiosyncratic shocks is systematic across countries, confirming
    a robust regime-switching pattern rather than a single-country artifact.
failed_attempts:
- approach: Contagion defined as transmission of shocks above and beyond domestic
    fundamentals and common shocks
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This framing did not cleanly separate push from pull factors, making
    it impossible to disentangle whether capital flow movements were driven by global
    conditions or country-specific fundamentals.
  span: s:012
- approach: Static factor models assuming constant coefficients across all time periods
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Capital flow dynamics exhibited sign reversals during the crisis—risk
    increases triggered inflows into EMEs pre-crisis but outflows during the crisis—and
    static models with constant coefficients could not capture this regime-dependent
    reversal.
  span: s:010
- approach: Monthly-frequency data analysis of capital flow determinants
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Monthly-frequency data made it harder to identify the effect of specific
    shocks and important crisis events cleanly, obscuring the precise timing and magnitude
    of regime transitions.
  span: s:013
- approach: One-size-fits-push model attributing all capital flow variation to global
    factors alone
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The high cross-country heterogeneity—especially among EMEs during
    the height of the crisis—meant that a uniform model missed the critical role of
    domestic institutions, country risk, and macroeconomic fundamentals in mediating
    the impact of global shocks.
  span: s:015
operator_interface:
  requires:
  - A panel of unit-level outcomes driven by a shared set of common factors and unit-specific
    covariates
  - A clearly defined regime indicator (binary or multi-state) partitioning the time
    axis into distinct periods
  - Common factors that are approximately mutually uncorrelated (or have been orthogonalized)
  - Unit-level determinants that interact with common factors to generate cross-unit
    heterogeneity
  produces:
  - Regime-specific coefficient estimates whose signs and magnitudes may differ across
    regimes
  - Variance decomposition attributing outcome variation to common-factor versus unit-specific
    contributions per regime
  - Detection of sign-reversal patterns in coefficients across regimes
  conflicts_with:
  - Regimes that are not cleanly separable (gradual transitions or overlapping regime
    boundaries)
  - Common factors that are highly collinear, making individual factor attribution
    unstable
  - Units for which the regime dummy is constant (no within-unit regime variation)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: regime_switching_factor_decomposition
  abstract_form: 'Estimate a factor model in which all coefficients on common factors
    are allowed to differ between a baseline regime and an alternate regime via a
    regime-dummy interaction, then decompose outcome variance into common-factor and
    unit-specific contributions per regime to identify which driver class dominates
    in each period.

    '
  before_state: 'A panel of unit-level outcomes influenced by a set of shared exogenous
    factors and unit-specific covariates, where the relationship between factors and
    outcomes is assumed (or previously estimated) to be constant across all time periods,
    masking potential sign reversals or magnitude shifts during distinct regimes.

    '
  obstacle: 'Static-coefficient models conflate regime-specific effects into a single
    average, making it impossible to detect sign reversals in factor loadings across
    regimes or to cleanly attribute outcome variance to common versus unit-specific
    drivers when the dominant driver class changes between regimes.

    '
  transformation: 'Augment a standard factor model with a regime-dummy interaction
    term so that each coefficient decomposes into a baseline-regime component and
    a regime-increment component (total regime effect = baseline + increment). Interact
    unit-level determinants with common factors to capture cross-unit heterogeneity
    in factor loadings. Perform variance decomposition of outcomes into contributions
    from common factors and unit-specific determinants, computed separately for each
    regime.

    '
  invariant_exploited: 'Additive separability of regime effects: the total coefficient
    in the alternate regime equals the baseline coefficient plus the regime increment,
    allowing clean decomposition and sign-reversal detection. Near-orthogonality of
    common factors ensures that variance contributions are approximately additive
    and attributable.

    '
  cost_paid: 'Additional degrees of freedom from regime-specific coefficients (doubles
    the number of factor loadings per unit); sensitivity to regime-boundary definition;
    exclusion of units that are sources of common factors (to avoid endogeneity);
    sample-selection bias from data-cleaning thresholds applied to unit-level observations.

    '
  preconditions:
  - A binary or discrete regime indicator with clearly bounded temporal boundaries
  - Common factors that are approximately uncorrelated with each other (low multicollinearity)
  - Sufficient within-unit time variation across both regimes to identify regime-specific
    coefficients
  - Unit-level determinants that are time-varying or interactable with common factors
  failure_modes:
  - Gradual or ambiguous regime boundaries cause misclassification and attenuate regime-specific
    coefficient estimates
  - Highly collinear common factors make individual factor attribution unstable and
    variance decomposition non-unique
  - Units that are themselves sources of common shocks (endogeneity) bias factor coefficient
    estimates
  - If the regime dummy captures too narrow a window, the regime-increment coefficient
    has high variance and may not be statistically distinguishable from zero
sources:
- id: W3122665146
  title: Capital flows, push versus pull factors and the global financial crisis
  url: https://doi.org/10.1016/j.jinteco.2012.05.003
solves:
- P-capital-flows-push-versus-pull-factors-and-the-global-fi
uses:
- variance-decomposition-attribution
- regime-varying-coefficient-estimation
breaks_obstacle:
- static-coefficient-sign-reversal-blindness
- push-pull-attribution-entanglement
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7dc8fe9b068e
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 63.99
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Common global "push" factors—crisis events, liquidity, and risk shocks—were the dominant drivers of capital flows during the 2007–08 crisis, but country-specific "pull" factors (institutions, macro fundamentals, country risk) became dominant in explaining the post-crisis recovery surge, and the signs of these effects reversed dramatically between the two regimes [s:006].
- **The Trick:** Estimate a factor model that allows all coefficients to differ between a pre-crisis/non-crisis regime and a crisis regime, then decompose the variance of capital flows into push versus pull contributions to quantify which set of drivers dominates in each period [s:016].
- **Counterfactual:** Without the regime-switching factor model, one would conflate the flight-to-safety reversal (risk increases causing outflows from EMEs during the crisis but inflows before it) with a single static relationship, missing the fact that countries with large negative risk coefficients pre-crisis had the most positive coefficients during the crisis [s:025][s:027].

## 1. What Was the Problem?

The causes of the 2008 collapse and subsequent surge in global capital flows remained an open and highly controversial issue [s:006]. Massive fluctuations in global capital flows occurred since 2005, with the 2007–08 crisis triggering strong portfolio capital inflows into bonds of some advanced economies, while the 2009–10 recovery saw a surge in capital flows to emerging economies [s:007]. What was striking was not only the global reach but also the high degree of heterogeneity in capital flows across both advanced and emerging market economies [s:007][s:009]. Some observers stressed "push" factors—monetary and fiscal policies in advanced economies—as the main culprits, while others emphasized "pull" factors such as real divergences between EMEs and AEs [s:007]. The core identification problem was disentangling these two competing explanations and quantifying their relative importance across countries and time periods [s:006][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The literature had focused on contagion defined as transmission of shocks above and beyond what domestic fundamentals and common shocks can explain, but this framing did not cleanly separate push from pull factors [s:012]. Prior work using monthly-frequency data made it harder to identify the effect of specific shocks and important crisis events cleanly [s:013]. The key bottleneck was that capital flow dynamics during the crisis exhibited sign reversals: an increase in risk before the crisis was associated with capital flows out of AEs and into EMEs, but this effect reversed during the crisis [s:010][s:027]. Static models that assumed constant coefficients across regimes could not capture this reversal. Furthermore, the high cross-country heterogeneity—especially among EMEs during the height of the crisis—meant that a one-size-fits-all model would miss the critical role of domestic institutions, country risk, and macroeconomic fundamentals in mediating the impact of global shocks [s:015][s:006].

## 3. What Solution Worked

Fratzscher employed a factor model coupled with a dataset of high-frequency (weekly) portfolio capital flows to 50 economies, distinguishing between common global factors ("push") and country-specific determinants ("pull") [s:006]. The model formulation allowed coefficients on common factors to differ between non-crisis and crisis periods via a crisis dummy interaction, and included a rich set of country-level determinants (trade openness, financial openness, institutional quality, macro fundamentals) that interact with the common shocks to explain cross-country heterogeneity [s:016][s:019]. The factor model included five common factors (liquidity/TED spread, risk, US equity returns, US macro news, and a composite of eight key crisis events) plus two idiosyncratic factors (domestic equity returns and domestic macro news) [s:017][s:021]. This design cleanly identified which drivers dominated in each regime and quantified their economic relevance [s:021][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **High-frequency data construction:** Weekly portfolio capital flow data for 50 countries were assembled from fund-level data, excluding small funds (<USD 5 million) and funds with extreme weekly net flows (>50% or <−50% of AUM) to avoid outlier distortion [s:013].
2. **Factor model specification:** A factor model was formulated where net capital flows $f_{i,t}$ depend on common factors $S_t$ with regime-varying coefficients $E_{i,0}$ (non-crisis) and $J_{i,0}$ (additional crisis effect), plus country-specific determinants $Z_{i,t}$ that interact with the factors [s:016].
3. **Crisis period definition:** The financial crisis dummy $D_t$ was defined from 7 August 2007 to 15 March 2009, with robustness checks focusing on the post-Lehman period after 15 September 2008 [s:016].
4. **Common factor identification:** Seven factors were included—liquidity (TED spread), risk, US equity returns, US macro news, domestic equity returns, domestic macro news, and eight key crisis event dummies—with generally small correlations across factors [s:017][s:019].
5. **Determinant interaction:** Country-level determinants (trade openness, financial openness, institutional quality, macro fundamentals) were interacted with common shocks to explain cross-country heterogeneity in flow responses [s:019][s:028].
6. **Regime-switching discovery:** The signs of model parameters changed substantially during the crisis—for instance, risk increases triggered inflows into EMEs pre-crisis but outflows during the crisis, consistent with flight-to-safety [s:010][s:027].
7. **Quantitative decomposition:** The variance decomposition showed push factors dominated during the crisis while pull factors dominated in the recovery, particularly for Emerging Asia and Latin America [s:006][s:008].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified version of the factor model where net capital flows to country $i$ at time $t$ are: $f_{i,t} = E_{i,0} \cdot S_t + J_{i,0} \cdot S_t \cdot D_t + \epsilon_{i,t}$, where $S_t$ is a common risk shock, $D_t$ is the crisis dummy, $E_{i,0}$ is the non-crisis coefficient, and $J_{i,0}$ is the additional crisis-period coefficient [s:016]. The key finding is that $E_{i,0}$ and $J_{i,0}$ can have opposite signs, producing a regime reversal [s:027]. Below is a deterministic numpy check verifying that the total crisis-period effect equals $E + J$ and that a sign reversal is captured correctly [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two countries: one EME, one AE
# Non-crisis risk coefficient (E) and crisis increment (J)
E_eme, J_eme = -0.5, 0.8   # EME: risk hurts flows pre-crisis, reverses in crisis
E_ae,  J_ae  =  0.3, -0.6  # AE: risk helps flows pre-crisis, reverses in crisis

# Crisis dummy
D_crisis = 1.0
D_normal = 0.0

# Total effect = E + J * D
effect_eme_crisis = E_eme + J_eme * D_crisis   # -0.5 + 0.8 = 0.3
effect_ae_crisis  = E_ae  + J_ae  * D_crisis    #  0.3 - 0.6 = -0.3
effect_eme_normal = E_eme + J_eme * D_normal    # -0.5
effect_ae_normal  = E_ae  + J_ae  * D_normal    #  0.3

# Verify sign reversal for EME: negative pre-crisis, positive in crisis
assert effect_eme_normal < 0 and effect_eme_crisis > 0, "EME sign reversal failed"
# Verify sign reversal for AE: positive pre-crisis, negative in crisis
assert effect_ae_normal > 0 and effect_ae_crisis < 0, "AE sign reversal failed"
# Verify total crisis effect equals E + J
assert np.isclose(effect_eme_crisis, E_eme + J_eme), "Additivity failed"
```

## 6. Verification & Where It Breaks

The factor model's key empirical finding—that common push factors dominated during the crisis while pull factors dominated in the recovery—was verified through variance decomposition showing that country-specific determinants (institutional quality, macro fundamentals, country risk) explained a large part of the cross-country heterogeneity [s:006][s:011]. The strong negative correlation between non-crisis and crisis parameters across all common and idiosyncratic shocks confirmed the regime-switching pattern is systematic, not an artifact of a single country [s:025]. However, the paper acknowledges that the period 2005–2010 was extraordinary, and whether the current dynamics would continue into the future remained an open issue [s:008]. The model also relies on weekly fund-level data with specific cleaning rules (excluding funds <USD 5 million or with extreme weekly flows >50% of AUM), which may introduce sample-selection concerns [s:013]. The US is excluded from estimations because most common shocks are US variables, which limits applicability to the largest capital-flow destination [s:016]. Finally, European sovereign debt events of 2009–10 showed no statistically significant global outreach to EMEs, suggesting the model's crisis-event dummies may not capture all regional contagion channels [s:025][s:026].
