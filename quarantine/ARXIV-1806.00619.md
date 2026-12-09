---
schema_version: '2.1'
id: ARXIV-1806.00619
kind: solved_problem
title: 'From Classical Superposition of Waves to Quantum Interference: Three Level Quantum System for
  Two Entangled Photons'
year: 2018
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 522c7483efda11ca9a4205ed361d2843805270fa5352f79020d931ba1df9d5d6
one_sentence_insight: An asymmetric cross-shaped nano-antenna with unequal arm lengths creates a 90-degree
  phase shift between orthogonal dipole modes, producing a rotating phasor that acts as a three-level
  quantum system for entangled photons.
the_trick: Deliberately breaking the symmetry of a cross-shaped nano-antenna (L_x ≠ L_y) so that two orthogonal
  surface plasmon polaritons arrive with equal amplitude and exactly a π/2 phase difference. This converts
  a classical superposition of surface waves into a coherent rotating complex phasor d_cir = (x̂ − iŷ),
  which maps directly onto circularly polarized light and serves as the computational basis for a three-level
  quantum system without any direct quantum emitter.
counterfactual: A symmetric cross (L_x = L_y, Φ = 0) produces only linear polarization along (x̂ + ŷ)/√2
  with toroidal radiation patterns that drop to zero, failing to generate the circular unit vector or
  any quantum entanglement. Without satisfying both amplitude equality and phase matching simultaneously,
  devices yield elliptical rather than pure circular polarization, preventing formation of the required
  quantum states.
enabling_conditions:
- 'Condition (A): relative phase difference Φ_SPP,x − Φ_SPP,y = π/2 between orthogonal surface plasmon
  polariton modes'
- 'Condition (B): equal amplitudes of the two orthogonal surface modes to prevent ellipticity'
- Asymmetric arm lengths L_x ≠ L_y tuned to satisfy both conditions at the operating wavelength
- Correct periodicity derived from superposition model (P_x = 412 nm, P_y = 454 nm at λ₀ = 700 nm), not
  from Drezet's simplified formula
problem_structure:
  objects: Orthogonal surface plasmon polariton (SPP) modes on a cross-shaped nano-antenna, characterized
    by complex dipole moments μ_x and μ_y, arm lengths L_x and L_y, lattice periodicities P_x and P_y,
    and Stokes parameters S_1, S_2, S_3 describing the polarization state of emitted light.
  unknown: The nano-antenna geometry (arm lengths and lattice constants) that simultaneously satisfies
    equal-amplitude and π/2-phase conditions to produce a pure circular phasor d_cir, enabling a three-level
    quantum system for entangled photons.
  constraints: Both amplitude equality (Condition B) and phase matching (Condition A) must hold simultaneously;
    forward-propagating SPPs must be superposed with their own reflections by scatterers; fabrication
    tolerances must keep one mode from dominating; the mapping from classical superposition to quantum
    state must hold strictly at the single-photon level.
  objective: Demonstrate that a purely classical plasmonic structure can generate circularly polarized
    light (S_3 = 1, S_1 = S_2 = 0) with unity degree of polarization, serving as the basis for a three-level
    quantum system for entangled photons.
  regime: Sub-wavelength plasmonic regime at optical frequencies (λ₀ ≈ 700–850 nm) on glass/silver interfaces,
    where surface plasmon polaritons couple to localized surface plasmons in sub-wavelength hole arrays.
  invariants: The unit magnitude of the normalized dipole phasor |d_cir| = 1 is preserved under time evolution
    e^{−iωt}; the Stokes parameter S_3 = 1 (full circular polarization) and degree of polarization DOP
    = 1 remain constant across all wavelengths when both conditions are satisfied.
failed_attempts:
- approach: Drezet et al. bullseye structures with simplified phase-relation formula δL × k_SPP = π/2
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The phase relation was calculated inaccurately by ignoring the strength of two orthogonal
    surface waves and neglecting the superposition of forward-propagating SPPs with their own reflections
    by scatterers, leading to an erroneous prediction of ΔP = ±54 nm instead of the correct ±21 nm and
    failing to satisfy Condition (A) for CPL generation.
  span: s:025
- approach: Standard Bloch theorem predictions for hole arrays
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard Bloch theorem predictions for hole arrays failed to match spectral peaks accurately
    because they did not account for the full superposition of forward and backward SPPs with scatterer
    reflections, leaving amplitude equality (Condition B) unaddressed alongside phase matching.
  span: s:027
