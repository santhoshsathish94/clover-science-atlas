---
schema_version: '2.1'
id: ARXIV-1311.6349
kind: solved_problem
title: 'On stratification, barotropic tides, and secular changes in surface tidal
  elevations: Two-layer analytical model'
year: 2013
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 73c85f84f7fbc7af99de30f3abd173fbe55bf8cb4506ae7a4aec16ae37ebe246
one_sentence_insight: Ocean stratification perturbs barotropic gravity wave speeds,
  shifting large-scale surface tidal elevations by 2–10% in amplitude and 2–4° in
  phase.
the_trick: Diagonalizing the coupled two-layer shallow-water momentum system into
  barotropic and baroclinic eigenmodes via a matrix decomposition cleanly separates
  the dynamics into two independent spatial scales governed by k^BT and k^BC. Each
  decoupled mode is then solved independently using Green's functions and recombined
  through a Neumann series expansion in the topographic parameter σ, which couples
  modes only where bottom topography is nonzero. This exposes exactly how the stratification
  parameters α (density contrast) and γ (layer thickness ratio) control each mode's
  contribution to the surface tide.
counterfactual: Without the eigenmode decomposition, the two-layer system remains
  a coupled ODE pair with spatially varying topography, making it impossible to isolate
  which stratification parameter drives which tidal response. The analytical scales
  k^BT and k^BC cannot be connected to the barotropic and baroclinic signals observed
  in global numerical models.
enabling_conditions:
- Density contrast parameter α ≪ 1 (typical ocean value ≈ 0.0017), ensuring well-separated
  barotropic and baroclinic wavenumber scales
- Linearized, non-rotating shallow-water dynamics with arbitrary bottom topography
  in one horizontal dimension
- Low-damping regime where s₁ ≈ s₂ ≈ 1/ε², simplifying the quartic dispersion relation
- Topographic amplitude σ small enough for Neumann series convergence
problem_structure:
  objects: Two-layer shallow-water system with upper and lower layer mass and momentum
    equations, characterized by reduced gravity g′, layer depths H₁ and h₂(x), linearized
    damping δ₁ and δ₂, and arbitrary bottom topography. The coupled system is cast
    as a matrix ODE in elevations and velocities.
  unknown: Barotropic and baroclinic surface tidal elevations N₁^{BT,BC} as functions
    of stratification parameters α and γ, and their sensitivity to topographic features.
  constraints: Linearized dynamics (no advection), non-rotating (no Coriolis), shallow-water
    approximation, non-Boussinesq formulation, one horizontal dimension, steady-state
    harmonic forcing at tidal frequency ω.
  objective: Analytically determine how stratification parameters α and γ shift barotropic
    tidal amplitude and phase relative to a single-layer (unstratified) baseline,
    and connect those shifts to signals seen in global numerical simulations.
  regime: Small-density-contrast regime (α ≪ 1), low-damping regime, moderate topographic
    amplitude (σ small enough for perturbative Neumann series), one-dimensional horizontal
    geometry with finite or infinite basin extent.
  invariants: The product k_BT² · k_BC² = s₁s₂/α and the sum k_BT² + k_BC² = (s₁+s₂)/α
    are fixed by the quartic dispersion relation. Mode mixing occurs only where topography
    is nonzero; in flat regions the barotropic and baroclinic modes propagate independently.
failed_attempts:
- approach: Regional studies of seasonal stratification changes in shelf seas or internal-tide
    impacts on tide-gauge records
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These studies examined local or regional effects without providing
    a global analytical framework, so they could not link stratification parameters
    to barotropic tidal changes in a controlled, interpretable way.
  span: s:003
- approach: Muller (2012) eddy-viscosity shelf model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Muller used eddy viscosities rather than gravity wave speeds and
    focused on shelves rather than the deep ocean, missing the dominant mechanism
    by which stratification alters barotropic tides.
  span: s:004
- approach: Full numerical simulations with realistic domains (e.g., Hallberg Isopycnal
    Model)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Full numerical models captured qualitative amplitude and phase shifts
    but entailed many coupled physical processes, making it impossible to isolate
    the causal role of individual stratification parameters such as density contrast
    α and layer thickness ratio γ.
  span: s:007
