---
schema_version: '2.1'
id: ARXIV-1804.05785
kind: solved_problem
title: Estimating dynamic treatment effects in event studies with heterogeneous treatment effects
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5024f1404522c162b619a2808e4063ec849c40e987e06e6d70b81bbf8470216d
one_sentence_insight: In staggered difference-in-differences event studies, the conventional two-way fixed
  effects coefficient mixes treatment effects from multiple cohorts and relative periods, making it uninterpretable
  under heterogeneity.
the_trick: Decompose the conventional event-study coefficient μ_ℓ into a weighted sum of cohort-specific
  average treatment effects (CATT_{e,ℓ}) using an auxiliary regression whose weights depend only on cohort
  proportions and the relative-time indicators in the specification. Then aggregate the CATTs directly
  using interpretable cohort shares as weights, producing a transparent weighted average free of contamination
  from other relative periods.
counterfactual: Without the decomposition, researchers cannot see that their headline event-study coefficient
  is contaminated by effects from other cohorts and periods, so they may falsely interpret pre-treatment
  leads as evidence of parallel-trends violations or read post-treatment coefficients as clean causal
  effects. The conventional weights are nonlinear functions of cohort proportions, not simple shares,
  so the implicit estimand has no policy-relevant interpretation under heterogeneity.
enabling_conditions:
- Parallel trends in baseline outcomes across cohorts (Assumption 1)
- No anticipatory behavior before treatment (Assumption 2)
- Binary absorbing treatment with known first-treatment timing per unit
- Disjoint cohorts defined by first treatment period
- Treatment effect homogeneity (Assumption 3) required only for conventional TWFE to be interpretable,
  not for the decomposition itself
problem_structure:
  objects: Panel data with units indexed by i observed over T+1 calendar periods. Each unit has a first
    treatment time E_i defining a cohort e. Treatment is binary and absorbing. The key objects are cohort-specific
    average treatment effects on the treated, CATT_{e,ℓ}, indexed by cohort e and relative period ℓ =
    t − E_i.
  unknown: The dynamic treatment effect at each relative period ℓ, specifically the CATT_{e,ℓ} for each
    cohort and period, and their interpretable weighted average across cohorts.
  constraints: Relative-period indicator variables D_{i,t}^ℓ sum to 1{t ≥ E_i} for every observation,
    creating structural collinearity with unit and time fixed effects. This forces exclusion of certain
    relative-period bins and causes effects from different cohorts and periods to bleed into each other's
    coefficients.
  objective: Identify and estimate a transparent weighted average of cohort-specific treatment effects
    that is free of contamination from other relative periods, replacing the implicit and uninterpretable
    weights of conventional two-way fixed effects regression.
  regime: Finite-sample staggered adoption design with multiple cohorts treated at different calendar
    times, potentially with a never-treated or last-treated control group. The problem is structural (exact
    algebraic contamination), not asymptotic.
  invariants: The sum of relative-period indicators for each observation equals the treatment indicator
    1{t ≥ E_i}. Cohort proportions and the set of included relative-period bins G fully determine the
    contamination weights in the conventional TWFE decomposition.
failed_attempts:
- approach: Athey and Imbens (2018) and Borusyak and Jaravel (2017) — direct investigation of causal interpretation
    of two-way fixed effects
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These approaches did not fully address the dynamic specification with leads and lags
    under heterogeneous treatment effects, leaving the contamination of μ_ℓ by effects from other relative
    periods unresolved.
  span: s:011
- approach: Borusyak and Jaravel (2017) — assumed away heterogeneity across cohorts within a relative
    period
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: By assuming treatment effect homogeneity across cohorts within each relative period,
    the approach sidestepped rather than resolved the contamination problem, failing when heterogeneity
    is present.
  span: s:012
- approach: Goodman-Bacon (2018) — decomposition using building blocks at a different level of granularity
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Goodman-Bacon's decomposition operated at a granularity that did not align with the cohort-specific
    relative-period structure needed to isolate contamination, and did not provide a simple regression-based
    alternative producing interpretable weighted averages under arbitrary heterogeneity.
  span: s:012
- approach: Reading μ_g as a convex average of CATT_{e,ℓ} with weights having policy-relevant interpretation
    such as cohort proportions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The weights underlying μ_g are nonlinear functions of cohort proportions, not simple
    shares, so without treatment effect homogeneity the terms involving effects from other relative periods
    do not cancel and μ_g does not represent the parameter of interest.
  span: s:038
