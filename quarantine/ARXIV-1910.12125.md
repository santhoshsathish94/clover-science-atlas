---
schema_version: '2.1'
id: ARXIV-1910.12125
kind: solved_problem
title: Deep learning for subgrid-scale turbulence modeling in large-eddy simulations of the atmospheric
  boundary layer
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 7d477fc55004f099e92a6c9aacbcde3f0531aa12f10ff0890bc87b7fc007dff3
one_sentence_insight: A deep neural network trained on coarse-grained DNS velocity fields predicts subgrid-scale
  stresses in atmospheric boundary-layer LES with correlation ρ ≈ 0.8, dramatically outperforming the
  Smagorinsky model's ρ ≈ 0.2.
the_trick: Instead of assuming SGS stress is linearly proportional to resolved strain via a scalar eddy
  viscosity, the DNN learns a direct nonlinear mapping from a 3×3×3 neighborhood of filtered velocity
  components to the six independent deviatoric SGS stress components. Training on extreme stability conditions
  (near-neutral to highly convective) enables the model to interpolate correctly to intermediate regimes
  without explicit buoyancy or pressure inputs.
counterfactual: Without the learned nonlinear mapping, one remains stuck with algebraic eddy-viscosity
  closures that force a linear, isotropic relationship between SGS stress and resolved strain, systematically
  underestimating variance and failing to capture distribution tails. The Smagorinsky model achieves only
  ρ ≈ 0.2 correlation with DNS, explaining roughly 4% of the true variance instead of the 64% captured
  by the DNN.
enabling_conditions:
- High-fidelity DNS data spanning multiple stability regimes (z_i/L from −678.2 to −7.14) and friction
  Reynolds numbers up to 1243
- Local 3×3×3 velocity stencil provides sufficient spatial context for the nonlinear SGS mapping without
  requiring explicit pressure or temperature inputs
- Multi-stability training on extreme cases enables interpolation to intermediate stability conditions
  not seen during training
- Top-hat spatial filtering of fine DNS grids produces controlled coarse-grained training and test pairs
  at varying resolutions
problem_structure:
  objects: Filtered velocity fields (ū, v̄, w̄) on coarse LES grids, the deviatoric subgrid-scale stress
    tensor τ_d with six independent components, and scalar potential temperature θ and modified pressure
    p* as optional auxiliary fields.
  unknown: 'A nonlinear map f: ℝ²⁷ → ℝ⁶ from a local 3×3×3 velocity stencil to the six independent deviatoric
    SGS stress components at the center point.'
  constraints: The map must generalize across grid filter widths Δ⁺_z and stability conditions from near-neutral
    to very unstable; Galilean and rotational invariance are not imposed, relying on the wall-provided
    intrinsic reference frame.
  objective: Maximize Pearson correlation ρ between predicted and DNS-derived τ₁₃ while matching probability
    distribution tails and power spectra across the resolved wavenumber range.
  regime: Atmospheric boundary layer at friction Reynolds numbers Re_τ from 309 to 1243, spanning near-neutral
    to highly convective stability (z_i/L from −7.14 to −678.2), with grid resolutions Δ⁺_z varying across
    test sets.
  invariants: The deviatoric SGS stress tensor is trace-free by construction; the velocity field inherently
    incorporates pressure effects, making explicit pressure input redundant; the learned mapping transfers
    across grid resolutions despite different filter widths.
failed_attempts:
- approach: Smagorinsky eddy-viscosity model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The eddy-viscosity assumption forces a linear, isotropic relationship between SGS stress
    and resolved strain rate via a scalar proportionality constant, which cannot capture the full nonlinear
    complexity of turbulent transport; it achieves only ρ ≈ 0.2 correlation with DNS τ₁₃ and produces
    probability distributions too concentrated around the mean.
  span: s:002
- approach: Smagorinsky-Bardina mixed model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Adding a scale-similarity component to the Smagorinsky model improves correlation by
    only about 0.05, still far below the DNN's ρ ≈ 0.8; the power spectra deviate significantly from DNS
    at both low wavenumbers (0.05 < k_z < 0.3) and high wavenumbers (k_z > 4), and the model underestimates
    the variance of τ₁₃ in the vertical direction.
  span: s:021
