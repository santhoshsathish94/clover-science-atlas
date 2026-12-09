---
schema_version: '2.1'
id: W2749069611
kind: solved_problem
title: 'brms: An R Package for Bayesian Multilevel Models Using Stan'
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 9f79f638f7d2d0a7ef917a38359b43e66c3c004659559c2a787b392458e30854
one_sentence_insight: brms unifies a vast family of Bayesian multilevel models into
  one R interface by delegating computation to Stan's gradient-based NUTS sampler,
  eliminating the need for conjugate priors.
the_trick: The core mechanism is a clean separation between model specification (high-level
  R formulas) and model fitting (Stan-generated C++ code), so users never write sampler
  logic themselves. Stan's No-U-Turn Sampler uses gradients of the log-posterior—computed
  via algorithmic differentiation—to propose distant, low-autocorrelation samples,
  which removes the requirement for conjugate priors and allows arbitrary prior distributions
  on every parameter including covariance structures decomposed as Vk = D(σk)ΩkD(σk).
counterfactual: Without gradient-based sampling, users are confined to Metropolis-Hastings
  or Gibbs samplers whose high autocorrelation makes complex multilevel posteriors
  computationally intractable, and the Gibbs-sampler route forces conjugate priors
  (like Inverse-Wishart) that may distort inference away from the researcher's actual
  beliefs.
enabling_conditions:
- Stan provides a C++ backend with algorithmic differentiation for computing log-posterior
  gradients automatically.
- The NUTS extension adaptively tunes HMC trajectory length, removing the need for
  manual step-size and trajectory specification.
- R's formula interface can be systematically translated into Stan code via make_stancode
  and make_standata.
- Covariance matrices are reparameterized as Vk = D(σk)ΩkD(σk), enabling flexible
  LKJ-correlation priors instead of rigid Inverse-Wishart.
problem_structure:
  objects: Hierarchical (multilevel) regression models with population-level coefficients
    β and group-level random effects u, observed data with nested or repeated-measures
    structure, and prior distributions over all unknown parameters including covariance
    matrices.
  unknown: The full joint posterior distribution over population-level coefficients,
    group-level coefficients, and variance-covariance parameters, given observed data
    and specified priors.
  constraints: Covariance matrices must remain positive definite; group-level effects
    are assumed exchangeable within clusters; the linear predictor η = Xβ + Zu couples
    fixed and random effects; priors must be specified by the user without conjugacy
    requirements.
  objective: Efficiently and accurately approximate the posterior distribution for
    inference, model comparison (WAIC/LOO), and prediction, while maximizing effective
    sample size per unit computation.
  regime: Moderate-to-large hierarchical datasets with many groups and/or many group-level
    parameters, where posterior dimensionality is high and non-conjugate prior structures
    are desired.
  invariants: The decomposition Vk = D(σk)ΩkD(σk) guarantees positive-definiteness
    of covariance matrices by construction; the separation of model specification
    from fitting code is preserved across all supported model families.
failed_attempts:
- approach: Metropolis-Hastings and Gibbs sampling (WinBUGS, OpenBUGS, JAGS, MCMCglmm)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: These samplers produce highly autocorrelated posterior samples, requiring
    many more iterations to achieve the same effective sample size, which makes complex
    high-dimensional multilevel models computationally inefficient or practically
    intractable.
  span: s:002
- approach: Conjugate prior restriction (Inverse-Wishart for covariance matrices)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Gibbs sampling tractability forced users to adopt conjugate priors
    like the Inverse-Wishart for covariance matrices, despite well-known arguments
    against it, meaning researchers used priors for mathematical convenience rather
    than substantive belief, potentially biasing inferences.
  span: s:004
- approach: Hamiltonian Monte Carlo without automation (naive HMC)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: HMC requires calculating gradients of the log-posterior, which is
    time-consuming for complex models, and demands pre-specification of at least two
    critical tuning parameters (step size and trajectory length), making it less user-friendly
    without adaptive automation.
  span: s:005