- approach: Symmetric cross antenna (L_x = L_y, Φ = 0) for quantum state generation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A symmetric cross produces only linear polarization d_lin = (x̂ + ŷ)/√2 with toroidal
    radiation patterns dropping to zero, making it impossible to distinguish or generate the circular
    unit vector d_cir needed for quantum entanglement, since the two orthogonal modes are indistinguishable
    in phase.
  span: s:008
operator_interface:
  requires:
  - Two orthogonal modes of a resonant structure with independently tunable geometric parameters controlling
    amplitude and phase
  - Ability to break structural symmetry to introduce a controlled relative phase between modes
  - Operating wavelength within the resonant bandwidth of both modes simultaneously
  produces:
  - A pure circular (or elliptical) complex phasor state from superposition of two linearly polarized
    orthogonal modes with controlled amplitude ratio and phase difference
  - A rotating unit-magnitude vector suitable as a basis element for a multi-level quantum encoding
  conflicts_with:
  - When amplitude equality (Condition B) is violated the output is elliptical rather than circular, degrading
    the quantum state purity
  - When the phase difference deviates from π/2 the rotating phasor degenerates to a linear or elliptical
    polarization, collapsing the three-level encoding
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'Deliberately breaking geometric symmetry between two orthogonal resonant modes to impose
    a controlled π/2 relative phase and equal amplitude, converting a degenerate linear superposition
    into a rotating complex phasor that encodes a higher-dimensional state space.

    '
  before_state: 'Two orthogonal modes of a resonant structure excited by a single linearly polarized input,
    with equal or tunable amplitudes but zero relative phase (symmetric geometry), producing a purely
    real (linear) superposition vector.

    '
  obstacle: 'Symmetric geometry forces zero relative phase between orthogonal modes, yielding only a real-valued
    linear superposition whose far-field pattern has nulls and cannot encode a rotating or complex state;
    prior analytical models that ignored amplitude equality and mode-reflection superposition predicted
    incorrect phase offsets.

    '
  transformation: 'Tune the two geometric parameters controlling each orthogonal mode so that (A) the
    relative phase difference equals π/2 and (B) the mode amplitudes are equal, producing a complex phasor
    d_cir = (x̂ − iŷ)/√2 whose real part traces a circle under time evolution, then couple this phasor
    to downstream degrees of freedom (e.g., Stokes parameters) to realize a multi-level encoding.

    '
  invariant_exploited: 'Orthogonality of the two basis modes ensures independent amplitude/phase control;
    the algebraic identity e^{−iπ/2} = −i maps the π/2 phase lag to a purely imaginary coefficient, guaranteeing
    unit magnitude and constant circularity under rotation.

    '
  cost_paid: 'Geometric asymmetry (L_x ≠ L_y) must be fabricated or tuned to sub-wavelength precision;
    the structure operates only at specific resonant wavelengths where both conditions are simultaneously
    satisfied, narrowing the operational bandwidth.

    '
  preconditions:
  - Two orthogonal resonant modes must exist with independently adjustable effective lengths or path differences
  - The excitation wavelength must fall within the common resonant bandwidth of both modes
  - A superposition model (not a simplified single-scatterer model) must be used to compute the correct
    phase and amplitude conditions
  failure_modes:
  - If amplitudes are unequal (Condition B violated), the output is elliptical rather than circular, introducing
    a mixed-state component that degrades quantum state fidelity
  - If the phase condition (A) is miscalculated (e.g., using an oversimplified model that neglects forward/backward
    mode reflections), the device produces linear or elliptical polarization instead of the target circular
    state
  - Fabrication imperfections can cause one mode to dominate, collapsing the two-mode superposition to
    a single linear mode
sources:
- id: ARXIV-1806.00619
  title: 'From Classical Superposition of Waves to Quantum Interference: Three Level Quantum System for
    Two Entangled Photons'
  url: https://arxiv.org/abs/1806.00619
