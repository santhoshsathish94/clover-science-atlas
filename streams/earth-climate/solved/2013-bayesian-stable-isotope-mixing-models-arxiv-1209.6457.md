---
schema_version: '2.1'
id: ARXIV-1209.6457
kind: solved_problem
title: Bayesian stable isotope mixing models
year: 2013
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 175ecb075bca8d84b2cace3f8de15365067600f06e4af47a20c0a30f6223779e
one_sentence_insight: A Bayesian hierarchical model with an isometric log-ratio transform maps dietary
  proportions into unconstrained Euclidean space, enabling flexible covariance, covariate regression,
  and time-series extensions.
the_trick: Replace the Dirichlet distribution on the simplex with an isometric log-ratio (ilr) transform
  that maps K proportions into K−1 unconstrained real coordinates via an orthonormal basis, where standard
  multivariate normal priors, regression covariates, and spline basis functions can be applied without
  violating compositional constraints. Source values and trophic enrichment factors are treated as random
  effects with empirically estimated hyper-parameters, cutting feedback to improve MCMC efficiency.
counterfactual: Without the ilr transform, models remain locked to Dirichlet sub-compositional independence
  assumptions or suffer rank deficiency (clr) and non-permutation-invariance (alr), making covariate modelling
  and hierarchical random effects structurally impossible.
enabling_conditions:
- All food sources are known and included in the model
- Trophic enrichment factors are estimable from experimental data with quantifiable uncertainty
- Isometric log-ratio transform provides a bijective, permutation-invariant mapping between the simplex
  and unconstrained Euclidean space
- MCMC sampling (JAGS) with empirical Bayes approximation for source and TEF hyper-parameters
problem_structure:
  objects: Consumer isotopic signatures (vectors of stable isotope ratios in consumer tissues), candidate
    source isotopic signatures, trophic enrichment factors (TEFs), and dietary proportion vectors constrained
    to the probability simplex.
  unknown: Dietary proportion vector p_i for each consumer i, representing the fractional contribution
    of each of K food sources, estimated jointly with source means, TEF distributions, and covariate regression
    coefficients.
  constraints: Proportions must sum to one and remain non-negative (compositional constraint on the simplex).
    Consumer isotopic values are convex combinations of source values corrected by TEFs plus residual
    noise. All sources must be known and included; omitting a source biases all estimates.
  objective: Posterior distribution of dietary proportions given consumer isotopic data, source signatures,
    TEFs, and optional covariates, with model complexity penalised via DIC (p_D and p_V).
  regime: Finite mixture regime with K candidate sources and J isotopes; typically K > J (underdetermined),
    requiring Bayesian priors for identifiability. Individual-level variation and potential covariate
    effects (sex, age, season) add hierarchical structure.
  invariants: Proportions sum to one (compositional closure). The ilr transform preserves sub-compositional
    coherence and permutation invariance. Round-trip identity between simplex and Euclidean coordinates
    is exact.
failed_attempts:
- approach: Exact linear mixing model requiring J+1 = K (number of isotopes plus one equals number of
    sources)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The model required an exact match between the number of isotopes and sources, yielding
    a single deterministic solution with no uncertainty quantification and no ability to handle underdetermined
    systems where sources exceed isotopes.
  span: s:018
- approach: IsoSource (relaxed constraint producing solution histograms)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: IsoSource relaxed the exact-match constraint but produced histograms of valid solutions
    without probabilistic interpretation, offering no coherent posterior distribution over dietary proportions
    and no mechanism for covariate integration or hierarchical structure.
  span: s:018
- approach: MixSIR and SIAR (Bayesian models with Dirichlet priors on proportions)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Dirichlet priors enforce rigid sub-compositional independence, a structural constraint
    that persists in the posterior even when modelling dependence through hyper-parameters, and none of
    these approaches naturally supported covariate integration, time-varying sources, or flexible hierarchical
    random effects on dietary proportions.
  span: s:019
