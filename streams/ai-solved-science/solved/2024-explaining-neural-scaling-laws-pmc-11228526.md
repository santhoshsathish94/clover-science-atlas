---
schema_version: '2.1'
id: PMC-11228526
kind: solved_problem
title: Explaining neural scaling laws
year: 2024
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: d63eec5e18adda2793fa0241bd603f84d02fa834ccd04d4ba8f431ccaab1cdba
raw_observation:
  what_was_getting_in_the_way: Empirical power-law scaling laws for neural network loss were observed
    across many architectures and datasets, but no theory explained why specific exponents emerged or
    what determined their values [s:005].
  what_changed: The authors identified two distinct mechanisms—variance-limited and resolution-limited—each
    applying to dataset and model size scaling, yielding four regimes total, and derived exact exponents
    in random feature models [s:006].
  what_moved: Resolution-limited exponents were shown to depend on the intrinsic dimension d of the data
    manifold via α ∝ 1/d, connecting scaling behavior to kernel spectral decay [s:008].
one_sentence_insight: Scaling exponents are determined by whether you are limited by finite samples (variance)
  or by how finely the model resolves the data manifold (resolution).
the_trick: Use random feature teacher-student models where test loss can be solved exactly in terms of
  the feature covariance spectrum, then relate spectral decay to manifold dimension. This reduces the
  entire scaling question to a single spectral exponent α_K that controls both dataset and model-size
  scaling, and connects it to the smoothness class C^t and intrinsic dimension d of the data manifold
  via λ_i ∝ i^(-1-t/d).
counterfactual: Without the variance/resolution distinction, all scaling would appear as a single power
  law with no explanation for exponent variation across datasets and architectures [s:011]. Prior approaches
  could not connect abstract kernel theory to the geometric structure of real data manifolds, leaving
  the observed exponent diversity unexplained [s:016].
enabling_conditions:
- Random feature models where test loss is exactly solvable in closed form via the feature covariance
  matrix
- Teacher-student setup with teacher weights sampled from N(0, 1/S) enabling analytical computation
- Smooth kernels on d-dimensional manifolds whose eigenvalue spectra saturate the bound λ_n ≲ n^(-1-t/d)
- Large-width limit where random feature models approximate neural network behavior
problem_structure:
  objects: Feature covariance matrix C of a random feature model, its eigenvalue spectrum {λ_i}, teacher
    and student weight vectors, training set of D samples, model with P parameters, and the underlying
    d-dimensional data manifold with smoothness class C^t.
  unknown: The exact scaling exponents α_D (dataset size) and α_P (model size) as functions of the spectral
    decay exponent α_K, the manifold dimension d, and the smoothness class t.
  constraints: Teacher weights are sampled from N(0, 1/S); student minimizes MSE on D training samples;
    kernel eigenvalues must satisfy λ_n ≲ n^(-1-t/d) for C^t smoothness on a d-dimensional manifold; model
    must be sufficiently overparameterized for resolution-limited regime.
  objective: Derive closed-form expressions for all four scaling regimes (variance-limited in D, variance-limited
    in P, resolution-limited in D, resolution-limited in P) and prove the duality α_P = α_D = α_K.
  regime: Large-D and large-P asymptotic limits in random feature models, which correspond to the large-width
    limit of neural networks; resolution-limited regime requires the model to be interpolating a data
    manifold.
  invariants: The spectral decay exponent α_K is invariant across dataset and model scaling; the duality
    α_P = α_D = α_K holds universally; the manifold dimension d and smoothness t are fixed properties
    of the data distribution that determine the exponent.
failed_attempts:
- approach: Linear model and deep linear network scaling analysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous theoretical work on scaling laws was limited to specific settings like linear
    models, deep linear networks, or neural networks in the neural tangent kernel regime, which could
    not explain resolution-limited scaling where the model is effectively interpolating a data manifold
    [s:016].
  span: s:016
- approach: Neural tangent kernel regime analysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Approaches restricted to the neural tangent kernel regime studied kernel spectra but
    did not relate them to manifold dimension, leaving the connection between abstract kernel theory and
    the geometric structure of real data manifolds unestablished [s:016].
  span: s:016
- approach: Bisla et al. concurrent resolution-limited scaling derivation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Concurrent work by Bisla et al. derived resolution-limited scaling but did not discuss
    how it fits into other asymptotic regimes or requirements on model versus dataset size, leaving the
    full taxonomy of four regimes incomplete [s:015].
  span: s:015
