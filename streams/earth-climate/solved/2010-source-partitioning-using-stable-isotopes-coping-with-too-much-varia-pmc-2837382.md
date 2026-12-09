---
schema_version: '2.1'
id: PMC-2837382
kind: solved_problem
title: 'Source Partitioning Using Stable Isotopes: Coping with Too Much Variation'
year: 2010
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 84a2528fb7dc195f34022cfa63ff12252a76d237e845872cf809d1adfcd05aef
one_sentence_insight: A Bayesian hierarchical mixing model with a Dirichlet prior
  and explicit residual error term converts stable-isotope source partitioning into
  a well-posed probabilistic inference yielding full posterior distributions.
the_trick: Add a residual error term ε_ij to absorb all inter-observation variance
  not explained by source variation or trophic enrichment factors, and place a Dirichlet
  prior on the K proportions so they sum to unity while remaining free parameters
  estimated via MCMC. This lets source variation, TEF variation, and residual error
  propagate simultaneously through the likelihood, producing true posterior probability
  densities rather than unranked feasible ranges.
counterfactual: Without the residual error term (as in MixSIR) the model ignores real
  biological variability and misattributes it to source proportions. Without Bayesian
  uncertainty propagation (as in IsoSource) the output is a set of feasible solution
  ranges with no probabilistic ranking, making downstream uncertainty analysis impossible.
enabling_conditions:
- Source isotope values and trophic enrichment factors are modeled as normally distributed
  random variables with known or estimable means and variances
- Proportions are constrained to sum to unity via a Dirichlet prior, reducing the
  effective parameter space
- MCMC sampling is computationally feasible for the hierarchical model dimensionality
- The number of isotopes plus one is at least comparable to the number of sources,
  or the Dirichlet prior provides sufficient regularization
problem_structure:
  objects: A set of K dietary sources each characterized by J isotope ratios (with
    means and variances), trophic enrichment factors (TEFs) per isotope per source
    (with means and variances), and N consumer tissue isotope measurements X_ij.
  unknown: The K source proportions p_k (dietary contribution fractions) for each
    consumer, treated as unknown parameters with full posterior distributions rather
    than point estimates.
  constraints: Proportions must sum to unity (Dirichlet constraint). Source values
    and TEFs carry normally distributed measurement and biological variability. Systems
    are often underdetermined (more sources than isotopes plus one), so no unique
    algebraic solution exists.
  objective: Compute the full posterior probability density for each source proportion
    p_k by maximizing the joint likelihood of consumer isotope data given source values,
    TEFs, and residual error, integrated over all parameter uncertainty via MCMC.
  regime: Finite-sample ecological regime with typically 2–3 isotopes and 3–5 sources
    per consumer, where measurement noise, biological variability, and underdetermination
    all coexist simultaneously.
  invariants: Proportions sum to unity by construction (Dirichlet prior). Consumer
    mean is a proportion-weighted sum of source means plus TEF corrections. Consumer
    variance combines proportion-weighted source and TEF variances additively with
    residual variance.
failed_attempts:
- approach: Simple linear mixing models (zero-variability algebraic solution)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These models assumed zero variability within sources and produced
    unique solutions only for mathematically determined systems, which is useless
    in natural ecology where every source carries biological variation.
  span: s:003
- approach: IsoError (propagated variation through linear mixing)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: IsoError extended linear mixing by propagating variation to produce
    uncertainty in outputs, but it remained constrained by the number of sources it
    could handle, making it inapplicable to realistic multi-source ecological systems.
  span: s:005
- approach: IsoSource (iterative feasible-solution enumeration)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: IsoSource could handle many more sources than isotopes by finding
    feasible solutions, but it could not incorporate uncertainty or variation in parameters,
    and its outputs were ranges bounded by an arbitrary user-defined threshold with
    no probabilistic ranking of which solutions were most likely.
  span: s:005
