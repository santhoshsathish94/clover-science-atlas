---
schema_version: '2.1'
id: ARXIV-1904.02180
kind: solved_problem
title: 'dynesty: a dynamic nested sampling package for estimating Bayesian posteriors
  and evidences'
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ef26cb799c7bdb8ce597b8daad26e8296625d643fb6a6ff901d3ba5500c9765d
one_sentence_insight: Varying the number of live points adaptively during Nested Sampling
  lets computational effort concentrate where posterior or evidence accuracy demands
  it, breaking the uniform-resolution bottleneck.
the_trick: Replace the constant live-point count K with a variable K(X) governed by
  a user-chosen importance function I(X), so that more live points are allocated in
  regions needing high resolution and fewer where rapid prior-volume traversal suffices.
  This allows the algorithm to slow down in the posterior bulk for accurate posterior
  reconstruction and speed up in prior-dominated tails for efficient evidence integration,
  or to mix both allocations via a default 80/20 split.
counterfactual: Without adaptive K, Static Nested Sampling enforces a uniform integration
  rate ΔlnX across all of prior space, forcing users to globally increase K to improve
  either posterior or evidence accuracy at a uniform runtime cost. There is no way
  to trade off between the two objectives without paying for full-resolution sampling
  everywhere.
enabling_conditions:
- A known and well-defined prior transform T mapping parameters to a unit-cube domain
  so that constrained-prior sampling reduces to uniform sampling in a shrinking volume.
- A well-motivated stopping criterion bounding remaining evidence via L_max * X_hat,
  allowing termination when estimated error falls below tolerance.
- An importance function I(X) that meaningfully distinguishes regions of prior space
  requiring different resolution levels.
problem_structure:
  objects: Likelihood-constrained nested shells in D-dimensional parameter space,
    each defined by a threshold on the likelihood function L(Θ). Live points are sampled
    from the constrained prior; dead points accumulate with associated likelihood
    values and prior-volume weights.
  unknown: The Bayesian evidence Z_M (a scalar integral of the likelihood over the
    prior) and the posterior distribution P(Θ) (a probability density over parameter
    space), both analytically intractable for complex models.
  constraints: Parameters must lie within a known prior domain; a prior transform
    T must exist mapping to [0,1]^D; likelihood evaluations are the only oracle; the
    number of live points K controls the resolution-vs-runtime tradeoff.
  objective: Minimize total likelihood evaluations (runtime) while achieving target
    accuracy on both the evidence estimate Z_hat and the posterior reconstruction
    P_hat, with the ability to prioritize one over the other.
  regime: Finite-sample regime with D-dimensional parameter spaces; accuracy scales
    as O(K^{-1}) in log-prior-volume per iteration for Static NS, with dynamic allocation
    redistributing this budget non-uniformly.
  invariants: The sequence of dead-point likelihood values L_i is monotonically non-decreasing;
    the expected log-prior-volume shrinks by exactly -1/K_i per iteration; the evidence
    integral Z_M = ∫ L(Θ) π(Θ) dΘ is fixed regardless of sampling strategy.
failed_attempts:
- approach: Static Nested Sampling with constant K
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Fixing K for the entire run enforces a constant rate ΔlnX of prior-volume
    compression, spending equal effort resolving every region of prior space regardless
    of whether it lies in the posterior bulk or the prior-dominated tails, making
    it impossible to trade off posterior accuracy against evidence accuracy without
    globally increasing runtime.
  span: s:036
- approach: MCMC methods (e.g., ensemble or affine-invariant samplers)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: MCMC methods struggle with widely-separated modes in multi-modal
    posteriors and cannot estimate the evidence Z_M at all, which is the quantity
    needed for Bayesian model comparison, leaving a fundamental gap in the inference
    toolkit.
  span: s:010
- approach: Global K increase in Static Nested Sampling
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Increasing K globally improves both posterior and evidence estimates
    but at a uniform cost in runtime, offering no way to prioritize one objective
    over the other, so users who need only posterior accuracy still pay for evidence-grade
    sampling in the tails.
  span: s:036