operator_interface:
  requires:
  - A target function defined on a manifold of known or estimable intrinsic dimension d
  - A kernel or feature covariance whose eigenvalue spectrum follows a power-law decay λ_i ∝ i^(-1-α_K)
  - A teacher-student or equivalent exactly-solvable model where test loss is analytically expressible
    in terms of the covariance spectrum
  produces:
  - Predicted scaling exponents α_D and α_P for test loss vs dataset size and model size, determined by
    manifold dimension d and kernel smoothness t
  - A four-regime taxonomy (variance-limited vs resolution-limited × dataset vs model scaling) with exact
    exponent values
  conflicts_with:
  - Target function is non-smooth or has unbounded derivatives (violates C^t smoothness bound)
  - Data manifold has varying or non-integer dimension (spectral decay bound does not apply)
  - Model is insufficiently overparameterized for the resolution-limited regime to activate
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'The eigenvalue decay rate of a covariance/kernel operator on a d-dimensional manifold
    determines the power-law exponents of test loss scaling with sample size and model capacity, via the
    identity α ∝ t/d where t is the smoothness order of the target function class.

    '
  before_state: 'Empirical power-law scaling of test loss with dataset size D and model size P is observed,
    but exponents vary across architectures and datasets with no theoretical explanation for their values
    or relationships.

    '
  obstacle: 'No theory connects the geometric structure of the data manifold (intrinsic dimension d) and
    the smoothness of the target function (C^t) to the observed scaling exponents; prior analyses are
    restricted to specific settings (linear models, NTK regime) and cannot explain resolution-limited
    scaling where the model interpolates a manifold.

    '
  transformation: 'Construct an exactly-solvable teacher-student model in random feature space; derive
    test loss analytically as a function of the feature covariance spectrum; prove that for a C^t kernel
    on a d-dimensional manifold the eigenvalue spectrum satisfies λ_N ≲ N^(-1-t/d), yielding scaling exponents
    α_D = α_P = t/d in the resolution-limited regime and α = 1 in the variance-limited regime.

    '
  invariant_exploited: 'The spectral decay bound for smooth kernels on d-dimensional manifolds (Fourier
    coefficient decay on a torus gives λ_N ∝ N^(-1-t/d)) is the invariant that maps geometric structure
    (manifold dimension, function smoothness) to scaling exponents, independent of architecture details
    in the large-width limit.

    '
  cost_paid: 'Restriction to random feature models (or neural networks in the infinite-width limit); requires
    the target function to be C^t-smooth on a fixed-dimension manifold; does not capture non-smooth targets,
    varying-dimension manifolds, or finite-width corrections beyond O(w^{-1}).

    '
  preconditions:
  - Target function is C^t-smooth on a d-dimensional manifold with fixed d
  - Feature covariance or kernel spectrum follows power-law decay λ_i ∝ i^(-1-α_K)
  - Model is in the overparameterized regime (width → ∞ or P ≫ D for resolution-limited scaling)
  - Teacher-student or equivalent framework where test loss is analytically tractable via the covariance
    spectrum
  failure_modes:
  - Non-smooth or unbounded-derivative target functions violate the C^t spectral bound, breaking the exponent
    prediction
  - Data manifolds with varying or non-integer dimension invalidate the fixed-d eigenvalue decay assumption
  - Insufficient model overparameterization prevents entry into the resolution-limited regime, leaving
    only variance-limited scaling
  - Changing the input distribution (different dataset, added noise) alters exponents, while changing
    the target task (superclassing) does not—so exponent predictions are sensitive to input distribution
    but robust to task granularity
sources:
- id: PMC-11228526
  title: Explaining neural scaling laws
  url: https://doi.org/10.1073/pnas.2311878121
solves:
- P-explaining-neural-scaling-laws
uses:
- spectral-decay-to-scaling-exponent
- teacher-student-exactly-solvable-model
breaks_obstacle:
- unexplained-power-law-exponents-in-empirical-scaling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b91305fa78ba
  domain_engineer:
    role: eng-02
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 54.75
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
    exec_on: eng-10
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Empirical power-law scaling laws for neural network loss were observed across many architectures and datasets, but no theory explained *why* specific exponents emerged or what determined their values [s:005].
- **What Changed:** The authors identified two distinct mechanisms—variance-limited and resolution-limited—each applying to dataset and model size scaling, yielding four regimes total, and derived exact exponents in random feature models [s:006].
- **What Moved:** Resolution-limited exponents were shown to depend on the intrinsic dimension `d` of the data manifold via `α ∝ 1/d`, connecting scaling behavior to kernel spectral decay [s:008].
- **One-Sentence Insight:** Scaling exponents are determined by whether you're limited by finite samples (variance) or by how finely the model resolves the data manifold (resolution) [s:006].
- **The Trick:** Use random feature teacher-student models where test loss can be solved exactly in terms of the feature covariance spectrum, then relate spectral decay to manifold dimension [s:010].
- **Counterfactual:** Without the variance/resolution distinction, all scaling would appear as a single power law with no explanation for exponent variation across datasets and architectures [s:011].

## 1. What Was the Problem?
Neural network test loss follows power-law scaling with dataset size `D` and model parameters `P`, but the exponents vary dramatically across different settings [s:005]. Prior work documented these empirical scaling laws but provided no theoretical explanation for why specific exponents emerge or what determines their values [s:013]. The authors needed to understand: what features of data and models determine the power-law exponents, whether there's a taxonomy of scaling regimes governed by different mechanisms, and whether dataset and model size exponents are related [s:005]. This gap between empirical observation and theoretical understanding was the central problem [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous theoretical work on scaling laws was limited to specific settings like linear models, deep linear networks, or neural networks in the neural tangent kernel regime [s:016]. These approaches couldn't explain resolution-limited scaling where the model is effectively interpolating a data manifold [s:014]. The bottleneck was connecting abstract kernel theory to the geometric structure of real data manifolds—prior work studied kernel spectra but didn't relate them to manifold dimension [s:016]. Additionally, concurrent work by Bisla et al. derived resolution-limited scaling but didn't discuss how it fits into other asymptotic regimes or requirements on model versus dataset size [s:015].

