---
schema_version: '2.1'
id: ARXIV-2203.03505
kind: solved_problem
title: Real-space Bell inequalities in de Sitter
year: 2022
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 42af3f06851e85833e5f967b20196dd6ecab337a38e864b3e4d38e8545172a12
one_sentence_insight: Coarse-graining a quantum field into two spatial spheres and
  mapping continuous variables onto pseudo-spins via GKMR lets you compute real-space
  Bell inequalities from Gaussian covariance matrices alone.
the_trick: The GKMR construction maps continuous field eigenstates into SU(2) pseudo-spin
  operators, which are then Wigner-Weyl transformed so that all spin correlators reduce
  to Gaussian phase-space integrals over the covariance matrix. This collapses the
  Bell expectation value B into a closed-form expression depending only on six independent
  covariance-matrix entries built from the field's power spectra, bypassing the need
  to diagonalize or explicitly construct entangled particle states.
counterfactual: Without the GKMR mapping, quantum field observables remain continuous-valued
  and cannot be fed into a Bell inequality, which requires dichotomic (two-outcome)
  measurements. One would be stuck with Fourier-space Bell tests whose apparent violations
  reflect the non-locality of Fourier decomposition rather than genuine spatial quantum
  correlations.
enabling_conditions:
- The quantum state must be Gaussian (valid at linear order in cosmological perturbation
  theory), so the Wigner function is fully specified by a covariance matrix.
- A compact window function with finite smoothing parameter delta must be used to
  coarse-grain the field, avoiding divergences from a sharp cutoff.
- The two coarse-graining spheres must be spatially disjoint (non-overlapping) to
  define a genuine bipartition of the field degrees of freedom.
problem_structure:
  objects: A scalar quantum field phi on a de Sitter (or Minkowski) background, coarse-grained
    into two spatially separated spheres of radius R. The field's two-point functions
    (power spectra P_phiphi, P_pipipi, P_phipi) enter through a 4x4 covariance matrix
    gamma_ab. GKMR pseudo-spin operators S_x, S_y, S_z are built from field eigenstates
    at each sphere.
  unknown: The Bell expectation value B as a function of sphere separation, coarse-graining
    scale R, and cosmological parameters (Hubble rate H, window smoothing delta).
    Specifically, whether B exceeds the classical bound of 2, signaling genuine quantum
    nonlocality in real space.
  constraints: Bell operators require dichotomic observables satisfying SU(2) algebra
    (S_i^2 = 1). The Wigner function of a Gaussian state is positive, so Bell violation
    demands improper operators whose Wigner-Weyl transforms exceed their spectral
    range. Tracing over field modes outside the two spheres produces a mixed state,
    diluting correlations.
  objective: Determine whether real-space Bell inequality violation (B > 2) is achievable
    for quantum fields in de Sitter space, and identify the parameter regimes (HR,
    separation, smoothing) where it occurs or fails.
  regime: Linear-order cosmological perturbation theory on a de Sitter background
    with Hubble rate H. The coarse-graining scale R relative to the Hubble radius
    (HR < 1 vs HR > 1) defines qualitatively distinct regimes. Minkowski vacuum serves
    as the zero-curvature baseline.
  invariants: The covariance matrix gamma_ab is fully determined by the field power
    spectra and window function, making it the sole carrier of all correlation information.
    The SU(2) algebra of GKMR operators is preserved regardless of the state. In Minkowski
    vacuum, B never exceeds 2 regardless of separation or coarse-graining parameters.
failed_attempts:
- approach: Fourier-space Bell inequality tests for quantum fields
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Fourier-space Bell violations could not distinguish genuine quantum
    correlations from artifacts of the non-local Fourier decomposition itself, since
    locality is a real-space concept and Fourier modes are delocalized over all space.
  span: s:007
- approach: Direct construction of spin operators from continuous field Fourier modes
    without coarse-graining
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Bell operators require spin-1/2 observables satisfying SU(2) algebra,
    but scalar-field Fourier modes are continuous variables with infinite-dimensional
    spectra, making it impossible to directly form dichotomic Bell operators without
    an intermediate mapping such as GKMR.
  span: s:006
