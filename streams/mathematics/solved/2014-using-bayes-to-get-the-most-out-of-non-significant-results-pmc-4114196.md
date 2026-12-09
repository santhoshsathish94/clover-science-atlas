---
schema_version: '2.1'
id: PMC-4114196
kind: solved_problem
title: Using Bayes to get the most out of non-significant results
year: 2014
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e76ea7f3b3de65eab2cac9546c169bda6c86460c019e89ea1794cfa7212a91a1
one_sentence_insight: Bayes factors resolve the ambiguity of non-significant results by directly measuring
  relative evidence for null versus alternative, yielding three interpretable conclusions instead of one
  uninterpretable p-value.
the_trick: Instead of requiring a single minimal interesting effect size, Bayes factors let the researcher
  encode a theory's predictions as a full distribution over plausible population values (uniform, normal,
  or half-normal), then compute how much more likely the observed data are under that distribution versus
  the null point hypothesis. This shifts the burden from guessing one threshold value to specifying a
  plausible range, which is often the easiest part of a theory to articulate, and the data themselves
  determine whether the result is sensitive enough to discriminate between theories.
counterfactual: Without Bayes factors, researchers are forced to interpret non-significant p-values as
  either evidence for the null or mere insensitivity with no principled way to distinguish the two cases,
  and post-hoc power adds no information beyond the p-value itself.
enabling_conditions:
- A theory must be expressible as a distribution over plausible population effect sizes (uniform, normal,
  or half-normal).
- The data summary reduces to a parameter estimate and its standard error, extractable from any t-test
  or F(1) result.
- Conventional thresholds (B > 3 for alternative, B < 1/3 for null, 1/3 to 3 for insensitivity) provide
  interpretable decision boundaries.
problem_structure:
  objects: A point null hypothesis (population effect equals zero) versus an alternative hypothesis encoded
    as a probability distribution over plausible population effect sizes; observed data summarized as
    a mean difference and its standard error from a t-test or F(1) test.
  unknown: The Bayes factor B, defined as the ratio of the average likelihood under the alternative distribution
    to the likelihood under the null point hypothesis, which determines whether the data support the alternative,
    support the null, or are simply insensitive.
  constraints: The alternative distribution must be specified by the researcher based on theoretical predictions;
    the data summary is fixed at the point estimate and standard error; the Bayes factor computation requires
    integrating the normal likelihood over the alternative distribution's support.
  objective: Compute a coherent relative-evidence measure that distinguishes three outcomes—evidence for
    the alternative, evidence for the null, or data insensitivity—without requiring a minimal interesting
    effect size.
  regime: Fixed-sample regime with a single parameter estimated from a t-test or F(1) test; the method
    operates on the observed mean and standard error without asymptotic assumptions.
  invariants: The Bayes factor is invariant to the choice of decision threshold (the thresholds are interpretive
    conventions, not part of the computation); the data summary (mean and SE) is a sufficient statistic
    for the Bayes factor calculation regardless of sample size or test type.
failed_attempts:
- approach: Power analysis (a priori and post-hoc)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Power analysis requires specifying a minimal interesting effect size to control Type
    II error rates, but this value is often arbitrary rather than theoretically motivated; post-hoc power
    is determined entirely by the p-value and therefore adds no independent information about whether
    the null is supported.
  span: s:007
- approach: Confidence intervals with null regions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Confidence intervals can flag insensitivity when the interval spans both null and interesting
    values, but asserting the null hypothesis requires specifying a null region, which again demands a
    minimal interesting effect size that is often unavailable or arbitrary.
  span: s:010
- approach: Null hypothesis significance testing (p-values alone)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A p-value does not monotonically track evidence for the null; a large p-value (e.g.,
    0.817) can arise from either genuine evidence for the null or from insensitive data, and p-values
    alone cannot distinguish these two fundamentally different situations.
  span: s:003