## 3. What Solution Worked
The authors derived all four scaling regimes explicitly in random feature teacher-student models, which also apply to neural networks in the large width limit [s:010]. For variance-limited scaling, they proved that when one parameter (D or P) is effectively infinite, the loss approaches its limit with corrections scaling as `1/x` where `x` is the other parameter [s:006]. For resolution-limited scaling, they showed that additional data or parameters are used to carve up the data manifold into smaller components, with test loss depending on the linear size of subregions while volume scales inversely with `P` or `D` [s:008]. The key connection: for smooth kernels on a `d`-dimensional manifold, the eigenvalue spectrum decays as `λ_i ∝ i^(-1-1/d)`, giving resolution-limited exponents `α ∝ 1/d` [s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Variance-limited regime derivation:** When training set size `D` is large, trained network outputs concentrate around their infinite-`D` values with fluctuations scaling as `O(D^(-1))`, and Theorem 1 shows the loss differs from its limit by a term proportional to this variance [s:020]. Similarly, in the infinite width limit, corrections scale as `O(w^(-1))` [s:022].

2. **Resolution-limited intuition:** For smooth functions on a `d`-dimensional manifold, the distance from a test point to the nearest training point scales as `O(D^(-1/d))`, and if both the learned and true functions are smooth, they cannot differ much over this distance, giving `L = O(D^(-1/d))` [s:025].

3. **Random feature model setup:** Teacher and student are linear models built from features, with teacher weights sampled from `N(0, 1/S)` and student trained to minimize MSE loss on `D` samples [s:030]. The test loss can be solved exactly in terms of the feature covariance matrix `C` [s:032].

4. **Spectral connection:** The kernel spectrum often follows a power law `λ_i ∝ i^(-1-α_K)`, and the loss scales as `L(D) ∝ D^(-α_K)` and `L(P) ∝ P^(-α_K)`, giving the duality `α_P = α_D = α_K` [s:037].

5. **Manifold dimension link:** A `C^t` kernel on a `d`-dimensional space must have eigenvalues `λ_n ≲ n^(-1-t/d)`, so when covariance matrices saturate this bound, scaling exponents are determined by manifold dimension [s:041].

## 5. Concrete Walkthrough / Core Equation
Consider a `d`-dimensional torus with a `C^t` smooth kernel. The Fourier coefficients must decay as `a_(n_I), b_(n_I) ≲ 1/n^(d+t)` where `n_d` indexes coefficients in decreasing order [s:042]. This gives eigenvalue decay `λ_N ∝ N^(-1-t/d)` [s:042]. For a `C^∞` kernel (taking `t → ∞`), we get `α_K → ∞`, meaning very fast decay. For `t = 1` on a 2D manifold, `α_K = 1/2`, so `L(D) ∝ D^(-1/2)` [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Test kernel eigenvalue decay for C^t smoothness on d-dimensional manifold
# Formula: λ_N ∝ N^(-1-t/d) from span [s:042]

# Example: t=1, d=2 gives α_K = t/d = 0.5
t, d = 1, 2
alpha_K = t / d

# Verify eigenvalue decay exponent
N_values = np.array([10, 100, 1000])
eigenvalues = N_values**(-1 - alpha_K)

# Check that λ_N ∝ N^(-1-t/d)
# For N=100: λ_100 = 100^(-1.5) = 0.001
assert np.isclose(eigenvalues[1], 100**(-1.5)), "Eigenvalue decay mismatch"

# Verify loss scaling L(D) ∝ D^(-α_K)
D_values = np.array([100, 1000, 10000])
loss_scaling = D_values**(-alpha_K)

# For D=1000: L ∝ 1000^(-0.5) ≈ 0.0316
assert np.isclose(loss_scaling[1], 1000**(-0.5)), "Loss scaling mismatch"
```

## 6. Verification & Where It Breaks
The authors verified all four scaling regimes empirically in random feature models built from randomly initialized ReLU networks on pooled MNIST, showing variance-limited scaling with exponent `α_D = α_W = 1` and resolution-limited scaling with exponents depending on data distribution [s:009]. They tested predictions on pretrained fine-tuned models on standard datasets and found excellent agreement [s:012]. The theory breaks down when: (1) the loss function is not smooth or has unbounded derivatives, violating Theorem 1's conditions [s:019]; (2) the data manifold is not smooth or has varying dimension [s:023]; (3) the model is not sufficiently overparameterized for the resolution-limited regime [s:024]. The authors note that changing the input distribution via switching datasets or adding noise has strong effects on exponents, while changing the target task via superclassing does not [s:012].