operator_interface:
  requires:
  - A linear system of N coupled wave-like fields with a small dimensionless coupling
    parameter (e.g., density contrast) that admits a clean eigenvalue separation into
    fast and slow modes
  - A spatially varying coefficient (topography or impedance) whose amplitude is small
    enough to serve as a perturbative expansion parameter
  - A dispersion relation whose roots are well-separated in magnitude under the small-parameter
    limit
  produces:
  - Decoupled per-mode Green's function solutions on distinct spatial scales, each
    independently solvable in a given geometry
  - A perturbative series (Neumann or equivalent) that recombines modes through the
    spatially varying coefficient, yielding closed-form expressions for observable
    quantities in terms of the original physical parameters
  - Quantitative sensitivity of each mode's amplitude and phase to each controlling
    parameter, isolating causal contributions
  conflicts_with:
  - Strong spatial variation in the coupling coefficient causes the perturbative series
    to diverge
  - Rotational or advective nonlinearities break the linearity required for eigenmode
    diagonalization
  - When the small coupling parameter is not small enough to guarantee root separation,
    mode mixing becomes O(1) and the decomposition loses interpretive power
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'Diagonalize a coupled linear wave system into independent eigenmodes
    via matrix decomposition, solve each mode separately with Green''s functions,
    and recombine through a perturbative series in a small spatial-variation parameter
    to isolate each mode''s contribution to the observable.

    '
  before_state: 'A system of N coupled linear wave equations with spatially varying
    coefficients, where the coupling matrix has off-diagonal terms proportional to
    a small dimensionless parameter, making direct solution intractable because all
    modes are entangled through both the coupling matrix and the spatial variation.

    '
  obstacle: 'The coupled system cannot be solved mode-by-mode because spatially varying
    coefficients mix the eigenmodes, and numerical solutions of the full system cannot
    isolate which physical parameter drives which component of the response.

    '
  transformation: '(1) Cast the coupled system in matrix form and diagonalize the
    coupling matrix to obtain eigenvalues defining distinct propagation scales (wavenumbers)
    for each mode. (2) Construct Green''s functions for each decoupled mode in the
    given geometry. (3) Expand the full solution as a Neumann series in the amplitude
    of the spatially varying coefficient, where each order couples modes only through
    that coefficient. (4) Project back to physical variables via the eigenvector matrix
    to extract per-mode contributions to the observable.

    '
  invariant_exploited: 'The eigenvalue separation of the coupling matrix under a small
    dimensionless parameter (α ≪ 1) guarantees that the resulting wavenumbers are
    well-separated in magnitude (|k_fast| ≪ |k_slow|), establishing a clean scale
    separation that makes the perturbative recombination convergent and the per-mode
    decomposition physically interpretable.

    '
  cost_paid: 'The Neumann series is only convergent for small spatial-variation amplitude;
    the linearization discards nonlinear advection and rotational effects; the eigenmode
    decomposition is exact only for the linearized system, so mode mixing at strong
    topographic features is captured only to the order of the series truncation.

    '
  preconditions:
  - The system must be linearizable around a base state with constant-coefficient
    coupling matrix
  - A dimensionless coupling parameter must exist that is asymptotically small, ensuring
    eigenvalue (wavenumber) separation
  - The spatially varying coefficient (topography, impedance gradient) must have small
    amplitude relative to the mean state for the perturbative series to converge
  - The geometry (finite or infinite domain) must admit Green's function construction
    for each decoupled mode
  failure_modes:
  - Large spatial variation in the coupling coefficient causes the Neumann series
    to diverge, requiring alternative solution methods (e.g., direct Fourier or numerical)
  - When the small parameter is not asymptotically small, eigenvalue roots are not
    well-separated and mode decomposition loses physical interpretability
  - Nonlinear or rotational terms break the linearity assumption, invalidating the
    eigenmode diagonalization entirely
  - The Fourier series method (alternative to Neumann) is restricted to finite domains
    and cannot handle open or infinite geometries
sources:
- id: ARXIV-1311.6349
  title: 'On stratification, barotropic tides, and secular changes in surface tidal
    elevations: Two-layer analytical model'
  url: https://arxiv.org/abs/1311.6349