operator_interface:
  requires:
  - A known, invertible prior transform mapping parameters to a unit-cube domain
  - A likelihood function evaluable at arbitrary parameter draws
  - A user-chosen importance function governing adaptive allocation of sampling budget
  produces:
  - Posterior density estimate reconstructed from weighted dead-point samples
  - Evidence (marginal likelihood) estimate via trapezoid integration over the likelihood-constrained
    shell sequence
  - Adaptive resolution profile concentrating budget where the importance function
    demands it
  conflicts_with:
  - Prior distributions lacking a known analytic transform to a unit-cube domain
  - Extremely narrow likelihood peaks that the initial live-point set fails to discover,
    causing premature termination
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Replace a fixed-resolution partitioning of a shrinking domain into
    nested constrained sub-regions with an adaptive-resolution scheme that allocates
    finer partitions where a user-specified importance function demands higher detail
    and coarser partitions where rapid traversal suffices, then recombines weighted
    sub-region samples into global integral and density estimates.

    '
  before_state: 'A fixed number K of sample points uniformly distributed across a
    domain, enforcing a constant compression rate Δln X = −1/K per iteration, so that
    every sub-region receives identical sampling resolution regardless of its contribution
    to either of two competing estimation objectives.

    '
  obstacle: 'A uniform-resolution constraint forces the same integration rate everywhere,
    making it impossible to prioritize one estimation objective (e.g., posterior bulk
    accuracy) over another (e.g., evidence tail coverage) without globally increasing
    the sampling budget and runtime.

    '
  transformation: 'At each iteration, set the number of live points K_i according
    to an importance function I(X), so the local compression rate becomes −1/K_i,
    yielding non-uniform prior-volume shrinkage that concentrates resolution in high-importance
    regions and accelerates traversal in low-importance regions; dead-point samples
    are then recombined with importance weights proportional to likelihood times local
    volume increment.

    '
  invariant_exploited: 'The exponential shrinkage identity E[ln X_i − ln X_{i−1}]
    = −1/K for K uniformly distributed live points, generalized to a variable-K setting
    where the cumulative log-volume is the sum of −1/K_i terms, preserving unbiasedness
    of the volume estimate while allowing non-uniform resolution.

    '
  cost_paid: 'Additional tuning parameters governing how K_i varies (importance function
    shape, stopping tolerances, allocation mixtures); potential premature termination
    if a narrow high-likelihood peak is missed by the initial live-point set; increased
    algorithmic complexity relative to the static variant.

    '
  preconditions:
  - A known invertible prior transform mapping the parameter space to a unit-cube
    domain
  - A likelihood function that is pointwise evaluable
  - A well-defined importance function specifying where higher resolution is desired
  failure_modes:
  - Prior lacks a known analytic transform to a unit-cube domain (e.g., conditional
    or jointly distributed priors)
  - Extremely narrow likelihood peak not discovered by the initial live-point set,
    causing the stopping criterion L_max · X_hat to terminate prematurely
  - Poorly chosen importance function misallocates budget, yielding worse estimates
    than the static variant at equal cost
sources:
- id: ARXIV-1904.02180
  title: 'dynesty: a dynamic nested sampling package for estimating Bayesian posteriors
    and evidences'
  url: https://doi.org/10.1093/mnras/staa278