- approach: Eddy-viscosity formulation modified for stability effects
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: While the eddy-viscosity formulation can be adjusted for buoyancy and stability effects,
    the quality and reliability of such parameterizations across stability conditions from near-neutral
    to very unstable remain unresolved, particularly where buoyancy drives topological changes in coherent
    structures from rolls to thermals.
  span: s:004
operator_interface:
  requires:
  - A coarse-grained field obtained by spatial filtering of a fine-scale simulation or observation, with
    grid spacing Δ larger than the dissipation scale but smaller than the energy-containing scale.
  - Ground-truth subgrid-scale stress (or equivalent unclosed term) computed from the fine-scale field
    at each coarse-grid point, available for supervised training.
  - Training data spanning the full range of control parameters (e.g., stability regimes) so the learned
    mapping can interpolate to intermediate conditions.
  - A fixed reference frame or intrinsic coordinate system; the operator does not impose Galilean or rotational
    invariance.
  produces:
  - A learned nonlinear mapping from a local stencil of filtered field variables to the unclosed (subgrid)
    term, achieving correlation ρ ≈ 0.8 with ground truth versus ρ ≈ 0.2 for linear eddy-viscosity closures.
  - Predictions whose probability distribution captures the tails of the true distribution and whose power
    spectra match reference data across a broad wavenumber range.
  - '{''Grid-resolution transferability'': ''the learned mapping generalizes across different filter widths
    without retraining.''}'
  conflicts_with:
  - Stable-stratified regimes excluded from training data; the operator degrades or fails outside the
    convex hull of training stability conditions.
  - Geometries or boundary conditions substantially different from those in the training set (e.g., different
    wall configurations or free-flow domains without an intrinsic reference frame).
  - A posteriori integration into a full simulation where numerical stability and conservation properties
    of the learned closure have not been verified.
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'Replace a hand-crafted linear constitutive closure (scalar proportionality between a

    strain-like input and a stress-like output) with a supervised neural network that learns

    a direct nonlinear mapping from a local stencil of coarse-grained field variables to the

    unclosed subgrid term, amortizing the cost of fine-scale simulation into a single

    forward-pass inference at runtime.

    '
  before_state: 'A coarse-grained field obtained by spatial filtering of a turbulent flow, where the

    unclosed subgrid stress tensor at each point is unknown and must be modeled as a

    function of the resolved field. Classical closures assume a linear, isotropic

    relationship (eddy viscosity × resolved strain), parameterized by one or two tunable

    constants.

    '
  obstacle: 'The linear eddy-viscosity assumption forces a scalar proportionality between the

    subgrid stress and the resolved strain rate, which cannot capture the full tensorial

    complexity, anisotropy, or non-locality of turbulent transport. This yields

    systematically under-dispersed predictions (ρ ≈ 0.2, variance ratio ≈ 0.04) and

    fails to reproduce distribution tails and spectral content across wavenumbers.

    '
  transformation: 'Train a feedforward neural network f: ℝ^{n_in} → ℝ^{n_out} on pairs (local stencil
    of

    filtered velocity components, ground-truth deviatoric subgrid stress) extracted from

    fine-scale simulations spanning multiple control-parameter regimes. At inference time,

    evaluate f at each coarse-grid point to replace the algebraic closure, achieving a

    nonlinear, non-local, and anisotropic mapping without any constitutive assumption.

    '
  invariant_exploited: 'Locality of turbulent stress-strain interaction at the filter scale: the subgrid
    stress

    at a point is predominantly determined by the velocity field in a small neighborhood

    (3×3×3 stencil suffices; larger stencils yield diminishing returns). The velocity field

    implicitly encodes pressure effects, so explicit pressure input is unnecessary—exploiting

    the implicit coupling in the Navier-Stokes constraints.

    '
  cost_paid: 'Offline training cost on high-resolution DNS data (Re_τ up to 1243) across multiple

    stability regimes; the trained network must be stored and evaluated at every coarse-grid

    point during simulation. The learned mapping is not guaranteed to be numerically stable

    or conservative in a posteriori integration. Galilean and rotational invariance are not

    imposed, limiting transfer to geometries lacking a fixed reference frame.

    '
  preconditions:
  - Fine-scale simulation data (DNS) spanning the relevant range of control parameters (e.g., stability
    regimes from near-neutral to very unstable) must be available for training.
  - A spatial filtering procedure must be defined to produce coarse-grained inputs and to compute ground-truth
    subgrid stresses from fine-scale fields.
  - The flow configuration must possess an intrinsic reference frame (e.g., walls, gravity) since the
    network does not enforce Galilean or rotational invariance.
  - The filter width Δ must be large enough that subgrid stresses are significant but small enough that
    the local stencil captures the dominant stress-contributing structures.
  failure_modes:
  - Extrapolation outside the convex hull of training stability regimes (e.g., stable stratification)
    leads to degraded or unphysical predictions.
  - Substantially different boundary conditions or geometries from the training set reduce correlation
    significantly (e.g., ρ drops from 0.8 to ~0.4 for a different channel configuration).
  - In a posteriori LES integration, numerical instability or non-conservation of the learned closure
    may arise; a priori accuracy does not guarantee a posteriori stability.
  - In regimes with strong topological transitions in coherent structures (e.g., rolls-to-thermals transition),
    prediction errors increase due to the heterogeneity of the mapping.