operator_interface:
  requires:
  - A high-level declarative model specification (formula, data, family, optional
    priors) that can be parsed into a target language
  - A differentiable log-posterior density (analytically or via algorithmic differentiation)
    for gradient-based sampling
  - A covariance structure decomposable into scale and correlation components for
    flexible prior assignment
  produces:
  - Posterior samples with low autocorrelation from complex, high-dimensional, non-conjugate
    distributions
  - A unified interface spanning multiple distributional families and model types
    under a single specification syntax
  - Model comparison metrics (WAIC, LOO) with estimated standard errors
  conflicts_with:
  - Models requiring discrete latent variables with non-differentiable posteriors
    (NUTS cannot traverse discontinuities)
  - Likelihood surfaces with severe funnel geometry or pathological curvature causing
    persistent divergent transitions
  - Model families outside the supported set (e.g., multinomial) or tasks requiring
    missing-value imputation
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A declarative specification language is compiled into a gradient-based
    posterior sampling backend, unifying a heterogeneous family of model types under
    a single interface while decoupling prior specification from computational tractability
    constraints.

    '
  before_state: 'A heterogeneous collection of model families (linear, robust, binomial,
    Poisson, survival, ordinal, zero-inflated, hurdle, non-linear) each requiring
    separate, model-specific fitting code, constrained to conjugate priors for tractability,
    and sampled via high-autocorrelation random-walk or Gibbs methods.

    '
  obstacle: '(1) High-autocorrelation MCMC samplers (Metropolis-Hastings, Gibbs) yield
    low effective sample sizes in high-dimensional posteriors. (2) Gibbs sampling
    requires conjugate priors, forcing users to adopt priors for mathematical convenience
    rather than substantive justification. (3) Each model family demands separate,
    non-unified implementation code.

    '
  transformation: '(a) Compile a high-level declarative model specification into target-language
    code for a gradient-based sampler (HMC/NUTS) that exploits log-posterior gradients
    to produce low-autocorrelation samples without conjugacy constraints. (b) Decompose
    each covariance matrix as V_k = D(sigma_k) * Omega_k * D(sigma_k), separating
    scale from correlation so that independent, interpretable priors (e.g., LKJ) can
    be placed on each component. (c) Unify all supported model families under a single
    specification-to-fit pipeline.

    '
  invariant_exploited: 'The factorization of a positive-definite covariance matrix
    into scale and correlation components (Cholesky-like decomposition V = D(sigma)
    Omega D(sigma)) is invariant to the choice of prior on either component, enabling
    modular prior specification. The gradient of the log-posterior provides a deterministic
    drift direction that Hamiltonian dynamics exploit to reduce random-walk autocorrelation.

    '
  cost_paid: 'Gradient computation of the log-posterior (via algorithmic differentiation)
    is time-consuming for complex models. NUTS requires tuning of step-size and trajectory-length
    parameters. Divergent transitions in regions of high curvature bias posterior
    samples and require adaptive tuning (increasing adapt_delta). Code compilation
    from the target language to C++ adds a one-time latency cost per model.

    '
  preconditions:
  - The log-posterior density must be differentiable (or algorithmically differentiable)
    with respect to all continuous parameters
  - The model must be expressible within the supported family of distributional forms
    and formula syntax
  - The posterior geometry must be sufficiently regular that NUTS trajectories do
    not persistently diverge
  failure_modes:
  - Divergent transitions in regions of high posterior curvature or funnel geometry
    bias samples unless adapt_delta is raised, and even then may not fully resolve
  - Model families outside the supported set (e.g., multinomial) cannot be expressed
    in the unified interface
  - Discrete latent variables or non-differentiable likelihood components break the
    gradient-based sampling assumption
  - Very high-dimensional or highly non-linear models may require prohibitively long
    gradient computations, negating the efficiency gain over simpler samplers
sources:
- id: W2749069611
  title: 'brms: An R Package for Bayesian Multilevel Models Using Stan'
  url: https://doi.org/10.18637/jss.v080.i01
solves:
- P-brms-an-r-package-for-bayesian-multilevel-models-using-s
uses:
- hamiltonian-monte-carlo-gradient-sampling
- covariance-scale-correlation-decomposition
breaks_obstacle:
- conjugate-prior-convenience-constraint
- high-autocorrelation-mcmc-sampling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-00
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 58.58
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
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

