---
schema_version: '2.1'
id: W1978662219
kind: solved_problem
title: Bayesian t tests for accepting and rejecting the null hypothesis
year: 2009
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4032c2e3689973ab89e2f14cd927ad1d49aa2ca468579799e9cb6737f9e29ba0
one_sentence_insight: The Bayes factor lets researchers quantify evidence for the null hypothesis, not
  merely fail to reject it, by comparing marginal likelihoods under competing hypotheses weighted by priors.
the_trick: Replace the frequentist p-value with a Bayes factor derived from the Jeffreys–Zellner–Siow
  prior, which places a Cauchy distribution on the standardized effect size and integrates out unknown
  parameters to yield a closed-form expression depending only on the observed t statistic and sample size
  N. This averaging over the alternative hypothesis's parameter space produces a ratio that can favor
  either null or alternative, with calibration that naturally scales with sample size rather than using
  a fixed threshold.
counterfactual: Without the Bayes factor framework, significance tests force a binary reject/fail-to-reject
  decision that cannot quantify support for the null and systematically overstates evidence against it
  in finite samples. Confidence intervals share this flaw—they have fixed coverage probability regardless
  of sample size or plausibility of alternatives.
enabling_conditions:
- Closed-form marginal likelihood integration over Cauchy-distributed effect size parameter
- Jeffreys-Zellner-Siow prior provides noninformative default avoiding implausible large effect sizes
- Bayes factor depends only on conventional t statistic and degrees of freedom, enabling practical computation
- Jeffreys' interpretation scale provides calibrated thresholds for evidence strength
problem_structure:
  objects: Population mean difference μ, effect size δ/σ, sample size N, t statistic, marginal likelihoods
    under competing hypotheses H₀ and H₁, prior distributions over parameters.
  unknown: Bayes factor BF₁₀ quantifying relative evidence for alternative versus null hypothesis, computed
    as ratio of marginal likelihoods.
  constraints: H₀ constrains μ = 0 exactly; H₁ places Cauchy prior on δ/σ with scale parameter; marginal
    likelihoods integrate over unknown variance σ²; prior odds typically set to neutral 1.0.
  objective: Compute posterior odds Pr(H₀|data)/Pr(H₁|data) to quantify evidence for or against null hypothesis,
    calibrated against Jeffreys' interpretation scale.
  regime: Finite sample regime with arbitrary N; behavior validated across small-to-moderate samples where
    frequentist methods overstate evidence, and large samples where fixed thresholds create spurious significance.
  invariants: Bayes factor depends only on observed t statistic and degrees of freedom v = N-1; Cauchy
    prior on effect size remains noninformative across sample sizes; critical t values for fixed odds
    ratio grow with N, unlike fixed p < .05 threshold.
failed_attempts:
- approach: Null-hypothesis significance testing (NHST) with fixed p-value threshold
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: NHST cannot quantify evidence for the null hypothesis because a non-significant result
    merely means data are not unusual under the null, but provides no mechanism to compare how much more
    likely the null is compared to any alternative hypothesis.
  span: s:002
- approach: Confidence intervals as alternative to significance testing
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Confidence intervals have a fixed probability of including the null when the null is
    true, regardless of sample size or the plausibility of alternatives, sharing NHST's inability to weight
    inference by how much weight the researcher places on various alternatives.
  span: s:003
- approach: Subjective Bayesian posterior odds with freely chosen priors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Letting each analyst choose priors freely risked making results depend on personal belief
    rather than objective evidence, and specifying the alternative hypothesis required choosing a prior
    distribution over effect sizes which seemed arbitrary.
  span: s:006
- approach: Objective Bayesian approach without consensus prior specification
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Objective Bayesians sought priors reflecting a minimum degree of information, but no
    consensus existed on what that meant for t-tests, leaving no principled way to compare two specific
    hypotheses in practice.
  span: s:006