- approach: Additive log-ratio (alr) transform for unconstrained proportion modelling
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The alr transform requires choosing a denominator proportion, breaking permutation invariance
    so that results depend on an arbitrary choice of reference source, making the model structurally asymmetric
    across sources.
  span: s:026
- approach: Centred log-ratio (clr) transform for unconstrained proportion modelling
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The clr transform produces a rank K−1 covariance matrix (inherently singular) and lacks
    sub-compositional coherence, making it incompatible with standard multivariate normal priors and hierarchical
    random effects.
  span: s:026
operator_interface:
  requires:
  - A compositional input vector constrained to the probability simplex (non-negative components summing
    to one)
  - A known orthonormal basis matrix for the isometric log-ratio transform of the given dimension
  - A likelihood model expressible in unconstrained Euclidean coordinates after transform
  produces:
  - Unconstrained real-valued coordinates supporting full-covariance multivariate normal priors
  - A bijective round-trip guarantee (forward and inverse transforms recover the original composition
    exactly)
  - Compatibility with standard regression, spline, and hierarchical random-effect structures on the transformed
    coordinates
  conflicts_with:
  - Models requiring direct interpretability of transformed coordinates as original proportions (ilr loses
    direct mapping)
  - Systems where the number of components is unknown or variable (basis matrix is dimension-fixed)
  - Cases where a component is structurally zero (log is undefined; requires zero-replacement heuristics)
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A bijective, dimension-preserving map from the probability simplex Δ^{K-1} to ℝ^{K-1}
    via an orthonormal log-ratio basis, enabling unconstrained multivariate statistical modelling of compositional
    data while preserving the sum-to-one constraint through the inverse transform.

    '
  before_state: 'A K-component compositional vector constrained to the simplex (non-negative, summing
    to one), with prior distributions forced into rigid families (e.g., Dirichlet) that impose sub-compositional
    independence, or alternative log-ratio transforms that introduce rank deficiency or break permutation
    symmetry.

    '
  obstacle: 'The simplex constraint Σp_k = 1 creates a (K-1)-dimensional manifold embedded in ℝ^K; direct
    multivariate normal priors violate non-negativity and the sum constraint, while the additive log-ratio
    (alr) breaks permutation invariance by privileging one component, and the centred log-ratio (clr)
    produces a singular (rank K-1) covariance matrix, blocking full-covariance modelling and covariate
    regression.

    '
  transformation: 'Apply the isometric log-ratio (ilr) transform: given an orthonormal basis matrix V
    ∈ ℝ^{(K-1)×K} whose rows span the contrast subspace orthogonal to (1,…,1), compute φ = V · log(p),
    mapping the composition p ∈ Δ^{K-1} to unconstrained coordinates φ ∈ ℝ^{K-1}. The inverse p = softmax(V^T
    φ) recovers the composition. Standard multivariate normal priors, linear regression covariates, and
    spline bases are then placed on φ without constraint violation.

    '
  invariant_exploited: 'Orthonormality of the contrast basis V (V V^T = I_{K-1}, V · 1_K = 0) ensures
    the transform is an isometry between the Aitchison geometry on the simplex and Euclidean space ℝ^{K-1},
    preserving inner products, distances, and permutation symmetry of components while reducing dimension
    by exactly one (matching the simplex manifold dimension).

    '
  cost_paid: 'Loss of direct interpretability: each coordinate φ_k is a weighted log-contrast of proportions,
    not a single proportion, requiring inverse transform for ecological or domain interpretation. The
    choice of orthonormal basis (Helmert, etc.) is arbitrary and affects coordinate-level interpretation
    though not the joint distribution. MCMC fitting in JAGS adds computational cost relative to closed-form
    linear solutions.

    '
  preconditions:
  - All K components must be strictly positive (no structural zeros; compositional data with zeros require
    a prior zero-replacement step)
  - The orthonormal basis matrix V must be specified and fixed before transform
  - The likelihood or observation model must be expressible as a function of the unconstrained coordinates
    φ (or via the inverse softmax map)
  failure_modes:
  - If a true component is zero or near-zero, the log transform is undefined or numerically unstable,
    requiring ad hoc zero-replacement that biases the composition
  - If two or more components are structurally indistinguishable in the observation model, the posterior
    on their proportions is non-identified regardless of the coordinate transform
  - If the number of components K changes across observations (e.g., variable source sets), the fixed-dimension
    basis matrix cannot be applied without re-parameterisation
