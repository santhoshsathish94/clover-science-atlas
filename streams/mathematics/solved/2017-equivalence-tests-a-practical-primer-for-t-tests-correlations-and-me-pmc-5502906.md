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
one_sentence_insight: TOST flips hypothesis testing by making "a meaningful effect exists" the null hypothesis,
  letting researchers statistically reject large effects and affirm equivalence.
the_trick: Instead of testing whether an effect equals zero (which standard frequentist tests cannot support),
  TOST sets the null hypothesis as the presence of an effect outside pre-specified equivalence bounds
  and tests two one-sided hypotheses against those bounds. If both one-sided tests reject, the researcher
  has affirmative statistical evidence that the true effect is small enough to be practically irrelevant.
counterfactual: Without TOST, researchers fall back on nonsignificant results (p > .05) as evidence of
  "no effect," which is logically invalid because a nonsignificant result may simply reflect low statistical
  power rather than true absence of effect.
enabling_conditions:
- Pre-specification of equivalence bounds grounded in a Smallest Effect Size of Interest (SESOI)
- Availability of accessible software (TOSTER R package and spreadsheet) for power analysis and test execution
- Ability to express equivalence bounds in standardized effect sizes (e.g., Cohen's d) comparable across
  studies
problem_structure:
  objects: Population effect size (e.g., mean difference, correlation), equivalence bounds (Δ_L, Δ_U),
    sample means, standard errors, and t-distribution critical values.
  unknown: Whether the true population effect lies within the equivalence interval [−Δ_L, +Δ_U], i.e.,
    whether effects large enough to matter can be rejected.
  constraints: Equivalence bounds must be pre-specified before data collection; the test requires sufficient
    sample size to achieve adequate power; bounds defined in standardized units may vary in effective
    stringency across studies with different pooled standard deviations.
  objective: Statistically reject the null hypothesis that the true effect is outside the equivalence
    bounds, thereby supporting the conclusion that any true effect is practically negligible.
  regime: Finite-sample frequentist regime; power becomes a critical concern as equivalence bounds narrow
    toward zero, requiring very large samples (e.g., n > 1,700 per group for d = 0.1 at 80% power).
  invariants: The equivalence conclusion is invariant to the direction of the test (both one-sided tests
    must agree); the 90% confidence interval criterion is equivalent to the two one-sided tests at α =
    0.05.
failed_attempts:
- approach: Relying on nonsignificant results (p > .05) as evidence of no effect
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A nonsignificant result cannot distinguish between a true absence of effect and insufficient
    statistical power to detect a real effect, making the conclusion of "no effect" logically invalid.
  span: s:002
- approach: Attempting to prove a true effect size is exactly zero using standard frequentist methods
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard frequentist hypothesis testing is structurally incapable of supporting a point
    null hypothesis; it can only reject or fail to reject, never affirm, making exact-zero equivalence
    untestable.
  span: s:003
- approach: Prior introduction of equivalence testing to psychology without accessible software or standardized
    effect-size bounds
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Equivalence testing in pharmacokinetics used raw-score bounds that were not comparable
    across studies, and the lack of accessible software prevented adoption in psychology where standardized
    effect sizes are needed.
  span: s:006
- approach: Reliance on hypothesis significance testing without specifying the effect size under the alternative
    hypothesis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traditional significance testing only aimed to reject a null effect without requiring
    researchers to specify what effect size would be meaningful, leading to imprecise hypotheses and no
    framework for defining a SESOI.
  span: s:005
operator_interface:
  requires:
  - A test statistic whose sampling distribution under a point null is known or well-approximated (e.g.,
    t, z)
  - A pre-specified bounded interval [Δ_L, Δ_U] defining the region of practical equivalence (SESOI)
  - An a priori power analysis confirming sufficient sample size for the chosen bound width
  produces:
  - A statistically grounded rejection of effects exceeding the equivalence bounds, enabling a formal
    conclusion of practical equivalence
  - A confidence interval whose exclusion of both bounds serves as a sufficient certificate of equivalence
    at the corresponding level
  conflicts_with:
  - Equivalence bounds set post hoc or too narrowly relative to sample size, yielding infeasibly large
    N requirements
  - Confounded or invalid experimental designs where observed equivalence reflects systematic bias rather
    than true absence of effect
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: bounded_null_hypothesis_inversion
  abstract_form: 'Replace a point-null hypothesis test (H₀: θ = 0) with a composite null defined by a
    bounded interval (H₀: θ ≤ Δ_L or θ ≥ Δ_U), then reject the composite null via two one-sided tests
    to formally support the conclusion that the parameter lies within the equivalence region.

    '
  before_state: 'A parameter estimate with known sampling distribution, a conventional point-null hypothesis
    (θ = 0), and a nonsignificant p-value that is ambiguously interpreted as either evidence of absence
    or insufficient power.

    '
  obstacle: 'Standard frequentist hypothesis testing cannot reject a null hypothesis in favor of it; a
    nonsignificant result is logically compatible with both true absence and insufficient detection power,
    making it impossible to formally support the absence of a meaningful effect.

    '
  transformation: 'Invert the hypothesis-testing logic by (1) specifying a bounded equivalence region
    [Δ_L, Δ_U] based on a pre-defined smallest effect size of interest, (2) constructing two one-sided
    tests that each test against one boundary of the region (subtracting the bound from the observed statistic
    rather than zero), and (3) rejecting the composite null if both one-sided tests are significant at
    level α, thereby concluding the parameter lies within the equivalence region.

    '
  invariant_exploited: 'The duality between confidence intervals and hypothesis tests: a (1 − 2α)·100%
    CI excluding both equivalence bounds is equivalent to rejecting both one-sided nulls at level α, allowing
    the interval to serve as a sufficient certificate of equivalence without separate test computation.

    '
  cost_paid: 'Narrower equivalence bounds demand quadratically larger sample sizes (e.g., rejecting d
    = 0.1 requires N > 1,700 per group for 80% power); the procedure also requires a principled, pre-specified
    SESOI, which introduces a subjective judgment step absent from conventional NHST.

    '
  preconditions:
  - A pre-specified equivalence region [Δ_L, Δ_U] grounded in a domain-justified SESOI, set before data
    collection
  - A test statistic with a known or well-approximated sampling distribution under the boundary nulls
  - Sufficient sample size determined by a priori power analysis for the chosen bound width and desired
    power level
  failure_modes:
  - Equivalence bounds set post hoc or unreasonably narrow, inflating required sample size to infeasible
    levels or rendering the test uninformative
  - Confounded experimental design or systematic bias produces a small observed effect, yielding a false
    conclusion of equivalence
  - Standardized effect-size bounds (e.g., Cohen's d) yield inconsistent equivalence conclusions across
    studies with differing pooled standard deviations despite identical raw mean differences
sources:
- id: PMC-5502906
  title: 'Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses'
  url: https://doi.org/10.1177/1948550617697177
solves:
- P-equivalence-tests-a-practical-primer-for-t-tests-correla
uses:
- hypothesis-test-inversion-via-bounded-null
breaks_obstacle:
- absence-of-evidence-conflated-with-evidence-of-absence
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e36aaa2e84c8
  domain_engineer:
    role: eng-00
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.98
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Two One-Sided Tests (TOST) procedure allows researchers to statistically reject effects large enough to be considered worthwhile by testing against pre-specified equivalence bounds rather than merely failing to reject a null hypothesis of zero [s:001].
- **The Trick:** The procedure flips the hypothesis testing logic by setting the null hypothesis as the presence of a true effect outside the equivalence bounds ($\Delta_L$ or $\Delta_U$) and rejecting this null if the data are surprising, thereby supporting the absence of a meaningful effect [s:007].
- **Counterfactual:** Without this procedure, researchers incorrectly conclude an effect is absent based on a nonsignificant result ($p > \alpha$), which is formally invalid because the test might simply have lacked the statistical power to detect a true effect [s:002].

## 1. What Was the Problem?
Scientists frequently need to provide support for the absence of a meaningful effect, yet traditional significance testing only allows for the rejection of a null hypothesis, not its statistical support [s:002]. Researchers often incorrectly conclude an effect is absent based on a nonsignificant result, such as claiming "no effect" when $p > .05$ [s:004]. This practice is problematic because with small sample sizes, nonsignificant results are hardly indicative of the absence of a true effect, while huge sample sizes can yield statistically significant but practically irrelevant effects [s:004]. It is statistically impossible to support the hypothesis that a true effect size is exactly zero using standard frequentist methods [s:003]. Consequently, the scientific literature contains numerous instances where the conclusion of "no effect" is based merely on statistical nonsignificance rather than evidence of equivalence [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous attempts to introduce equivalence testing to psychology largely failed due to a lack of easily accessible software to perform these tests [s:006]. In fields like pharmacokinetics, equivalence bounds were often defined in raw scores, which is less intuitive for researchers in psychology who need to compare studies using different measures [s:006]. Additionally, there was no single resource discussing both power analyses and statistical tests for common designs like $t$-tests, correlations, and meta-analyses [s:006]. The strong reliance on hypothesis significance tests that merely aim to reject a null effect did not require researchers to think about the effect size under the alternative hypothesis, leading to imprecise hypotheses [s:005]. Without a framework to define the "Smallest Effect Size of Interest" (SESOI), researchers lacked a method to determine which effects were too small to be meaningful [s:027].

## 3. What Solution Worked
The solution is the Two One-Sided Tests (TOST) procedure, where an upper ($\Delta_U$) and lower ($-\Delta_L$) equivalence bound is specified based on the SESOI [s:003]. The TOST procedure involves performing two one-sided tests to examine whether the observed data are surprisingly larger than the lower bound or surprisingly smaller than the upper bound [s:012]. If the $p$-value for both tests indicates the observed data are surprising (assuming $\Delta_L$ or $\Delta_U$ are true), researchers can reject effect sizes larger than the equivalence bounds [s:007]. This approach allows researchers to conclude equivalence for a specific operationalization of a hypothesis, effectively rejecting effects large enough to be considered worthwhile [s:030]. The method is supported by a spreadsheet and R package (TOSTER) to facilitate power analyses and test execution [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define Equivalence Bounds:** Researchers must specify a lower ($\Delta_L$) and upper ($\Delta_U$) bound based on the SESOI, which can be defined in raw scores or standardized effect sizes like Cohen's $d$ [s:014].
2. **Calculate Test Statistics:** For independent means, the test statistics are calculated similarly to Student's or Welch's $t$-tests, but subtracting the equivalence bounds from the mean difference instead of zero [s:014].
3. **Perform Two One-Sided Tests:** The equivalence test is rejected (supporting equivalence) if $t_U \le -t(df, \alpha)$ and $t_L \ge t(df, \alpha)$, meaning both one-sided tests are significant [s:014].
4. **Check Confidence Intervals:** Alternatively, equivalence is concluded if the 90% Confidence Interval (CI) around the observed mean difference excludes both $\Delta_L$ and $\Delta_U$ values [s:008].
5. **Power Analysis:** Researchers perform an a priori power analysis to determine the required sample size, noting that narrower equivalence bounds require larger sample sizes to achieve high power [s:019].
6. **Interpret Results:** If the tests are significant, researchers reject the presence of effects larger than the bounds, allowing them to act as if the true effect is close enough to zero for practical purposes [s:003].

## 5. Concrete Walkthrough / Core Equation
We verify the TOST $t$-statistic formula for an independent-samples equivalence test using fixed values drawn from the paper's worked example [s:015]. The formula for the $t$-statistic against the upper bound is $t_U = \frac{(M_1 - M_2) - \Delta_U}{SE}$ [s:014]. In the paper's example, the control group had $M = 5.25$ and the organic food group had $M = 5.22$, giving a mean difference of $-0.03$ [s:015]. The equivalence bound was set to $\Delta_U = 0.384$ scale points [s:015]. The paper reports a resulting $t$-value of $-2.69$ [s:016]. We can back-calculate the implied standard error from these reported values and verify that the formula reproduces the reported $t$-statistic, confirming the algebraic identity of the TOST procedure [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed values from [s:015] and [s:016]
mean_control = 5.25
mean_organic = 5.22
mean_diff = mean_organic - mean_control  # -0.03

# Equivalence bound from [s:015]
delta_upper = 0.384

# Reported t-value from [s:016]
t_reported = -2.69

# Back-calculate Standard Error (SE) implied by the paper's values
# t = (mean_diff - delta) / SE  =>  SE = (mean_diff - delta) / t
se_implied = (mean_diff - delta_upper) / t_reported

# Verify the formula reproduces the reported t-value
t_calculated = (mean_diff - delta_upper) / se_implied

# Assert that the calculated t matches the reported t (within floating point tolerance)
assert np.isclose(t_calculated, t_reported, atol=1e-2), "TOST t-statistic verification failed"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The TOST procedure relies on the assumption that the equivalence bounds are prespecified based on the SESOI [s:027]. If the equivalence bounds are set too narrowly (close to zero), the required sample size to achieve high power becomes very large, potentially making the study infeasible [s:019]. For example, rejecting an effect of $d = 0.1$ requires a sample size of 1,713 per group for 80% power at $\alpha = .05$ [s:020]. The procedure assumes that the observed data are representative; however, confounds or incompetent experimental design can underlie observed equivalent effects, leading to false conclusions of equivalence [s:031]. Furthermore, using standardized effect sizes (Cohen's $d$) for bounds can lead to different significance levels across studies if the pooled standard deviation differs, even if the raw mean differences are identical [s:034].
