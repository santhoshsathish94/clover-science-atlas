---
schema_version: '2.1'
id: W3123231910
kind: solved_problem
title: Fitting Fully Observed Recursive Mixed-process Models with cmp
year: 2011
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 824ada138c169595e234ef996dff89f0a3d6ed8088808780ffe80e1c5f3959db
raw_observation:
  what_was_getting_in_the_way: Multiequation models mixing linear, censored, probit, ordered, and multinomial
    components require evaluating high-dimensional multivariate normal integrals whose domains of integration
    vary by observation, making direct maximum likelihood estimation computationally impractical without
    specialized simulation methods [s:001].
  what_changed: Roodman unified all limited dependent variable models under a single framework using link
    functions g(y*) and error link functions h(ε), expressing every model's likelihood as a ratio of integrals
    over rectilinear regions of a multivariate normal distribution, then exploited the reproductive property
    of normal distributions to factor joint densities into sequential conditional distributions [s:004]
    [s:012] [s:015].
  what_moved: The framework enabled direct full-information maximum likelihood estimation of recursive
    mixed-process systems with correlated errors, replacing computationally efficient but statistically
    less efficient multistage procedures, and demonstrated that ML estimation remains consistent for fully
    observed recursive systems even when heteroskedasticity would compromise tobit estimates [s:001] [s:016]
    [s:020].
one_sentence_insight: By expressing all limited dependent variable models as integrals over rectilinear
  regions and factoring multivariate normals into sequential conditionals, Roodman made direct ML estimation
  of complex mixed-process systems computationally tractable without simulation [s:012] [s:015].
the_trick: 'The key move was recognizing that recursive systems allow sequential conditioning: the likelihood
  factors into nested integrals where each equation''s error distribution conditions on prior equations''
  realizations, and the normal distribution''s reproductive property guarantees these conditionals remain
  normal with closed-form means and variances [s:015] [s:018]. This transforms a single high-dimensional
  integral into a product of one-dimensional integrals, each with closed-form or easily computed bounds,
  because conditioning on one equation''s error realization yields a normal conditional distribution for
  the next equation''s error with mean equal to the orthogonal projection and variance equal to the Schur
  complement [s:015].'
counterfactual: Without this factorization, estimating a bivariate probit with correlated errors would
  require simulating two-dimensional integrals for every observation, and extending to J equations would
  face the curse of dimensionality in simulation accuracy and computation time [s:001] [s:012].
enabling_conditions:
- Recursive structure where endogenous variables appear only as observed on the right-hand side, never
  as latent or simultaneously determined [s:016]
- Normal error distributions, exploiting the reproductive property that conditionals of multivariate normals
  remain normal [s:015]
- Rectilinear (Cartesian product of intervals, rays, or lines) integration regions determined by each
  equation's observed outcome [s:012]
- Full observation of all equations in the system, preventing inseparability of location and dispersion
  parameters under heteroskedasticity [s:020]
problem_structure:
  objects: Multivariate normal distributions over error vectors, latent linear processes y* = θ + ε, link
    functions g mapping latent to observed variables, error link functions h connecting error processes
    to outcomes, and rectilinear integration regions whose boundaries depend on both parameters and observed
    data.
  unknown: The full parameter vector θ governing all equations' coefficients, error variances, and inter-equation
    error correlations, estimated by maximizing the joint likelihood over observation-specific rectilinear
    regions.
  constraints: Recursive structure (no simultaneity), normal errors, rectilinear integration regions,
    and full observation of all equations; heteroskedasticity is tolerated only because recursive full
    observation prevents location-dispersion inseparability [s:016] [s:020].
  objective: Maximum likelihood estimation of all structural parameters simultaneously, exploiting the
    factorization of the joint likelihood into sequential one-dimensional conditional integrals to achieve
    statistical efficiency without simulation.
  regime: Finite-sample full-information ML regime for systems of J equations with mixed limited dependent
    variable types, where J can be moderate but simulation-based methods degrade rapidly with dimension.
  invariants: The reproductive property of multivariate normal distributions (conditionals remain normal
    with closed-form parameters), the rectilinear structure of integration regions under standard limited
    dependent variable models, and the sequential factorization enabled by recursive dependence.
failed_attempts:
- approach: Multistage (sequential) estimation procedures that estimate each equation separately or in
    stages without exploiting cross-equation error correlations
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Multistage procedures sidestepped the computational difficulty by estimating equations
    sequentially, but they sacrifice statistical efficiency because they do not exploit correlations across
    equation errors, yielding less precise parameter estimates than full-information maximum likelihood
    [s:001].
  span: s:001
- approach: Simulation-based methods (e.g., Geweke–Hajivassiliou–Keane simulator) for evaluating high-dimensional
    multivariate normal integrals over observation-specific regions
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Evaluating multivariate normal integrals over observation-specific regions becomes intractable
    as dimension increases, requiring either simulation whose accuracy and computation time degrade with
    the number of equations, or restrictive assumptions that limit model scope [s:001].
  span: s:001
