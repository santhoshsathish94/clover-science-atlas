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
one_sentence_insight: The brms package unifies a vast array of Bayesian multilevel models into a single
  R interface powered by Stan's HMC/NUTS sampler, eliminating the need for users to write custom sampling
  code.
the_trick: brms acts as a high-level R front-end that translates user-specified formulas into Stan C++
  code via make_stancode and make_standata, automatically generating the log-posterior and its gradients.
  This lets NUTS use gradient information to propose distant states with far less autocorrelation than
  Metropolis-Hastings or Gibbs samplers, while simultaneously freeing users from conjugate prior constraints
  by parameterizing covariance matrices through a Cholesky-like decomposition with LKJ correlation priors.
counterfactual: Without brms, researchers would remain confined to packages like lme4 or MCMCglmm that
  lack support for robust linear models, generalized additive models, non-linear models, censored data,
  and flexible covariance priors, or they would have to hand-code Stan models from scratch—a process error-prone
  and inaccessible to most practitioners.
enabling_conditions:
- Stan's algorithmic differentiation provides exact gradients of the log-posterior for NUTS sampling
- NUTS sampler does not require conjugate priors, enabling fully flexible prior specification
- A formula-to-Stan translation layer (make_stancode / make_standata) abstracts away C++ coding from the
  user
- Covariance matrices are parameterized via Cholesky-like decomposition with LKJ correlation priors instead
  of Inverse-Wishart
problem_structure:
  objects: Bayesian multilevel models with linear predictor η = Xβ + Zu, where X is the population-level
    design matrix, Z is the group-level design matrix, β are fixed coefficients, u are random effects,
    and V_k are group-level covariance matrices decomposed as D(σ_k)Ω_k D(σ_k).
  unknown: The full joint posterior distribution over population-level coefficients β, group-level effects
    u, covariance parameters σ_k, correlation matrices Ω_k, and family-specific parameters θ, given observed
    data and user-specified priors.
  constraints: Covariance matrices must remain positive-definite; correlation matrices must have unit
    diagonal and eigenvalues in [0,1]; response distributions must match the chosen family (e.g., lognormal
    for survival, ordinal for Likert outcomes); censored observations require special likelihood handling.
  objective: Produce high-quality, low-autocorrelation posterior samples from complex multilevel models
    while allowing arbitrary (non-conjugate) prior specifications on all model parameters.
  regime: Finite-sample Bayesian regime with moderate-to-large group counts and complex response distributions;
    the problem is most acute when conjugate Gibbs samplers break down or produce high autocorrelation
    in high-dimensional covariance structures.
  invariants: The decomposition V_k = D(σ_k)Ω_k D(σ_k) guarantees positive-definiteness of V_k by construction;
    the LKJ prior on Ω_k controls correlation shrinkage independently of scale parameters σ_k; the linear
    predictor structure η = Xβ + Zu is preserved across all supported families.
failed_attempts:
- approach: WinBUGS, OpenBUGS, JAGS, and MCMCglmm using Metropolis-Hastings, Gibbs, and slice sampling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These packages relied on combinations of Metropolis-Hastings updates, Gibbs sampling,
    and slice sampling whose posterior samples exhibited high autocorrelation, requiring many iterations
    to achieve adequate effective sample sizes, and they imposed conjugate priors (e.g., Inverse-Wishart)
    to keep Gibbs samplers tractable, preventing users from freely specifying priors reflecting actual
    beliefs about correlation structures or shrinkage behavior.
  span: s:002
- approach: lme4 package for frequentist multilevel modeling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: lme4 offered no support for robust linear models, ordinal models, zero-inflated models,
    generalized additive models, or non-linear models, leaving researchers unable to fit these common
    model families within a multilevel framework.
  span: s:020
- approach: MCMCglmm package for Bayesian multilevel models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: MCMCglmm lacked support for generalized additive models, non-linear models, and flexible
    population-level priors, restricting the range of models practitioners could specify without writing
    custom code.
  span: s:020
- approach: rstanarm and rethinking packages using Stan's HMC sampler
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These Stan-based packages still lacked features like robust linear models, category-specific
    effects, censored data, and customized covariance structures, so they could not serve as a unified
    solution for the full spectrum of multilevel model families.
  span: s:021