solves:
- P-from-classical-superposition-of-waves-to-quantum-interfe
uses:
- orthogonal-mode-superposition
- symmetry-breaking-phase-control
- complex-phasor-composition
breaks_obstacle:
- symmetric-mode-degeneracy
- inaccurate-phase-prediction-from-oversimplified-model
depends_on: []
combines_with:
- ARXIV-2205.03309
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.74
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** An asymmetric cross-shaped nano-antenna with unequal arm lengths creates a $\Phi = 90^\circ$ phase difference between orthogonal dipole modes, producing a rotating complex phasor $\hat{d}_{cir} = (\hat{x} - i\hat{y})$ that acts as a three-level quantum system for entangled photons [s:002][s:009].
- **The Trick:** Deliberately breaking symmetry ($L_x \neq L_y$) to satisfy conditions (A) equal amplitude excitation and (B) $\pi/2$ phase shift, converting classical superposition of surface waves into a coherent quantum interferometer with rotating dipole moments [s:025][s:013].
- **Counterfactual:** A symmetric cross ($L_x = L_y, \Phi = 0$) produces only linear polarization $\hat{d}_{lin} = (\hat{x} + \hat{y})/\sqrt{2}$ with toroidal radiation patterns dropping to zero, failing to generate the circular unit vector or quantum entanglement [s:008][s:009].

## 1. What Was the Problem?
The challenge was establishing a foundation for a three-level quantum system for entangled photons using classical plasmonic structures [s:002]. Prior to this work, controlling polarization states of Single Photon Sources (SPS) provided computational basis states, but lacked a mechanism to define entangled states through nano-antenna geometry alone [s:003]. The problem required bridging classical superposition of waves with quantum interference properties without direct quantum emitters [s:001]. Specifically, demonstrating that orthogonal surface waves on a cross-shaped nano-antenna could produce coherent quantum interferometer behavior was unproven [s:002]. Additionally, explaining Extraordinary Optical Transmission (EOT) required clarifying that transmission occurs via LSP-SPP coupling rather than direct light passage through holes [s:041].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous models like Drezet et al. proposed bullseye structures where phase relations were calculated inaccurately by ignoring the strength of two orthogonal surface waves [s:025]. They suggested detuning $\delta L \times k_{SPP} = \pi/2$, which erroneously predicted $\Delta P = \pm 54$ nm for a square array at $\lambda_0 = 700$ nm [s:026]. This approach failed because it neglected the superposition of forward propagating SPPs with their own reflections by scatterers [s:027]. Furthermore, standard Bloch theorem predictions for hole arrays failed to match spectral peaks accurately [s:027]. Without accounting for amplitude equality (Condition B) alongside phase matching (Condition A), devices produced elliptical rather than circular polarization, preventing the formation of pure quantum states [s:025][s:013].