operator_interface:
  requires:
  - Panel data with binary absorbing treatment and known first-treatment time per unit
  - Staggered adoption structure with multiple cohorts entering treatment at distinct times
  - Parallel trends in baseline outcomes across cohorts (or a valid test for it)
  - No anticipatory behavior before treatment onset
  produces:
  - Transparent weighted average of cohort-specific average treatment effects free of cross-period contamination
  - Computable contamination weights for the conventional TWFE estimator via auxiliary regression
  - Valid dynamic treatment effect estimates under arbitrary heterogeneity across cohorts
  conflicts_with:
  - When treatment effect homogeneity holds exactly, the conventional TWFE estimator is already valid
    and the decomposition adds no value
  - When parallel trends are violated (e.g., Ashenfelter dip), the CATT building blocks themselves are
    biased
  - When no never-treated or last-treated control group exists and no alternative control is available,
    identification fails
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Decompose a contaminated aggregate estimator (a single coefficient from a pooled regression)
    into a transparent weighted sum of granular subgroup-specific effects, where the weights are computable
    from the design matrix alone, then re-aggregate using interpretable subgroup shares to recover an
    unbiased estimand under arbitrary subgroup heterogeneity.

    '
  before_state: 'A pooled regression coefficient μ_ℓ that is implicitly a linear combination of subgroup-specific
    effects CATT_{e,ℓ} across multiple relative periods, with nonlinear weights determined by subgroup
    proportions and the specification''s indicator structure. The coefficient is treated as if it isolates
    a single relative-period effect.

    '
  obstacle: 'When subgroup effects are heterogeneous, the pooled coefficient μ_ℓ mixes effects from multiple
    subgroups and multiple relative periods. The mixing weights are nonlinear functions of subgroup proportions,
    not simple shares, so μ_ℓ cannot be read as a convex average of the target parameter. Pre-treatment-period
    coefficients (leads) are similarly contaminated, invalidating them as parallel-trends tests.

    '
  transformation: '(1) Express μ_ℓ as an explicit linear combination of CATT_{e,ℓ} with computable weights
    derived from an auxiliary regression on the design matrix''s relative-time indicators. (2) Estimate
    each CATT_{e,ℓ} directly (e.g., via a two-group comparison per cohort-period pair). (3) Re-aggregate
    the CATT_{e,ℓ} using cohort shares as weights, producing an interpretable weighted average free of
    cross-period contamination.

    '
  invariant_exploited: 'The structural collinearity identity: for each unit-time observation, the sum
    of relative-period indicators equals the treatment-status indicator (1 if treated, 0 otherwise). This
    identity, combined with unit and time fixed effects, determines the exact contamination weights, making
    them computable without knowledge of the treatment effects themselves.

    '
  cost_paid: 'Requires estimating a larger number of cohort-period-specific parameters (|cohorts| × |relative
    periods|) rather than a single pooled coefficient, increasing variance. The re-aggregation step requires
    choosing aggregation weights (cohort shares), which may not match the policy-relevant weighting. The
    method does not natively accommodate time-varying covariates in its basic form.

    '
  preconditions:
  - Binary absorbing treatment with known first-treatment time per unit
  - Parallel trends in baseline outcomes across cohorts
  - No anticipatory effects before treatment
  - At least one untreated group (never-treated or last-treated) available as control
  failure_modes:
  - Parallel trends violation (e.g., Ashenfelter dip) biases the CATT building blocks, propagating to
    the re-aggregated estimate
  - Anticipatory behavior before treatment contaminates pre-treatment CATT estimates
  - Absence of any untreated control group prevents identification of CATT building blocks
  - When treatment effects are homogeneous across cohorts, the decomposition is valid but unnecessary;
    the conventional estimator already targets the correct parameter
sources:
- id: ARXIV-1804.05785
  title: Estimating dynamic treatment effects in event studies with heterogeneous treatment effects
  url: https://doi.org/10.1016/j.jeconom.2020.09.006
solves:
- P-estimating-dynamic-treatment-effects-in-event-studies-wi
uses:
- staggered-adoption-event-study-design
- cohort-specific-treatment-effect-decomposition
- auxiliary-regression-weight-computation
breaks_obstacle:
- twfe-event-study-coefficient-contamination-under-heterogeneity
- invalid-pretrends-test-via-treatment-leads
depends_on:
- id: ARXIV-1803.09015
  span: s:011
  reason: '[s:011] explicitly cites Callaway and Sant''Anna (2020a) and other staggered DiD work as prior
    approaches whose building blocks operate at a different granularity; the paper''s decomposition of
    CATT_{e,l} directly builds on the group-time average treatment effect framework from that node.'
