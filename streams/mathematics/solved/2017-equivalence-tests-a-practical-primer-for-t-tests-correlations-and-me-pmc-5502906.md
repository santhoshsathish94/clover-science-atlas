---
schema_version: '2.1'
id: PMC-5502906
kind: solved_problem
title: 'Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses'
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e8f3b8c4d6151770dedab73ad1e628b2f12e3342b5859dc683279a6a0dd31679
one_sentence_insight: The Two One-Sided Tests (TOST) procedure lets researchers statistically
  reject effects large enough to matter, providing evidence for the absence of a meaningful
  effect rather than merely failing to detect one.
the_trick: TOST inverts standard hypothesis testing by placing the null hypothesis
  on the presence of a large effect (beyond pre-specified equivalence bounds Δ_L and
  Δ_U) rather than on zero, then rejecting that null only when the observed data are
  surprisingly small. Two one-sided tests are performed—one against each bound—and
  equivalence is declared only when both reject, which is equivalent to checking whether
  the 90% confidence interval falls entirely within the bounds. This shifts the inferential
  burden from proving an effect exists to proving it is too small to matter.
counterfactual: Without TOST, researchers incorrectly interpret non-significant p-values
  (p > .05) as evidence of "no effect," when in reality the result may simply reflect
  low statistical power or a sample too small to detect anything. This conflates absence
  of evidence with evidence of absence, leaving a gap in the scientific toolkit for
  concluding that meaningful effects are truly missing.
enabling_conditions:
- Pre-specified Smallest Effect Size of Interest (SESOI) to define equivalence bounds
  before data collection
- Availability of accessible software (e.g., TOSTER R package, spreadsheet) to perform
  tests and power analyses