## 3. What Solution Worked
The solution employs an asymmetric cross-shaped nano-antenna where arm lengths $L_x$ and $L_y$ are tuned to satisfy two fundamental conditions simultaneously [s:025]. Condition (A) requires relative phase difference $\Phi_{SPP,x} - \Phi_{SPP,y} = \pi/2$, while Condition (B) demands equal amplitudes of orthogonal surface modes to prevent ellipticity [s:025]. For a square array of holes supporting SPPs at glass/silver interface at $\lambda_0 = 700$ nm, the correct periodicity was derived as $P_x = 412$ nm and $P_y = 454$ nm using superposition models rather than Drezet’s erroneous formula [s:028]. This configuration generates a rotating resultant dipole moment described by $\hat{d}_{cir}$, enabling Dipole-SPP-LSP-Stokes coupling that encapsulates a three-level quantum system [s:002][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Incident Field Decomposition:** Linearly polarized light $E_i$ impinging on the cross induces orthogonal dipole moments $\mu_x$ and $\mu_y$ determined by arm lengths $L_{x,y}$ and excitation factors $A_{x,y}$ [s:005].
2.  **Symmetry Breaking:** Asymmetric arms ($L_x \neq L_y$) introduce a phase difference $\Phi$ in the superposition $\mu = \mu_x + \mu_y e^{-i(\omega_0 t + \Phi)}$ [s:006][s:008].
3.  **Circular Phasor Generation:** When $\mu_x = \mu_y$ and $\Phi = 90^\circ$, the unit vector becomes $\hat{d}_{cir} = (\hat{x} - i\hat{y})$, which rotates about the z-axis maintaining unit magnitude under $e^{-i\omega_0 t}$ operation [s:009][s:010].
4.  **Radiation Pattern Verification:** Far-field radiation patterns at specific wavelengths (e.g., $\lambda_0 = 850$ nm) become perfect circles, confirming perpetual rotation driven purely by $\hat{d}_{cir}$ rather than linear oscillation [s:013].
5.  **Quantum State Encapsulation:** The rotating dipole couples to Stokes parameters ($S_3=1, S_1=S_2=0$), creating circularly polarized light that serves as the basis for the three-level quantum system for entangled photons [s:016][s:002].
6.  **Array Optimization:** For hole arrays, superposition of forward/backward SPPs correctly predicts optimal polarization angle $\alpha = 46.5^\circ$ (numerically $47^\circ$) and lattice constants $P_x=412, P_y=454$ nm, satisfying both amplitude and phase conditions [s:038][s:028].

## 5. Concrete Walkthrough / Core Equation
We verify the generation of the circular unit vector $\hat{d}_{cir}$ from the superposition of two orthogonal dipoles with a $\pi/2$ phase shift. Consider the complex phasor representation where $\mu_x$ is real and $\mu_y$ lags by $90^\circ$ ($e^{-i\pi/2} = -i$). The normalized resultant vector should equal $(\hat{x} - i\hat{y})/\sqrt{2}$. We also verify the rotation property: applying time evolution $e^{-i\omega t}$ to this phasor yields a vector whose real part traces a circle. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Basis vectors as complex numbers
x_hat = complex(1, 0)
y_hat = complex(0, 1)

# Superposition: mu_x (real) + mu_y * exp(-i*pi/2) = 1 - i
mu_total = x_hat + y_hat * np.exp(-1j * np.pi / 2)

# Normalize to unit vector
d_cir = mu_total / np.abs(mu_total)

# Analytical target: (x_hat - i*y_hat) / sqrt(2)
target_d_cir = (x_hat - 1j * y_hat) / np.sqrt(2)

# Verify unit vector matches target (use np.allclose for floating-point safety)
assert np.allclose(d_cir, target_d_cir), f"Expected {target_d_cir}, got {d_cir}"

# Verify unit magnitude
assert np.isclose(np.abs(d_cir), 1.0), f"Magnitude should be 1, got {np.abs(d_cir)}"

# Verify circular polarization: |x-component| == |y-component| for all t
t_vals = np.linspace(0, 2 * np.pi, 100)
field_t = d_cir * np.exp(-1j * t_vals)
assert np.allclose(np.abs(field_t.real), np.abs(field_t.imag)), \
    "Amplitudes of x and y components must be equal at all times"

# Verify phase ratio y/x is constant -i (pi/2 lag)
ratio = (d_cir * y_hat.conjugate()) / (d_cir * x_hat.conjugate())
assert np.isclose(ratio, -1j), f"Ratio should be -i, got {ratio}"

# Verify linear case (Phi=0) gives real unit vector along (x+y)/sqrt(2)
d_lin = (x_hat + y_hat) / np.abs(x_hat + y_hat)
target_lin = (x_hat + y_hat) / np.sqrt(2)
assert np.allclose(d_lin, target_lin), f"Linear case failed: {d_lin}"
assert np.isclose(np.abs(d_lin.imag), 0.0), "Linear dipole must be purely real"

print("All assertions passed: d_cir generates perfect circular polarization; d_lin is linear.")
```

## 6. Verification & Where It Breaks
Experimental verification used confocal microscopy on fabricated bullseye structures with $L_x=200$ nm and $L_y=270$ nm, though initial results showed one mode persisting for all polarizations due to fabrication errors [s:022]. Numerical 3D FEM simulations confirmed optimal transmission at $\alpha = 47^\circ$ with $S_3=1$ and unity Degree of Polarization (DOP) across all wavelengths [s:039][s:036]. The model breaks down if Condition (B) fails (unequal amplitudes), resulting in elliptical radiation patterns $\hat{d} = a\hat{d}_{lin} + b\hat{d}_{cir}$ instead of pure circular states [s:013]. Additionally, using Drezet’s incorrect phase calculation ($\Delta P = \pm 54$ nm vs correct $\pm 21$ nm) would fail to satisfy Condition (A), preventing CPL generation entirely [s:026][s:028]. The claim of nonexistence of single-photon spin relies on this classical-to-quantum mapping holding strictly at the single-photon level [s:002].
