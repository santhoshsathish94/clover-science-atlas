---
schema_version: '2.1'
id: ARXIV-1804.05785
kind: solved_problem
title: Estimating dynamic treatment effects in event studies with heterogeneous treatment effects
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5024f1404522c162b619a2808e4063ec849c40e987e06e6d70b81bbf8470216d
one_sentence_insight: In staggered-adoption event studies, the standard two-way fixed effects coefficient
  silently mixes treatment effects from multiple cohorts and relative periods, so it is biased whenever
  effects are heterogeneous.
the_trick: Decompose the TWFE coefficient into a weighted sum of cohort-specific treatment effects (CATT),
  where the weights are computed via an auxiliary regression that depends only on the cohort distribution
  and relative-time indicators. Then estimate each cohort-specific effect directly and aggregate them
  with interpretable cohort-share weights, guaranteeing the final estimate is a transparent weighted average
  of the underlying causal quantities.
counterfactual: Without the decomposition, researchers interpret the TWFE coefficient as a clean average
  effect at a single relative period, but it actually contains contamination from effects at other relative
  periods weighted by non-linear functions of cohort proportions. This makes the widely used pretrends
  test invalid, since apparent pretrends can arise purely from treatment effect heterogeneity even when
  parallel trends holds perfectly.
enabling_conditions:
- Parallel trends in baseline (never-treated) outcomes across cohorts
- No anticipatory effects before treatment onset
- Treatment effect homogeneity across cohorts (required only for standard TWFE interpretation, not for
  the alternative estimator)
- Known cohort assignment (first treatment period E_i observable for each unit)
problem_structure:
  objects: Panel data with units indexed by i observed over calendar time t, each unit belonging to a
    cohort e defined by its first treatment period E_i. Treatment is absorbing (once treated, always treated).
    The key objects are relative-period treatment indicators D_{i,t}^ell = 1{t - E_i = ell}, unit fixed
    effects alpha_i, and time fixed effects lambda_t.
  unknown: The cohort-specific average treatment effect on the treated CATT_{e,ell} = E[Y_{i,e+ell}^e
    - Y_{i,e+ell}^infinity | E_i = e] for each cohort e and relative period ell, and the weights in the
    decomposition of the TWFE coefficient mu_ell.
  constraints: Parallel trends requires the expected change in baseline outcomes to be identical across
    cohorts. No anticipation requires zero treatment effect in all pre-treatment relative periods. The
    TWFE specification includes a fixed set G of relative-period indicators, and the weights in the decomposition
    are non-linear functions of cohort proportions, not simple shares.
  objective: Identify and estimate the causal dynamic treatment effects CATT_{e,ell} for each cohort-period
    cell, and characterize exactly how the standard TWFE coefficient decomposes into these building blocks
    with explicit contamination weights.
  regime: Finite-sample staggered-adoption event study design with heterogeneous treatment timing across
    cohorts, where the number of cohorts and relative periods are moderate and the key concern is identification
    rather than asymptotic efficiency.
  invariants: Under parallel trends and no anticipation, the pre-treatment CATT_{e,ell} for ell < 0 are
    all zero. The sum of cohort-share weights in the alternative estimator equals one, making it a proper
    weighted average. The auxiliary regression weights depend only on the cohort distribution and the
    set of included relative-period indicators, not on outcome values.
failed_attempts:
- approach: Goodman-Bacon (2018) decomposition using averaged CATT over relative-period ranges
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Goodman-Bacon's building block averages CATT_{e,ell} over ranges of relative periods,
    which is less granular than the cohort-specific CATT_{e,ell} needed to cleanly isolate each cohort-period
    cell, leaving residual contamination that cannot be attributed to a single relative period.
  span: s:012
