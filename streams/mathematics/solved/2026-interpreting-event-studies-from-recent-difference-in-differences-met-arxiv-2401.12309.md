---
schema_version: '2.1'
id: ARXIV-2401.12309
kind: solved_problem
title: Interpreting event-studies from recent difference-in-differences methods
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: aee35c27fd6941094ab6c8aaee134d2cd6b4aa17eec0ed7351ca3236b788243f
one_sentence_insight: Modern DiD event-study methods construct pre-treatment coefficients
  asymmetrically from post-treatment coefficients, creating spurious kinks or jumps
  at the treatment date even without any treatment effect.
the_trick: The asymmetry arises because CS uses short-differences (consecutive-period
  comparisons) for pre-treatment coefficients but long-differences (comparison to
  the period before treatment) for post-treatment coefficients, while BJS uses the
  earliest pre-treatment period as baseline for pre-treatment but the average of all
  pre-treatment periods for post-treatment. Deriving population-level formulas under
  a controlled DGP with a known linear parallel-trends violation exposes the structural
  mismatch, and switching to symmetric baselines (universal base period for CS, pre-treatment
  average for both sides in BJS) restores equivalence with TWFE.
counterfactual: Without recognizing this asymmetry, researchers apply visual heuristics
  familiar from TWFE event-studies—interpreting discontinuities at the treatment date
  as evidence of genuine treatment effects—and reach misleading conclusions about
  parallel trends validity.
enabling_conditions:
- Non-staggered (single-cohort) treatment timing so that all units share the same
  treatment period
- A controlled DGP with known ground-truth (no treatment effect, linear parallel-trends
  violation) enabling population-level coefficient derivation
- Software support for alternative base-period specifications (e.g., base_period='universal'
  in did, long2 in csdid)
problem_structure:
  objects: Event-study coefficient vectors {β_r} indexed by relative time r, estimated
    from panel data with treated and control groups observed over calendar periods
    t = −T̲, …, T̄. Each coefficient is a weighted combination of group-mean outcome
    differences across periods.
  unknown: The population-level value of each event-study coefficient β_r under a
    known DGP, and whether the resulting plot faithfully reflects parallel-trends
    violations versus genuine treatment effects.
  constraints: Pre-treatment coefficients must use a baseline period; the choice of
    baseline (consecutive vs. universal vs. earliest vs. average) is a free parameter
    that differs across methods and across pre/post treatment sides, creating structural
    asymmetry. No treatment effects are present by construction in the diagnostic
    DGP.
  objective: Ensure that event-study plots from modern DiD methods are numerically
    equivalent to dynamic TWFE event-studies in the non-staggered setting, so that
    visual heuristics for detecting parallel-trends violations remain valid.
  regime: Finite-sample panel with a single treatment cohort (non-staggered), balanced
    calendar-time panel, iid errors, and a linear parallel-trends violation parameterized
    by γ.
  invariants: Under the null of no treatment effect and a linear parallel-trends violation,
    the true TWFE coefficient β_r = γ·(r+1) is linear in r for all r regardless of
    sign; any deviation from linearity in a method's event-study plot is an artifact
    of the baseline-period asymmetry, not a treatment effect.
failed_attempts:
- approach: Applying TWFE visual heuristics (looking for kinks or jumps at the treatment
    date as evidence of treatment effects) to event-study plots produced by CS and
    BJS methods.
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Researchers implicitly assumed that event-study plots from CS and
    BJS could be interpreted using the same visual heuristics as TWFE plots, but nobody
    recognized the structural asymmetry in how these methods construct pre-treatment
    versus post-treatment coefficients, causing spurious kinks (CS) or jumps (BJS)
    at the treatment date even when no treatment effect exists.
  span: s:002
- approach: Adopting CS and BJS as replacements for TWFE to avoid contamination of
    event-study coefficients under heterogeneous effects and staggered timing.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: While Sun and Abraham (2021) showed TWFE coefficients can be contaminated
    by treatment effects at different relative times, the new methods were adopted
    without verifying that their default event-study plots preserve the same interpretive
    properties, leaving researchers unable to distinguish genuine treatment effects
    from baseline-period artifacts.
  span: s:004