- approach: Using quantum discord as a proxy for Bell violation in real space
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Quantum discord remains non-vanishing in the Minkowski vacuum where
    no entangled particles exist, yet Bell violation is absent (B < 2), demonstrating
    that discord and Bell violation are confounded indicators that do not reliably
    track each other across different spacetimes.
  span: s:030
operator_interface:
  requires:
  - A Gaussian (or near-Gaussian) state fully characterized by a finite covariance
    matrix in a continuous phase space
  - A spatially compact window function enabling coarse-graining into two disjoint
    subsystems
  - An SU(2)-algebra-compatible mapping from continuous field eigenstates to dichotomic
    pseudo-spin operators
  produces:
  - A Bell expectation value B computable entirely from covariance-matrix entries,
    enabling violation tests without full Hilbert-space reconstruction
  - Spin correlators expressed as closed-form transcendental functions (arctan, arctanh)
    of covariance ratios
  conflicts_with:
  - Non-Gaussian states where the Wigner function is not fully specified by second
    moments
  - Regimes where the coarse-graining window function is too sharp, causing divergences
    in intermediate correlator integrals
  - Settings where the traced-out environment introduces strong decoherence that drives
    B below the classical bound regardless of intrinsic entanglement
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'Coarse-grain a continuous-variable system into two spatially separated
    subsystems via a compact window function, map the resulting continuous degrees
    of freedom onto dichotomic pseudo-spin operators satisfying SU(2) algebra, and
    reduce all two-point correlators to closed-form expressions in the subsystem covariance
    matrix.

    '
  before_state: 'A continuous-variable system (infinite-dimensional phase space) filling
    a connected domain, with no natural bipartition into space-like separated subsystems,
    and a Gaussian state specified by a covariance matrix over the full phase space.

    '
  obstacle: 'Bell-type inequalities require dichotomic (two-outcome) observables,
    but the system has continuous amplitudes; moreover, restricting attention to two
    spatial regions implicitly traces over the complement, producing a mixed state
    whose quantum correlations are diluted by effective decoherence, making it unclear
    whether any violation survives.

    '
  transformation: '(1) Spatially average the continuous field over two disjoint compact
    regions using a smooth window function, yielding coarse-grained canonical pairs
    per region. (2) Construct pseudo-spin operators from the sign and delta functions
    of the coarse-grained field variable, satisfying SU(2) commutation relations and
    eigenvalue constraint S_i^2 = 1. (3) Compute Wigner-Weyl transforms of the pseudo-spin
    operators and integrate against the Gaussian Wigner function, reducing all spin
    correlators to arctan/arctanh expressions in covariance-matrix entries. (4) Assemble
    the Bell parameter B from optimized correlator combinations.

    '
  invariant_exploited: 'The SU(2) algebra of the pseudo-spin operators ensures S_i^2
    = 1 (bounded spectrum), and the Gaussianity of the state guarantees that the Wigner
    function is a positive Gaussian in phase space, so all operator expectation values
    factorize into products of covariance-matrix entries—eliminating the need for
    full Hilbert-space computation.

    '
  cost_paid: 'Information loss from spatial coarse-graining (degrees of freedom outside
    the window are traced out, producing mixed-state dilution); regularization cost
    from the window-function smoothing parameter (sharp cutoffs cause divergences);
    restriction to Gaussian states (non-Gaussian corrections are inaccessible); and
    the computational overhead of evaluating transcendental correlator formulas rather
    than simple matrix products.

    '
  preconditions:
  - The quantum state must be Gaussian (fully specified by second moments / covariance
    matrix)
  - A compact, smooth window function must be available to define spatially localized
    subsystems
  - The two subsystems must be spatially disjoint (non-overlapping support of the
    window functions)
  - The continuous-to-dichotomic mapping must preserve SU(2) commutation relations
    (valid for scalar fields with Z_2 symmetry phi -> -phi)
  failure_modes:
  - Non-Gaussian states (e.g., beyond linear perturbation theory) where the Wigner
    function is not determined by covariance alone
  - Sharp window functions (zero smoothing width) causing divergences in intermediate
    integrals
  - Extreme decoherence from tracing out large environments, driving B below the classical
    bound of 2 regardless of intrinsic entanglement
  - Absence of Z_2 symmetry in the field, preventing the GKMR even/odd state construction
    from yielding valid SU(2) pseudo-spins
