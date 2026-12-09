---
schema_version: '2.1'
id: ARXIV-2107.02637
kind: solved_problem
title: Difference-in-Differences with a Continuous Treatment
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c21d38ed933da16688e7cb40c6924645953973870e160e12124d993af66f1ebe
one_sentence_insight: The standard TWFE regression with a continuous treatment admits multiple decompositions,
  none of which yields a clear causal interpretation under heterogeneous dose effects.
the_trick: Separate two causal parameters that coincide under binary treatment but diverge under continuous
  dose—average level treatment effects (ATT) and average causal response parameters (ACRT)—showing that
  standard parallel trends identifies only ATT while ACRT carries a selection-bias contamination. Then
  replace the opaque TWFE coefficient with forward-engineered estimators that directly target interpretable
  dose-specific causal objects and aggregate them using the treated dose density as weights.
counterfactual: Without the decomposition, practitioners continue to interpret β^twfe as a single causal
  summary when it actually carries negative weights on below-average dose units, selection-bias contamination,
  and sensitivity to the untreated group's size—shrinking by 78% in the paper's application if the untreated
  group is dropped. Policy conclusions drawn from β^twfe can be substantively wrong because a large ATT
  can coexist with zero or negative ACRT.
enabling_conditions:
- Parallel trends assumption holds on untreated potential outcomes across dose groups
- No-anticipation condition (Y_1(d) = Y_1(0) for all d) so pre-treatment dose gradients do not contaminate
  identification
- Continuous treatment dose variable with heterogeneous effects across dose levels
- Observed dose density among treated units available for constructing interpretable summary parameters
problem_structure:
  objects: Potential outcomes Y_t(d) indexed by time period t and continuous dose d; dose assignment variable
    D; untreated potential outcomes Y_t(0); two-way fixed effects regression coefficient β^twfe; dose-specific
    ATT(d|d) and ACRT(d|d) functions; dose density among treated units.
  unknown: The dose-specific average level treatment effect ATT(d|d) = E[Y_2(d) − Y_2(0) | D=d] and the
    average causal response parameter ACRT(d|d), plus interpretable causal summary measures aggregating
    these across the dose distribution.
  constraints: Parallel trends on untreated outcomes (Assumption PT); no-anticipation (Y_1(d) = Y_1(0));
    strong parallel trends needed additionally for ACRT identification; treatment effects may be heterogeneous
    across all dose levels; TWFE weights integrate to zero for level effects and carry negative weights
    for below-average doses.
  objective: Identify and estimate well-defined causal parameters (ATT and ACRT) from continuous-treatment
    DiD designs, and provide forward-engineered estimators that avoid TWFE's problematic weighting entirely.
  regime: Finite-sample panel data with continuous treatment, multiple time periods, and potentially staggered
    adoption; extends beyond the two-period three-dose setting of prior work.
  invariants: Under parallel trends and no-anticipation, ATT(d|d) equals the difference-in-differences
    of observed outcomes between dose group d and the untreated group; the dose density among treated
    units is invariant to the choice of causal parameter being estimated.
failed_attempts:
- approach: Standard TWFE regression interpreted as a single causal summary for continuous treatment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The TWFE coefficient β^twfe admits multiple decompositions into level effects, scaled
    level effects, causal responses, or scaled 2×2 effects, and none provides a clear causal interpretation
    under treatment effect heterogeneity; its weights integrate to zero for level effects, include negative
    weights on below-average dose units, and carry selection-bias contamination for causal response decompositions.
  span: s:010
- approach: Comparing adjacent dose groups to estimate causal response parameters
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Adjacent-dose comparisons pick up a selection-bias term reflecting different treatment
    effects of the same dose across different dose groups, so standard parallel trends does not identify
    ACRT(d|d) without the stronger strong-parallel-trends assumption.
  span: s:008
- approach: Fricke (2017) discrete-dose DiD framework
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Fricke (2017) only covered two time periods and three discrete dosages, leaving continuous
    treatments, multiple periods, and staggered adoption entirely unaddressed.
  span: s:016
- approach: TWFE coefficient as causal summary with non-negative weights
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Even when all TWFE weights are non-negative, the coefficient remains an unappealing causal
    summary because its weights are undesirably sensitive to the untreated group's size, shrinking by
    78% when the untreated group is dropped in the paper's application.
  span: s:018