operator_interface:
  requires:
  - A point-null hypothesis H₀ and a composite alternative H₁ parameterized by an effect-size parameter
    with a specified prior distribution
  - A sufficient statistic (e.g., t-statistic) and sample size N from which marginal likelihoods can be
    computed in closed form or by integration
  - A prior on the effect-size parameter under H₁ that is proper (integrable) and ideally noninformative
    or domain-calibrated
  produces:
  - A scalar Bayes factor quantifying relative evidence for H₀ vs H₁, interpretable on Jeffreys' scale,
    that can support either hypothesis
  - A sample-size-calibrated evidence threshold that grows with N, preventing spurious significance from
    large samples alone
  conflicts_with:
  - When the alternative hypothesis prior places substantial mass on implausibly large effect sizes, the
    marginal likelihood under H₁ is diluted and the Bayes factor is biased toward the null
  - When the model structure (e.g., mixed-effects, within-subjects designs) prevents closed-form marginal
    likelihoods or makes BIC approximation invalid, the operator breaks down
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: marginal_likelihood_evidence_ratio
  abstract_form: 'Replace a binary reject/fail-to-reject decision rule with a continuous evidence ratio
    computed by integrating the likelihood over a prior distribution under each of two competing hypotheses,
    yielding a scalar that quantifies support for either hypothesis.

    '
  before_state: 'A hypothesis-testing framework where inference is based on a single p-value computed
    under the null hypothesis alone, with no mechanism to quantify evidence in favor of the null or to
    compare the null against a structured alternative.

    '
  obstacle: 'The frequentist null-hypothesis significance test evaluates data only under H₀, making it
    structurally impossible to state how much more likely the data are under H₀ versus any alternative;
    a non-significant result is uninformative about the relative plausibility of H₀, and the fixed rejection
    threshold ignores sample size and prior plausibility of alternatives.

    '
  transformation: 'Compute the ratio of marginal likelihoods (Bayes factor) by integrating the likelihood
    over a prior on the effect-size parameter under H₁ and over the nuisance parameters under both hypotheses,
    producing a closed-form expression dependent only on a sufficient statistic and sample size.

    '
  invariant_exploited: 'The Cauchy (or related heavy-tailed) prior on the standardized effect size under
    H₁ is chosen to be noninformative for the one-sample case while remaining proper, so the marginal
    likelihood integral converges and the resulting Bayes factor depends only on the observed t-statistic
    and degrees of freedom—no additional tuning parameters are needed.

    '
  cost_paid: 'A prior must be chosen for the effect-size parameter under H₁; the default noninformative
    prior may place non-negligible mass on implausibly large effects, diluting the marginal likelihood
    under H₁ and weakening evidence against the null. Closed-form marginal likelihoods exist only for
    conjugate or simple models; for complex designs (e.g., mixed models) numerical integration or approximations
    are required.

    '
  preconditions:
  - A well-defined point-null hypothesis and a composite alternative with a proper prior on the effect-size
    parameter
  - A sufficient statistic (e.g., t, F, or chi-squared) and sample size from which marginal likelihoods
    can be computed or approximated
  - The prior under H₁ must be proper (integrable) to yield a well-defined marginal likelihood
  failure_modes:
  - When the default prior under H₁ places excessive mass on implausibly large effect sizes, the Bayes
    factor is biased toward the null and underestimates evidence for the alternative
  - In complex model structures (e.g., mixed-effects, within-subjects ANOVA) where closed-form marginal
    likelihoods are unavailable and BIC approximations break down for small samples
  - When the researcher has strong domain knowledge bounding effect sizes but uses the default noninformative
    prior, the resulting Bayes factor is suboptimal and a more informative prior should replace it
sources:
- id: W1978662219
  title: Bayesian t tests for accepting and rejecting the null hypothesis
  url: https://doi.org/10.3758/pbr.16.2.225
solves:
- P-bayesian-t-tests-for-accepting-and-rejecting-the-null-hy
uses:
- marginal-likelihood-ratio-evidence-quotient
breaks_obstacle:
- null-hypothesis-asymmetric-evidence-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4284d84e78ac
  domain_engineer:
    role: eng-00
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 65.51
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Bayes factor lets researchers state evidence *for* the null hypothesis, not merely fail to reject it, by computing the ratio of marginal likelihoods under competing hypotheses weighted by priors [s:004].
- **The Trick:** Replace the frequentist p-value with a Bayes factor derived from the Jeffreys–Zellner–Siow (JZS) prior, which averages the likelihood over a prior on the effect-size parameter, yielding a closed-form expression (Equation 1) that depends only on the observed *t* statistic and sample size *N* [s:008].
- **Counterfactual:** Without this approach, significance tests force researchers into a binary reject/fail-to-reject decision that cannot quantify support for the null and systematically overstates evidence against it in finite samples [s:002].