operator_interface:
  requires:
  - A model expressible as a linear predictor eta = X*beta + Z*u with a chosen response family and link
    function
  - A Stan-compatible differentiable log-posterior (gradients computable via algorithmic differentiation)
  - Group-level covariance matrices decomposable via Cholesky-like factorization V = D(sigma) * Omega
    * D(sigma)
  produces:
  - Posterior samples with low autocorrelation from NUTS, supporting summary, hypothesis testing, WAIC,
    and LOO model comparison
  - Fully flexible prior specification on population-level effects, group-level standard deviations, and
    correlation matrices without conjugacy constraints
  conflicts_with:
  - Models requiring multinomial response distributions (not supported)
  - Models requiring built-in missing-value imputation (not supported)
  - Extremely high-dimensional covariance structures where gradient computation becomes prohibitively
    expensive
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A high-level declarative interface translates a wide class of heterogeneous model specifications
    (spanning multiple response families, link functions, autocorrelation structures, and prior families)
    into a single unified low-level computational backend, eliminating the need for per-model custom solver
    code.

    '
  before_state: 'A fragmented landscape of specialized solvers, each handling a narrow subset of model
    families; users must select the correct solver, hand-code model-specific sampling logic, and are constrained
    by conjugate prior requirements imposed by tractable samplers (e.g., Gibbs with Inverse-Wishart).

    '
  obstacle: 'No single solver supports the full cross-product of response distributions, random-effect
    structures, autocorrelation patterns, and flexible (non-conjugate) prior specifications; existing
    tools either lack model breadth or impose rigid prior structures that prevent expressing genuine prior
    beliefs.

    '
  transformation: '(1) Parse a high-level formula into population-level effects, group-level effects,
    and family-specific parameters following a linear predictor decomposition. (2) Auto-generate a differentiable
    log-posterior program in a low-level probabilistic programming language. (3) Decompose covariance
    matrices via V = D(sigma)*Omega*D(sigma) with a flexible correlation prior on Omega, decoupling scale
    from correlation. (4) Compile and run a gradient-based sampler (HMC/NUTS) that does not require conjugacy,
    producing low-autocorrelation posterior samples.

    '
  invariant_exploited: 'The Cholesky-like covariance decomposition V = D(sigma)*Omega*D(sigma) is an exact
    algebraic identity that separates scale parameters from correlation structure, allowing independent
    prior specification on each factor without loss of generality; additionally, the gradient of the log-posterior
    is always computable via algorithmic differentiation regardless of conjugacy, so NUTS can exploit
    Hamiltonian dynamics on any differentiable target.

    '
  cost_paid: 'Gradient computation via algorithmic differentiation is expensive for complex models; users
    must monitor divergent transitions and tune adapt_delta; the auto-generated Stan code may be less
    efficient than hand-tuned samplers for specific model families; no built-in support for multinomial
    models or missing-value imputation.

    '
  preconditions:
  - The model must be expressible as a linear predictor with a chosen response family and link function
  - The log-posterior must be differentiable with respect to all parameters (required for HMC/NUTS)
  - Group-level covariance matrices must be positive-definite and decomposable via Cholesky factorization
  - A Stan-compatible compilation and execution environment must be available
  failure_modes:
  - Divergent transitions in NUTS indicate posterior geometry too complex for the current step size, leading
    to biased samples if adapt_delta is not increased
  - Models outside the supported family set (e.g., multinomial) cannot be expressed
  - Extremely high-dimensional covariance structures cause gradient computation to become prohibitively
    slow
  - Auto-generated Stan code may not achieve optimal sampling efficiency compared to hand-tuned implementations
    for specific model families
sources:
- id: W2749069611
  title: 'brms: An R Package for Bayesian Multilevel Models Using Stan'
  url: https://doi.org/10.18637/jss.v080.i01
solves:
- P-brms-an-r-package-for-bayesian-multilevel-models-using-s
uses:
- hamiltonian-monte-carlo-gradient-sampling
- cholesky-covariance-decomposition
- lkj-correlation-prior
- automatic-differentiation-log-posterior
breaks_obstacle:
- conjugate-prior-constraint-on-gibbs-samplers
- high-autocorrelation-of-metropolis-hastings-samples
- fragmented-software-landscape-for-multilevel-models
depends_on:
- id: W2577537660
  span: s:005
  reason: '[s:005] explicitly states brms leverages Stan''s HMC and NUTS sampler, which is the core mechanism
    introduced by the Stan paper (W2577537660); brms acts as the high-level interface to Stan''s backend.'