solves:
- P-on-stratification-barotropic-tides-and-secular-changes-i
uses:
- matrix-eigendecomposition-of-coupled-linear-system
- green-function-per-eigenmode
- neumann-perturbative-series-in-coupling-parameter
breaks_obstacle:
- coupled-multilayer-wave-system-with-spatially-varying-topography
- entangled-numerical-model-cannot-isolate-individual-parameter-effects
depends_on: []
combines_with:
- ARXIV-1909.03244
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 46.37
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Adding ocean stratification to a two-layer shallow-water model perturbs barotropic gravity wave speeds, which measurably shifts large-scale surface tidal elevations by 2–10 % in amplitude and 2–4° in phase, effects that a simple analytical model reproduces qualitatively from realistic global simulations [s:004][s:040][s:041].
- **The Trick:** Diagonalizing the coupled two-layer momentum system into barotropic and baroclinic eigenmodes via a matrix decomposition, then solving each mode independently with Green's functions and recombining through a Neumann series in the topographic parameter σ, yields a clean separation that exposes how stratification parameters α and γ control both modes [s:020][s:021][s:024].
- **Counterfactual:** Without the eigenmode decomposition, the two-layer system remains a coupled ODE pair with spatially varying topography, making it impossible to isolate which stratification parameter drives which tidal response or to connect the analytical scales k^BT and k^BC to the barotropic and baroclinic signals seen in global numerical models [s:020][s:027].