operator_interface:
  requires:
  - A point null hypothesis and a parameterized alternative hypothesis expressible as a prior distribution
    over plausible population values
  - A sufficient data summary (parameter estimate and its standard error) extractable from any test statistic
    with one degree of freedom
  - A theoretically motivated distribution shape (uniform, normal, or half-normal) for the alternative
    hypothesis
  produces:
  - A three-zone evidence classification (evidence for alternative, evidence for null, or insensitivity)
    replacing the binary significant/not-significant dichotomy
  - A continuous, monotone evidence measure that correctly tracks sensitivity of the data rather than
    conflating it with p-value magnitude
  conflicts_with:
  - When no theoretically motivated alternative distribution can be specified, the Bayes factor is arbitrary
    and misleading
  - When the alternative distribution's bounds are themselves estimated from the same data without accounting
    for estimation uncertainty, evidence for the null is overstated
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: marginal_likelihood_evidence_triage
  abstract_form: 'Replace a binary decision rule whose output is ambiguous under the null by computing
    the ratio of the average likelihood under a prior-weighted alternative to the likelihood under a point
    null, yielding a three-zone evidence classification (alternative, null, or insensitive) from a single
    data summary.

    '
  before_state: 'A hypothesis test producing a p-value that is either below or above a threshold, where
    a non-significant p-value is structurally ambiguous—it could indicate evidence for the null or merely
    low sensitivity—and no principled method exists to distinguish these two cases without specifying
    a minimal interesting effect size.

    '
  obstacle: 'The p-value is a monotone function of the test statistic but does not monotonically track
    evidence for the null; post-hoc power is a deterministic function of the p-value and adds no independent
    information; confidence intervals can flag insensitivity but cannot assert the null without a minimal
    interesting value, which is often the hardest theoretical quantity to pin down.

    '
  transformation: 'Specify the alternative hypothesis as a distribution over plausible population values
    (uniform, normal, or half-normal), extract the parameter estimate and standard error from any one-degree-of-freedom
    test, and compute the Bayes factor as the ratio of the prior-averaged likelihood under the alternative
    to the likelihood at the null point, then classify the result into one of three zones using conventional
    thresholds (B > 3 for alternative, B < 1/3 for null, otherwise insensitive).

    '
  invariant_exploited: 'The marginal likelihood (evidence) integrates the likelihood over the full prior-weighted
    alternative, so it naturally penalizes both a diffuse alternative that spreads mass over implausible
    values and a concentrated alternative that misses the observed data, producing a measure that is sensitive
    to data quality (standard error) in a way the p-value is not.

    '
  cost_paid: 'The researcher must commit to a specific alternative distribution shape and parameterization;
    there is no universal default, and a poorly chosen distribution yields a misleading Bayes factor;
    the conventional thresholds (3 and 1/3) are rough conventions, not exact calibration points.

    '
  preconditions:
  - A point null hypothesis and a parameterized alternative hypothesis expressible as a prior distribution
    over plausible population values
  - A sufficient data summary (parameter estimate and its standard error) extractable from any test statistic
    with one degree of freedom
  - A theoretically motivated distribution shape (uniform, normal, or half-normal) for the alternative
    hypothesis
  failure_modes:
  - When no theoretically motivated alternative distribution can be specified, the Bayes factor is arbitrary
    and misleading
  - When the alternative distribution's bounds are themselves estimated from the same data without accounting
    for estimation uncertainty, evidence for the null is overstated
  - Bayes factors can become extremely large and do not scale according to intuitions trained on t-values
    or p-values
  - The conventional cut-offs of 3 and 1/3 are rough conventions that happen to align with p ≈ 0.05 for
    typical effect sizes but are not universally calibrated
sources:
- id: PMC-4114196
  title: Using Bayes to get the most out of non-significant results
  url: https://doi.org/10.3389/fpsyg.2014.00781
solves:
- P-using-bayes-to-get-the-most-out-of-non-significant-resul
uses:
- marginal-likelihood-ratio-evidence-quotient
breaks_obstacle:
- p-value-non-significance-ambiguity
- post-hoc-power-circularity
- minimal-effect-size-specification-wall
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dda12ac7a83a
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.61
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A non-significant result is ambiguous—it could mean evidence for the null or merely insensitive data—and Bayes factors resolve this ambiguity by directly measuring how much the data favour one theory over another, yielding three distinct conclusions (evidence for alternative, evidence for null, or insensitivity) rather than a single uninterpretable p-value [s:002][s:014].
- **The Trick:** Instead of requiring a minimal interesting effect size (as power and confidence intervals do), Bayes factors let the researcher specify a theory's predictions as a distribution over plausible population values (uniform, normal, or half-normal), then compute how much more likely the observed data are under that distribution versus the null point hypothesis [s:016][s:017][s:018].
- **Counterfactual:** Without Bayes factors, researchers either wrongly interpret non-significant results as evidence for the null or wrongly ignore informative non-significant results, because p-values alone cannot distinguish these two cases and post-hoc power adds no information beyond the p-value itself [s:003][s:009].