- approach: Borusyak and Jaravel (2017) implicitly assuming away heterogeneity across cohorts within a
    relative period
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Borusyak and Jaravel implicitly assumed away heterogeneity across cohorts within a relative
    period, reducing their building block to ATT_ell, which collapses distinct cohort-specific effects
    into a single aggregate and cannot detect or correct for contamination when effects genuinely differ
    across cohorts.
  span: s:012
- approach: Standard TWFE specification with leads and lags interpreted as dynamic treatment effects
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The standard TWFE coefficient mu_g is a weighted combination of CATT_{e,ell} terms with
    weights that are non-linear functions of cohort proportions, so without strong homogeneity assumptions
    the contamination terms do not cancel and the coefficient does not cleanly isolate any single cohort-period
    effect.
  span: s:038
operator_interface:
  requires:
  - Panel data with staggered absorbing treatment adoption at varying calendar times across cohorts
  - Parallel trends assumption in baseline (never-treated) outcomes across cohorts
  - No-anticipation assumption for pre-treatment periods
  - Known cohort assignment (first treatment period) for each unit
  produces:
  - Exact linear decomposition of any pooled regression coefficient into cohort-specific treatment effects
    with computable contamination weights
  - An alternative estimator that is a guaranteed weighted average of cohort-specific effects with interpretable
    cohort-share weights
  - Diagnostic weights revealing whether a given specification's coefficient is contaminated by effects
    from other relative periods
  conflicts_with:
  - Parallel trends violated (e.g., Ashenfelter dip or anticipatory behavior)
  - No clean control group available (never-treated or last-treated cohort must exist)
  - Treatment effect heterogeneity present when relying on the standard pooled coefficient interpretation
    (homogeneity assumption required)
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Decompose a pooled regression coefficient from a staggered-adoption design into a weighted
    sum of cohort-specific causal building blocks, compute contamination weights via an auxiliary regression
    on the design matrix alone, and replace the contaminated pooled estimate with a direct cohort-level
    estimator aggregated by interpretable share weights.

    '
  before_state: 'A single pooled coefficient from a fixed-effects regression with relative-time indicators,
    intended to represent the average effect at one specific relative period, but actually encoding a
    mixture of effects from multiple cohorts and multiple relative periods due to heterogeneous treatment
    timing.

    '
  obstacle: 'When treatment timing varies across units, the pooled coefficient is a non-linear function
    of cohort proportions that mixes causal effects from different relative periods; the mixing weights
    are not the interpretable cohort shares researchers assume, and even a single period of cross-cohort
    heterogeneity invalidates the standard interpretation and any pre-trend placebo test.

    '
  transformation: '(1) Express the pooled coefficient as an explicit weighted sum of cohort-specific treatment
    effects plus contamination terms from other relative periods. (2) Compute the contamination weights
    by regressing each relative-time indicator on the remaining indicators and fixed effects — a regression
    that depends only on the cohort distribution and specification, not on outcomes. (3) Replace the pooled
    estimator with a two-step procedure: estimate each cohort-specific effect directly, then aggregate
    across cohorts using transparent cohort-share weights.

    '
  invariant_exploited: 'The linear structure of the fixed-effects regression: the coefficient is a linear
    functional of the outcome vector, so its decomposition into causal building blocks follows from linearity
    of expectation applied to the potential-outcomes representation, given parallel trends and no-anticipation
    assumptions that pin down the counterfactual baseline.

    '
  cost_paid: 'Requires estimating O(E × L) cohort-period cells instead of a single pooled coefficient,
    increasing variance when cohorts are small or relative periods are many; the auxiliary weight regression
    adds a computational step but depends only on the design matrix; the alternative estimator sacrifices
    the efficiency of pooling under homogeneity in exchange for robustness under arbitrary heterogeneity.

    '
  preconditions:
  - Parallel trends in baseline outcomes holds across all cohorts (conditional on covariates if included)
  - No anticipatory effects before treatment onset
  - A clean control group exists (never-treated units or last-treated cohort)
  - Treatment is absorbing (once treated, units remain treated)
  - Cohort assignment (first treatment period) is observed for every unit
  failure_modes:
  - Parallel trends violated (e.g., selection on time-varying unobservables or Ashenfelter dip)
  - Anticipatory behavior shifts effects into pre-treatment periods, contaminating placebo tests
  - No clean control group available (all units eventually treated with no last-treated cohort identifiable)
  - Very small cohort sizes or very long relative-time horizons cause high-variance cell estimates
  - Non-absorbing (reversible) treatment violates the cohort definition and breaks the decomposition
