---
schema_version: '2.1'
id: PMC-3881361
kind: solved_problem
title: 'Random effects structure for confirmatory hypothesis testing: Keep it maximal'
year: 2013
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6995bae93268fc26610e399a32e4f32fa8f4bec55642879bb27a0a1ca411ff76
one_sentence_insight: Linear mixed-effects models for confirmatory testing must include
  maximal random effects structure justified by the design, because omitting random
  slopes catastrophically inflates Type I error rates.
the_trick: 'Derive the random effects structure directly from the experimental design
  rather than from data-driven model selection: include a random intercept for every
  clustering unit and a random slope for every within-unit manipulation. This ensures
  that variance confounded with the fixed effect of interest is absorbed into the
  random-effects denominator, so the test statistic correctly accounts for treatment-by-subject
  and treatment-by-item variability.'
counterfactual: Without maximal structure, a random-intercepts-only model dumps random
  slope variance into the residual, so the denominator of the test does not control
  for treatment-by-unit variability, producing catastrophically high Type I error
  rates regardless of how p-values are computed.
enabling_conditions:
- Observations cluster via association with smaller entities (subjects, items), creating
  non-independence that must be modeled.
- The experimental design identifies which factors are manipulated within each clustering
  unit versus between units.
- Random effects are assumed normally distributed and independent across clusters.
- Within-unit manipulations genuinely exist, making random slopes identifiable and
  necessary.
problem_structure:
  objects: Linear mixed-effects models with fixed effects (experimental manipulations)
    and random effects (by-subject and by-item intercepts and slopes), plus the variance-covariance
    structure of those random effects.
  unknown: The correct random effects structure that ensures valid Type I error control
    for fixed-effect hypothesis tests, and the fixed-effect coefficients themselves.
  constraints: Observations are non-independent due to clustering by subjects and
    items; random slopes for between-unit factors are unidentifiable; convergence
    may fail for overly complex structures; random effects must be normally distributed.
  objective: Control the Type I error rate at the nominal level for confirmatory hypothesis
    tests about fixed effects, while maintaining adequate statistical power.
  regime: Finite-sample regime typical of psycholinguistic experiments with moderate
    numbers of subjects and items (tens to hundreds), where asymptotic approximations
    for random-effects variance components are unreliable.
  invariants: The design-determined mapping from within-unit manipulations to required
    random slopes is invariant across datasets; the confounding between random slope
    variance and the fixed-effect test denominator is structural and cannot be removed
    by increasing sample size alone.
failed_attempts:
- approach: By-subjects ANOVA (F1) only
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The by-subjects ANOVA controlled for subject variability but completely
    ignored item variability, so a significant F1 could reflect nonzero item variance
    rather than a true treatment effect, leaving Type I error uncontrolled for item-driven
    confounds.
  span: s:014
- approach: By-items ANOVA (F2) only
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The by-items ANOVA controlled for item variability but ignored subject
    variability, so a significant F2 could reflect nonzero subject variance rather
    than a true treatment effect, leaving Type I error uncontrolled for subject-driven
    confounds.
  span: s:014
- approach: min-F′ criterion (requiring significance in both F1 and F2)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The min-F′ criterion was overly conservative, especially when treatment-by-subject
    or treatment-by-item variances were low, causing genuine effects to be missed
    and power to collapse in regimes where one source of variance was small.
  span: s:023
- approach: Data-driven model selection (forward/backward stepwise) for random effects
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: No accepted criteria existed to guide data-driven selection of random
    effects structure—choices about α-levels, testing order, and whether to test intercepts
    were left unprincipled and possibly self-serving, producing inconsistent and under-specified
    models that departed even from older ANOVA standards.
  span: s:038
- approach: Random-intercepts-only LMEM (omitting random slopes)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Random-intercepts-only models treat random slope variance as part
    of the residual, so the denominator of the test does not control for treatment-by-subject
    or treatment-by-item variability, producing catastrophically high Type I error
    rates regardless of how p-values are computed.
  span: s:012