sources:
- id: ARXIV-2203.03505
  title: Real-space Bell inequalities in de Sitter
  url: https://arxiv.org/abs/2203.03505
solves:
- P-real-space-bell-inequalities-in-de-sitter
uses:
- spatial-window-coarse-graining
- continuous-to-dichotomic-operator-mapping
- wigner-phase-space-integration
- covariance-matrix-correlator-reduction
breaks_obstacle:
- continuous-variables-incompatible-with-dichotomic-inequalities
- non-locality-of-fourier-decomposition-masks-real-space-correlations
- effective-decoherence-from-traced-out-environment-dilutes-quantum-correlations
depends_on: []
combines_with:
- ARXIV-2302.02685
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 52.15
  clarity_editor:
    role: eng-08
    exec_on: eng-09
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
- **One-Sentence Insight:** Real-space Bell inequalities for quantum fields in de Sitter space can be constructed by coarse-graining the field into two spatially separated spheres, mapping continuous field variables onto pseudo-spin operators via GKMR construction, and computing spin correlators entirely from the covariance matrix of a Gaussian state [s:008][s:017][s:028].
- **The Trick:** The Wigner-Weyl transform of GKMR pseudo-spin operators reduces spin correlators to Gaussian phase-space integrals, so the Bell expectation value $B = 2\sqrt{\langle\hat{\mathcal{S}}_z\hat{\mathcal{S}}_z\rangle^2 + \langle\hat{\mathcal{S}}_x\hat{\mathcal{S}}_x\rangle^2}$ depends only on covariance-matrix entries built from the field's power spectra [s:027][s:028][s:022].
- **Counterfactual:** Without the GKMR mapping from continuous field variables to SU(2) pseudo-spins, one cannot form a Bell operator at all, since Bell inequalities require dichotomic observables and quantum fields have continuous amplitudes [s:006][s:014].

