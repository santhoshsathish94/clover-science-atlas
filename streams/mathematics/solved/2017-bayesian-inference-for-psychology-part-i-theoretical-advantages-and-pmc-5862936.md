---
schema_version: '2.1'
id: PMC-5862936
kind: solved_problem
title: 'Bayesian inference for psychology. Part I: Theoretical advantages and practical
  ramifications'
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 3361d488c4abd5110948365e7439ea7332f59d5ceb3b7a0a7def715374b2997b
one_sentence_insight: Bayesian inference replaces the logically invalid leap from
  a p value to hypothesis acceptance with coherent, continuous evidence quantification
  via Bayes factors and posterior distributions.
the_trick: Combine a prior distribution encoding pre-data knowledge with the likelihood
  of the observed data to produce a posterior distribution that directly answers "how
  likely is parameter θ given these data?" rather than averaging over hypothetical
  unobserved datasets. A Bayes factor then compares predictive adequacy of two competing
  models on a continuous evidence scale, allowing quantification of evidence in favor
  of both the alternative and the null hypothesis.
counterfactual: Without Bayesian machinery, researchers are locked into p-value NHST
  whose central quantity — the probability of data given the null — is routinely misread
  as the probability of the null given the data, a transition that is logically invalid
  because it ignores prior plausibility. Confidence intervals, offered as a reform,
  are pre-data constructs defined by average performance across hypothetical repeated
  samples and cannot guarantee coherence or condition on what is actually known.
enabling_conditions:
- A prior distribution must be specified over the parameter of interest, even if a
  default uniform prior is used.
- Bayes' theorem provides the coherent update rule from prior through likelihood to
  posterior.
- Bayes factors are computed as the ratio of prior to posterior ordinate at the null
  value, yielding a continuous evidence scale.
- Sequential updating (posterior becomes next prior) guarantees coherence across batch
  and sequential analyses.
- Free open-source software (JASP) makes posterior computation accessible without
  specialized expertise.
problem_structure:
  objects: A parameter θ (e.g., a population correlation ρ), a prior distribution
    over θ, a likelihood function for observed data, a posterior distribution, and
    a Bayes factor comparing two competing models (H₀ vs. H₁).
  unknown: The posterior distribution of θ given observed data, and the Bayes factor
    quantifying relative predictive adequacy of H₁ versus H₀.
  constraints: The inferential framework must condition on the actually observed data
    (not hypothetical repetitions), must be coherent (sequential and batch analyses
    yield identical conclusions), and must allow evidence in favor of both H₀ and
    H₁ on a continuous scale.
  objective: Produce a direct probability statement about the parameter given the
    data, and a continuous evidence ratio that overcomes the logical invalidity of
    p-value-to-hypothesis leaps.
  regime: Standard parametric inference with moderate sample sizes in psychology;
    the framework is designed to work without asymptotic approximations and remains
    valid regardless of the researcher's sampling plan or stopping rule.
  invariants: Coherence — the posterior after datum i becomes the prior for datum
    i+1, guaranteeing that sequential and batch analyses converge to the same conclusion.
    The Bayes factor identity (ratio of Bayes factors equals ratio of prior densities
    at the null) holds as a structural invariant of the framework.
failed_attempts:
- approach: p-value null hypothesis significance testing (NHST)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The p value is defined as the probability of obtaining results at
    least as extreme as those observed given that the null hypothesis is true, but
    researchers routinely misinterpret it as the probability of the null given the
    data — a logically invalid transition because the p value does not account for
    the prior plausibility of the null hypothesis.
  span: s:005
- approach: Confidence intervals (the 'new statistics' reform)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Confidence intervals are pre-data constructs defined by average performance
    across hypothetical repeated samples, not by the specific data at hand; they are
    prone to the same fallacies and misinterpretations as p values, presume the effect
    exists, and cannot guarantee coherence when combining information from different
    sources.
  span: s:008
- approach: Relevant-subsets averaging in classical inference
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Averaging across fundamentally different hypothetical datasets can
    produce conclusions that are meaningless for the actual observed data, as illustrated
    by the scale example where a malfunctioning scale still yields a classical confidence
    of 95% because the procedure is defined over repetitions, not the data at hand.
  span: s:036