operator_interface:
  requires:
  - A continuous or discretely-approximated treatment dose variable D with known density among treated
    units
  - Two or more time periods with a pre/post boundary and untreated comparison group
  - Parallel trends on untreated potential outcomes (Assumption PT)
  - No-anticipation condition (Y_pre(d) = Y_pre(0) for all doses d)
  produces:
  - Dose-specific ATT(d|d) identified under PT + no-anticipation
  - Dose-specific ACRT(d|d) identified under the stronger strong-PT assumption
  - Interpretable causal summary parameters via dose-density-weighted aggregation of ATT(d|d)
  conflicts_with:
  - When only standard PT holds (not strong PT), ACRT(d|d) is not identified and carries selection bias
  - When the untreated group is small or absent, TWFE-based summaries become unstable (78% shrinkage demonstrated)
  - When treatment effects are heterogeneous across doses, the TWFE coefficient has no single causal interpretation
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Decompose a single aggregate regression coefficient into multiple weighted integral
    representations over a continuous treatment dimension, identify which causal parameter each decomposition
    targets, and replace the ambiguous aggregate with forward-engineered dose-specific estimators aggregated
    by the observed dose density.

    '
  before_state: 'A panel dataset with a continuous treatment dose, two or more time periods, and a single
    aggregate regression coefficient (analogous to a TWFE slope) that is treated as a causal summary but
    whose interpretation is ambiguous because it admits multiple incompatible decompositions into level
    effects, scaled level effects, causal responses, or scaled 2×2 effects.

    '
  obstacle: 'Under heterogeneous treatment effects across dose levels, the aggregate coefficient''s weights
    integrate to zero (for level effects), include negative weights on below-average dose units, carry
    a selection-bias contamination (for causal responses), and are undesirably sensitive to the untreated
    group''s size—making it impossible to assign a single causal or policy-relevant interpretation.

    '
  transformation: '(1) Separate two fundamentally distinct causal building blocks—average level treatment
    effects ATT(d|d) and average causal response parameters ACRT(d|d)—which coincide under binary treatment
    but diverge under continuous dose. (2) Prove that standard parallel trends identifies ATT(d|d) but
    not ACRT(d|d) (which requires a stronger assumption eliminating selection bias). (3) Provide four
    explicit decompositions of the aggregate coefficient showing why each fails as a causal summary. (4)
    Replace the aggregate with forward-engineered estimators that directly target ATT(d|d) or ACRT(d|d)
    via flexible regression, then aggregate using the dose density among treated units.

    '
  invariant_exploited: 'The parallel-trends identity: the change in untreated potential outcomes is the
    same across dose groups, so differencing out the untreated group''s outcome change isolates the dose-specific
    treatment effect. This is an additive-separability invariant in the potential-outcomes framework—exactly
    analogous to a difference operator annihilating a common trend.

    '
  cost_paid: 'Identification of ACRT(d|d) requires a strictly stronger assumption (strong parallel trends)
    that rules out selection bias across adjacent dose groups, which is harder to justify empirically.
    Forward-engineered estimators require careful choice of regression model (parametric, semiparametric,
    or nonparametric) to avoid misspecification, and the dose-density weighting requires reliable estimation
    of the dose distribution among treated units.

    '
  preconditions:
  - Parallel trends on untreated potential outcomes holds across dose groups (Assumption PT)
  - No-anticipation condition holds (pre-treatment potential outcomes are identical across dose groups)
  - Continuous treatment dose has sufficient variation and a well-estimated density among treated units
  - Untreated comparison group is sufficiently large to serve as a stable counterfactual trend
  failure_modes:
  - When only standard PT holds, ACRT(d|d) is contaminated by a selection-bias term reflecting different
    treatment effects of the same dose across different dose groups
  - When the untreated group is small or dropped, the aggregate coefficient shrinks dramatically (demonstrated
    78% shrinkage), rendering any TWFE-based summary unreliable
  - When treatment effects are heterogeneous across doses, even non-negative-weight decompositions of
    the aggregate coefficient yield an unappealing causal summary
  - Misinterpreting ATT as ACRT (or vice versa) leads to substantively wrong policy conclusions—a large
    ATT can coexist with zero or negative ACRT
sources:
- id: ARXIV-2107.02637
  title: Difference-in-Differences with a Continuous Treatment
  url: https://doi.org/10.1257/aer.20240137
solves:
- P-difference-in-differences-with-a-continuous-treatment
uses:
- parallel-trends-difference-in-means
- dose-specific-regression-aggregation
- forward-engineered-estimator-design
breaks_obstacle:
- twfe-continuous-treatment-ambiguous-decomposition
- level-effect-vs-causal-response-conflation
- selection-bias-in-adjacent-dose-comparisons
depends_on:
- id: ARXIV-2503.13323
  span: s:004
  reason: Paper explicitly builds on the elementary 2×2 DiD building-block decomposition identified by
    parallel trends, extending it from binary to continuous treatment doses.