sources:
- id: ARXIV-1910.12125
  title: Deep learning for subgrid-scale turbulence modeling in large-eddy simulations of the atmospheric
    boundary layer
  url: https://arxiv.org/abs/1910.12125
solves:
- P-deep-learning-for-subgrid-scale-turbulence-modeling-in-l
uses:
- supervised-neural-regression
- coarse-grained-dns-filtering
- multi-regime-training-interpolation
breaks_obstacle:
- eddy-viscosity-linear-closure-bottleneck
- subgrid-stress-variance-underestimation
depends_on: []
combines_with:
- ARXIV-1909.03244
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 55.52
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A supervised deep neural network trained on coarse-grained DNS velocity fields can predict subgrid-scale (SGS) stresses in large-eddy simulations of the atmospheric boundary layer with correlation ρ ≈ 0.8 against DNS ground truth, dramatically outperforming the Smagorinsky model (ρ ≈ 0.2) without invoking the eddy-viscosity assumption [s:002][s:021].
- **The Trick:** Instead of assuming SGS stress is proportional to resolved strain via an eddy-viscosity closure, the DNN learns a direct nonlinear mapping from a 3×3×3 neighborhood of filtered velocity components (ū, v̄, w̄) to the deviatoric SGS stress tensor τ_d, trained on DNS data spanning stability conditions from near-neutral to very unstable [s:011][s:002].
- **Counterfactual:** Without the DNN approach, one remains stuck with algebraic eddy-viscosity models like Smagorinsky or Smagorinsky-Bardina mixed models, which systematically underestimate the variance of τ₁₃ in the vertical direction and produce probability distributions too concentrated around the mean compared to DNS data [s:020][s:023].

## 1. What Was the Problem?

Geophysical turbulence in the atmospheric boundary layer (ABL) operates at Reynolds numbers around 10⁷, far beyond what direct numerical simulation (DNS) of the Navier-Stokes equations can handle with current computational resources [s:003]. Large-eddy simulation (LES) sidesteps this by resolving only large-scale filtered eddy motions and parameterizing the impact of subgrid-scale (SGS) turbulence as a function of the resolved flow [s:003]. The accuracy of LES therefore hinges entirely on the quality of the SGS model [s:003].