operator_interface:
  requires:
  - A panel DGP with a known or hypothesized baseline period for each coefficient
    construction
  - A clear distinction between pre-treatment and post-treatment coefficient construction
    rules in the estimator
  - A controlled DGP or analytical derivation to expose the structural asymmetry before
    applying visual heuristics
  produces:
  - Symmetrically constructed event-study coefficients whose pre/post-treatment patterns
    are comparable to a reference specification
  - A diagnostic criterion (kink or jump at treatment date) that correctly distinguishes
    genuine treatment effects from baseline-construction artifacts
  conflicts_with:
  - Staggered treatment timing where the composition of units contributing to each
    coefficient changes across relative-time periods
  - In-sample imputation approaches that systematically attenuate pre-trend magnitudes
    by a factor of N₀/N
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Two estimators of the same population quantity construct their pre-treatment
    and post-treatment coefficients using structurally asymmetric baseline references
    (short-differences vs. long-differences, or earliest-period vs. average-of-pre-periods),
    producing spurious discontinuities at the treatment boundary that are indistinguishable
    from genuine effects under standard visual heuristics.

    '
  before_state: 'A panel dataset with treated and control units observed over multiple
    time periods, where an estimator produces event-study coefficients by comparing
    each unit''s outcome trajectory to a chosen baseline period, with the baseline
    choice differing between pre-treatment and post-treatment coefficient construction.

    '
  obstacle: 'The asymmetry in baseline-period selection between pre-treatment and
    post-treatment coefficients creates a structural kink or jump at the treatment
    date even when no treatment effect exists, which researchers misread as evidence
    of a genuine effect using visual heuristics calibrated to a symmetric reference
    specification.

    '
  transformation: 'Derive the population-level formula for each estimator''s event-study
    coefficients under a controlled DGP with a known violation of the identifying
    assumption and zero treatment effect; identify the specific baseline asymmetry
    (short-diff vs. long-diff, or earliest-period vs. average) responsible for the
    artifact; apply a symmetric baseline rule (e.g., universal pre-treatment baseline)
    to restore equivalence with the reference specification.

    '
  invariant_exploited: 'The algebraic identity that a two-group, two-period difference-in-differences
    coefficient is symmetric in the relative-time index r regardless of sign, so that
    any asymmetry in the constructed coefficients must originate from the baseline-period
    choice rather than from the data-generating process.

    '
  cost_paid: 'Using a universal baseline for pre-treatment coefficients discards the
    efficiency gain of short-differences (which have lower variance under spherical
    errors); using the pre-treatment average as baseline forces pre-treatment coefficients
    to average to zero by construction, which can mask genuine pre-trends.

    '
  preconditions:
  - A panel with a clearly defined treatment timing (single or staggered) and a designated
    pre-treatment period
  - The estimator's coefficient construction rule must be derivable in closed form
    or simulable under a controlled DGP
  - The researcher must distinguish between visual heuristics calibrated to one specification
    and those applied to another
  failure_modes:
  - In staggered settings the composition of units contributing to each event-study
    coefficient changes across relative-time periods, so symmetric baseline rules
    do not restore equivalence with the reference specification
  - In-sample imputation approaches attenuate pre-trend magnitudes by a factor of
    N₀/N, producing coefficients that still exhibit jumps at the treatment date even
    after baseline correction
  - When the pre-treatment average is used as baseline, the constraint that pre-treatment
    coefficients sum to zero can mislead researchers comparing pre- and post-treatment
    averages
sources:
- id: ARXIV-2401.12309
  title: Interpreting event-studies from recent difference-in-differences methods
  url: https://doi.org/10.1007/s42973-026-00235-x
solves:
- P-interpreting-event-studies-from-recent-difference-in-dif
uses: []
breaks_obstacle:
- asymmetric_baseline_artifact_in_event_study_coefficients
depends_on:
- id: ARXIV-2107.02637
  span: s:004
  reason: '[s:004] cites Sun and Abraham (2021) showing TWFE event-study coefficients
    are contaminated under heterogeneous effects and staggered timing, which is the
    motivating problem for the methods whose asymmetry this paper diagnoses.'