## 1. What Was the Problem?
Observed secular changes in surface tidal elevations over the last century at specific locations have been documented across multiple tide-gauge and satellite-altimeter studies [s:001]. One plausible cause is changes in oceanic stratification, yet the mechanism by which stratification alters the large-scale barotropic tide—already well-known to introduce small-scale baroclinic tides—remained unexplained by a simple analytical framework [s:002]. Global numerical simulations with the Hallberg Isopycnal Model showed that adding a second layer to a one-layer model shifted barotropic tidal amplitudes by roughly 10 % and phases by about 10°, but no analytical model had reproduced these shifts in a controlled, interpretable way [s:002][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior regional studies examined either seasonal stratification changes in shelf seas or the impact of internal tides on tide-gauge records, but none provided a global analytical framework linking stratification parameters to barotropic tidal changes [s:003]. A related study by Muller (2012) used eddy viscosities rather than gravity wave speeds and focused on shelves rather than the deep ocean, missing the dominant mechanism at play [s:004]. Full numerical models in realistic domains captured the qualitative shifts but could not isolate the causal role of individual stratification parameters (density contrast α and layer thickness ratio γ) because they entailed many coupled physical processes [s:002][s:007].

## 3. What Solution Worked
The authors constructed a two-layer, linearized, non-rotating, shallow-water model in one horizontal dimension with astronomical forcing and arbitrary bottom topography, solvable in both finite and infinite basin geometries [s:005]. Three solution methods were developed: a Fourier series for finite basins, a Neumann (Green's function) series that naturally decomposes the system into barotropic and baroclinic modes, and a scattering solution for the infinite basin [s:017]. The Neumann series approach proved most analytically valuable because the eigenmode decomposition cleanly separated the two spatial scales governed by k^BT and k^BC, which satisfy a quartic dispersion relation whose roots are well-separated when α ≪ 1, as is typical for the ocean [s:021][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Write the two-layer shallow-water equations** with upper and lower layer mass conservation and momentum equations, introducing reduced gravity g′, layer depths H₁ and h₂(x), and linearized damping δ₁, δ₂ [s:010][s:013].
2. **Non-dimensionalize** using basin length L, tidal frequency ω, and reference velocity √(g/(H₁+H₂)), yielding four key parameters: ε (shallow-water nonlinearity), γ (layer thickness ratio), α = g′/g (density contrast), and δ₁, δ₂ (damping) [s:012][s:013].
3. **Assume separable steady-state solutions** u_j = U_j(x) e^{it}, substitute into the mass equations to express elevations N₁, N₂ in terms of velocity derivatives, and cast the system in matrix form N(x) = iε(I + e₁₂)ΓU′(x) [s:016].
4. **Diagonalize the coupling matrix B** to obtain eigenvalues that yield the quartic dispersion relation k⁴ − ((s₁+s₂)/α)k² + s₁s₂/α = 0, whose two positive-imaginary roots k^BT and k^BC define well-separated barotropic and baroclinic scales when α ≪ 1 [s:020][s:021].
5. **Construct Green's functions** for each decoupled mode in the basin geometry, then assemble the full solution via a Neumann series W = F₀ + σKW + σ²KW + … in the topographic amplitude σ, which couples the modes only through topography [s:023][s:024][s:027].
6. **Extract barotropic and baroclinic surface elevations** N₁^{BT,BC} from the mode velocities U^{BT,BC} using the normalized eigenvector matrix V, confirming that mode mixing occurs only where topography is nonzero [s:026][s:027].
7. **Run parameter sweeps** over α and γ in both finite and infinite basins with Gaussian topography, confirming that stratification perturbations produce 2–10 % amplitude changes and 2–4° phase shifts consistent with global HIM simulations [s:036][s:040][s:041].

## 5. Concrete Walkthrough / Core Equation
Consider the quartic dispersion relation that governs the two wavenumbers k^BT and k^BC [d:toy_check]:

$$k^4 - \frac{s_1 + s_2}{\alpha}\,k^2 + \frac{s_1 s_2}{\alpha} = 0$$

In the low-damping regime, s₁ ≈ s₂ ≈ 1/ε², so the equation simplifies to one controlled by the single stratification parameter αγ(1−γ) [s:022]. We verify that for typical ocean parameters (α ≈ 0.0017, γ = 0.175, ε ≈ 0.345), the two roots are well-separated with |k^BT| ≪ |k^BC|, confirming the scale separation that underpins the entire mode decomposition [s:021][s:036].

```python
# [d:toy_check]
import numpy as np

# Parameters from the paper (s:036)
alpha = 0.0017
gamma = 0.175
epsilon = 0.345
s1 = 1.0 / epsilon**2   # low-damping approximation s1 ~ s2 ~ 1/eps^2
s2 = s1

# Quartic: k^4 - ((s1+s2)/alpha)*k^2 + s1*s2/alpha = 0
# Substitute z = k^2: z^2 - ((s1+s2)/alpha)*z + s1*s2/alpha = 0
A_coeff = (s1 + s2) / alpha
B_coeff = s1 * s2 / alpha

discriminant = A_coeff**2 - 4 * B_coeff
z1 = (A_coeff + np.sqrt(discriminant)) / 2.0
z2 = (A_coeff - np.sqrt(discriminant)) / 2.0

k_BT = np.sqrt(z2)  # smaller root -> barotropic
k_BC = np.sqrt(z1)  # larger root  -> baroclinic

# Verify well-separated scales: |k_BT| << |k_BC|
assert k_BC / k_BT > 5.0, f"Scale ratio {k_BC/k_BT} too small"
# Verify both roots are real and positive (low-damping regime)
assert z1 > 0 and z2 > 0, "Roots must be positive for real wavenumbers"
# Verify the product k_BT^2 * k_BC^2 = s1*s2/alpha
assert np.isclose(k_BT**2 * k_BC**2, s1 * s2 / alpha, rtol=1e-10)
# Verify the sum k_BT^2 + k_BC^2 = (s1+s2)/alpha
assert np.isclose(k_BT**2 + k_BC**2, (s1 + s2) / alpha, rtol=1e-10)
```

## 6. Verification & Where It Breaks
The analytical results were validated against 1/8° Hallberg Isopycnal Model simulations in a realistic near-global domain: the two-layer HIM run produced RMS M₂ internal-tide sea-surface perturbations of 0.64 cm amplitude and 3.56° phase around Hawai'i, comparable to satellite-altimeter estimates of 0.87 cm and 4.35° [s:008]. The analytical model reproduces the qualitative pattern—barotropic amplitude changes of 2–10 % and phase shifts of 2–4°—seen in both finite and infinite basin experiments [s:040][s:041]. The Neumann series solution is numerically sensitive to topography amplitude σ and breaks down for large topographic features where the perturbative expansion in σ fails to converge [s:017]. The Fourier series method is more robust for finite basins but cannot handle infinite domains [s:017][s:039]. The model assumes linearized, non-rotating dynamics, so it cannot capture rotational effects such as Kelvin or Poincaré waves, and the non-Boussinesq formulation introduces a g′ term in the upper-layer momentum equation whose quantitative differences from the Boussinesq case were not pursued [s:014].