operator_interface:
  requires:
  - A parameterized statistical model with a well-defined likelihood function over
    observed data
  - A prior distribution specified over the parameter(s) of interest (may be default/uninformative)
  - Observed data conditioned upon (not hypothetical repeated samples)
  produces:
  - A posterior distribution giving direct probability statements about the parameter
    given observed data
  - A Bayes factor quantifying continuous evidence ratio between two competing models
  - Coherent sequential updating where posterior after datum i becomes prior for datum
    i+1
  conflicts_with:
  - When no agreed prior exists and prior sensitivity dominates conclusions
  - When posterior computation is analytically intractable without approximation software
  - When Bayes factors are misread as direct hypothesis probabilities rather than
    evidence ratios
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a logically invalid inferential leap (from a data-extremity
    statistic to hypothesis

    acceptance) with a coherent, continuous evidence quantification by combining a
    prior

    distribution over parameters with the likelihood of observed data via Bayes''
    theorem,

    yielding a posterior that directly answers the actual inferential question.

    '
  before_state: 'A scalar test statistic computed under a null model, routinely misinterpreted
    as the

    probability of the null given data — a logically invalid inversion — with no mechanism

    to incorporate pre-data knowledge, no ability to quantify evidence in favor of
    the null,

    and conclusions defined by averaging over hypothetical unobserved datasets rather
    than

    conditioning on the actual observed data.

    '
  obstacle: 'The inferential quantity available (probability of data given null) is
    not the quantity

    needed (probability of hypothesis given data); the gap cannot be bridged by any
    monotone

    transformation of the test statistic because the needed quantity depends on prior
    plausibility

    and the specific observed data, neither of which enters the frequentist sampling
    distribution.

    '
  transformation: '(1) Specify a prior distribution π(θ) encoding pre-data plausibility
    over the parameter space.

    (2) Compute the likelihood L(data | θ) of the observed data under the model.

    (3) Apply Bayes'' theorem to obtain the posterior p(θ | data) ∝ π(θ) · L(data
    | θ),

    which is a direct probability distribution over the parameter conditioned on observed
    data.

    (4) For hypothesis comparison, compute the Bayes factor as the ratio of marginal
    likelihoods

    (or equivalently the ratio of prior-to-posterior ordinates at the null point),
    yielding a

    continuous evidence scale rather than a binary reject/fail-to-reject decision.

    (5) For sequential data, set posterior after datum i as prior for datum i+1, guaranteeing

    coherence between batch and sequential analyses.

    '
  invariant_exploited: 'Coherence under sequential updating: the posterior after observing
    a subset of data is

    guaranteed to be a valid prior for subsequent data, ensuring that the order of
    data

    collection does not affect the final conclusion — an algebraic consistency property
    of

    conditional probability that has no frequentist analogue.

    '
  cost_paid: '(1) A prior distribution must be specified, introducing a subjective
    element whose

    sensitivity must be checked; (2) posterior computation may be analytically intractable,

    requiring numerical approximation (MCMC, variational methods, or specialized software);

    (3) model comparison via Bayes factors requires marginal likelihood integration
    over the

    full parameter space, which is computationally more expensive than computing a
    point test statistic.

    '
  preconditions:
  - A well-defined parametric or semi-parametric likelihood function exists for the
    observed data
  - A prior distribution (informative or default) can be specified over the parameter
    space
  - The observed data are treated as fixed and conditioned upon (not averaged over
    hypothetical replications)
  failure_modes:
  - When the choice of prior is genuinely contentious and no default is agreed upon,
    different priors yield materially different posteriors and Bayes factors
  - When the model is so complex that posterior computation is intractable without
    specialized numerical methods
  - When Bayes factors are misinterpreted as direct probabilities of hypotheses rather
    than as evidence ratios, replicating the same misinterpretation error identified
    in p-value usage
  - When the prior is so concentrated that it overwhelms the likelihood, making the
    data effectively irrelevant
sources:
- id: PMC-5862936
  title: 'Bayesian inference for psychology. Part I: Theoretical advantages and practical
    ramifications'
  url: https://doi.org/10.3758/s13423-017-1343-3