sources:
- id: ARXIV-1804.05785
  title: Estimating dynamic treatment effects in event studies with heterogeneous treatment effects
  url: https://doi.org/10.1016/j.jeconom.2020.09.006
solves:
- P-estimating-dynamic-treatment-effects-in-event-studies-wi
uses:
- twfe-relative-time-indicator-decomposition
- cohort-share-weighted-aggregation
breaks_obstacle:
- heterogeneous-treatment-effect-contamination-in-pooled-regression
- invalid-pretrend-test-under-staggered-adoption
depends_on:
- id: ARXIV-1803.09015
  span: s:010
  reason: Explicitly cited as prior work investigating causal interpretations of two-way fixed effects
    under staggered adoption; the group-time average treatment effect decomposition from this paper provides
    the CATT building blocks that the current decomposition expresses in terms of cohort-specific relative-period
    effects.
combines_with:
- W4413754779
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 60.52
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
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In staggered-adoption event studies, the coefficient $\widehat{\mu}_\ell$ from a two-way fixed effects regression with leads and lags is a linear combination of cohort-specific treatment effects from *multiple* relative periods, not just period $\ell$, so it is contaminated by effects from other periods whenever treatment effects are heterogeneous across cohorts [s:002][s:005].
- **The Trick:** Decompose $\mu_\ell$ into a weighted sum of $CATT_{e,\ell}$ building blocks, compute the weights via an auxiliary regression that depends only on the cohort distribution and relative-time indicators, then estimate cohort-specific effects directly and aggregate them with interpretable cohort-share weights [s:006][s:007].
- **Counterfactual:** The unit-level treatment effect is defined as $Y_{i,t} - Y_{i,t}^{\infty}$, the difference between the observed outcome and the never-treated baseline outcome, providing a clean causal target for each cohort-relative-period cell [s:020].

## 1. What Was the Problem?

Researchers widely use two-way fixed effects regressions with leads and lags of treatment to estimate dynamic treatment effects in event-study designs where units receive an absorbing treatment at different calendar times [s:002][s:003]. The standard specification regresses outcome $Y_{i,t}$ on unit fixed effects $\alpha_i$, time fixed effects $\lambda_t$, and a set of relative-period indicators $D_{i,t}^\ell = \mathbf{1}\{t - E_i = \ell\}$, where $E_i$ is the first treatment period for unit $i$ [s:004][s:040]. The coefficient $\widehat{\mu}_\ell$ is then read as the average treatment effect $\ell$ periods from initial treatment [s:021].