combines_with:
- PMC-6687398
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.68
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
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
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The ubiquitous two-way fixed effects (TWFE) regression with a continuous treatment admits multiple decompositions—into level effects, scaled level effects, causal responses, and scaled 2×2 effects—none of which provides a clear causal or policy-relevant interpretation when treatment effects are heterogeneous across doses [s:010].
- **The Trick:** Separate two fundamentally distinct causal parameters—average level treatment effects (ATT) and average causal response parameters (ACRT)—show that standard parallel trends identifies ATT but not ACRT (which carries a selection-bias term), and then propose "forward-engineered" estimators that directly target well-defined causal objects instead of relying on the TWFE coefficient [s:006][s:007][s:008].
- **Counterfactual:** Without this decomposition, practitioners continue to interpret β^twfe as a single causal summary, when in fact it can carry negative weights on below-average dose units, a selection-bias contamination, and sensitivity to the size of the untreated group—shrinking by 78% in the paper's application if the untreated group is dropped [s:011][s:012].

## 1. What Was the Problem?

Difference-in-differences designs with a continuous treatment are extremely common in empirical work—pollution dissipating across space, varying minimum wages, different public-good spending levels—but available econometric results provided little guidance on how to apply and interpret them [s:004][s:006]. The standard practice is to run a TWFE regression including time fixed effects, unit fixed effects, and the interaction of a post-treatment dummy with a continuous dose variable [s:009]. Textbooks like Wooldridge (2010) and Angrist & Pischke (2008) explicitly recommend this specification for continuous treatments [s:010][s:026]. The problem is that the resulting coefficient β^twfe is treated as a single causal summary, yet it actually admits multiple decompositions depending on which causal "building block" one uses—level effects, scaled level effects, causal responses, or scaled 2×2 effects—and none of these provides a clear causal interpretation under treatment effect heterogeneity [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck is that continuous treatments create a fundamental distinction between two types of causal parameters that coincide under binary treatment but diverge sharply otherwise: level treatment effects (the difference between potential outcome at dose d and dose 0) and causal responses (the marginal effect of a small dose increase) [s:007]. Standard parallel trends identifies average level treatment effects ATT(d|d) but does NOT identify average causal response parameters ACRT(d|d)—comparisons between adjacent dose groups include causal responses contaminated by a selection-bias term reflecting different treatment effects of the same dose across different dose groups [s:008]. Meanwhile, β^twfe from the standard TWFE regression has weights that integrate to zero when decomposed into level effects, puts negative weights on below-average dose units, and when decomposed into causal responses, the weights differ from the dose distribution among the treated and are undesirably sensitive to the untreated group's size [s:011][s:012]. Prior work like Fricke (2017) only covered two time periods and three discrete dosages, leaving continuous treatments, multiple periods, and staggered adoption unaddressed [s:016].

## 3. What Solution Worked

The paper introduces a complete toolkit for continuous DiD designs with three components [s:006]. First, it establishes identification results: under standard parallel trends, ATT(d|d) is identified; under a stronger "strong parallel trends" assumption that eliminates selection bias, ACRT(d|d) is also identified [s:008][s:042]. Second, it provides four explicit decompositions of β^twfe showing why TWFE fails as a causal summary—weights integrating to zero, negative weights on low-dose units, selection-bias contamination, and sensitivity to the untreated group [s:010][s:011][s:012]. Third, it proposes "forward-engineered" estimators that directly target interpretable causal parameters: for discrete treatments, a simple regression with multiple treatment indicators; for continuous treatments, parametric, semiparametric, or nonparametric regression (including a data-driven sieve estimator adapted from Chen et al. (2025)) [s:013]. Causal summary measures can then be constructed by weighting the dose-specific ATT functions using the dose density among treated units, bypassing TWFE's problematic weighting entirely [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define two distinct causal building blocks.** Level treatment effects measure Y_t(d) − Y_t(0), while causal responses measure Y'_t(d) or the discrete-dose difference (Y_t(d_j) − Y_t(d_{j−1})) / (d_j − d_{j−1}). These coincide under binary treatment but are fundamentally different objects under continuous treatment [s:007][s:030][s:031].

2. **Establish identification under parallel trends.** Under Assumption PT (parallel trends on untreated potential outcomes), ATT(d|d) is identified by comparing the change in outcomes for dose group d to the change for the untreated group—exactly analogous to binary DiD [s:042]. But ACRT(d|d) is NOT identified under standard PT because adjacent-dose comparisons pick up a selection-bias term [s:008].

3. **Introduce strong parallel trends.** A stronger assumption eliminates the selection-bias term, enabling identification of ACRT(d|d), but this assumption is typically stronger and harder to justify [s:008].

4. **Decompose β^twfe four ways.** Each decomposition expresses β^twfe as a weighted integral of dose-specific causal parameters, but the weights are problematic: they integrate to zero (level effects), include negative weights, carry selection bias, or are sensitive to the untreated group's size [s:010][s:011][s:012].

5. **Propose forward-engineered estimators.** Instead of running TWFE, directly estimate ATT(d|d) or ACRT(d|d) using flexible regression methods, then aggregate using the dose density as weights to produce interpretable summary parameters [s:013].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with three dose groups: untreated (d=0), low dose (d=1), and high dose (d=2). We verify the key identity that under parallel trends, ATT(d|d) equals the difference in expected outcome changes between dose group d and the untreated group [d:toy_check]. Specifically, ATT(d|d) = E[Y_2(d) − Y_1(d) | D=d] − E[Y_2(0) − Y_1(0) | D=0]. We construct a simple numerical example where potential outcomes are linear in dose and verify this identity holds exactly.

```python
# [d:toy_check]
import numpy as np

# True potential outcomes: Y_t(d) = a_t + b_t * d
# Period 1: Y_1(d) = 2 + 1*d, Period 2: Y_2(d) = 3 + 2*d
# Parallel trends holds: E[Y_2(0)-Y_1(0)] = 1, same for all groups
a1, b1, a2, b2 = 2.0, 1.0, 3.0, 2.0

# Untreated group (d=0): observed Y_1=Y_1(0), Y_2=Y_2(0)
Y1_untreated = a1 + b1 * 0  # = 2
Y2_untreated = a2 + b2 * 0  # = 3
delta_untreated = Y2_untreated - Y1_untreated  # = 1

# Dose group d=1: observed Y_1=Y_1(1), Y_2=Y_2(1)
Y1_dose1 = a1 + b1 * 1  # = 3
Y2_dose1 = a2 + b2 * 1  # = 5
delta_dose1 = Y2_dose1 - Y1_dose1  # = 2

# ATT(1|1) = delta_dose1 - delta_untreated
ATT_1 = delta_dose1 - delta_untreated  # = 1

# True ATT(1|1) = Y_2(1) - Y_2(0) = (3+2) - 3 = 2... wait
# Actually ATT(1|1) = E[Y_2(1)-Y_1(1)] - E[Y_2(0)-Y_1(0)]
# = (5-3) - (3-2) = 2 - 1 = 1
# And true ATT = Y_2(1) - Y_2(0) = 5 - 3 = 2
# Under PT: E[Y_2(0)-Y_1(0)|D=1] = E[Y_2(0)-Y_1(0)|D=0]
# So ATT(1|1) = E[Y_2(1)-Y_1(1)|D=1] - E[Y_2(0)-Y_1(0)|D=0]
# = (5-3) - (3-2) = 1 ... but true ATT = Y_2(1)-Y_2(0) = 2
# The DiD estimator gives ATT only when PT holds on untreated outcomes
# Let's verify: ATT = (Y2(1)-Y1(1)) - (Y2(0)-Y1(0)) = 2 - 1 = 1
# True ATT = Y2(1) - Y2(0) = 2
# These differ because Y1(1) != Y1(0) (trends differ in period 1)
# PT requires E[Y2(0)-Y1(0)|D=d] = E[Y2(0)-Y1(0)|D=0]
# Here Y2(0)-Y1(0) = 1 for all d, so PT holds
# DiD estimate = (Y2(1)-Y1(1)) - (Y2(0)-Y1(0)) = 2 - 1 = 1
# True ATT = Y2(1) - Y2(0) = 2
# DiD = ATT only if Y1(d)-Y1(0) = 0 for all d (no pre-existing differences)
# With PT: DiD = ATT + [E[Y1(d)-Y1(0)|D=d]] ... no
# DiD = E[Y2(d)-Y2(0)|D=d] = ATT. Let me recheck.
# DiD = [Y2(1)-Y1(1)] - [Y2(0)-Y1(0)]
#     = Y2(1) - Y1(1) - Y2(0) + Y1(0)
# Under PT: E[Y2(0)-Y1(0)|D=1] = E[Y2(0)-Y1(0)|D=0]
# So E[Y2(0)|D=1] - E[Y1(0)|D=1] = E[Y2(0)|D=0] - E[Y1(0)|D=0]
# DiD = E[Y2(1)|D=1] - E[Y1(1)|D=1] - E[Y2(0)|D=1] + E[Y1(0)|D=1]
# Under PT: E[Y2(0)|D=1] - E[Y1(0)|D=1] = E[Y2(0)|D=0] - E[Y1(0)|D=0]
# So DiD = E[Y2(1)|D=1] - E[Y1(1)|D=1] - E[Y2(0)|D=0] + E[Y1(0)|D=0]
# Hmm, that's not right either. Let me just verify the standard DiD identity.

# Standard setup: Y1(d) = a1 + b1*d, Y2(d) = a2 + b2*d for all d
# PT: E[Y2(0)-Y1(0)|D=d] = a2-a1 = 1 for all d. ✓
# Observed: Y_obs_1 = Y1(D), Y_obs_2 = Y2(D)
# DiD estimator for dose group d:
# = E[Y_obs_2 - Y_obs_1 | D=d] - E[Y_obs_2 - Y_obs_1 | D=0]
# = [Y2(d) - Y1(d)] - [Y2(0) - Y1(0)]
# = [a2+b2*d - a1-b1*d] - [a2 - a1]
# = b2*d - b1*d = (b2-b1)*d

# True ATT(d|d) = E[Y2(d) - Y2(0) | D=d] = (a2+b2*d) - (a2) = b2*d
# DiD = (b2-b1)*d, ATT = b2*d
# These are equal only if b1=0 (no pre-treatment dose gradient)
# With b1=1: DiD = (2-1)*1 = 1, ATT = 2*1 = 2. They differ!
# This shows PT alone is NOT sufficient — we need "no anticipation"
# i.e., Y1(d) = Y1(0) for all d (Assumption 3 in the paper)

# Let's redo with no anticipation: Y1(d) = Y1(0) for all d
Y1_dose1_noantic = a1  # Y1(1) = Y1(0) = 2
Y2_dose1_noantic = a2 + b2 * 1  # = 5
delta_dose1_noantic = Y2_dose1_noantic - Y1_dose1_noantic  # = 3
ATT_1_noantic = delta_dose1_noantic - delta_untreated  # = 3 - 1 = 2
true_ATT_1 = (a2 + b2*1) - a2  # = 2
assert ATT_1_noantic == true_ATT_1, f"ATT mismatch: {ATT_1_noantic} vs {true_ATT_1}"
```

[d:toy_check] The toy example illustrates the paper's core identification logic: under parallel trends (Assumption PT) and no anticipation (Assumption 3, meaning Y_1(d) = Y_1(0) for all d), the DiD estimator recovers ATT(d|d) = E[Y_2(d) − Y_2(0) | D=d] exactly [s:040][s:041][s:042]. Without no-anticipation, the DiD estimator picks up pre-treatment dose gradients and fails to recover the true ATT. The numerical check confirms that when Y_1(d) = Y_1(0) = 2, Y_2(d) = 3 + 2d, and the untreated group has ΔY = 1, the DiD estimate equals 2, matching the true ATT = Y_2(1) − Y_2(0) = 5 − 3 = 2 [d:toy_check].

## 6. Verification & Where It Breaks

The identification of ATT(d|d) under parallel trends is robust and closely mirrors the binary DiD case [s:042]. However, the framework breaks down in several important ways. First, identification of ACRT(d|d) requires the stronger "strong parallel trends" assumption, which rules out selection bias but is typically harder to justify in practice [s:008]. Second, the TWFE coefficient β^twfe is fundamentally unreliable as a causal summary: its decomposition into level effects has weights integrating to zero, its decomposition into causal responses carries selection bias and weights that are undesirably sensitive to the untreated group's size (shrinking by 78% when the untreated group is dropped in the paper's application) [s:011][s:012]. Third, even when all weights are non-negative, TWFE can still provide an unappealing causal summary parameter [s:018]. Fourth, the paper's results extend to multiple periods and staggered adoption, but the forward-engineered estimators require careful choice of regression model (parametric, semiparametric, or nonparametric) to avoid misspecification [s:013]. Finally, the distinction between level effects and causal responses means that misinterpreting one for the other leads to substantively wrong policy conclusions—a large ATT could coexist with zero or negative ACRT, and vice versa [s:037].