combines_with:
- ARXIV-1904.02180
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 56.73
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The `brms` package unifies a vast array of Bayesian multilevel models—linear, robust, binomial, Poisson, survival, ordinal, zero-inflated, hurdle, and non-linear—into a single, flexible R interface powered by Stan's Hamiltonian Monte Carlo (HMC) and no-U-turn sampler (NUTS), eliminating the need for users to write custom sampling code [s:001][s:005].
- **The Trick:** By translating a high-level R formula into Stan's C++ backend via `make_stancode` and `make_standata`, `brms` leverages NUTS to produce far less autocorrelated posterior samples than traditional Metropolis-Hastings or Gibbs samplers, while simultaneously allowing fully flexible, non-conjugate prior specifications (e.g., LKJ correlation priors) that were previously impractical [s:004][s:005][s:006].
- **Counterfactual:** Without `brms`, researchers would remain confined to packages like `lme4` or `MCMCglmm`, which lack support for robust linear models, generalized additive models, non-linear models, censored data, and flexible covariance priors, or they would have to hand-code Stan models from scratch, a process error-prone and inaccessible to most practitioners [s:020][s:021].

## 1. What Was the Problem?
Researchers needing to fit multilevel models (MLMs) with complex response distributions—such as ordinal, survival, zero-inflated, or non-linear outcomes—faced a fragmented software landscape [s:001]. Existing R packages like `lme4` and `MCMCglmm` could handle linear, binomial, and count models, but `lme4` offered no support for robust linear models, ordinal models, zero-inflated models, generalized additive models, or non-linear models [s:020]. Meanwhile, `MCMCglmm` supported some of these but lacked generalized additive models, non-linear models, and flexible population-level priors [s:020]. On the Bayesian side, packages like `rstanarm` and `rethinking` used Stan's HMC sampler but still lacked features like robust linear models, category-specific effects, censored data, and customized covariance structures [s:021]. The core problem was that no single tool allowed a practitioner to specify a wide range of distributions, link functions, autocorrelation structures, censored data, and flexible priors within a unified multilevel framework without writing low-level sampling code [s:001][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant Bayesian MLM packages—WinBUGS, OpenBUGS, JAGS, and MCMCglmm—relied on combinations of Metropolis-Hastings updates, Gibbs sampling, and slice sampling [s:002]. A main problem with these algorithms is their high autocorrelation in posterior samples, meaning many iterations are needed to achieve adequate effective sample sizes [s:002][s:005]. Stan's HMC and NUTS samplers produce samples that are much less autocorrelated, but they require calculating the gradient of the log-posterior via algorithmic differentiation, which is time-consuming for complex models [s:005]. Furthermore, traditional packages imposed conjugate priors (e.g., Inverse-Wishart for covariance matrices) to keep Gibbs samplers tractable, despite good arguments against such priors [s:004]. This conjugacy requirement meant users could not freely specify priors reflecting their actual beliefs about correlation structures or shrinkage behavior [s:004]. The bottleneck was thus twofold: inefficient samplers for complex models, and rigid prior structures that prevented flexible Bayesian modeling [s:002][s:004][s:005].