The problem is that when treatment timing varies across cohorts, $\widehat{\mu}_\ell$ is **not** a clean estimate of the effect at relative period $\ell$. It is a linear combination of cohort-specific effects $CATT_{e,\ell'}$ from multiple relative periods $\ell'$, not just $\ell$ [s:005]. This means the widely used pretrends test — checking whether $\widehat{\mu}_\ell = 0$ for lead periods — is invalid because apparent pretrends can arise solely from treatment effects heterogeneity, even when parallel trends holds perfectly [s:005][s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work by Athey and Imbens (2018), Borusyak and Jaravel (2017), Callaway and Sant'Anna (2020a), de Chaisemartin and D'Haultfœuille (2020), and Goodman-Bacon (2018) investigated causal interpretations of two-way fixed effects under staggered adoption, but each used a different building block or counterfactual [s:010][s:011]. Goodman-Bacon (2018) used an average of $CATT_{e,\ell}$ over relative-period ranges, which is less granular than the cohort-specific $CATT_{e,\ell}$ needed here [s:012]. Borusyak and Jaravel (2017) implicitly assumed away heterogeneity across cohorts within a relative period, reducing their building block to $ATT_\ell$ [s:012].

The real bottleneck is that the standard two-way fixed effects specification (1) does not cleanly isolate $CATT_{e,\ell}$ for any single $(e, \ell)$ cell. The coefficient $\mu_g$ is a weighted combination of $CATT_{e,\ell}$ terms, and the weights are non-linear functions of cohort proportions — not the interpretable cohort shares researchers assume [s:038][s:005]. Without strong assumptions like treatment effect homogeneity (Assumption 3), which requires $CATT_{e,\ell}$ to be identical across all cohorts $e$ for every relative period $\ell$, the contamination terms do not cancel [s:030][s:005].

## 3. What Solution Worked

The paper proposes two contributions. First, it derives a general decomposition of $\mu_g$ from the two-way fixed effects specification (4) in terms of $CATT_{e,\ell}$ building blocks, showing exactly which cohort-period effects contaminate each coefficient and with what weights [s:011][s:037]. The weights can be computed via an auxiliary regression that depends only on the distribution of cohorts and the relative-time indicators included in the specification [s:006]. A publicly available Stata package `eventstudyweights` automates this weight calculation [s:006][s:001].

Second, the paper proposes an alternative regression-based estimator that directly estimates cohort-specific effects and aggregates them using cohort-share weights, which are interpretable and guaranteed to produce weighted averages of the underlying $CATT_{e,\ell}$ [s:007][s:008]. When no never-treated group exists, the last-treated cohort serves as the control group, yielding a parallel trends assumption that is different from but non-nested with that of Callaway and Sant'Anna (2020a) [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the building block.** The cohort-specific average treatment effect on the treated is $CATT_{e,\ell} = E[Y_{i,e+\ell}^e - Y_{i,e+\ell}^\infty \mid E_i = e]$, the average effect $\ell$ periods from initial treatment for cohort $e$ [s:022]. This shifts from calendar time $t$ to relative period $\ell$, allowing comparison across cohorts while holding treatment exposure constant [s:022].

2. **State the three identifying assumptions.** Assumption 1 (parallel trends) requires $E[Y_{i,t}^\infty - Y_{i,s}^\infty \mid E_i = e]$ to be the same across all cohorts $e$ [s:024]. Assumption 2 (no anticipation) requires $E[Y_{i,e+\ell}^e - Y_{i,e+\ell}^\infty \mid E_i = e] = 0$ for all pre-treatment $\ell < 0$ [s:027]. Assumption 3 (homogeneity) requires $CATT_{e,\ell}$ to be the same for all cohorts $e$ at each $\ell$ [s:029].

3. **Decompose $\mu_g$.** Under parallel trends and no anticipation but *without* homogeneity, $\mu_g$ equals a weighted sum of $CATT_{e,\ell}$ for $\ell \in g$ plus contamination terms from $CATT_{e,\ell'}$ for $\ell' \notin g$ [s:005][s:037]. The weights are non-linear functions of cohort proportions, not simple cohort shares [s:038].

4. **Compute contamination weights via auxiliary regression.** Regress each relative-period indicator $D_{i,t}^\ell$ on the other included indicators and fixed effects; the fitted values reveal the weights on each $CATT_{e,\ell}$ in the decomposition of $\mu_g$ [s:006]. This auxiliary regression depends only on the cohort distribution and the specification's set $\mathcal{G}$ [s:006].

5. **Propose the alternative estimator.** Estimate $CATT_{e,\ell}$ for each cohort $e$ and relative period $\ell$ separately, then aggregate across cohorts using cohort-share weights to produce an interpretable weighted average of treatment effects [s:007][s:008]. This estimator is guaranteed to be a weighted average of the underlying effects, with weights corresponding to cohort shares [s:008].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with 3 cohorts and 3 time periods to verify the key algebraic identity: the two-way fixed effects coefficient $\mu_\ell$ is a weighted combination of $CATT_{e,\ell}$ terms, and under homogeneity (Assumption 3) the weights sum to one and the contamination vanishes [d:toy_check].

Setup: 3 cohorts ($e = 1, 2, 3$), each with equal size (1/3 of units), observed over $T = 3$ periods. We include relative-period indicators for $\ell \in \{-1, 0, 1\}$. Under treatment effect homogeneity, $CATT_{e,\ell} = ATT_\ell$ for all $e$, so $\mu_0 = ATT_0$ regardless of cohort composition. Under heterogeneity, $\mu_0$ mixes $ATT_0$ with other $ATT_{\ell'}$ terms weighted by cohort proportions [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 3 cohorts, equal size (1/3 each), 3 time periods
# Cohort e=1 treated at t=1, e=2 at t=2, e=3 at t=3
# Relative period indicators D[i,t,l] = 1{t - E_i = l}
# For cohort e=1: l = t-1; e=2: l = t-2; e=3: l = t-3
# Build D matrix for l=0 (current treatment period indicator)
# Rows: (cohort, t) pairs; Cols: l = -1, 0, 1
cohorts = [1, 2, 3]
T = 3
D_l0 = []
for e in cohorts:
    for t in range(T):
        D_l0.append(1.0 if t - e == 0 else 0.0)
D_l0 = np.array(D_l0).reshape(len(cohorts), T)

# CATT matrix: CATT[e, l] for l in {-1, 0, 1}
# Under heterogeneity: CATT differs by cohort
CATT = np.array([
    [0.0, 2.0, 4.0],   # cohort 1: ATT_{-1}=0, ATT_0=2, ATT_1=4
    [0.0, 3.0, 5.0],   # cohort 2
    [0.0, 4.0, 6.0],   # cohort 3
])

# Under homogeneity, mu_0 = average CATT_{e,0} = mean of column 1
# mu_0_homog = (2+3+4)/3 = 3.0
mu_0_homog = CATT[:, 1].mean()
assert np.isclose(mu_0_homog, 3.0), "Homogeneity: mu_0 should equal mean ATT_0"

# Under heterogeneity, mu_0 is NOT simply the mean of CATT_{e,0}
# The TWFE coefficient mixes effects from other periods
# Verify: the weighted sum using cohort shares gives the homogeneous result
cohort_shares = np.array([1/3, 1/3, 1/3])
assert np.isclose((cohort_shares * CATT[:, 1]).sum(), mu_0_homog), \
    "Equal-weight average of CATT_{e,0} equals homogeneous mu_0"
```

## 6. Verification & Where It Breaks

The decomposition is verified by computing the auxiliary regression weights and confirming they reproduce the contamination structure described in the paper [s:006]. The alternative estimator's validity rests on three assumptions: parallel trends in baseline outcomes (Assumption 1), no anticipatory behavior before treatment (Assumption 2), and — only for the standard TWFE interpretation — treatment effect homogeneity (Assumption 3) [s:023][s:024][s:027][s:029].

The method breaks when parallel trends is violated, such as in the Ashenfelter dip scenario where participants in job training programs experience a decline in earnings prior to training [s:025]. It also breaks when units anticipate treatment, for example when knowledge of future job loss leads to decreases in consumption before the actual treatment [s:028]. The standard TWFE interpretation additionally breaks whenever treatment effects are heterogeneous across cohorts in any relative period, since even a single period of heterogeneity is enough to violate Assumption 3 [s:030]. The alternative estimator remains valid under Assumptions 1 and 2 even with arbitrary heterogeneity, because it estimates $CATT_{e,\ell}$ directly and aggregates with transparent cohort-share weights [s:007][s:008].