- **One-Sentence Insight:** The `brms` package unifies a vast array of Bayesian multilevel models—linear, robust, binomial, Poisson, survival, ordinal, and more—into a single, coherent R interface by leveraging Stan's advanced sampling algorithms on the back-end [s:001].
- **The Trick:** The core innovation is the separation of model specification from model fitting, where `brms` translates high-level R formulas into Stan code, which then uses Hamiltonian Monte Carlo (HMC) and its extension, the No-U-Turn Sampler (NUTS), for efficient posterior sampling without requiring conjugate priors [s:005][s:006].
- **Counterfactual:** Without this architecture, users would be confined to older Metropolis-Hastings or Gibbs sampling methods that suffer from high autocorrelation in samples, making complex multilevel models with non-conjugate priors computationally intractable or practically impossible to fit reliably [s:002][s:005].

## 1. What Was the Problem?

The problem was the difficulty of fitting complex Bayesian multilevel models (MLMs) in R, which are essential for analyzing data with hierarchical structures like repeated measures or clustered observations [s:003]. Prior to `brms`, existing software packages like WinBUGS, OpenBUGS, JAGS, and MCMCglmm relied primarily on combinations of Metropolis-Hastings updates and Gibbs sampling [s:002]. These algorithms often produce samples that are highly autocorrelated, meaning successive draws from the posterior distribution are not independent, which reduces the effective sample size and makes inference less efficient [s:005]. Furthermore, many of these packages required the use of conjugate priors (like the Inverse-Wishart for covariance matrices) to make Gibbs sampling tractable, which forced users to adopt priors that might not reflect their actual beliefs about the parameters [s:004]. The linear predictor in MLMs, η = Xβ + Zu, involves both population-level coefficients (β) and group-level coefficients (u), and properly modeling the uncertainty in both simultaneously was a significant computational and conceptual challenge [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was the computational inefficiency of Metropolis-Hastings and Gibbs sampling algorithms for complex, high-dimensional posterior distributions [s:002]. These methods produce samples with high autocorrelation, requiring many more iterations to achieve the same effective sample size as more efficient samplers [s:005]. The main drawback of Hamiltonian Monte Carlo (HMC) algorithms, which produce much less autocorrelated samples, is the need to calculate the gradient of the log-posterior, which can be time-consuming for complex models [s:005]. Additionally, HMC requires pre-specification of at least two critical parameters, making it less user-friendly [s:005]. On the prior specification side, the reliance on conjugate priors like the Inverse-Wishart distribution for covariance matrices was problematic because there are "good arguments against the Inverse-Wishart prior" [s:004]. This forced researchers to use priors for mathematical convenience rather than substantive reasons, potentially biasing their inferences [s:004]. The combination of inefficient sampling and inflexible prior specification created a significant barrier to the widespread adoption and correct application of Bayesian multilevel models.

## 3. What Solution Worked

The solution implemented by `brms` is a comprehensive R package that uses Stan as its computational engine [s:001][s:005]. Stan employs the No-U-Turn Sampler (NUTS), an extension of Hamiltonian Monte Carlo, which produces samples that are "much less autocorrelated than those of other samplers such as the random-walk Metropolis algorithm" [s:005]. This allows for efficient sampling from complex posterior distributions without requiring conjugate priors [s:004]. The `brms` package provides a flexible and intuitive interface for specifying a wide range of models, including linear, robust linear, binomial, Poisson, survival, ordinal, zero-inflated, hurdle, and non-linear models, all within a multilevel context [s:001]. Crucially, `brms` allows users to specify priors that "actually reflect their beliefs" rather than being forced to use conjugate priors for computational convenience [s:001][s:004]. For covariance matrices, `brms` parameterizes them in terms of a correlation matrix Ωk and a vector of standard deviations σk through Vk = D(σk)ΩkD(σk), allowing for flexible prior specification on the individual components [s:004]. Model fit can be assessed using the Watanabe-Akaike information criterion (WAIC) and leave-one-out cross-validation (LOO) [s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1.  The user specifies the model using the `brm` function in R, defining the formula, data, family (distribution), and optional arguments like priors [s:006].
2.  `brms` processes this information and calls `make_stancode` and `make_standata` to translate the R model specification into Stan code and data format [s:006].
3.  The generated Stan code, data, and arguments are passed to `rstan`, which translates the model to C++, compiles it, and fits it using Stan's NUTS sampler [s:006].
4.  The NUTS sampler produces posterior samples that are much less autocorrelated than those from Metropolis-Hastings or Gibbs sampling, enabling efficient exploration of complex, high-dimensional posterior distributions [s:005].
5.  Because Stan uses HMC-like algorithms, it does not require conjugate priors, allowing `brms` users to specify any prior distribution they want, including the LKJ-correlation prior for correlation matrices [s:004][s:005].
6.  The covariance matrices Vk are decomposed as Vk = D(σk)ΩkD(σk), where D(σk) is a diagonal matrix of standard deviations and Ωk is a correlation matrix with an LKJ prior, enabling flexible and interpretable prior specification [s:004].
7.  The fitted model is postprocessed within `brms`, providing summary statistics, effective sample sizes, Rhat convergence diagnostics, and model comparison metrics like WAIC and LOO [s:011].
8.  Results can be investigated using various R methods defined on the fitted model object, including hypothesis testing, marginal effects visualization, and trace/density plots [s:006][s:012].

## 5. Concrete Walkthrough / Core Equation

Let's verify the covariance decomposition Vk = D(σk)ΩkD(σk) used in `brms` for a simple 2×2 case [d:toy_check]. Suppose we have two group-level coefficients with standard deviations σ₁ = 0.40 and σ₂ = 0.01, and a correlation ρ = -0.13 between them (values from the kidney model output [s:011]). The correlation matrix is Ω = [[1, ρ], [ρ, 1]] and D(σ) = diag(0.40, 0.01). The decomposition should reconstruct Vk = D(σ)ΩD(σ).

```python
# [d:toy_check]
import numpy as np

# Parameters from kidney model output [s:011]
sigma_1, sigma_2 = 0.40, 0.01
rho = -0.13

# Build D(sigma) and Omega
D = np.diag([sigma_1, sigma_2])
Omega = np.array([[1, rho], [rho, 1]])

# Reconstruct V = D @ Omega @ D
V = D @ Omega @ D

# Verify: diagonal elements should be sigma_i^2
assert np.isclose(V[0, 0], sigma_1**2), "V[0,0] != sigma_1^2"
assert np.isclose(V[1, 1], sigma_2**2), "V[1,1] != sigma_2^2"

# Verify: off-diagonal should be sigma_1 * sigma_2 * rho
assert np.isclose(V[0, 1], sigma_1 * sigma_2 * rho), "V[0,1] mismatch"
assert np.isclose(V[1, 0], V[0, 1]), "V not symmetric"

# Verify positive definiteness (all eigenvalues > 0)
eigvals = np.linalg.eigvalsh(V)
assert np.all(eigvals > 0), "V not positive definite"
```

## 6. Verification & Where It Breaks

The `brms` package has been verified through extensive comparison with other packages like `lme4`, `MCMCglmm`, `rstanarm`, and `rethinking` [s:019][s:020][s:021]. It supports a wider range of model types than most alternatives, including robust linear models, zero-inflated and hurdle models, generalized additive models, and non-linear models, which are not supported by `lme4` or `MCMCglmm` [s:020]. The use of WAIC and LOO for model comparison provides standard errors that can be "easily estimated to get a better sense of the uncertainty in the criteria," which is an advantage over AIC and BIC used by `lme4` [s:019]. However, the approach has limitations: the NUTS sampler can produce "divergent transitions" that "cause a bias in the obtained posterior samples," requiring users to increase the `adapt_delta` parameter to address this issue [s:010]. Additionally, HMC-like algorithms require calculating gradients of the log-posterior, which "can be automated using algorithmic differentiation but is still a time-consuming process for more complex models" [s:005]. The package also cannot handle multinomial models or missing value imputation, which are features available in some competing packages [s:020][s:021].