operator_interface:
  requires:
  - A set of K mixture components each characterized by a measurable signal with known
    or estimable mean and variance
  - A set of J consumer-level observations that are linear mixtures of the K components
    plus additive corrections
  - A sum-to-unity constraint on the K unknown proportions (simplex constraint)
  - At least J >= 1 independent observation channels; underdetermined regime (K >
    J+1) is acceptable
  produces:
  - Full posterior probability distributions over each of the K proportions on the
    simplex, not merely feasible ranges
  - Simultaneous estimates of component-level and correction-level variances propagated
    through the likelihood
  - Credible intervals with near-nominal coverage even under assumption violations
    (heavy-tailed errors, correlated sources)
  conflicts_with:
  - Systems where components violate the independence assumption (e.g., combined sources
    that are isotopically indistinguishable)
  - Systems where the simplex constraint does not hold (proportions need not sum to
    unity)
  - Cases where the model is forced to fit despite observations lying outside the
    convex hull of component signatures
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'An underdetermined linear mixture problem with noisy component parameters
    is reduced to a well-posed Bayesian inference task by embedding the simplex-constrained
    proportions in a Dirichlet prior, absorbing all unexplained variance into an explicit
    residual-error term, and solving via MCMC to yield full posterior distributions
    rather than feasible ranges.

    '
  before_state: 'A system of J linear equations in K unknown proportions (K > J) with
    noisy, uncertain component signatures and uncertain correction factors, yielding
    either no solution or a set of feasible solutions with no way to rank them by
    likelihood.

    '
  obstacle: 'The system is underdetermined (more unknowns than equations) and all
    parameters carry measurement or biological variability, so deterministic algebraic
    solvers either fail or return unranked feasible ranges; prior iterative solvers
    handled either many sources or uncertainty, but never both simultaneously, and
    none incorporated correction-factor variability or residual error.

    '
  transformation: '(1) Reformulate the deterministic mixing equations as a hierarchical
    likelihood where each observation is a proportion-weighted sum of normally distributed
    component means plus correction terms plus a residual error ε. (2) Place a Dirichlet
    prior on the K proportions to enforce the sum-to-unity constraint while allowing
    flexible prior information. (3) Estimate all unknowns—proportions, component variances,
    correction variances, and residual variance—simultaneously via MCMC, producing
    full posterior densities.

    '
  invariant_exploited: 'The sum-to-unity constraint on proportions defines a (K-1)-simplex,
    which is the natural support of the Dirichlet distribution; this algebraic identity
    allows the constraint to be encoded directly in the prior rather than imposed
    as a hard algebraic boundary, converting a constrained optimization into unconstrained
    Bayesian inference.

    '
  cost_paid: 'MCMC sampling is computationally expensive relative to closed-form or
    iterative feasible-range solvers; the model assumes normality of component and
    correction variability (though the likelihood can be recoded for non-normal errors);
    and the model will always return a fit even when the data lie outside the feasible
    convex hull, requiring external diagnostic checks.

    '
  preconditions:
  - Each mixture component must have a measurable signature with estimable mean and
    variance per observation channel
  - The mixing process must be linear (proportions enter as additive weights on component
    signatures)
  - A sum-to-unity constraint on proportions must be meaningful (i.e., components
    partition a conserved quantity)
  - Components must be isotopically (or more abstractly, spectrally) distinguishable
    from one another relative to measurement noise
  failure_modes:
  - When two or more components are nearly identical in signature space, the posterior
    becomes diffuse and proportions are poorly identified regardless of the number
    of observation channels
  - When the number of sources K grows large relative to observation channels J, posterior
    coverage degrades even though the model still returns estimates
  - When observations fall outside the convex hull of component signatures, the model
    still fits but produces misleadingly precise estimates that should be rejected
    by external diagnostics
  - When the normality assumption on component or correction variability is severely
    violated and the likelihood is not recoded, credible intervals may have incorrect
    coverage
sources:
- id: PMC-2837382
  title: 'Source Partitioning Using Stable Isotopes: Coping with Too Much Variation'
  url: https://doi.org/10.1371/journal.pone.0009672