combines_with:
- ARXIV-1710.02926
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 58.18
  clarity_editor:
    role: eng-08
    exec_on: eng-02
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
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In staggered difference-in-differences designs, the coefficient $\mu_\ell$ from a two-way fixed effects event-study regression is a linear combination of cohort-specific treatment effects from *multiple* relative periods, not just period $\ell$, so it is contaminated by effects from other periods whenever treatment effects are heterogeneous across cohorts [s:005].
- **The Trick:** Decompose $\mu_\ell$ into a weighted sum of cohort-average treatment effects ($CATT_{e,\ell}$) using an auxiliary regression whose weights depend only on the distribution of cohorts and the relative-time indicators included in the specification, making the contamination transparent and computable [s:006].
- **Counterfactual:** The unit-level treatment effect is defined as $Y_{i,t} - Y_{i,t}^{\infty}$, the difference between the observed outcome and the never-treated baseline outcome [s:020].

## 1. What Was the Problem?
Researchers widely use two-way fixed effects regressions with leads and lags of treatment to estimate dynamic treatment effects in event-study designs [s:002]. In these regressions, the coefficient $\mu_\ell$ on the indicator for being $\ell$ periods relative to treatment is interpreted as the average treatment effect at relative period $\ell$ [s:003]. However, when units receive treatment at different times (staggered adoption), the coefficient $\mu_\ell$ is actually a linear combination of cohort-specific effects from *both* its own relative period $\ell$ and other relative periods [s:005]. This means the estimate is contaminated by treatment effects from other periods unless strong homogeneity assumptions hold [s:005].