combines_with: []
provenance:
  memory_snapshot_sha: 248e53d96471
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 64.27
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The default event-study plots produced by recent difference-in-differences methods (Callaway–Sant'Anna and Borusyak–Jaravel–Spiess) do not match traditional TWFE event-study plots even in non-staggered settings, because they construct pre-treatment coefficients asymmetrically from post-treatment coefficients, creating spurious kinks or jumps at the treatment date [s:002].
- **The Trick:** The asymmetry arises because CS uses "short-differences" (consecutive-period comparisons) for pre-treatment coefficients but "long-differences" (comparison to the period before treatment) for post-treatment coefficients, while BJS uses the earliest pre-treatment period as the baseline for pre-treatment coefficients but the average of all pre-treatment periods for post-treatment coefficients [s:014][s:017].
- **Counterfactual:** Without recognizing this asymmetry, researchers would apply visual heuristics familiar from TWFE event-studies—looking for discontinuities at the treatment date as evidence of a genuine treatment effect—and reach misleading conclusions about parallel trends violations [s:019].

## 1. What Was the Problem?

Modern difference-in-differences analyses routinely report event-study plots showing differences in outcome trends between treated and comparison groups before and after treatment [s:003]. These plots serve two purposes: evaluating dynamic treatment effect patterns and providing visual evidence about parallel trends validity [s:003]. A discontinuity or kink near the treatment date is conventionally considered convincing evidence of a non-zero treatment effect rather than a smooth parallel trends violation [s:003]. However, the default event-study plots produced by software for several popular recent methods—including Callaway–Sant'Anna (CS) and Borusyak–Jaravel–Spiess (BJS)—do not match those of traditional dynamic TWFE specifications even when specialized to non-staggered treatment timing [s:005]. In a simulation with no treatment effect but a linear parallel trends violation (γ = 0.5), TWFE correctly shows a straight line, while CS produces a kink at treatment and BJS produces a sharp downward jump [s:007][s:010]. This means researchers could falsely interpret these artifacts as evidence of treatment effects [s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The development of recent DiD methods was motivated by legitimate concerns about TWFE specifications: Sun and Abraham (2021) showed that TWFE event-study coefficients can be "contaminated" by treatment effects at different relative times under heterogeneous effects and staggered timing [s:004]. This undermined confidence in TWFE event-studies for interpreting post-treatment dynamics [s:004]. However, researchers adopting these new methods implicitly assumed their event-study plots could be interpreted using the same visual heuristics as TWFE plots [s:002]. The bottleneck was that nobody recognized the structural asymmetry in how these methods construct pre-treatment versus post-treatment coefficients [s:014]. CS defaults to short-differences for pre-treatment (comparing consecutive periods r+1 vs r) but long-differences for post-treatment (comparing period r+1 vs period 0) [s:014][s:015]. BJS uses the earliest pre-treatment period −T̲ as the baseline for pre-treatment coefficients but the average of all pre-treatment periods for post-treatment coefficients [s:017]. This asymmetry is invisible unless one derives the population-level formulas under a known DGP [s:012].

## 3. What Solution Worked

The paper provides both a diagnostic explanation and practical fixes [s:006]. For CS, the solution is straightforward: use "long-differences" for pre-treatment coefficients as well, setting the baseline to the period before treatment for all coefficients [s:021]. This is implemented via `base_period = 'universal'` in the `did` R package and `long2` in the `csdid` Stata package, making CS event-studies numerically equivalent to dynamic TWFE in the non-staggered setting [s:021]. For BJS, the challenge is harder because the method uses all pre-treatment data for predicting post-treatment counterfactuals (which is efficient under spherical errors) [s:022]. One natural fix is to use the average of pre-treatment periods as the reference for both pre-treatment and post-treatment coefficients, which matches TWFE up to a constant vertical shift [s:023][s:024]. Alternatively, BJS recommends completely separating pre-trend testing from estimation, placing pre-treatment estimates on a different plot [s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Set up a controlled DGP:** Units are either treated at t=1 or never-treated, with outcomes Y_it(0) = γ·t·D_i + ε_it for treated and Y_it(0) = ε_it for controls, where ε_it are iid standard normal draws and γ = 0.5 [s:007]. There are no treatment effects (Y_it(1) = Y_it(0)), so any deviation from parallel trends is purely a violation, not a causal effect [s:007].
2. **Derive TWFE population coefficients:** The dynamic TWFE OLS coefficient β̂_r is a 2-group, 2-period DiD comparing periods r+1 and 0, which is symmetric in r regardless of sign [s:013]. Under the DGP, β_r = γ·(r+1), producing a straight line through the origin [s:013].
3. **Derive CS population coefficients:** CS pre-treatment coefficients are short-differences (β_r^CS = γ for r < 0), while post-treatment coefficients are long-differences (β_r^CS = γ·(r+1) for r ≥ 0) [s:014][s:015]. This creates a kink at r = 0: flat pre-trend at height γ, then upward slope post-treatment [s:015].
4. **Derive BJS population coefficients:** BJS pre-treatment coefficients compare period r+1 to the earliest period −T̲, while post-treatment coefficients compare period r+1 to the average of pre-treatment periods [s:017]. The average pre-treatment outcome for treated units equals −½·T̲·γ, creating a jump at zero [s:018].
5. **Verify empirically:** All three methods are applied to the same simulated dataset with 100 units (half treated), periods t = −15 to t = 10, confirming the theoretical predictions match the plotted event-studies [s:008][s:009].

## 5. Concrete Walkthrough / Core Equation

Let us verify the key algebraic identity: under the DGP where treated units have Y_it = γ·t + ε_it and controls have Y_it = ε_it, the TWFE event-study coefficient β_r equals γ·(r+1) for all r, while the CS pre-treatment coefficient equals γ (constant) for all r < 0 [d:toy_check]. This demonstrates the asymmetry: TWFE gives a linear pattern, CS gives a flat pre-trend then a kink [d:toy_check].

```python
# [d:toy_check]
import numpy as np

gamma = 0.5
# Simulate population-level expectations (no noise)
# Treated group mean outcome at time t: gamma * t
# Control group mean outcome at time t: 0

# TWFE coefficient: beta_r = (E[Y_treated|r+1] - E[Y_treated|0]) - (E[Y_control|r+1] - E[Y_control|0])
# = gamma*(r+1) - gamma*0 - 0 + 0 = gamma*(r+1)
r_values = np.arange(-3, 4)  # relative times -3 to 3
twfe_coeffs = gamma * (r_values + 1)

# CS pre-treatment (short-diff): beta_r = (E[Y_treated|r+1] - E[Y_treated|r]) - (E[Y_control|r+1] - E[Y_control|r])
# = gamma*(r+1) - gamma*r - 0 + 0 = gamma  for r < 0
cs_pre_coeffs = np.full(len(r_values[r_values < 0]), gamma)

# CS post-treatment (long-diff): beta_r = gamma*(r+1) for r >= 0
cs_post_coeffs = gamma * (r_values[r_values >= 0] + 1)

# Verify TWFE is linear: beta_r = gamma*(r+1)
assert np.allclose(twfe_coeffs, gamma * (r_values + 1))
# Verify CS pre-treatment is constant = gamma (the kink)
assert np.allclose(cs_pre_coeffs, gamma)
# Verify CS post-treatment matches TWFE for r >= 0
assert np.allclose(cs_post_coeffs, gamma * (r_values[r_values >= 0] + 1))
# Verify the kink: CS pre-treatment != TWFE pre-treatment (except at r=-1)
assert cs_pre_coeffs[0] != twfe_coeffs[0]  # gamma != gamma*(-3+1) = -gamma
```

## 6. Verification & Where It Breaks

The theoretical derivations are verified by simulation: with 100 units and γ = 0.5, the TWFE plot shows an approximately linear pre-trend continuing into post-treatment with no break, while CS shows flat pre-treatment coefficients with a kink at treatment, and BJS shows an upward pre-trend with a sharp downward jump at treatment [s:010]. The fix for CS (using `base_period = 'universal'`) makes its event-study numerically equivalent to TWFE in the non-staggered setting [s:021]. However, the analysis breaks down in staggered settings where the composition of units contributing to each event-study coefficient changes across relative time periods [s:028]. In staggered settings with balanced calendar-time panels, the panel is necessarily imbalanced in relative time, making aggregated event-studies harder to interpret [s:028]. Additionally, the BJS fix (using pre-treatment average as reference) guarantees that pre-treatment coefficients average to zero by construction, which can mislead researchers comparing averages before and after treatment [s:024]. The in-sample imputation approach used by `fect` and `did2s` packages systematically underestimates pre-trend magnitudes by a factor of N₀/N, producing attenuated coefficients that still show jumps at the treatment date [s:030].