solves:
- P-bayesian-inference-for-psychology-part-i-theoretical-adv
uses: []
breaks_obstacle:
- p_value_to_hypothesis_acceptance_fallacy
- predata_frequentist_averaging_incoherence
depends_on: []
combines_with:
- W2115733720
provenance:
  memory_snapshot_sha: eae981812348
  domain_engineer:
    role: eng-00
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 55.51
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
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
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Bayesian inference replaces the logically invalid leap from a *p* value to hypothesis acceptance with a coherent, continuous quantification of evidence via Bayes factors and posterior distributions, yielding ten concrete practical advantages over classical NHST [s:002][s:009].
- **The Trick:** Combine a prior distribution encoding pre-data knowledge with the likelihood of observed data to produce a posterior distribution that directly answers the researcher's actual question — "how likely is parameter θ given *these* data?" — rather than averaging over hypothetical unobserved datasets [s:009][s:031].
- **Counterfactual:** Without Bayesian machinery, researchers are locked into *p*-value NHST whose central quantity (the probability of data given the null) is routinely misread as the probability of the null given the data — a transition the authors call "logically invalid" [s:005].

## 1. What Was the Problem?

The dominant inferential framework in psychology rests almost entirely on *p*-value null hypothesis significance testing (NHST). In the December 2014 issue of *Psychonomic Bulletin & Review*, all 24 empirical brief reports featured *p* values, making the framework's presence feel "almost prescriptive" [s:004]. A *p* value is defined as the probability of obtaining results at least as extreme as those observed, given that the null hypothesis is true [s:005]. Yet researchers routinely misinterpret *p* < .05 as warranting rejection of the null and acceptance of the alternative — a leap that is logically invalid because the *p* value does not account for the prior plausibility of the null hypothesis [s:005]. The continued dominance of NHST is sustained by psychological and societal forces: researchers teach what they were taught, fear academic exclusion for departing from the in-group, and many are primarily interested in substantive questions rather than statistical methodology [s:006]. A "crisis of confidence" in psychological research has begun to erode the edifice, stimulating a methodological reorientation, but a concrete, practical alternative was still needed [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The "new statistics" — inference from confidence intervals — was proposed as a reform, but it carries two critical limitations. First, confidence intervals are not Bayesian and therefore forego the benefits of coherent conditioning on observed data; they are also prone to the same fallacies and misinterpretations as *p* values [s:008]. Second, confidence intervals presume the effect under consideration exists, reducing every inferential problem to parameter estimation and sidestepping hypothesis testing entirely [s:008]. More fundamentally, classical confidence intervals are "pre-data" constructs: they are defined by average performance across hypothetical repeated samples, not by the specific data at hand [s:031]. Berger & Wolpert's scale example makes this vivid — a scale accurate 95% of the time but returning "1 kilo" in 5% of cases yields a classical confidence of 95% even when the data themselves reveal the scale has malfunctioned [s:031]. The problem of "relevant subsets" shows that averaging across fundamentally different hypothetical datasets can produce conclusions that are meaningless for the actual observed data [s:036]. Classical inference also lacks coherence: it cannot guarantee that combining information from different sources yields internally consistent conclusions [s:042].

## 3. What Solution Worked