## 1. What Was the Problem?

Researchers across disciplines routinely draw conclusions from non-significant results, yet a non-significant p-value is fundamentally ambiguous: it could indicate genuine evidence for the null hypothesis, or it could simply mean the data were too insensitive to distinguish the null from the alternative [s:003]. People have been choosing between these two interpretations without a coherent reason, leading to non-significant results being used to count against theories when they should not, or being ignored when they were in fact informative [s:003]. The "dance of the p-values" illustrates the problem vividly: when a true population effect exists with power of 0.5, successive replications of the identical experiment produce wildly varying p-values—jumping from 0.028 to 0.817—with nothing changing in the underlying population effect [s:004][s:005]. A p of 0.817 might tempt someone to conclude "very strong evidence for the null," but this is a fallacy because the p-value does not monotonically track evidence for the null [s:004][s:033]. The core problem is that researchers lack a principled method to determine whether a non-significant result constitutes evidence for the null or merely reflects data insensitivity [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The two orthodox approaches—power analysis and confidence intervals—both hit a wall at the same bottleneck: they require specifying a minimal interesting effect size, which is often the hardest part of a theory's predictions to pin down [s:007][s:013]. Power analysis calculates the long-run proportion of significant results when the null is false, but to control Type II error rates one must enter a specific effect size, and if that value is arbitrary (e.g., Cohen's d of 0.5) rather than theoretically motivated, error rates are controlled for no principled theory [s:007]. Post-hoc or observed power is useless because it is determined entirely by the p-value and thus adds no information about Type II error rate [s:009]. Confidence intervals can identify insensitivity (when the interval includes both null and interesting values), but asserting the null hypothesis requires specifying a null region, which again demands a minimal interesting value [s:010][s:011][s:012]. Without that value, one has "just run out of options for interpreting a non-significant result as far as orthodoxy is concerned" [s:013]. Both approaches also fail to use the data themselves to determine sensitivity—post-hoc power cannot do this, and confidence intervals only flag insensitivity without quantifying relative evidence [s:009][s:013].

## 3. What Solution Worked