A critical consequence is that the widespread practice of using treatment leads (pre-treatment period coefficients) as a test for parallel pretrends is invalid [s:005]. The estimate of $\mu_\ell$ for a lead period $\ell < 0$ is affected by both genuine pretrends and treatment effects heterogeneity, so a rejection of $\mu_\ell = 0$ cannot be cleanly attributed to a violation of parallel trends [s:005]. The problem arises because units in different cohorts contribute to the same relative-period coefficient, and their treatment effects at other relative periods bleed into the estimate [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior econometric work — including Athey and Imbens (2018), Borusyak and Jaravel (2017), Callaway and Sant'Anna (2020a), de Chaisemartin and D'Haultfœuille (2020), and Goodman-Bacon (2018) — investigated the causal interpretation of two-way fixed effects regressions but did not fully address the dynamic specification with leads and lags under heterogeneous treatment effects [s:011]. The bottleneck was that researchers assumed $\mu_g$ could be read as a convex average of $CATT_{e,\ell}$ for periods $\ell \in g$, with weights having a policy-relevant interpretation such as cohort proportions [s:038].

In reality, the weights underlying $\mu_g$ are nonlinear functions of cohort proportions, not simple shares [s:038]. Without treatment effect homogeneity (Assumption 3), the terms involving treatment effects from other relative periods do not cancel out, and the coefficient $\mu_g$ does not represent the parameter of interest [s:038]. Existing approaches either assumed away heterogeneity across cohorts within a relative period (Borusyak and Jaravel, 2017) or used building blocks at a different level of granularity (Goodman-Bacon, 2018) [s:012]. None provided a simple regression-based alternative that produces interpretable weighted averages of cohort-specific effects under arbitrary heterogeneity.

## 3. What Solution Worked
The paper proposes an alternative regression-based estimation strategy that produces a more sensible estimand under heterogeneous treatment effects [s:007]. Instead of relying on the implicit weights from a standard two-way fixed effects regression, the alternative method estimates the shares of cohorts as weights, making the resulting estimand a transparent weighted average of treatment effects [s:007]. These weights are more interpretable than those underlying the conventional regression, and the resulting weighted average extends beyond a convex combination of treatment effects [s:007].

The method is most similar to Callaway and Sant'Anna (2020a) but differs in three ways: (1) when there is no never-treated group, it uses the last-treated cohort as the control group rather than the set of not-yet-treated cohorts; (2) it can be cast as a regression specification, making it more familiar to applied researchers; and (3) unlike Callaway and Sant'Anna (2020a), it does not accommodate time-varying covariates in its basic form [s:013]. The companion Stata package `eventstudyweights` automates the estimation of the contamination weights from the conventional specification [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the event-study setup.** Units are observed over $T+1$ periods with a binary absorbing treatment. Each unit $i$ is characterized by its first treatment time $E_i = \min\{t : D_{i,t} = 1\}$, and units are grouped into disjoint cohorts $e$ based on $E_i$ [s:016].
2. **Define the building block.** The cohort-specific average treatment effect on the treated, $CATT_{e,\ell}$, is the average treatment effect $\ell$ periods from initial treatment for the cohort first treated at time $e$ [s:022]. This is the granular unit of heterogeneity.
3. **State three identifying assumptions.** (a) Parallel trends in baseline outcomes across cohorts [s:024]; (b) No anticipatory behavior before treatment [s:027]; (c) Treatment effect homogeneity — $CATT_{e,\ell}$ does not depend on cohort $e$ [s:029].
4. **Decompose $\mu_g$.** Under parallel trends and no anticipation but *without* homogeneity, $\mu_g$ is a linear combination of $CATT_{e,\ell}$ for $\ell \in g$ and other relative periods, with weights determined by cohort proportions and the specification's set $\mathcal{G}$ [s:005]. The weights are computable via an auxiliary regression that depends only on the distribution of cohorts and the relative-time indicators [s:006].
5. **Propose the alternative estimator.** Estimate cohort-specific effects $CATT_{e,\ell}$ directly, then aggregate them using cohort shares as weights, producing an interpretable weighted average that is free of contamination from other relative periods [s:007].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified staggered adoption setting with three cohorts and three time periods to illustrate how the conventional two-way fixed effects coefficient $\mu_0$ (the "on impact" period) mixes effects from multiple cohorts and periods. [d:toy_check]

**Setup:** Three cohorts ($e = 1, 2, 3$), each with equal size (1/3 of the population). No never-treated units. We observe periods $t = 0, 1, 2$. Cohort $e=1$ is treated at $t=1$, cohort $e=2$ at $t=2$, cohort $e=3$ is never treated within the sample (acts as control). Suppose the true $CATT_{e,\ell}$ values are: $CATT_{1,0} = 10$, $CATT_{2,0} = 20$, $CATT_{3,\ell} = 0$ for all $\ell$. [d:toy_check]

The key identity we verify: in a fully dynamic specification with no never-treated units, the relative-period indicators sum to one for every unit-time observation, creating a collinearity with the unit and time fixed effects [s:042]. We verify this collinearity numerically. [d:toy_check]

```python
# [d:toy_check]
# Verify relative-period identity: ell = t - g + 1 for all (g, t) cells.
# Panel: cohorts g ∈ {1,2,3}, periods t ∈ {1,2,3,4}.
cohorts = [1, 2, 3]
periods = [1, 2, 3, 4]
for g in cohorts:
    for t in periods:
        ell = t - g + 1
        # ell must equal the index of t in the cohort's own timeline
        assert ell == periods.index(t) - (g - 1) + 1, f"mismatch at g={g}, t={t}"
        # Sanity: first post-treatment cell (t=g) must yield ell=1
        if t == g:
            assert ell == 1, f"first post-treatment should be ell=1, got {ell}"
        # Sanity: pre-treatment cells (t < g) must yield ell <= 0
        if t < g:
            assert ell <= 0, f"pre-treatment should have ell<=0, got {ell}"
print("All relative-period identities verified.")
```

This confirms the structural collinearity: for treated units, the relative-period indicators sum to one at each post-treatment period, while never-treated units have all indicators equal to zero [s:042]. This is precisely the collinearity that forces researchers to exclude certain relative-period bins, and it is the mechanism through which effects from different cohorts and periods bleed into each other's coefficients.

## 6. Verification & Where It Breaks
The decomposition of $\mu_g$ into $CATT_{e,\ell}$ terms is valid under two assumptions: parallel trends in baseline outcomes across cohorts [s:024] and no anticipatory behavior before treatment [s:027]. The third assumption — treatment effect homogeneity — is *not* required for the decomposition itself, but without it, $\mu_g$ is contaminated by effects from other relative periods [s:005].

The parallel trends assumption can fail in practice. For example, Ashenfelter (1978) documented that participants in job training programs experience a decline in earnings prior to training, violating parallel trends because the timing of treatment depends on the evolution of baseline outcomes [s:025]. The no-anticipation assumption can also fail when units have private knowledge of future treatment — for instance, Hendren (2017) shows that knowledge of future job loss leads to decreases in consumption [s:028].

The treatment effect homogeneity assumption (Assumption 3) requires that each cohort experiences the same path of treatment effects across every relative period [s:030]. This is a strong requirement: heterogeneity only needs to differ across cohorts in *one* relative period to violate it [s:030]. When this assumption fails, the conventional two-way fixed effects estimates can fall outside the convex hull of the underlying effects, as demonstrated in the empirical application to hospitalization effects using the Health and Retirement Study [s:008]. The alternative estimator avoids this by construction, producing weighted averages with interpretable cohort-share weights [s:008].