## 1. What Was the Problem?
Bell inequalities test whether quantum correlations can be explained by local realism, but they were originally designed for pairs of spin-1/2 particles [s:001]. Extending them to quantum fields in cosmology is motivated by the fact that inflationary quantum fluctuations seed all cosmic structure at energy scales up to $10^{16}\,\GeV$, where quantum mechanics has never been directly tested [s:002]. The core difficulty is that a quantum field fills all of space rather than providing two space-like separated subsystems, and its phase space is continuous rather than dichotomic [s:014]. Prior work showed Bell violations in Fourier space, but Fourier-space locality is not physically meaningful—locality is a real-space concept—so Fourier-space violations could simply reflect the non-locality of Fourier decomposition rather than genuine quantum correlations [s:007]. The challenge is therefore to construct real-space Bell inequalities for quantum fields in a de Sitter background [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Two technical obstacles blocked progress. First, Bell operators are built from spin operators satisfying SU(2) algebra, but scalar-field Fourier modes are continuous variables, so one must construct pseudo-spin operators from continuous data [s:006]. Second, for Gaussian states (which include the cosmological vacuum), the Wigner function is positive, and Bell violations with positive Wigner functions require "improper" operators whose Wigner-Weyl transforms take values outside their spectrum [s:006]. Beyond these operator-construction issues, a deeper physical obstacle arises: in real space, the quantum state of a field restricted to two spheres is a mixed state because one implicitly traces over all field degrees of freedom outside those spheres [s:009][s:024]. This "effective decoherence" dilutes quantum correlations—quantum discord values in real space are much smaller than in Fourier space [s:009]. In the Minkowski vacuum specifically, no entangled particles are created, yet quantum discord is still non-vanishing, making it unclear whether any Bell violation could occur [s:030][s:036].

## 3. What Solution Worked
The solution proceeds in two steps. First, the field is coarse-grained within two non-overlapping spheres of radius $R$ separated by distance $d$, defining rescaled field variables $\tilde{\phi}_R(\vec{x})$ and $\tilde{\pi}_R(\vec{x})$ at each location [s:008][s:016]. Second, GKMR pseudo-spin operators are constructed from the eigenstates of the coarse-grained field, satisfying $\hat{\mathcal{S}}_i^2 = 1$ and SU(2) commutation relations [s:017][s:020]. For a Gaussian state, the spin correlators are computed via Wigner-Weyl transforms of the GKMR operators integrated against the Gaussian Wigner function, reducing everything to the covariance matrix $\gamma_{ab}$ [s:021][s:026][s:027]. The Bell expectation value is then $B = 2\sqrt{\langle\hat{\mathcal{S}}_z\hat{\mathcal{S}}_z\rangle^2 + \langle\hat{\mathcal{S}}_x\hat{\mathcal{S}}_x\rangle^2}$, which is fully determined by six independent covariance-matrix entries [s:028][s:023]. In Minkowski vacuum, $B$ never exceeds $2$ (asymptotic maximum $\approx 1.6$), confirming no Bell violation [s:035]. In de Sitter, the covariance matrix depends on four parameters ($HR$, $\alpha$, $\beta$, $\delta$), and qualitatively different behaviors emerge depending on whether the coarse-graining scale $R$ is smaller or larger than the Hubble radius [s:041][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define coarse-grained field variables.** Spatially average the field $\phi(\vec{x})$ over a sphere of radius $R$ using a compact window function $W$, producing $\phi_R(\vec{x})$ and its conjugate momentum $\pi_R(\vec{x})$ [s:016].
2. **Construct GKMR pseudo-spins.** Build even and odd states $|\mathcal{E}\rangle$, $|\mathcal{O}\rangle$ from field eigenstates $|\tilde{\phi}_R\rangle$ and $|-\tilde{\phi}_R\rangle$, then define $\hat{\mathcal{S}}_x$, $\hat{\mathcal{S}}_y$, $\hat{\mathcal{S}}_z$ as integral operators over these states, satisfying SU(2) algebra [s:019][s:020].
3. **Express the state as a Gaussian Wigner function.** For a Gaussian state, the Wigner function is fully specified by the $4\times 4$ covariance matrix $\gamma_{ab}$, whose entries are integrals of the field power spectra $\mathcal{P}_{\phi\phi}$, $\mathcal{P}_{\pi\pi}$, $\mathcal{P}_{\phi\pi}$ weighted by the window function [s:021][s:022].
4. **Compute Wigner-Weyl transforms of GKMR operators.** The transforms involve $\text{sign}[\tilde{\phi}_R]$, $\delta[\tilde{\phi}_R]$, and principal-value terms in $\tilde{\pi}_R$, and the product of two operators at different locations factorizes [s:027].
5. **Evaluate spin correlators as Gaussian integrals.** The correlators $\langle\hat{\mathcal{S}}_x\hat{\mathcal{S}}_x\rangle$ and $\langle\hat{\mathcal{S}}_z\hat{\mathcal{S}}_z\rangle$ reduce to arctan and arctanh expressions in terms of covariance-matrix entries [s:032].
6. **Assemble the Bell parameter.** Optimize over measurement angles in the $(xz)$-plane to get $B = 2\sqrt{\langle\hat{\mathcal{S}}_z\hat{\mathcal{S}}_z\rangle^2 + \langle\hat{\mathcal{S}}_x\hat{\mathcal{S}}_x\rangle^2}$ [s:028].
7. **Apply to Minkowski and de Sitter.** Plug in the respective power spectra to obtain the covariance matrix, then evaluate $B$ as a function of separation and coarse-graining parameters [s:031][s:041].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified two-mode Gaussian state where the covariance matrix has the block structure with $\gamma_{11} = \gamma_{22} = \gamma_{\text{diag}}$, $\gamma_{12} = \gamma_{14} = 0$, $\gamma_{24} = 0$, and off-diagonal spatial correlations $\gamma_{13} = \gamma_{\text{corr}}$. The key correlator formula from the paper is [s:032]:

$$\langle\hat{\mathcal{S}}_x(\vec{x}_1)\hat{\mathcal{S}}_x(\vec{x}_2)\rangle = \frac{2}{\pi}\arctan\left(\frac{\gamma_{13}}{\sqrt{\gamma_{11}^2 - \gamma_{13}^2}}\right)$$

and the Bell parameter is $B = 2\sqrt{\langle\hat{\mathcal{S}}_z\hat{\mathcal{S}}_z\rangle^2 + \langle\hat{\mathcal{S}}_x\hat{\mathcal{S}}_x\rangle^2}$. For the Minkowski vacuum, $\gamma_{13}/\gamma_{11} = \mathcal{L}_1/\mathcal{K}_1 < 1$ always, so the arctan argument is always finite and $B$ stays below 2 [s:035]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy covariance matrix mimicking Minkowski vacuum structure
# gamma_11 = gamma_22 (diagonal), gamma_13 = cross-correlation
# gamma_12 = gamma_14 = gamma_24 = 0 (no field-momentum correlators)
gamma_11 = 1.0
gamma_22 = 1.0
gamma_13 = 0.5  # cross-correlation, must satisfy |gamma_13| < gamma_11

# Compute S_x S_x correlator: (2/pi) * arctan(gamma_13 / sqrt(gamma_11^2 - gamma_13^2))
arg = gamma_13 / np.sqrt(gamma_11**2 - gamma_13**2)
Sxx_corr = (2.0 / np.pi) * np.arctan(arg)

# For S_z S_z, use the analogous formula from the paper (eq. 32):
# S_z S_z = (1/4) / sqrt((gamma_11^2 - gamma_13^2) * (gamma_22^2 - gamma_24^2))
# With gamma_24 = 0:
SzSz_corr = 0.25 / np.sqrt((gamma_11**2 - gamma_13**2) * (gamma_22**2 - 0**2))

# Bell parameter
B = 2.0 * np.sqrt(SzSz_corr**2 + Sxx_corr**2)

# Verify: B < 2 (no Bell violation in Minkowski vacuum)
assert B < 2.0, f"Bell parameter {B} exceeds 2, unexpected for Minkowski vacuum"

# Verify: Sxx_corr is positive and less than 1
assert 0 < Sxx_corr < 1.0, f"Sxx correlator {Sxx_corr} out of expected range"

# Verify: as gamma_13 -> 0, Sxx_corr -> 0 (no correlation, no violation)
gamma_13_small = 0.001
arg_small = gamma_13_small / np.sqrt(gamma_11**2 - gamma_13_small**2)
Sxx_small = (2.0 / np.pi) * np.arctan(arg_small)
assert Sxx_small < 0.01, f"Sxx correlator should vanish for uncorrelated system"

# Verify: as gamma_13 -> gamma_11, Sxx_corr -> 1 (maximal correlation)
gamma_13_max = 0.9999 * gamma_11
arg_max = gamma_13_max / np.sqrt(gamma_11**2 - gamma_13_max**2)
Sxx_max = (2.0 / np.pi) * np.arctan(arg_max)
assert Sxx_max > 0.9, f"Sxx correlator should approach 1 for maximal correlation"

print(f"Sxx_corr = {Sxx_corr:.6f}, SzSz_corr = {SzSz_corr:.6f}, B = {B:.6f}")
print("All assertions passed: no Bell violation in Minkowski vacuum toy model.")
```

## 6. Verification & Where It Breaks
The Minkowski vacuum result is robust: $B$ never exceeds $2$, with an asymptotic maximum of approximately $1.6$ at large coarse-graining parameter $\delta$ [s:035]. This is consistent with the absence of entangled particles in the vacuum state [s:036]. The result also shows that quantum discord, which is non-vanishing in this setup, is not a reliable indicator of Bell violation—their behaviors as functions of separation $\alpha$ happen to match in Minkowski space (both decay as $\alpha^{-4}$), but this similarity breaks down in de Sitter space [s:037]. In de Sitter, the covariance matrix depends on four parameters ($HR$, $\alpha$, $\beta$, $\delta$), and qualitatively different behavior emerges depending on whether $HR < 1$ or $HR > 1$—that is, whether the coarse-graining patches are smaller or larger than the Hubble radius [s:042]. The framework breaks down or requires caution in several regimes: (1) the sharp window function ($\delta = 0$) creates divergences in intermediate quantities, necessitating a smoothed window [s:029]; (2) the analysis assumes Gaussian states, which holds at linear order in cosmological perturbation theory but not beyond [s:021]; (3) practical measurement of GKMR operators involving the momentum field is problematic in cosmology because the momentum is associated with the "decaying mode" [s:011]; and (4) environmental decoherence and cosmic variance from sky observations are additional obstacles left aside in this work [s:011].