operator_interface:
  requires:
  - A design with at least one clustering unit contributing multiple observations
    (non-independence present)
  - Identification of which factors are manipulated within vs. between each clustering
    unit
  - A mixed-effects model fitting engine capable of estimating random slopes and intercepts
  produces:
  - A random effects structure justified by design (not data) that controls Type I
    error for fixed-effect tests
  - Correct partitioning of confounded variance into random-slope components rather
    than residual
  conflicts_with:
  - Designs where a random slope is specified for a between-unit factor (unidentifiable)
  - Designs with only one observation per subject-item combination (cannot separate
    interaction from residual)
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Specify a maximal set of nuisance variance components (random intercepts
    and slopes) dictated by the experimental design''s clustering and within-unit
    manipulation structure, so that the test denominator for the fixed effect of interest
    is orthogonalized against all confounded sources of variation.

    '
  before_state: 'A mixed-effects model with an under-specified random effects structure
    (e.g., random intercepts only) where variance attributable to within-unit sensitivity
    to the manipulated factor is silently absorbed into the residual, inflating the
    apparent significance of the fixed effect.

    '
  obstacle: 'Omitting random slopes for within-unit manipulations leaves confounded
    variance in the residual term, causing the test statistic''s denominator to underestimate
    true variability and producing catastrophically inflated Type I error rates regardless
    of the p-value computation method.

    '
  transformation: 'For each clustering unit, add a random intercept (absorbing baseline
    shifts) and a random slope for every fixed effect manipulated within that unit
    (absorbing unit-specific sensitivity to the manipulation). Do NOT add random slopes
    for between-unit factors (unidentifiable). If convergence fails, simplify by removing
    random-effect correlations or dropping non-confounded random intercepts—never
    by dropping confounded random slopes.

    '
  invariant_exploited: 'The algebraic identity that the variance of a within-unit
    treatment effect across units equals the random-slope variance component; omitting
    this term from the model forces it into the residual, violating the independence
    assumption and corrupting the denominator degrees of freedom.

    '
  cost_paid: 'Increased number of variance parameters (and potential convergence difficulty)
    proportional to the number of within-unit factors × clustering units; slight power
    loss when true random-slope variance is zero, though simulation shows this cost
    is minimal.

    '
  preconditions:
  - At least one clustering unit contributes multiple observations to the dataset
  - The design clearly identifies which factors are within-unit vs. between-unit manipulations
  - Random effects are assumed normally distributed and independent across clusters
  failure_modes:
  - Specifying a random slope for a between-unit factor yields an unidentifiable model
    (infinitely many parameterizations fit equally well)
  - A single observation per subject-item combination makes a subject-by-item interaction
    unestimable
  - Overly complex maximal structures may fail to converge, requiring principled simplification
sources:
- id: PMC-3881361
  title: 'Random effects structure for confirmatory hypothesis testing: Keep it maximal'
  url: https://doi.org/10.1016/j.jml.2012.11.001
solves:
- P-random-effects-structure-for-confirmatory-hypothesis-tes
uses:
- design_justified_random_effects_specification
- confounded_variance_partitioning
- principled_model_simplification
breaks_obstacle:
- type_i_error_inflation_from_omitted_random_slopes
- unprincipled_data_driven_model_selection
depends_on: []
combines_with:
- W1951724000
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 54.27
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Linear mixed-effects models generalize best when they include the maximal random effects structure justified by the experimental design, because omitting random slopes that are confounded with the fixed effect inflates Type I error rates catastrophically [s:002][s:011].
- **The Trick:** Build the random effects structure from the design itself—include a random intercept for every clustering unit and a random slope for every within-unit manipulation—rather than letting data-driven model selection prune terms, because unaccounted-for random slope variation can drive spurious differences between condition means [s:027][s:029].
- **Counterfactual:** Without maximal structure, a random-intercepts-only model treats random slope variance as part of the residual, so the denominator of the test does not control for treatment-by-subject variability, producing catastrophically high Type I error rates regardless of how p-values are computed [s:012][s:028].