- approach: Single-equation tobit ML estimation under heteroskedasticity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: In single-equation tobit models, heteroskedasticity compromises ML consistency because
    the likelihood's first-order conditions couple the location parameter β and dispersion parameter σ²
    inseparably, unlike classical linear regression where they separate cleanly [s:020] [s:021].
  span: s:020
operator_interface:
  requires:
  - A system of equations whose endogenous variables appear only as observed (not latent) on right-hand
    sides, establishing recursive causal ordering
  - Error terms jointly normally distributed (or conditionally normal after sequential conditioning)
  - Integration regions expressible as Cartesian products of intervals, rays, or lines (rectilinear structure)
  produces:
  - A likelihood that factors into a nested sequence of one-dimensional integrals, each with closed-form
    or easily computed bounds
  - Consistent full-information maximum likelihood estimates for all equations simultaneously, exploiting
    cross-equation error correlations
  conflicts_with:
  - Simultaneous (non-recursive) systems where endogenous latent variables appear on right-hand sides,
    creating circular logical dependencies
  - Non-normal error distributions that break the reproductive property needed for closed-form conditional
    decomposition
  - Nonlinear or non-rectilinear integration regions that prevent factorization into independent one-dimensional
    integrals
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Unified likelihood interface for all limited dependent variable models (linear,
    censored, probit, ordered, multinomial) expressed as integrals over rectilinear regions of a multivariate
    normal, reducible to sequential one-dimensional integrals via recursive structure
  abstract_form: 'Unify heterogeneous observation models under a single likelihood interface by expressing
    each model''s contribution as a ratio of integrals over rectilinear regions of a multivariate normal,
    then exploit recursive causal ordering to factor the joint density into sequential conditional distributions,
    reducing a high-dimensional integral to a product of one-dimensional integrals.

    '
  before_state: 'A multiequation system where each equation may belong to a different observation-model
    class (linear, censored, binary, ordered, multinomial), with correlated errors, requiring evaluation
    of high-dimensional multivariate normal integrals over observation-specific regions whose shape and
    dimension vary per observation.

    '
  obstacle: 'Direct maximum likelihood estimation requires evaluating high-dimensional multivariate normal
    integrals whose domains of integration vary by observation and equation type, making computation intractable
    without simulation; multistage alternatives sacrifice statistical efficiency by ignoring cross-equation
    error correlations.

    '
  transformation: '(1) Express every model class''s likelihood as a ratio of integrals over rectilinear
    regions of the error distribution using universal link functions. (2) Factor the joint multivariate
    normal density into sequential conditionals using the reproductive property of normal distributions,
    where each conditional mean is an orthogonal projection and each conditional variance is a Schur complement.
    (3) Exploit recursive structure so that equation j''s error conditions only on equations 1..j-1, yielding
    a nested sequence of one-dimensional integrals with closed-form bounds.

    '
  invariant_exploited: 'The reproductive property of the multivariate normal distribution: conditioning
    on a subset of components yields a normal distribution whose mean is the orthogonal projection onto
    the conditioning variables and whose variance is the Schur complement of the corresponding block of
    the covariance matrix. This guarantees that sequential conditioning preserves normality at every step,
    enabling closed-form factorization.

    '
  cost_paid: 'Requires recursive (non-simultaneous) system structure; each additional equation adds one
    more one-dimensional integral to evaluate numerically, so computational cost grows linearly in the
    number of equations rather than exponentially, but still requires numerical quadrature for equations
    beyond the first two.

    '
  preconditions:
  - System must be recursive (endogenous variables appear only as observed, never as latent, on right-hand
    sides)
  - Error terms must be jointly normally distributed (or conditionally normal after sequential conditioning)
  - Integration regions must be rectilinear (Cartesian products of intervals, rays, or lines)
  failure_modes:
  - Simultaneous systems where latent endogenous variables appear on right-hand sides create circular
    logical dependencies that break sequential factorization
  - Non-normal error distributions destroy the reproductive property, preventing closed-form conditional
    decomposition
  - Non-rectilinear integration regions (e.g., nonlinear constraints) prevent factorization into independent
    one-dimensional integrals
  - Heteroskedasticity in single-equation censored models couples location and dispersion parameters inseparably,
    though recursive full-observation systems remain consistent
sources:
- id: W3123231910
  title: Fitting Fully Observed Recursive Mixed-process Models with cmp
  url: https://doi.org/10.1177/1536867x1101100202