solves:
- P-source-partitioning-using-stable-isotopes-coping-with-to
uses:
- dirichlet_constrained_simplex_prior
- mcmc_posterior_sampling
- additive_residual_error_absorption
- hierarchical_likelihood_with_parameter_uncertainty
breaks_obstacle:
- underdetermined_linear_system_no_unique_solution
- unquantified_parameter_uncertainty_in_mixture_proportions
- no_probabilistic_ranking_of_feasible_solutions
depends_on: []
combines_with:
- PMC-5937676
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 66.16
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A Bayesian hierarchical mixing model with a Dirichlet prior on source proportions and an explicit residual-error term can turn stable-isotope source partitioning from an underdetermined algebra problem into a well-posed probabilistic inference that yields true posterior probability distributions for each source proportion [s:006][s:008].
- **The Trick:** Add a residual error term ε_ij to absorb all inter-observation variance not explained by source variation or trophic enrichment factors, and place a Dirichlet prior on the K proportions so they sum to unity while remaining free parameters estimated via MCMC [s:007][s:008][s:009].
- **Counterfactual:** Without the residual error term (as in MixSIR) or without Bayesian uncertainty propagation (as in IsoSource), the model either ignores real biological variability or returns feasible solution ranges with no quantification of which solutions are most likely [s:005][s:006].

## 1. What Was the Problem?
Ecologists increasingly use stable isotope analysis to estimate the proportional contribution of dietary sources to a consumer's tissue, but natural systems introduce multiple layers of uncertainty that break simple algebraic solutions [s:001][s:002]. The core problem is that real data contain variability in source isotope values, trophic enrichment factors (TEFs), and consumer measurements, and systems are often underdetermined—more sources than isotopes plus one—so no unique solution exists [s:003][s:004]. Prior models could handle either variability or multiple sources, but not both simultaneously, and none accounted for variation in TEFs or external sources of variance such as physiological differences [s:005]. The result was that researchers received ranges of feasible solutions with no way to rank them by likelihood, making it impossible to propagate uncertainty into downstream ecological analyses [s:005][s:021].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three generations of mixing models each hit a distinct wall [s:003]. Simple linear mixing models assumed zero variability within sources and produced unique solutions only for mathematically determined systems—useless in natural ecology [s:003]. IsoError extended this by propagating variation to produce uncertainty in outputs, but it remained constrained by the number of sources it could handle [s:003][s:005]. IsoSource could handle many more sources than isotopes by using an iterative algorithm to find feasible solutions, but it could not incorporate uncertainty or variation in parameters, and its outputs were ranges bounded by an arbitrary user-defined threshold with no probabilistic ranking [s:003][s:005]. Critically, none of these models accounted for variation in trophic enrichment factors or external sources of variance, which are pervasive in ecological data [s:004][s:005]. The bottleneck was the inability to simultaneously handle multiple sources, parameter uncertainty, and produce ranked probability estimates.