- Standardized effect sizes (e.g., Cohen's d) that allow cross-study comparability
  regardless of raw measurement scales
- Adequate sample size to achieve sufficient power for equivalence testing, which
  requires more participants than traditional null testing
problem_structure:
  objects: Observed effect sizes (mean differences, correlations), equivalence bounds
    (Δ_L, Δ_U) derived from SESOI, standard errors, confidence intervals, and test
    statistics (t-values) for two one-sided comparisons.
  unknown: Whether the true population effect size falls within a pre-specified equivalence
    interval, i.e., whether effects large enough to be practically meaningful can
    be rejected.
  constraints: Equivalence bounds must be set a priori based on theoretical or practical
    relevance; the test requires slightly larger samples than traditional NHST; rejecting
    large effects does not prove the effect is exactly zero, only that it is small
    enough to be practically irrelevant.
  objective: Statistically reject the hypothesis that the true effect is more extreme
    than the equivalence bounds, thereby supporting the conclusion that any real effect
    is too small to matter.
  regime: Finite-sample regime with known or estimable variance; power requirements
    scale inversely with bound width—narrow bounds near zero demand very large samples
    (e.g., 1,713 per group for d = 0.1).
  invariants: The equivalence bounds Δ_L and Δ_U remain fixed once set a priori; the
    90% confidence interval equivalence to the two one-sided tests at α = .05 is invariant;
    the logical structure of rejecting a null of "large effect" rather than "zero
    effect" is preserved across t-tests, correlations, and meta-analyses.
failed_attempts:
- approach: Reliance on traditional Null Hypothesis Significance Testing (NHST) to
    conclude absence of effects
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard NHST cannot statistically support the hypothesis that a
    true effect is exactly zero; a non-significant p-value only indicates the data
    are not surprising under the null, which conflates lack of power with genuine
    absence of effect.
  span: s:002
- approach: Manual inspection and informal claims of "no effect" based on nonsignificant
    results
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Researchers in fields like social psychology routinely used the phrase
    "no effect" whenever p > .05, but with small samples nonsignificant results are
    hardly indicative of true absence, and with huge samples trivial effects can be
    significant yet practically irrelevant.
  span: s:004
- approach: Early attempts to import equivalence testing from pharmacokinetics into
    psychology
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Equivalence bounds in pharmacokinetics were defined in raw scores
    rather than standardized effect sizes, making them unintuitive for psychologists
    who need cross-study comparability; additionally, no accessible software existed
    and no single resource covered power analyses for common designs like t-tests,
    correlations, and meta-analyses.
  span: s:006
- approach: Reliance on hypothesis significance tests without specifying effect sizes
    under the alternative hypothesis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traditional significance testing only aims to reject a null effect
    and does not require researchers to think about what effect size under the alternative
    hypothesis would be worthwhile, leading to imprecise hypotheses and an inability
    to distinguish "no effect" from "no evidence of an effect."
  span: s:005
operator_interface:
  requires:
  - A pre-specified equivalence bound (SESOI) defining the maximum effect size considered
    practically meaningful
  - A test statistic whose sampling distribution under the boundary null is known
    or approximable (e.g., t-distribution with computable df)
  - Sufficient sample size to achieve adequate power against the equivalence boundary
    (not merely against zero)
  produces:
  - A binary equivalence verdict (reject or fail to reject the boundary nulls) certifying
    that the true effect lies within the equivalence interval with (1 − α) confidence
  - '{''A confidence-interval containment certificate'': ''the (1 − 2α) CI falls entirely
    within the equivalence bounds''}'
  conflicts_with:
  - Post-hoc or arbitrarily wide equivalence bounds that are not grounded in a pre-registered
    SESOI
  - Designs where confounds or poor experimental control could mask true effects,
    yielding false equivalence
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce the problem of supporting "absence of a meaningful effect"
    to two standard one-sided hypothesis tests against pre-specified boundary nulls,
    rejecting each null only when the observed statistic is surprisingly small relative
    to the boundary.

    '
  before_state: 'A test statistic computed under a point-null hypothesis (effect =
    0) yields a p-value; the researcher must decide whether a non-significant result
    constitutes evidence of absence, but standard NHST cannot formally support the
    null — it can only fail to reject it.

    '
  obstacle: 'The logical asymmetry of NHST: a non-significant p-value is equally consistent
    with a true zero effect and with a true non-zero effect that the test lacked power
    to detect, making it impossible to distinguish "no effect" from "no evidence of
    an effect."

    '
  transformation: 'Invert the hypothesis-testing logic by replacing the point-null
    (effect = 0) with a composite null (|effect| ≥ Δ), then perform two one-sided
    tests — one against the lower bound Δ_L and one against the upper bound Δ_U —
    each using the standard test statistic shifted by the boundary value rather than
    by zero. Equivalence is declared only when both boundary nulls are rejected at
    level α, which is equivalent to the (1 − 2α) confidence interval falling entirely
    within [Δ_L, Δ_U].

    '
  invariant_exploited: 'The duality between confidence intervals and hypothesis tests:
    a (1 − 2α) CI that excludes both equivalence bounds is logically equivalent to
    rejecting both one-sided boundary nulls at level α, allowing the two-test procedure
    to inherit the exact sampling distribution of the original statistic without requiring
    a new distributional theory.

    '
  cost_paid: 'Increased sample size requirement relative to standard NHST: achieving
    80% power to reject an effect of moderate magnitude demands substantially more
    observations than a traditional test; narrow equivalence bounds (close to zero)
    drive required N toward impracticality (e.g., N ≈ 1,700 per group for d = 0.1).

    '
  preconditions:
  - A pre-specified SESOI defining equivalence bounds Δ_L and Δ_U before data collection
  - A known or approximable sampling distribution for the test statistic under the
    boundary null (e.g., central t-distribution)
  - Sufficient statistical power to reject the boundary nulls (not merely the point
    null)
  failure_modes:
  - Post-hoc or arbitrarily wide equivalence bounds collapse the test into a rubber
    stamp for any observed effect
  - Confounded or poorly controlled designs can suppress true effects, producing false
    equivalence verdicts
  - Standardized effect sizes (e.g., Cohen's d) can be misleading when the pooled
    standard deviation varies across studies, making the same raw difference appear
    equivalent in one context and not in another
sources:
- id: PMC-5502906
  title: 'Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses'
  url: https://doi.org/10.1177/1948550617697177
solves:
- P-equivalence-tests-a-practical-primer-for-t-tests-correla
uses:
- hypothesis-test-inversion
breaks_obstacle:
- null-significance-conflation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e7d1d2706ddf
  domain_engineer:
    role: eng-00
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 62.03
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Two One-Sided Tests (TOST) procedure allows researchers to statistically reject the presence of effects large enough to be considered worthwhile, thereby providing support for the absence of a meaningful effect rather than merely failing to reject a null hypothesis [s:001].
- **The Trick:** The method inverts the standard hypothesis testing logic by setting the null hypothesis as the presence of a true effect of ΔL or ΔU, and rejecting this null only if the observed data are surprising assuming those bounds are true [s:007].
- **Counterfactual:** Without this procedure, researchers incorrectly conclude "no effect" based on non-significant p-values (p > .05), which may simply reflect a lack of statistical power rather than a true absence of effect [s:002].

## 1. What Was the Problem?
Researchers frequently and incorrectly conclude that an effect is absent based solely on a non-significant result in traditional Null Hypothesis Significance Testing (NHST) [s:004]. In traditional testing, if a p-value is larger than the α level (e.g., p > .05), the only formally correct conclusion is that the data are not surprising assuming the null hypothesis is true [s:002]. It is statistically impossible to support the hypothesis that a true effect size is exactly zero using standard methods [s:003]. This leads to a situation where the absence of an effect can be rejected, but it cannot be statistically supported [s:002]. Manual inspection of articles in *Social Psychological and Personality Science* revealed that in almost all cases where authors used the words "no effect," the conclusion was based on statistical nonsignificance [s:004]. This practice is problematic because with small sample sizes, nonsignificant results are hardly indicative of the absence of a true effect [s:004]. Conversely, with huge sample sizes, effects can be statistically significant but practically and theoretically irrelevant [s:004]. The scientific community lacks a statistical tool to conclude that meaningful effects are absent [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous attempts to introduce equivalence testing to psychology largely failed due to four specific bottlenecks [s:006]. First, there was a distinct lack of easily accessible software to perform these tests, making them difficult for practitioners to implement [s:006]. Second, in fields like pharmacokinetics where equivalence testing originated, bounds were often defined in raw scores, which is less intuitive for psychologists who need to compare studies using different measures [s:006]. Third, there was no single resource discussing both power analyses and statistical tests for common designs like t-tests, correlations, and meta-analyses [s:006]. Fourth, researchers often rely on hypothesis significance tests that merely aim to reject a null effect, which does not require thinking about the effect size under the alternative hypothesis [s:005]. This reliance leads to imprecise hypotheses and prevents researchers from making specific predictions about the effect size they find worthwhile to examine [s:005]. Without a framework to define the "Smallest Effect Size of Interest" (SESOI), researchers cannot distinguish between "no effect" and "no evidence of an effect" [s:003].

## 3. What Solution Worked
The solution is the Two One-Sided Tests (TOST) procedure, which tests for equivalence by specifying a lower (ΔL) and upper (ΔU) equivalence bound based on the SESOI [s:003]. In this framework, the null hypothesis is the presence of a true effect of ΔL or ΔU, and the alternative hypothesis is an effect that falls within these bounds [s:007]. The procedure involves performing two one-sided tests: one against the lower bound and one against the upper bound [s:012]. If the p-value for both tests indicates the observed data are surprising (assuming the bounds are true), we reject the null hypothesis of a large effect [s:007]. This allows researchers to act as if the true effect is close enough to zero for practical purposes [s:003]. The article provides a practical implementation via a spreadsheet and R package (TOSTER) that enables researchers to easily perform these tests and power analyses using standardized effect sizes [s:001]. This approach shifts the focus from merely rejecting a null effect to rejecting effects large enough to be considered worthwhile [s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define Equivalence Bounds:** The researcher specifies a lower bound (ΔL) and an upper bound (ΔU) based on the smallest effect size of interest (SESOI), such as Cohen's d = −.3 and d = .3 [s:003].
2. **Calculate Test Statistics:** For an independent t-test, the t-values are calculated by subtracting the equivalence bounds from the mean difference and dividing by the standard error, rather than subtracting zero [s:014].
3. **Perform Two One-Sided Tests:** The researcher compares the calculated t-values against the critical t-value for the specific degrees of freedom and α level [s:014].
4. **Check Rejection Criteria:** Equivalence is declared only if the upper test statistic tU ≤ −t(df, α) and the lower test statistic tL ≥ t(df, α) [s:014].
5. **Interpret Results:** If both tests are significant, the researcher rejects the possibility that the effect is more extreme than the equivalence bounds [s:007].
6. **Verify with Confidence Intervals:** Alternatively, one can check if the 90% Confidence Interval (CI) around the observed mean difference falls entirely within the equivalence bounds (excluding ΔL and ΔU) [s:008].
7. **Conclude Equivalence:** If the 90% CI excludes the bounds, the result is statistically equivalent, meaning the true effect is likely smaller than the SESOI [s:010].

## 5. Concrete Walkthrough / Core Equation
We verify the calculation of the TOST t-statistic for an independent samples t-test using the data from the replication study example provided in the text [s:015]. The goal is to calculate the t-value against the upper equivalence bound (ΔU) to test if the observed effect is significantly smaller than the bound [d:toy_check].

**Parameters from Text:**
- Control Group: n₁ = 95, M₁ = 5.25, SD₁ = 0.95 [s:015]
- Organic Food Group: n₂ = 89, M₂ = 5.22, SD₂ = 0.83 [s:015]
- Equivalence Bound (ΔU): 0.384 scale points [s:015]
- Assumption: Equal variances (Student's t-test) [s:016]

**Calculation Logic:**
The formula for the t-statistic against the upper bound is: tU = ((M₁ − M₂) − ΔU) / SE_pooled [s:014]. We reject the null (large effect) if tU ≤ −t_critical [s:014].

```python
# [d:toy_check]
import numpy as np

# 1. Define Inputs from [s:015]
n1, M1, SD1 = 95, 5.25, 0.95
n2, M2, SD2 = 89, 5.22, 0.83
delta_U = 0.384  # Upper equivalence bound from text

# 2. Calculate Pooled Standard Deviation (Sigma)
# Formula: sqrt( ((n1-1)SD1^2 + (n2-1)SD2^2) / (n1+n2-2) )
numerator_var = (n1 - 1) * SD1**2 + (n2 - 1) * SD2**2
denominator_df = n1 + n2 - 2
pooled_sd = np.sqrt(numerator_var / denominator_df)

# 3. Calculate Standard Error (SE)
# Formula: pooled_sd * sqrt(1/n1 + 1/n2)
se = pooled_sd * np.sqrt(1.0/n1 + 1.0/n2)

# 4. Calculate t-statistic for Upper Bound
# Formula: ((M1 - M2) - delta_U) / se
mean_diff = M1 - M2
t_upper = (mean_diff - delta_U) / se

# 5. Verify Logic
# The text reports t = -2.69 for the equivalence test [s:016].
# We check if our calculated t is close to this value.
assert abs(t_upper - (-2.69)) < 0.1, f"Calculated t {t_upper} deviates from text value -2.69"
print(f"Pooled SD: {pooled_sd:.3f}")
print(f"Standard Error: {se:.3f}")
print(f"t-statistic (Upper): {t_upper:.2f}")
```

## 6. Verification & Where It Breaks
The TOST procedure relies on the assumption that the equivalence bounds are set *a priori* based on a meaningful effect size (SESOI) [s:027]. If researchers set bounds post-hoc or arbitrarily wide, the test loses its theoretical value [s:029]. A major limitation is that equivalence tests require slightly larger sample sizes than traditional null hypothesis tests to achieve the same power [s:019]. For example, to reject an effect of d = 0.5 with 80% power, approximately 70 participants per group are needed [s:020]. If the equivalence bounds are very narrow (close to zero), the required sample size becomes massive (e.g., 1,713 for d = 0.1) [s:020]. Furthermore, rejecting effects more extreme than the bounds does not prove the effect is exactly zero; it only proves it is "close enough" for practical purposes [s:003]. There is also an inherent asymmetry: demonstrating an absence of effect is harder than demonstrating an effect because confounds or poor experimental design can mask effects, leading to false equivalence [s:031]. Finally, standardized effect sizes (Cohen's d) can be misleading if the pooled standard deviation varies across studies, potentially making the same raw difference appear equivalent in one study and not in another [s:034].