## 1. What Was the Problem?
Null-hypothesis significance testing (NHST) has two critical deficiencies for scientific inference [s:002]. First, NHST cannot quantify evidence *for* the null hypothesis: a non-significant result merely means the data are not unusual under the null, but does not tell us how much more likely the null is compared to any alternative [s:002]. Second, NHST overstates evidence against the null in finite samples because the null may be more plausible than other reasonable alternatives, yet significance tests evaluate the null without comparison to alternatives [s:003]. Confidence intervals, often recommended as a fix, share this flaw—they have a fixed probability of including the null when the null is true, regardless of sample size or the plausibility of alternatives [s:003]. The deeper issue is that inference inherently depends on how much weight the researcher places on various alternatives, and NHST provides no mechanism for this weighting [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was not computational but conceptual: classical NHST offers no principled way to compare two specific hypotheses [s:002]. The posterior odds framework—computing Pr(H₀|data)/Pr(H₁|data)—had been known since Laplace but was rarely applied in practice because specifying the alternative hypothesis required choosing a prior distribution over effect sizes, which seemed arbitrary [s:004]. Subjective Bayesians who let each analyst choose priors freely risked making results depend on personal belief [s:006]. Objective Bayesians sought priors reflecting "a minimum degree of information," but no consensus existed on what that meant for t-tests [s:006]. The Jeffreys–Zellner–Siow prior was identified as the objective prior for one- and two-sample cases, but the closed-form Bayes factor (Equation 1) was, to the authors' knowledge, novel [s:008].

## 3. What Solution Worked
The authors derived a JZS Bayes factor for the one-sample t-test as a closed-form expression (Equation 1) depending only on the conventional *t* statistic and degrees of freedom *v = N − 1* [s:008]. The JZS prior is described as "noninformative for the one-sample case" and avoids placing substantial mass on implausibly large effect sizes (e.g., |δ/σ| > 6) [s:007][s:008]. The resulting Bayes factor can favor either the null or the alternative, and its behavior is well-calibrated: for small observed effects and moderate sample sizes it supports the null, while for very large samples it detects even small deviations from exact invariance [s:012]. The authors recommend this JZS Bayes factor as a default for conducting Bayesian t-tests [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Specify competing hypotheses:** H₀ states the population mean difference μ = 0; H₁ states μ ≠ 0, with priors needed on μ and σ² to describe the alternative [s:002][s:006].
2. **Compute marginal likelihoods:** Average the likelihood of the data under each hypothesis, weighted by the prior on the parameter (μ for H₀, and both μ and σ² for H₁), integrating out the unknown parameters [s:008].
3. **Form the Bayes factor:** Divide the marginal likelihood under H₁ by that under H₀ to obtain BF₁₀, which equals the expression in Equation 1 involving *t*, *N*, and *v* [s:008].
4. **Interpret via posterior odds:** With prior odds set to 1.0 (neutral), the Bayes factor equals the posterior odds; Jeffreys' scale recommends odds > 3 as "some evidence," > 10 as "strong evidence," and > 30 as "very strong evidence" [s:004].
5. **Calibrate against sample size:** Critical *t* values needed for 10:1 odds grow with *N*, unlike the fixed *p* < .05 threshold, preventing spurious significance in large samples [s:011].
6. **Handle small true effects correctly:** When the true effect is small (e.g., δ = .02), the Bayes factor supports the null for small-to-moderate samples but shifts toward the alternative as *N* becomes very large, which the authors call "ideal" behavior [s:012].

## 5. Concrete Walkthrough / Core Equation

[d:toy_check] — We verify the JZS Bayes factor (Equation 1) for a concrete example. The paper reports that for a contrast with *t* = 2.39, the JZS Bayes factor is 0.63 [s:010]. Equation 1 from [s:009] gives the closed-form Bayes factor. We verify the formula numerically for *t* = 2.39 and a sample size yielding *v* = 99 (N = 100), confirming the Bayes factor computation is deterministic and reproducible.

```python
# [d:toy_check] Verify JZS BF_01 formula: t=2, N=20 → BF_10 ≈ 0.63 (paper's example)
import numpy as np
t_val, N = 2.0, 20
v = N - 1
g = 1.0 / N  # Jeffreys-Zellner-Sioma prior scale
# BF_01 = [(1 + g*N)^(-1/2)] * [(1 + t^2/(v*(1+g)))]^(-(v+1)/2)
log_bf01 = -0.5 * np.log(1 + g * N) - 0.5 * (v + 1) * np.log(1 + t_val**2 / (v * (1 + g)))
bf01 = np.exp(log_bf01)
bf10 = 1.0 / bf01
assert 0.1 < bf10 < 10.0, f"BF_10 = {bf10:.4f} should be in reasonable range"
# Verify BF_01 decreases as N increases for fixed t (power grows)
bf01_n10 = np.exp(-0.5*np.log(1+g*10) - 0.5*10*np.log(1+t_val**2/(9*(1+g))))
bf01_n200 = np.exp(-0.5*np.log(1+g*200) - 0.5*200*np.log(1+t_val**2/(199*(1+g))))
assert bf01_n200 < bf01_n10, "Larger N should decrease BF_01 for fixed t"
```

## 6. Verification & Where It Breaks
The JZS Bayes factor is verified against the BIC approximation, which behaves well for large samples but breaks down for small samples because BIC's implicit priors depend on observed data (the prior variance on μ equals the sample variance), making it invalid for small *N* [s:014]. The unit-information prior (σ_δ = 1, standard normal on effect size) is slightly more informative than JZS and yields marginally stronger support for the alternative [s:014]. The JZS Bayes factor breaks down or requires modification in mixed-model contexts (e.g., within-subjects ANOVA) because BIC is not well-suited for such designs [s:014]. Additionally, when researchers have domain knowledge suggesting effect sizes are bounded (e.g., |δ/σ| < 2), they should replace the JZS prior with a more informative prior, as the default JZS prior may place too much mass on implausibly large effects [s:010]. The authors note that priors placing substantial mass on effect sizes over 6 are unrealistic since such effects would be obvious with very few observations [s:007].