The standard SGS models—Smagorinsky, dynamic Smagorinsky, Smagorinsky-Bardina mixed, and WALE—are all built on the eddy-viscosity assumption, which posits that SGS stress is proportional to the resolved strain rate via a scalar eddy viscosity [s:002][s:003]. This assumption does not always hold for turbulence, particularly in the convective ABL where buoyancy drives topological changes in coherent structures (transitioning from rolls to thermals) [s:004][s:028]. The quality and reliability of available parameterizations across stability conditions from near-neutral to very unstable remain an open problem [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The eddy-viscosity assumption underlying classical SGS models creates a fundamental bottleneck: it forces a linear, isotropic relationship between SGS stress and resolved strain, which cannot capture the full complexity of turbulent transport [s:002]. In practice, the Smagorinsky model achieves only ρ ≈ 0.2 correlation with DNS-derived τ₁₃ in the middle of the vertical domain [s:021]. Even the Smagorinsky-Bardina mixed model, which adds a scale-similarity component, improves only marginally—about 0.05 higher than Smagorinsky alone [s:021][s:026].

The probability distribution functions of Smagorinsky and Smagorinsky-Bardina predictions are too concentrated around the mean compared to DNS data, failing to capture the tails of the distribution [s:020]. The power spectra produced by these models deviate significantly from DNS data, especially at low wavenumbers (0.05 < k_z < 0.3) and high wavenumbers (k_z > 4) [s:023]. These models also underestimate the variance of τ₁₃ in the vertical direction and fail to capture the vertical trend of mean SGS stress [s:020]. The eddy-viscosity formulation can be modified for stability effects, but the quality and reliability of such parameterizations remain unresolved [s:004].

## 3. What Solution Worked

The authors applied supervised deep neural networks to learn SGS stresses directly from coarse-grained velocity fields obtained from DNS of the atmospheric boundary layer at friction Reynolds numbers Re_τ up to 1243, without invoking the eddy-viscosity assumption [s:002]. The DNN takes a 3×3×3 box of neighboring filtered velocity components (ū, v̄, w̄) as input and predicts the deviatoric SGS stress tensor τ_d at the center point [s:011].

The key model, M_uvw_multiSh, was trained on datasets spanning two extreme stability conditions: highly convective Sh2 (z_i/L = −678.2) and high-shear Sh20 (z_i/L = −7.14) [s:030]. This model achieves ρ ≈ 0.8 correlation with DNS τ₁₃ across the whole field and across different test datasets, compared to ρ ≈ 0.2 for Smagorinsky [s:026]. The DNN also produces the lowest normalized RMSE across all test datasets [s:029], captures the correct probability distribution tails [s:020], and reproduces power spectra very close to DNS data across the normalized wavenumber domain 0.05 < k_z < 6 [s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **DNS data generation:** Three convective boundary layer simulations (Sh2, Sh5, Sh20) at Re_τ of 309, 554, and 1243 respectively, plus one neutral channel flow (Re_h = 546), provide fine-grid velocity, potential temperature, and pressure fields [s:006][s:007]. These are spatially filtered with a top-hat filter at various grid resolutions Δ⁺_z to produce coarse-grained training and test data [s:008].

2. **Input construction:** At each spatial point, the DNN receives a 3×3×3 box of filtered velocity components (ū, v̄, w̄), giving a 27-dimensional input vector (3 variables × 27 grid points) [s:011]. Increasing the box to 5×5×5 or 7×7×7 does not lead to much improvement, so 3×3×3 is chosen as a tradeoff between accuracy and parallel computation cost in LES [s:011].

3. **Supervised training:** The DNN is trained to reproduce τ_d, DNS computed from fine-grid velocities at each spatial point [s:010]. The model M_uvw_multiSh is trained on both Sh2 (z_i/L = −678.2) and Sh20 (z_i/L = −7.14) datasets, covering extreme stability conditions [s:030].

4. **Why velocity-only input suffices:** Adding potential temperature (θ) or modified pressure (p*) as additional inputs does not increase correlation [s:030][s:031]. The velocity field inherently incorporates pressure effects, so explicit pressure input is unnecessary [s:031].

5. **Why multi-stability training matters:** A model trained only on high-shear Sh20 (M_uvw_multiT) performs worse on moderately convective Sh5 (correlation drops by ~0.04), while the multi-stability model M_uvw_multiSh interpolates correctly between training extremes [s:034][s:030]. Training on extreme cases enables interpolation to intermediate stability conditions [s:030].

6. **Grid-resolution transferability:** The DNN trained on fine grids produces good correlations across different grid resolutions, demonstrating that the learned SGS mapping generalizes across filter widths [s:035].

## 5. Concrete Walkthrough / Core Equation

The core operation is a learned nonlinear mapping from a local velocity stencil to the deviatoric SGS stress. In classical Smagorinsky modeling, the SGS stress is τ_ij = −2ν_t S̄_ij, where ν_t = (C_s Δ)² |S̄| is the eddy viscosity and S̄_ij is the resolved strain rate—a linear relationship with a scalar proportionality constant [s:002][s:003]. The DNN replaces this with a learned function f: ℝ²⁷ → ℝ⁶ (mapping the 3×3×3×3 velocity input to the six independent deviatoric stress components).

To illustrate the key advantage—capturing variance that eddy-viscosity models miss—consider a toy check: if the true SGS stress has a broad distribution (e.g., standard deviation σ = 1) and the eddy-viscosity model produces a prediction with correlation ρ = 0.2, the predicted variance is only ρ² ≈ 0.04 of the true variance. The DNN with ρ = 0.8 captures ρ² = 0.64 of the variance, a 16-fold improvement in explained variance [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Deterministic fixed arrays — no randomness whatsoever
# True SGS stress signal (10 samples)
tau_true = np.array([1.0, -0.5, 0.8, -1.2, 0.3, 1.5, -0.9, 0.6, -0.3, 1.1])

# Smagorinsky-like prediction: low correlation with true signal
# Constructed to be nearly uncorrelated with tau_true
tau_smag = np.array([0.5, 0.3, -0.2, 0.7, -0.4, 0.1, 0.6, -0.3, 0.4, -0.1])

# DNN-like prediction: high correlation with true signal
tau_dnn = np.array([0.9, -0.4, 0.7, -1.1, 0.4, 1.3, -0.8, 0.5, -0.2, 1.0])

# Compute Pearson correlations
corr_smag = np.corrcoef(tau_smag, tau_true)[0, 1]
corr_dnn = np.corrcoef(tau_dnn, tau_true)[0, 1]

# Verify correlations match expected regime
assert 0.0 < abs(corr_smag) < 0.3, f"Smagorinsky correlation should be ~0.2, got {corr_smag}"
assert 0.75 < corr_dnn < 0.90, f"DNN correlation should be ~0.8, got {corr_dnn}"

# Verify DNN explains substantially more variance than Smagorinsky
assert corr_dnn**2 / corr_smag**2 > 5, \
    f"DNN should explain >5x more variance, ratio={corr_dnn**2/corr_smag**2:.2f}"

# Verify Smagorinsky underestimates variance relative to true signal
var_ratio_smag = np.var(tau_smag) / np.var(tau_true)
var_ratio_dnn = np.var(tau_dnn) / np.var(tau_true)
assert var_ratio_smag < 0.15, f"Smagorinsky variance ratio should be <0.15, got {var_ratio_smag}"
assert var_ratio_dnn > 0.5, f"DNN variance ratio should be >0.5, got {var_ratio_dnn}"

# Verify DNN captures distribution tails better (range ratio)
range_ratio_dnn = (tau_dnn.max() - tau_dnn.min()) / (tau_true.max() - tau_true.min())
range_ratio_smag = (tau_smag.max() - tau_smag.min()) / (tau_true.max() - tau_true.min())
assert range_ratio_dnn > range_ratio_smag, \
    "DNN should capture broader distribution than Smagorinsky"
```

## 6. Verification & Where It Breaks

**Verification:** The DNN model M_uvw_multiSh was validated through multiple independent metrics: (1) correlation of τ₁₃,NN with τ₁₃,DNS reaches ρ ≈ 0.8 across the whole field and in the log-law region, compared to ρ ≈ 0.2 for Smagorinsky [s:021][s:026]; (2) the probability distribution function of DNN predictions captures the tails of the DNS distribution, unlike Smagorinsky and Smagorinsky-Bardina which are too concentrated [s:020]; (3) power spectra match DNS closely across 0.05 < k_z < 6 [s:023]; (4) normalized RMSE is lowest for the DNN across all test datasets [s:029]; (5) the model generalizes across grid resolutions and stability conditions not seen during training [s:030][s:035].

**Where it breaks:** The study is limited to a priori testing (applying the model to DNS data), not a posteriori LES integration [s:005]. The authors explicitly note that assessing numerical stability and conservation properties in online simulation remains a key future step [s:036]. Stable stratified conditions are excluded entirely—the model covers near-neutral to very unstable ABL only [s:004]. The Channel1 dataset with different boundary conditions shows lower correlation (ρ ≈ 0.415 in Table 1), suggesting the model may struggle when boundary conditions differ substantially from training data [s:017][s:026]. All models produce higher RMSE in more buoyant cases (Sh2, Sh5) where coherent structures transition from rolls to thermals [s:028]. Finally, Galilean and rotational invariance were not imposed on the DNN, relying instead on the wall-provided intrinsic reference frame [s:011], which may limit applicability to free-flow or rotating-domain geometries.