solves:
- P-dynesty-a-dynamic-nested-sampling-package-for-estimating
uses:
- nested-likelihood-constrained-shell-decomposition
- adaptive-live-point-allocation
- importance-weighted-sample-recombination
- exponential-prior-volume-shrinkage
breaks_obstacle:
- uniform-resolution-bottleneck-of-fixed-budget-sampling
- inability-to-trade-off-dual-estimation-objectives
- multimodal-posterior-trapping-of-local-chain-samplers
depends_on: []
combines_with:
- PMC-3329765
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 55.96
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-10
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
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By letting the number of live points $K_i$ vary adaptively during a Nested Sampling run, Dynamic Nested Sampling can focus computational effort on either posterior estimation or evidence estimation (or a mix of both), overcoming the rigid uniform-resolution bottleneck of Static Nested Sampling [s:039].
- **The Trick:** Replace the constant $K$ in Algorithm 1 with a variable $K(X)$ that follows a user-chosen importance function $\mathcal{I}(X)$, so that more live points are allocated where higher resolution is needed and fewer where the algorithm should traverse prior volume quickly [s:042].
- **Counterfactual:** Without this adaptive allocation, Static Nested Sampling forces the same integration rate $\Delta\ln X$ everywhere, meaning users cannot prioritize posterior accuracy over evidence accuracy (or vice versa) without globally increasing $K$ and runtime [s:036].

## 1. What Was the Problem?
Bayesian inference requires estimating the posterior $\mathcal{P}(\boldsymbol{\Theta})$ and the evidence $\mathcal{Z}_M$ for complex, often multi-modal distributions that are analytically intractable [s:005]. MCMC methods dominate astronomy but struggle with widely-separated modes and cannot easily estimate the evidence $\mathcal{Z}_M$ needed for model comparison [s:010]. Nested Sampling addresses both goals by slicing the posterior into nested likelihood-constrained shells and recombining weighted samples, but its standard (Static) implementation has three critical drawbacks: it requires a prior transform $\mathcal{T}$, its runtime is sensitive to prior volume size, and—most critically—its constant number of live points $K$ enforces a uniform integration rate that cannot be tuned to prioritize either the posterior or the evidence [s:037].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Static Nested Sampling fixes $K$ for the entire run, which sets a constant rate $\Delta\ln X$ of prior-volume compression per iteration [s:036]. This means the algorithm spends equal effort resolving every region of prior space, whether it lies in the posterior bulk (where importance weights are large) or in the prior-dominated tails (where evidence accuracy demands coverage) [s:041]. Users who care primarily about posterior accuracy must still pay for evidence-grade sampling in the tails, and vice versa [s:036]. Increasing $K$ globally improves both estimates but at a uniform cost in runtime, offering no way to trade off between the two objectives [s:036]. MCMC methods sidestep this by focusing exclusively on the posterior, but they cannot estimate $\mathcal{Z}_M$ at all and tend to fail on multi-modal posteriors [s:010].

## 3. What Solution Worked
Dynamic Nested Sampling, introduced by Higson et al. (2017b), makes a deceptively simple change: let the number of live points $K_i$ vary during runtime according to an importance function $\mathcal{I}(X)$ [s:039]. This allows the algorithm to slow down (more live points) in regions where the user wants higher resolution and speed up (fewer live points) where rapid traversal is acceptable [s:042]. The result is a method that can focus on posterior estimation like MCMC while retaining Nested Sampling's ability to compute evidence and handle multi-modal distributions [s:039]. The `dynesty` package implements this with well-motivated stopping criteria for both posterior and evidence estimation, plus a default 80%/20% posterior/evidence allocation mixture [s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Reparameterize to a unit-cube prior.** Apply a prior transform $\mathcal{T}$ mapping parameters $\boldsymbol{\Phi}\in[0,1]^D$ to $\boldsymbol{\Theta}$, so that sampling from the constrained prior becomes uniform sampling within a shrinking volume [s:020].
2. **Run Static Nested Sampling as the base.** Maintain $K$ live points, replace the worst-likelihood point each iteration, and track exponential shrinkage $\Delta\ln\hat{X}_i = -i/K$ in log-prior-volume [s:023].
3. **Vary $K_i$ adaptively.** At each iteration, set $K_i$ according to the importance function $\mathcal{I}(X)$, so that $K_i$ is larger where resolution is needed and smaller where rapid traversal suffices [s:042].
4. **Allocate samples by objective.** A posterior-focused run concentrates live points around the bulk of posterior mass; an evidence-focused run allocates them in prior-dominated regions [s:041].
5. **Apply well-motivated stopping criteria.** Terminate when the estimated remaining evidence $\Delta\hat{\mathcal{Z}}_i$ falls below a tolerance $\epsilon$ (default $10^{-2}$), using the upper bound $\hat{\mathcal{Z}}_i^{\max} \approx \mathcal{L}_i^{\max}\hat{X}_i$ [s:027].
6. **Estimate evidence and posterior from dead points.** Use the 2nd-order trapezoid rule on the sequence of $(\hat{X}_i, \mathcal{L}_i)$ pairs to compute $\hat{\mathcal{Z}}$, and assign importance weights $p_i \propto \mathcal{L}_i \Delta\hat{X}_i$ to reconstruct $\hat{\mathcal{P}}(\boldsymbol{\Theta})$ [s:030].