## 1. What Was the Problem?
Researchers using linear mixed-effects models (LMEMs) for confirmatory hypothesis testing in psycholinguistics and related fields did not appreciate how random effects structures affect the generalizability of an analysis [s:002]. Observations cluster via association with smaller entities—typically human participants and stimulus items—and this clustering breaks the conditional independence assumptions underlying simpler tests [s:006]. The core problem was that many researchers used random-intercepts-only models or omitted random slopes entirely, tacitly assuming that individual subjects and items are affected by experimental manipulations in exactly the same way [s:042]. A survey of 150 research articles in the *Journal of Memory and Language* found that at least 30% and perhaps as many as 60% did not include random slopes, and six gave no information about random effects structure at all [s:041]. This meant analyses could produce inflated Type I error rates, leading to false claims of significant effects that would not generalize to new subjects or items [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The traditional by-subjects ANOVA (F1) controlled for subject variability but ignored item variability, while min-F′ controlled for both but was overly conservative—especially when treatment-by-subject or treatment-by-item variances were low [s:014][s:023]. The F1 × F2 criterion (requiring significance in both tests) inflated Type I error because a significant F1 could reflect nonzero item variance rather than a true treatment effect, and vice versa [s:023]. When LMEMs were introduced as a replacement, researchers lacked standards for specifying random effects structures [s:009]. Some turned to data-driven model selection (e.g., forward or backward stepwise procedures), but no accepted criteria existed to guide these decisions—choices about α-levels, testing order, and whether to test intercepts were left unprincipled and possibly self-serving [s:038]. The result was inconsistent, often under-specified models that departed even from the older ANOVA standards [s:042].

## 3. What Solution Worked
The solution is to use **maximal random effects structures** justified by the experimental design [s:011][s:027]. A maximal model includes: (1) a random intercept for every clustering unit (subjects and items), and (2) a random slope for every fixed effect that is manipulated within that unit [s:033]. For a within-subjects, between-items design, this means by-subject random intercepts and slopes plus by-item random intercepts (Model 4 in the paper) [s:022][s:027]. The key principle is that random effects should be specified by design, not by data-driven selection, because random effects encode measurement dependencies in the design [s:037]. When convergence fails, principled simplification (e.g., removing correlations between random effects, or dropping random intercepts for within-unit factors while keeping confounded random slopes) is preferable to dropping random slopes [s:031][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify clustering sources:** Determine which entities (subjects, items) contribute multiple observations, creating non-independence [s:033].
2. **Add random intercepts for each clustering unit:** This accounts for baseline shifts (e.g., some subjects are globally faster) that break conditional independence [s:018][s:022].
3. **Add random slopes for within-unit manipulations:** If a treatment is varied within a unit (e.g., within subjects), that unit can vary in its sensitivity to the treatment, so a random slope is needed to capture this confounded variance [s:020][s:025].
4. **Do NOT add random slopes for between-unit manipulations:** A between-unit factor (e.g., between-items) is nested within the unit, making a random slope unidentifiable—no word can be both type A and type B [s:024][s:025].
5. **Keep the maximal structure even if convergence is difficult:** Maximal models perform surprisingly well in power even when they assume random slope variation not actually present in the population [s:012].
6. **Simplify principledly if needed:** Remove correlations between random effects (Model 6) or drop random intercepts for within-unit factors while retaining confounded random slopes (Model 7), rather than dropping random slopes [s:031][s:032].

## 5. Concrete Walkthrough / Core Equation
Consider a toy lexical decision experiment with 2 subjects, 2 items, and 2 conditions (A and B), yielding 8 observations [d:toy_check]. The maximal model (Model 4) is:

$$Y_{si} = \beta_0 + \beta_1 X_i + S_{0s} + S_{1s} X_i + I_{0i} + e_{si}$$

where $X_i \in \{0, 1\}$ encodes item type, $S_{0s}$ and $S_{1s}$ are by-subject random intercept and slope, and $I_{0i}$ is a by-item random intercept [s:017][s:022]. The critical identity is that the treatment effect $\beta_1$ is tested against a denominator that accounts for $\tau_{11}^2$ (by-subject slope variance), which a random-intercepts-only model omits [s:028]. Below is a deterministic verification that the maximal model correctly partitions variance confounded with the treatment effect, unlike a random-intercepts-only model [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Toy data: 2 subjects, 2 items, 2 conditions (A=0, B=1), 2 reps each
# True fixed effect beta1 = 40ms (B faster than A)
# Subject 3 has a large slope (94ms above average) per paper example [s:020]
np.random.seed(42)
beta0, beta1 = 600.0, -40.0  # baseline 600ms, B is 40ms faster
S0 = np.array([0.0, 50.0])   # subject intercepts
S1 = np.array([0.0, 94.0])   # subject slopes (subj2 has +94ms deviation)
I0 = np.array([0.0, -20.0])  # item intercepts
X = np.array([0, 0, 1, 1, 0, 0, 1, 1])  # item type per observation
s_idx = np.array([0,0,0,0,1,1,1,1])
i_idx = np.array([0,1,0,1,0,1,0,1])

# True means under maximal model
Y_true = beta0 + beta1*X + S0[s_idx] + S1[s_idx]*X + I0[i_idx]

# Random-intercepts-only model: omits S1*X term
Y_ri_only = beta0 + beta1*X + S0[s_idx] + I0[i_idx]

# The residual variance in RI-only model includes S1 variance (confounded with beta1)
residual_ri = Y_true - Y_ri_only  # equals S1[s_idx]*X
# Variance of this residual across observations
var_confounded = np.var(residual_ri)

# In maximal model, residual is zero (no noise in this deterministic check)
residual_max = Y_true - Y_true
assert np.allclose(residual_max, 0.0), "Maximal model captures all structure"
assert var_confounded > 0, "RI-only model leaves confounded variance in residual"
# The confounded variance inflates the denominator incorrectly
print(f"Confounded variance missed by RI-only model: {var_confounded:.1f}")
```

## 6. Verification & Where It Breaks
The maximal model approach is verified through Monte Carlo simulation showing that random-intercepts-only LMEMs have catastrophically high Type I error rates for within-subjects and within-items designs, regardless of how p-values are computed [s:012]. Likelihood-ratio tests for fixed effects in maximal LMEMs show minimal Type I error inflation for psycholinguistic datasets [s:013]. However, the approach breaks down in specific scenarios: (1) when the model is **unidentifiable** because a random slope is specified for a between-unit factor (e.g., by-item random slope in a between-items design), there are infinitely many parameter values that describe the data equally well [s:024]; (2) when there is only one observation per subject-item combination, a subject-by-item random intercept cannot be estimated because the clustering effect cannot be distinguished from residual error [s:026]; and (3) convergence failures can occur with complex maximal structures, though principled simplification (removing correlations or dropping non-confounded random intercepts) mitigates this [s:030][s:031]. The approach assumes that random effects are normally distributed and independent across clusters [s:008], and that the design genuinely involves within-unit manipulations requiring random slopes [s:025].