## 3. What Solution Worked
The `brms` package solves this by acting as a high-level R interface that translates user-specified formulas into Stan code automatically [s:006]. The user calls `brm()` with a formula, data, family, and optional priors; `brms` then invokes `make_stancode` and `make_standata` to generate the Stan program and data, which is compiled to C++ and fitted using NUTS [s:006]. This architecture gives access to Stan's full sampler capabilities—HMC and NUTS—without requiring users to write Stan code [s:005]. Crucially, because NUTS does not require conjugate priors, `brms` parameterizes covariance matrices via a Cholesky-like decomposition $V_k = D(\sigma_k)\Omega_k D(\sigma_k)$ with an LKJ correlation prior on $\Omega_k$, allowing fully flexible prior specification [s:004]. The package supports a wide range of families (linear, robust linear, binomial, Poisson, survival, ordinal, zero-inflated, hurdle, non-linear), autocorrelation structures, censored data, and model comparison via WAIC and LOO [s:001][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **User specifies model:** The user calls `brm()` with a formula (e.g., `time | cens(censored) ~ age * sex + disease + (1 + age|patient)`), data, family (e.g., `lognormal()`), and optional priors [s:007].
2. **Formula parsing:** `brms` parses the formula into population-level effects (fixed coefficients $\beta$), group-level effects (varying coefficients $u$), and family-specific parameters $\theta$, following the linear predictor $\eta = X\beta + Zu$ [s:003].
3. **Stan code generation:** `make_stancode` and `make_standata` translate the model into Stan's C++ language, including the log-posterior and its gradients [s:006].
4. **Covariance parameterization:** Group-level covariance matrices $V_k$ are decomposed as $V_k = D(\sigma_k)\Omega_k D(\sigma_k)$, with LKJ($\zeta$) priors on the correlation matrix $\Omega_k$, avoiding conjugate Inverse-Wishart priors [s:004].
5. **NUTS sampling:** The compiled Stan program runs HMC/NUTS, which uses gradient information to propose distant states with low autocorrelation, producing high-quality posterior samples [s:005].
6. **Post-processing and inference:** Results are returned as an R object supporting `summary()`, `plot()`, `hypothesis()`, `marginal_effects()`, WAIC, and LOO for model comparison [s:006][s:011][s:012].
7. **Prior flexibility:** Users can apply any prior distribution to population-level effects, group-level standard deviations, and correlation matrices, including horseshoe priors for sparse models [s:009][s:019].

## 5. Concrete Walkthrough / Core Equation
Consider the covariance decomposition $V_k = D(\sigma_k)\Omega_k D(\sigma_k)$ used in `brms` for a two-group-level covariance matrix [s:004]. Let $\sigma_1 = 0.4$, $\sigma_2 = 0.2$, and correlation $\rho = 0.5$. Then $\Omega = \begin{pmatrix} 1 & 0.5 \\ 0.5 & 1 \end{pmatrix}$ and $D(\sigma) = \text{diag}(0.4, 0.2)$. The resulting $V$ should have diagonal entries $\sigma_1^2 = 0.16$ and $\sigma_2^2 = 0.04$, and off-diagonal entry $\sigma_1 \sigma_2 \rho = 0.4 \times 0.2 \times 0.5 = 0.04$. We verify this identity numerically [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define standard deviations and correlation matrix
sigma = np.array([0.4, 0.2])
rho = 0.5
Omega = np.array([[1, rho], [rho, 1]])
D_sigma = np.diag(sigma)

# Compute V = D(sigma) @ Omega @ D(sigma)
V = D_sigma @ Omega @ D_sigma

# Verify diagonal entries equal sigma^2
assert np.isclose(V[0, 0], sigma[0]**2), f"Expected {sigma[0]**2}, got {V[0,0]}"
assert np.isclose(V[1, 1], sigma[1]**2), f"Expected {sigma[1]**2}, got {V[1,1]}"

# Verify off-diagonal entry equals sigma1 * sigma2 * rho
expected_offdiag = sigma[0] * sigma[1] * rho
assert np.isclose(V[0, 1], expected_offdiag), f"Expected {expected_offdiag}, got {V[0,1]}"

# Verify symmetry
assert np.isclose(V[0, 1], V[1, 0]), "V is not symmetric"

# Verify correlation recovered from V
corr_recovered = V[0, 1] / (np.sqrt(V[0, 0]) * np.sqrt(V[1, 1]))
assert np.isclose(corr_recovered, rho), f"Recovered correlation {corr_recovered} != {rho}"

print("All checks passed. V =\n", V)
```

## 6. Verification & Where It Breaks
The `brms` package was verified through multiple real-data examples: a kidney infection survival model with censored data and patient-level random effects [s:007][s:011], and an ordinal inhaler crossover trial with category-specific effects [s:015][s:016]. In the kidney example, NUTS sampling produced 4000 post-warmup samples with $\hat{R} = 1$ for all parameters, and WAIC was computed at 673.51 [s:011]. The `hypothesis()` method confirmed that the standard deviation of the patient intercept (0.40) was significantly larger than that of the patient-level age effect (0.01), with an evidence ratio of 50.28 [s:012]. However, the approach has limitations: HMC requires gradient computation which is time-consuming for complex models [s:005], and users must monitor divergent transitions by adjusting `adapt_delta` to avoid biased posterior samples [s:010]. The package does not support multinomial models or missing value imputation [s:020][s:021]. Additionally, while `brms` tries to detect common prior specification problems, there is no guarantee that defined priors are reasonable for a given model [s:010].