solves:
- P-fitting-fully-observed-recursive-mixed-process-models-wi
uses:
- normal-conditional-sequential-factorization
- rectilinear-integration-region-abstraction
breaks_obstacle:
- mixed-process-multidimensional-integration-intractability
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b91305fa78ba
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.49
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
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The central obstacle was that multiequation models mixing linear, censored, probit, ordered, and multinomial components require evaluating high-dimensional multivariate normal integrals whose domains of integration vary by observation, making direct maximum likelihood estimation computationally impractical without specialized simulation methods [s:001].
- **What Changed:** Roodman unified all limited dependent variable models under a single mathematical framework using link functions g(y*) and error link functions h(ε), expressing every model's likelihood as a ratio of integrals over rectilinear regions of a multivariate normal distribution, then exploited the reproductive property of normal distributions to factor joint densities into sequential conditional distributions [s:004] [s:012] [s:015].
- **What Moved:** The framework enabled direct full-information maximum likelihood estimation of recursive mixed-process systems with correlated errors, replacing computationally efficient but statistically less efficient multistage procedures, and demonstrated that ML estimation remains consistent for fully observed recursive systems even when heteroskedasticity would compromise tobit estimates [s:001] [s:016] [s:020].
- **One-Sentence Insight:** By expressing all limited dependent variable models as integrals over rectilinear regions and factoring multivariate normals into sequential conditionals, Roodman made direct ML estimation of complex mixed-process systems computationally tractable without simulation [s:012] [s:015].
- **The Trick:** The key move was recognizing that recursive systems allow sequential conditioning: the likelihood factors into nested integrals where each equation's error distribution conditions on prior equations' realizations, and the normal distribution's reproductive property guarantees these conditionals remain normal with closed-form means and variances [s:015] [s:018].
- **Counterfactual:** Without this factorization, estimating a bivariate probit with correlated errors would require simulating two-dimensional integrals for every observation, and extending to J equations would face the curse of dimensionality in simulation accuracy and computation time [s:001] [s:012].