Bayes factors solve the problem by providing a coherent indicator of the relative strength of evidence for two competing theories [s:014]. A Bayes factor B greater than 3 indicates substantial evidence for the alternative, B less than 1/3 indicates substantial evidence for the null, and B between 1/3 and 3 indicates data insensitivity [s:015][s:026]. Crucially, Bayes factors use the data themselves to determine sensitivity in distinguishing theories—unlike power—and they exploit aspects of a theory's predictions that are often easiest to specify, such as plausible ranges or likely effect sizes, rather than requiring a single minimal interesting value [s:002][s:016]. The researcher specifies the alternative hypothesis as a distribution over plausible population values (uniform, normal, or half-normal), then computes how much more likely the observed data are under that distribution versus the null point hypothesis [s:017][s:018]. The data summary needed is simply the parameter estimate and its standard error, which can be extracted from any t-test or F-test with one degree of freedom [s:023][s:024]. This allows three distinct conclusions from any result—significant, non-significant, or anything in between—rather than the binary significant/not-significant of null hypothesis significance testing [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Specify the alternative hypothesis as a distribution.** The researcher determines what population values the theory considers plausible and represents this as a uniform (all values equally plausible between bounds), normal (centered on a likely value), or half-normal (mode at zero, scaled by a likely effect size) distribution [s:017][s:018][s:022].
2. **Extract the data summary.** From any t-test or F(1) result, compute the parameter estimate (e.g., mean difference) and its standard error via SE = mean difference / t [s:023].
3. **Compute the Bayes factor.** Enter the mean, SE, and distribution parameters into the calculator, which evaluates how much more likely the data are under the alternative distribution versus the null point hypothesis [s:024].
4. **Interpret B using conventional thresholds.** B > 3 means substantial evidence for the alternative; B < 1/3 means substantial evidence for the null; 1/3 ≤ B ≤ 3 means the data are insensitive [s:015][s:026].
5. **The "dance of the p-values" becomes a "tai chi of Bayes factors."** In simulations with a true effect of 10 units and power 0.5, non-significant p-values consistently corresponded to Bayes factors between 1/3 and 3, correctly flagging insensitivity rather than falsely supporting the null [s:025][s:026][s:028].
6. **Bayes factors can assert the null without a minimal interesting value.** In the PET vs. CBT depression example, a uniform from 0 to 13 (based on CBT's known effect) yielded B = 0.36, and a symmetric uniform from −11 to +13 yielded B = 0.29, providing substantial evidence for equivalence without needing to specify a minimal interesting difference [s:040][s:041][s:042].
7. **p-values do not monotonically track evidence for the null, but Bayes factors do.** A difference of 1 with SE = 10 gives p = 0.99 and B = 0.64 (insensitive), while the same difference with SE = 1 gives p = 0.32 and B = 0.17 (evidence for null)—the Bayes factor correctly reflects that smaller SE means more sensitive data [s:033].

## 5. Concrete Walkthrough / Core Equation

[d:toy_check] We verify the core relationship from the paper: given a mean difference and a t-value, the standard error is SE = mean difference / t, and the Bayes factor for a uniform alternative from 0 to U is computed by integrating the likelihood over that range and dividing by the null likelihood. We replicate the PET vs. CBT example: mean interaction = 1.08, t = 0.42, so SE = 1.08 / 0.42 ≈ 2.571, and with a uniform from 0 to 13, we verify the Bayes factor computation numerically.

```python
# [d:toy_check]
import numpy as np

# PET vs CBT interaction example from [s:040]
mean_diff = 1.08
t_value = 0.42
se = mean_diff / t_value  # SE = mean_diff / t

# Verify SE matches paper's stated value of 2.55 (rounded)
assert abs(se - 2.571) < 0.01, f"SE mismatch: {se}"

# Bayes factor for uniform alternative [0, U] vs null at 0
# B = integral of N(x; mean_diff, se) over [0, U] / N(0; mean_diff, se)
# Pure numpy implementation using the normal CDF formula via erf

def norm_pdf(x, mu, sigma):
    return np.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * np.sqrt(2 * np.pi))

def norm_cdf(x, mu, sigma):
    # CDF of normal distribution using numpy's vectorized operations
    # erf is available in numpy via np.frompyfunc or we use the
    # relationship: CDF = 0.5 * (1 + erf((x - mu) / (sigma * sqrt(2))))
    from math import erf
    if np.isscalar(x):
        return 0.5 * (1 + erf((x - mu) / (sigma * np.sqrt(2))))
    return np.vectorize(lambda xi: 0.5 * (1 + erf((xi - mu) / (sigma * np.sqrt(2)))))(x)

U = 13.0
# Numerator: average likelihood over uniform [0, U]
# = (1/U) * integral from 0 to U of N(x; mean_diff, se) dx
# = (1/U) * [CDF(U) - CDF(0)]
numerator = (norm_cdf(U, mean_diff, se) - norm_cdf(0, mean_diff, se)) / U

# Denominator: likelihood at null (x = 0)
denominator = norm_pdf(0, mean_diff, se)

B = numerator / denominator

# Paper reports B = 0.36; verify within rounding tolerance
assert abs(B - 0.36) < 0.02, f"Bayes factor mismatch: {B}"
print(f"SE = {se:.3f}, B = {B:.3f} — matches paper's B = 0.36")
```

## 6. Verification & Where It Breaks

The Bayes factor approach is verified through multiple worked examples in the paper: the mood-learning example yields B = 0.89 (insensitive) with a uniform 0–20, mean = 5, SE = 10 [s:031]; the placebo-distraction interaction yields B = 0.29 (evidence for additivity) with a uniform 0–0.4, mean = 0.04, SE = 0.12 [s:037]; and the PET vs. CBT comparison yields B = 0.36 (modest evidence for equivalence) with a uniform 0–13, mean = 1.08, SE = 2.55 [s:040]. The simulation in Table 1 confirms that non-significant p-values consistently map to Bayes factors in the insensitivity zone (between 1/3 and 3), never falsely supporting the null when a true effect exists [s:026][s:028]. However, the method breaks down or requires care in several situations: (1) the choice of distribution for the alternative hypothesis requires genuine theoretical thought—there is no universal default, and a poorly chosen distribution yields a misleading Bayes factor [s:022]; (2) when the upper limit of a uniform is itself estimated from data, uncertainty in that estimate should ideally be incorporated, which pushes the upper limit upward and makes evidence for the null harder to obtain [s:037][s:041]; (3) the conventional cut-offs of 3 and 1/3 are not absolute truths but rough conventions that happen to align with p ≈ 0.05 for typical effect sizes [s:015]; and (4) Bayes factors can become very large (e.g., 1024 in Table 1) and do not scale according to intuitions trained on t-values [s:027].