sources:
- id: ARXIV-1209.6457
  title: Bayesian stable isotope mixing models
  url: https://doi.org/10.1002/env.2221
solves:
- P-bayesian-stable-isotope-mixing-models
uses:
- isometric-log-ratio-simplex-to-euclidean-mapping
- empirical-bayes-hyperparameter-marginalisation
breaks_obstacle:
- rigid-subcompositional-independence-of-simplex-priors
- rank-deficiency-and-non-permutation-invariance-of-alternative-log-ratio-transforms
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 57.14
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Stable isotope mixing models (SIMMs) can be unified into a single Bayesian hierarchical framework where dietary proportions are latent compositional parameters estimated via an isometric log-ratio (ilr) transform, enabling flexible covariance modelling, covariate integration, and time-series extensions that earlier rigid Dirichlet-based models could not support [s:002][s:012].
- **The Trick:** Replace the Dirichlet distribution on the simplex with an ilr transform that maps proportions into unconstrained Euclidean space, where standard multivariate normal priors, regression covariates, and spline basis functions can be applied without violating compositional constraints [s:013][s:026].
- **Counterfactual:** Without the ilr transform, models remain locked to Dirichlet sub-compositional independence assumptions or suffer rank deficiency (clr) and non-permutation-invariance (alr), making covariate modelling and hierarchical random effects structurally impossible [s:025][s:026].