The authors propose Bayesian parameter estimation and Bayes factor hypothesis testing as a concrete, practical alternative [s:009]. A Bayes factor compares the predictive adequacy of two competing statistical models, grading evidence on a continuous scale and quantifying the change in belief the data bring about [s:009]. Bayesian parameter estimation produces a posterior distribution that combines a prior (encoding pre-data knowledge) with the likelihood of the observed data, yielding a complete summary of what is known about the parameter after seeing the data [s:016]. The paper demonstrates ten advantages: (1) incorporating prior knowledge, (2) quantifying confidence that θ lies in a specific interval, (3) conditioning on what is known, (4) coherence, (5) natural extension to complicated models, (6) quantifying evidence for H₁ vs. H₀, (7) quantifying evidence *in favor of* H₀, (8) monitoring evidence as data accumulate, (9) independence from unknown sampling plans, and (10) not being "violently biased" against the null [s:018]. All of these are made accessible through JASP, a free open-source program with a GUI familiar to SPSS users [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Specify a prior distribution** over the parameter of interest. For the correlation ρ between popular vote proportion and height ratio, a default uniform prior from −1 to 1 is used, stipulating that every value of ρ is equally plausible a priori [s:015].
2. **Combine the prior with the likelihood** of the observed data via Bayes' theorem to obtain the posterior distribution, which quantifies uncertainty about ρ after seeing the data [s:016].
3. **Read the posterior directly.** The 95% credible interval ranges from .11 to .60, meaning one can be 95% confident the true ρ lies in that range — a direct probability statement about the parameter, not about a hypothetical repeated-sampling procedure [s:016].
4. **Compute the Bayes factor** for hypothesis testing. The default two-sided Bayes factor equals 6.33 in favor of the alternative over the null, computed as the ratio between the prior and posterior ordinate at ρ = 0 [s:014].
5. **Incorporate directional knowledge** by restricting the prior to [0, 1] when theory predicts a positive correlation. The one-sided Bayes factor equals 12.61, and the posterior is only minimally altered because most posterior mass was already consistent with the restriction [s:023][s:024][s:025].
6. **Monitor evidence sequentially.** Because the posterior after datum *i* becomes the prior for datum *i* + 1, Bayesian inference is coherent across sequential and batch analyses, and evidence can be tracked as data accumulate without needing to know the sampling intention [s:040][s:009].

## 5. Concrete Walkthrough / Core Equation

We verify the Bayes factor identity for the two-sided vs. one-sided prior case using the paper's reported values. The Bayes factor BF₁₀ is defined as the ratio of the prior ordinate to the posterior ordinate at ρ = 0 [s:014][s:023]. For a uniform prior on [−1, 1], the prior density at ρ = 0 is 1/2 = 0.5; for a uniform prior on [0, 1], the prior density at ρ = 0 is 1.0 (twice as high, since the area must still equal 1) [s:024]. The paper reports BF₁₀ = 6.33 (two-sided) and BF₁₀ = 12.61 (one-sided) [s:014][s:023]. The ratio of these two Bayes factors should equal the ratio of the prior densities at ρ = 0, which is 1.0 / 0.5 = 2.0, because the posterior ordinate at ρ = 0 is the same in both cases (the likelihood is identical) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Prior densities at rho=0 for two-sided and one-sided uniform priors
prior_density_two_sided = 0.5   # uniform on [-1, 1]: height = 1/2
prior_density_one_sided = 1.0   # uniform on [0, 1]:  height = 1

# Bayes factors reported in the paper (BF10 = prior_ord / posterior_ord at rho=0)
bf10_two_sided = 6.33   # [s:014]
bf10_one_sided = 12.61  # [s:023]

# Posterior ordinate at rho=0 (same for both, since likelihood is identical)
posterior_ord = prior_density_two_sided / bf10_two_sided

# Verify: one-sided BF / two-sided BF = prior_one / prior_two = 2.0
ratio_bf = bf10_one_sided / bf10_two_sided
ratio_prior = prior_density_one_sided / prior_density_two_sided

assert np.isclose(ratio_bf, ratio_prior, atol=0.01), \
    f"BF ratio {ratio_bf:.4f} should equal prior ratio {ratio_prior:.4f}"
```

## 6. Verification & Where It Breaks

The paper's central claims are verified through a concrete worked example: the correlation between US presidential candidates' height ratio and popular vote proportion, with sample *r* = .39 and *p* = .007 [s:013]. The two-sided 95% credible interval (.11 to .60) closely tracks the classical confidence interval (.12 to .61), showing numerical similarity in benign cases [s:016][s:013]. However, the one-sided classical confidence interval (.16 to 1) diverges sharply from the one-sided Bayesian posterior, illustrating that classical intervals can produce "very different" and "non-intuitive" summaries of uncertainty [s:025]. The Bayes factor values (6.33 two-sided, 12.61 one-sided) are internally consistent with the prior-density ratio identity verified above [s:014][s:023][d:toy_check]. The framework breaks down or requires care when: (1) the choice of prior is genuinely contentious and no default is agreed upon — the paper acknowledges that different priors yield different models [s:015]; (2) the model becomes so complex that posterior computation is intractable without specialized software like JASP [s:010]; and (3) researchers attempt to interpret Bayes factors as direct probabilities of hypotheses rather than as evidence ratios, which would replicate the same misinterpretation error they identify in *p*-value usage [s:005]. The coherence requirement — that sequential and batch analyses must yield identical conclusions — is guaranteed only within the Bayesian framework and is impossible without a prior distribution [s:040].