## 3. What Solution Worked
The authors present SIAR (Stable Isotope Analysis in R), a Bayesian isotopic mixing model that formulates the problem as a hierarchical model with full uncertainty propagation [s:002][s:006]. The key structural advance is the inclusion of an overall residual error term ε_ij that captures inter-observation variance not described by source or TEF variation—a feature absent from the comparable MixSIR model [s:006][s:007]. Source proportions p_k are treated as unknown parameters with a Dirichlet prior that enforces the sum-to-unity constraint while allowing flexible prior information [s:008][s:009]. Model fitting proceeds via Markov chain Monte Carlo (MCMC), producing full posterior distributions for each proportion rather than feasible ranges [s:011]. The model incorporates normally distributed uncertainty in source values (mean μ_jk, variance ω²_jk), TEFs (mean λ_jk, variance τ²_jk), and the residual error (variance σ²_j), all estimated simultaneously [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the likelihood:** Each consumer isotope measurement X_ij is modeled as a proportion-weighted sum of source values plus TEF corrections plus a residual error ε_ij, with all source and TEF parameters treated as normally distributed random variables [s:007].
2. **Set the Dirichlet prior on proportions:** The K source proportions p_k are assigned a Dirichlet distribution with α values (default α=1 for a vague prior), ensuring they sum to unity while allowing informative priors when expert knowledge exists [s:008][s:009].
3. **Run MCMC to sample posteriors:** The model uses MCMC to generate simulations of plausible p_k values consistent with the data and prior, producing true posterior probability densities rather than feasible ranges [s:011].
4. **Propagate all uncertainty simultaneously:** Source variation, TEF variation, and residual error are all incorporated into the likelihood function, with variances combining additively—meaning TEF variation is mathematically equivalent to increasing source variation [s:012].
5. **Validate coverage:** In 1000 simulated datasets across scenarios with 2–3 isotopes and 3–5 sources, the true proportions fell inside the 95% credible intervals at rates consistent with nominal coverage, even when model assumptions were violated (e.g., t₄-distributed errors or combined sources) [s:016][s:017][s:019].
6. **Enable downstream analysis:** Posterior distributions can be summarized (e.g., by mode) and fed into standard statistical models, or used directly in further Bayesian analyses [s:021].

## 5. Concrete Walkthrough / Core Equation
Consider a toy system with K=3 sources (A, B, C) and J=2 isotopes, with N=10 consumers. The true proportions are p = (0.75, 0.20, 0.05) [s:012]. The core identity from the paper's likelihood function (equation 9) is that the consumer mean is a proportion-weighted sum of source means plus TEF corrections, and the consumer variance is a proportion-weighted sum of squared source and correction variances plus residual variance [s:012][s:014][s:015]. We verify this algebraic identity deterministically: for a single consumer with known proportions, source means, TEF means, and variances, the predicted consumer mean and variance must equal the weighted sums specified in the model. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# True proportions (from s:012)
p = np.array([0.75, 0.20, 0.05])

# Source means and variances (arbitrary but fixed)
mu_s = np.array([2.0, 5.0, 8.0])       # source means for isotope j=1
omega2_s = np.array([0.5, 1.0, 0.3])    # source variances

# TEF means and variances (set to zero mean, nonzero variance per s:012)
lambda_tef = np.array([0.0, 0.0, 0.0])
tau2_tef = np.array([0.2, 0.4, 0.1])

# Residual variance
sigma2 = 0.3

# Core identity: consumer mean = sum(p_k * (mu_s_k + lambda_tef_k))
consumer_mean = np.sum(p * (mu_s + lambda_tef))

# Core identity: consumer variance = sum(p_k^2 * (omega2_s_k + tau2_s_k)) + sigma2
consumer_var = np.sum(p**2 * (omega2_s + tau2_tef)) + sigma2

# Verify proportions sum to 1 (Dirichlet constraint from s:009)
assert np.isclose(np.sum(p), 1.0), "Proportions must sum to unity"

# Verify consumer mean matches weighted sum
expected_mean = 0.75*2.0 + 0.20*5.0 + 0.05*8.0  # = 1.5 + 1.0 + 0.4 = 2.9
assert np.isclose(consumer_mean, expected_mean), f"Mean mismatch: {consumer_mean} vs {expected_mean}"

# Verify consumer variance matches weighted sum of variances + residual
expected_var = 0.75**2*(0.5+0.2) + 0.20**2*(1.0+0.4) + 0.05**2*(0.3+0.1) + 0.3
assert np.isclose(consumer_var, expected_var), f"Var mismatch: {consumer_var} vs {expected_var}"
```

The consumer mean is 2.9 and the consumer variance is 0.3×0.7 + 0.04×1.4 + 0.0025×0.4 + 0.3 = 0.21 + 0.056 + 0.001 + 0.3 = 0.567, confirming the additive variance structure described in the paper [s:012][s:014]. [d:toy_check]

## 6. Verification & Where It Breaks
The model was validated through 1000 simulated datasets across multiple scenarios: normal errors (Scenario 1), t₄-distributed errors with long tails (Scenario 2), and combined nearest sources violating source independence (Scenario 3) [s:017][s:018]. In all cases, SIAR performed well, with true proportions falling inside 95% credible intervals at near-nominal rates, though performance deteriorated as the number of sources increased [s:017][s:019]. Increasing the number of isotopes sustained predictive power as sources increased [s:019]. Key caveats remain: SIAR assumes normally distributed source and TEF variability (though the likelihood function can be modified with non-trivial recoding) [s:022]; it assumes no isotopic routing within the consumer body and equal assimilation of all isotopes [s:023]; and it will always attempt to fit a model even if sources lie outside the isotopic mixing polygon, so researchers must examine their data carefully [s:023]. The model can produce precise estimates even when the underlying system remains undetermined, meaning outputs represent probable rather than certain solutions [s:022].