## 1. What Was the Problem?
Ecologists need to quantify the proportional contributions of various food sources to a consumer's diet using stable isotope ratios measured in consumer tissues and candidate source materials [s:002][s:004]. The consumer's isotopic signature is a convex combination of source signatures weighted by dietary proportions, but trophic enrichment factors (TEFs) shift isotopic values during metabolic conversion, adding another layer of uncertainty [s:005][s:006]. Both source values and TEFs carry measurement uncertainty that must propagate into dietary proportion estimates [s:008]. The inference challenge is to estimate dietary proportions while accounting for uncertainty in sources, TEFs, individual variation among consumers, and potential covariate effects like sex, age, or season [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Early SIMMs required $J+1=K$ (number of isotopes plus one equals number of sources), yielding a single linear solution with no uncertainty quantification [s:018]. IsoSource relaxed this constraint but produced histograms of valid solutions without probabilistic interpretation [s:018]. MixSIR and SIAR introduced Bayesian frameworks but used Dirichlet priors on proportions, which enforce rigid sub-compositional independence—a structural constraint that persists in the posterior even when modelling dependence through hyper-parameters [s:019][s:025]. The additive log-ratio (alr) transform requires choosing a denominator proportion, breaking permutation invariance [s:026]. The centred log-ratio (clr) transform produces a rank $K-1$ covariance matrix and lacks sub-compositional coherence [s:026]. None of these approaches naturally supported covariate integration, time-varying sources, or flexible hierarchical random effects on dietary proportions [s:021][s:026].

## 3. What Solution Worked
The solution is a Bayesian hierarchical model where dietary proportions are transformed via the isometric log-ratio (ilr) into $K-1$ unconstrained coordinates, allowing multivariate normal priors with full covariance structure [s:012][s:013]. Source values and TEFs are treated as random effects with estimated means and covariances from experimental data [s:012][s:016]. Covariates enter through the mean of the transformed proportions, enabling regression on sex, age, or time [s:014][s:036]. For time-varying sources, P-splines model both consumer dietary proportions and source isotopic values as smooth functions of time [s:041][s:042]. The model is fitted in JAGS using MCMC, with empirical Bayes approximation for source and TEF hyper-parameters to improve computational efficiency [s:016][s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Consumer isotopic values $\mbox{\boldmath$Y$}_i$ are modelled as convex combinations of source values $\mbox{\boldmath$s$}_{ik}$ corrected by TEFs $\mbox{\boldmath$c$}_{ik}$, plus residual noise [s:011][s:012].
2. Dietary proportions $\mbox{\boldmath$p$}_i$ are transformed via ilr to $\mbox{\boldmath$\phi$}_i = \mbox{ilr}(\mbox{\boldmath$p$}_i)$, mapping the simplex to $\mathbb{R}^{K-1}$ using orthonormal basis functions [s:012][s:013].
3. Transformed proportions receive multivariate normal priors $\phi_{ik} \sim N(\gamma_{ik}, \kappa_k)$, where $\gamma_{ik}$ can depend on covariates through regression [s:013][s:014].
4. Source and TEF distributions are estimated empirically from experimental data, cutting feedback to improve MCMC efficiency [s:016].
5. Helmert contrasts re-parameterise the regression coefficients to reduce correlation across sources and improve convergence [s:036].
6. For time-varying systems, cubic B-spline basis functions model both dietary proportions and source values as smooth temporal functions [s:041][s:042].
7. Model selection uses Deviance Information Criterion (DIC) with both standard $p_D$ and $p_V$ methods to penalise complexity [s:037].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with $K=3$ sources and the ilr transform using Helmert basis functions. The ilr maps proportions $(p_1, p_2, p_3)$ on the simplex to coordinates $(\phi_1, \phi_2)$ in $\mathbb{R}^2$ via orthonormal basis vectors. The inverse transform exponentiates and renormalises to recover proportions. This preserves the compositional constraint $\sum_k p_k = 1$ while allowing unconstrained multivariate normal priors on $\phi$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Helmert basis for K=3 (orthonormal on simplex)
V = np.array([
    [1/np.sqrt(2), -1/np.sqrt(2), 0],
    [1/np.sqrt(6), 1/np.sqrt(6), -2/np.sqrt(6)]
])

# Test proportions on simplex
p = np.array([0.5, 0.3, 0.2])

# Forward ilr transform: phi = V @ log(p)
log_p = np.log(p)
phi = V @ log_p

# Inverse ilr: p = exp(V^T @ phi) / sum(exp(V^T @ phi))
log_p_recovered = V.T @ phi
p_recovered = np.exp(log_p_recovered)
p_recovered = p_recovered / p_recovered.sum()

# Verify round-trip identity
assert np.allclose(p, p_recovered, atol=1e-10), "ilr round-trip failed"
assert abs(p.sum() - 1.0) < 1e-10, "proportions don't sum to 1"
```

## 6. Verification & Where It Breaks
The model was validated on three case studies: Brent geese with static sources, geese with seasonal covariates, and barn swallows with time-varying sources [s:028][s:034][s:041]. Convergence was checked using the coda package and Brooks-Gelman-Rubin diagnostic across multiple MCMC chains [s:028][s:037]. The approach correctly identifies when sources are indistinguishable through strong negative correlations in the posterior dietary proportions [s:031]. However, the model requires that all food sources are known and included—omitting a source yields biased dietary proportions [s:022]. TEF estimation must be conducted appropriately or introduces extra uncertainty [s:022]. When two sources occupy the same position in iso-space, the model cannot distinguish their dietary contributions, requiring source aggregation [s:022]. The ilr transform loses direct interpretability between transformed coordinates $\phi_{ik}$ and original proportions $p_{ik}$ [s:013].