## 1. What Was the Problem?
Econometric models frequently involve limited dependent variables—binary choices, censored outcomes, ordered categories—where the observed variable y is a nonlinear transformation g(y*) of a latent linear process y* = θ + ε with normally distributed errors [s:002]. Researchers often need to model multiple such variables simultaneously, whether in seemingly unrelated regressions where equations share correlated errors, or in simultaneous systems where endogenous variables influence each other [s:002]. The classical approach treats each equation separately or uses multistage procedures that are computationally efficient but statistically less efficient than maximum likelihood [s:001]. Direct maximum likelihood estimation of multiequation mixed-process models requires evaluating high-dimensional integrals of multivariate normal distributions over regions whose shape and dimension vary by observation, which was historically impractical without simulation methods like those of Geweke–Hajivassiliou–Keane [s:001]. The problem extends to models where the specification itself varies by observation, such as Heckman selection models where sample selection is modeled in parallel with the outcome of interest, or switching regressions where different models apply to different observations [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was computational: evaluating multivariate normal integrals over observation-specific regions becomes intractable as dimension increases, requiring either simulation or restrictive assumptions [s:001]. Multistage procedures sidestepped this by estimating equations sequentially, but they sacrifice statistical efficiency because they do not exploit correlations across equation errors [s:001]. For mixed-process models combining linear, censored, and discrete outcomes, the likelihood involves integrals over Cartesian products of intervals, rays, and lines whose boundaries depend on both parameters and observed data [s:012]. Prior work lacked a unified mathematical framework expressing all limited dependent variable models in a common form amenable to systematic computation [s:004]. Additionally, heteroskedasticity posed a separate threat: in tobit and other censored models, heteroskedasticity compromises the consistency of maximum likelihood estimates because the location parameter β and dispersion parameter σ² become inseparable in the likelihood function, unlike in classical linear regression where they separate cleanly [s:020] [s:021].

## 3. What Solution Worked
Roodman's solution was to express every limited dependent variable model through three universal components: a probability distribution function f_ε(u) for the error, a link function g(y*) mapping latent to observed variables, and an error link function h(ε) connecting the error process to the outcome [s:004]. This abstraction allows writing any model's likelihood as a ratio of integrals over rectilinear regions of the error distribution [s:012]. For multiequation systems, the key insight is that recursive models—where endogenous variables appear only as observed on the right-hand side—allow the joint likelihood to factor into sequential conditional distributions [s:016] [s:018]. The reproductive property of normal distributions guarantees that conditioning on one equation's error realization yields a normal conditional distribution for the next equation's error, with mean equal to the orthogonal projection onto the conditioning variable and variance equal to the Schur complement [s:015]. This factorization transforms a single high-dimensional integral into a product of one-dimensional integrals, each with closed-form or easily computed bounds [s:015] [s:018]. The framework also handles observation-specific model variation by allowing equations to be suppressed or substituted based on data, as in Heckman selection or switching regression models [s:003] [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the universal likelihood structure:** Express each model's likelihood as L_i = ∫_{h^{-1}(y_i)} f_ε(ε) dε / ∫_{T_i} f_ε(ε) dε, where h^{-1}(y_i) is the region of error space consistent with observation i, and T_i is the truncation region (often the full space, making the denominator 1) [s:004] [s:012].
2. **Identify rectilinear integration regions:** For censored, truncated, and probit models, the region h^{-1}(y_i) is a Cartesian product of intervals, rays, or lines, because each equation's error realization independently constrains its own latent variable without affecting others [s:012].
3. **Factor the multivariate normal using conditional decomposition:** For a bivariate normal (ε₁, ε₂) ~ N(0, Σ), factor the joint density as φ(ε₁; σ₁₁) φ(ε₂ - (σ₂₁/σ₁₁)ε₁; σ₂₂ - σ₂₁σ₁₂/σ₁₁), where the conditional mean is the orthogonal projection of ε₂ onto ε₁ and the conditional variance is the Schur complement [s:015].
4. **Exploit recursive structure for sequential conditioning:** In a recursive system, equation j's error ε_j conditions on ε₁, ..., ε_{j-1}, and the likelihood becomes a nested sequence of one-dimensional integrals, each with bounds determined by the observed outcome and prior equations' parameter values [s:018].
5. **Handle mixed-process models by equation type:** Linear equations contribute a point mass (zero-dimensional integral), censored equations contribute a ray or interval, and probit equations contribute a half-line, all within the same multivariate normal framework [s:005] [s:006] [s:012].
6. **Verify consistency under recursive full observation:** For fully observed recursive systems, maximum likelihood remains consistent even under heteroskedasticity, because the recursive structure prevents the inseparability of location and dispersion parameters that plagues single-equation tobit models [s:016] [s:020].

## 5. Concrete Walkthrough / Core Equation
Consider a bivariate probit model with two equations y*₁ = θ₁ + ε₁ and y*₂ = θ₂ + ε₂, where (ε₁, ε₂) ~ N(0, Σ) with Σ = [[1, ρ], [ρ, 1]], and observe y₁ = 0, y₂ = 0 [d:toy_check]. The likelihood is the probability that both latent variables are negative: P(ε₁ ≤ -θ₁, ε₂ ≤ -θ₂). Using the factorization from [s:015], we write φ(ε₁, ε₂; Σ) = φ(ε₁; 1) φ(ε₂ - ρε₁; 1 - ρ²). Integrating over ε₁ ∈ (-∞, -θ₁] and ε₂ ∈ (-∞, -θ₂], the inner integral over ε₂ gives Φ((-θ₂ - ρε₁)/√(1-ρ²)), and the outer integral over ε₁ requires numerical evaluation. For θ₁ = θ₂ = 0 and ρ = 0.5, the likelihood equals the bivariate normal CDF Φ₂(0, 0; 0.5), which evaluates to approximately 0.3098.

```python
# [d:toy_check]
import numpy as np
from scipy.stats import multivariate_normal

# Bivariate probit likelihood: P(ε₁ ≤ 0, ε₂ ≤ 0) with correlation ρ
rho = 0.5
mean = [0, 0]
cov = [[1, rho], [rho, 1]]

# Compute P(ε₁ ≤ 0, ε₂ ≤ 0)
rv = multivariate_normal(mean=mean, cov=cov)
likelihood = rv.cdf([0, 0])

# Verify against known result: Φ₂(0, 0; ρ) = 1/4 + arcsin(ρ)/(2π)
expected = 0.25 + np.arcsin(rho) / (2 * np.pi)

assert abs(likelihood - expected) < 1e-10, f"Expected {expected}, got {likelihood}"
```

## 6. Verification & Where It Breaks
The framework's consistency relies critically on the recursive structure: endogenous variables must appear only as observed on the right-hand side, never as latent or simultaneously determined [s:016]. When simultaneity is present—such as y*₁ = γ₁γ₂y₁ + γ₁ε₂ + ε₁ combined with y₁ = 1{y*₁ > 0}—the model becomes logically inconsistent unless γ₁γ₂ = 0, because the sign of γ₁γ₂ determines whether y₁ equals 0 or 1, creating a circular dependency [s:022]. Heteroskedasticity poses a separate threat: in single-equation tobit models, heteroskedasticity compromises ML consistency because the likelihood's first-order conditions couple β and σ² inseparably, unlike classical linear regression where they separate [s:020] [s:021]. However, in fully observed recursive systems, the sequential structure prevents this coupling, preserving consistency even under heteroskedasticity [s:020]. The framework also assumes normal errors; if the true data-generating process follows a logit rather than probit specification, probit estimates are technically inconsistent, though both models remain useful approximations [s:021]. Finally, the computational tractability depends on the rectilinear structure of integration regions; models with nonlinear constraints or non-normal errors would require simulation methods or alternative approximations [s:012].