## 5. Concrete Walkthrough / Core Equation
Consider a toy problem where we want to verify the exponential shrinkage formula for Static Nested Sampling. With $K$ live points, after $i$ iterations the expected log-prior-volume shrinks by $\mathbb{E}[\ln\hat{X}_i - \ln\hat{X}_{i-1}] = -1/K$ per iteration, so $\hat{X}_i \approx e^{-i/K}$ [s:023]. In Dynamic Nested Sampling, if we set $K_i = K_0 \cdot \mathcal{I}(X_i)$, the shrinkage rate becomes $-1/K_i$ at each step, accumulating non-uniformly [s:042]. Below is a deterministic Python check that verifies the Static Nested Sampling shrinkage formula and contrasts it with a dynamic allocation:

```python
# [d:toy_check]
import numpy as np

# Static Nested Sampling: K=100 live points, 500 iterations
K_static = 100
N_iter = 500
# Expected log-prior-volume after i iterations: ln(X_i) = -i / K
i_vals = np.arange(1, N_iter + 1)
ln_X_static = -i_vals / K_static

# Verify: each step shrinks by exactly -1/K in log-space
dln_X_static = np.diff(np.concatenate([[0.0], ln_X_static]))
assert np.allclose(dln_X_static, -1.0 / K_static), "Static shrinkage failed"

# Dynamic: K_i varies — double K in first half, halve in second half
K_dynamic = np.where(i_vals <= N_iter // 2, 200, 50)
ln_X_dynamic = np.cumsum(-1.0 / K_dynamic)

# Verify: first half shrinks at -1/200, second half at -1/50
dln_dyn = np.diff(np.concatenate([[0.0], ln_X_dynamic]))
assert np.allclose(dln_dyn[:N_iter // 2], -1.0 / 200), "Dynamic phase-1 shrinkage failed"
assert np.allclose(dln_dyn[N_iter // 2:], -1.0 / 50), "Dynamic phase-2 shrinkage failed"

# Dynamic run traverses more prior volume in the low-K (fast) phase
assert ln_X_dynamic[-1] < ln_X_static[-1], "Dynamic should reach smaller X with adaptive K"
print("All assertions passed.")
```

## 6. Verification & Where It Breaks
The `dynesty` package was validated on a variety of toy problems and several astronomical applications, finding substantial improvements in sampling efficiency compared to popular MCMC approaches in the astronomical literature [s:002]. The evidence estimate uses a 2nd-order trapezoid rule on the dead-point sequence, with mean values of $\hat{X}_i$ by default [s:030]. However, the stopping criterion based on $\mathcal{L}_i^{\max}\hat{X}_i$ can terminate early if an extremely narrow likelihood peak has not yet been discovered by the $K$ live points, since $\mathcal{L}_i^{\max}$ may be much smaller than the true $\mathcal{L}^{\max}$ [s:029]. The prior transform $\mathcal{T}$ must be known and well-defined, which can be difficult when the prior involves conditional or jointly distributed parameters [s:034]. Finally, Dynamic Nested Sampling introduces many more tuning parameters (how $K_i$ varies, stopping tolerances, allocation schemes) compared to Static Nested Sampling, which can affect run behavior and reproducibility [s:040].
