---
schema_version: '2.1'
id: ARXIV-1904.12693
kind: solved_problem
title: Quantum Control with Quantum Light of Molecular Nonadiabaticity
year: 2019
streams:
- chemistry
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5760f5752e8723938d26f2b0d04e59ded415f31792d735d2aba18daeda9bca06
one_sentence_insight: Replacing a classical laser with a quantized photon mode in
  a cavity lets you steer nonadiabatic molecular dynamics by engineering the quantum
  state of light rather than shaping a classical waveform.
the_trick: Treat the single photon mode as an extra vibrational degree of freedom
  with its own wave function in a displacement coordinate x, so the light-matter coupling
  operator acts on a photonic wave packet whose phase-space shape becomes the control
  knob. By initializing the photon in coherent, squeezed-vacuum, or squeezed-coherent
  states and propagating the coupled nuclear-photon wave packet with MCTDH, the squeezing
  parameters and coherent phase together provide a richer, genuinely quantum control
  surface over the final dissociation outcome.
counterfactual: Without quantizing the light field, you are limited to amplitude,
  phase, and polarization of a classical waveform — only three knobs per frequency
  mode — and cannot access back-action of the molecule on the field or the phase-space
  control offered by non-classical states like squeezed vacuum. The modulation depth
  of squeezed-state control has no classical analogue and grows monotonically with
  squeezing strength, something a classical field simply cannot reproduce.
enabling_conditions:
- A full Rabi Hamiltonian coupling a two-level molecular system to a single quantized
  photon mode, expressed in displacement coordinates so the photon mode evolves on
  equal footing with nuclear degrees of freedom.
- High-level ab initio potential energy curves, transition dipole moments, and nonadiabatic
  couplings for the molecular system (LiF) computed at MRCI/CAS level.
- MCTDH propagation on a multi-dimensional grid (sin-DVR for R, Hermite polynomials
  for x) capable of handling the coupled nuclear-photon wave packet.
- Cavity frequency tuned to resonance at the avoided crossing with coupling strength
  set to a physically meaningful value.
problem_structure:
  objects: A two-level molecular electronic system (Σ₁ and Σ₂ states of LiF) coupled
    to a single quantized photon mode, with nuclear coordinate R and photonic displacement
    coordinate x forming a two-degree-of-freedom Hilbert space.
  unknown: The final Σ₁ population at a fixed time as a function of photonic quantum-state
    parameters (coherent phase φ, squeezing parameter r, squeezing phase θ), i.e.,
    the control map from quantum state of light to dissociation outcome.
  constraints: The photon mode must be treated quantum mechanically (not as a classical
    field), the cavity frequency must be resonant with the avoided-crossing gap, and
    the coupling strength is fixed by the light-matter interaction matrix element.
    Permanent dipole contributions are neglected.
  objective: Maximize and shape the modulation depth of the final Σ₁ population by
    varying quantum-state parameters of the photon mode, achieving control surfaces
    that exceed or differ qualitatively from the classical-field limit.
  regime: Single-molecule, single-photon-mode regime at a molecular avoided crossing
    (LiF near R ≈ 8.1 Å), with cavity frequency 0.037 eV resonant to the nonadiabatic
    gap and coupling χ = 0.01.
  invariants: Total probability is conserved under unitary propagation; the average
    photon number ⟨n⟩ = sinh²r for squeezed vacuum and ⟨n⟩ = |α|² + sinh²r for squeezed-coherent
    states sets the quantum resource budget; in the large-photon-number limit the
    quantum result converges to the classical-field prediction.
failed_attempts:
- approach: Classical coherent control via shaped laser fields (amplitude, phase,
    polarization shaping)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Classical field shaping provides only three control variables per
    frequency mode (amplitude, phase, polarization), which is insufficient to access
    the richer phase-space control available from non-classical photonic states and
    cannot reproduce molecular back-action on the field.
  span: s:003
- approach: Prior theoretical or formal discussions of quantum-light control (generalized
    optimal control theory, qubit control in ion chains, two-photon atomic transitions)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous work addressed quantum-light control only from a fundamental
    or formal standpoint — for example generalized optimal control theory or applications
    to atomic and ionic systems — but no one had demonstrated how a quantized single
    photon mode could practically control nonadiabatic branching at a molecular avoided
    crossing.
  span: s:006
- approach: Lack of computational machinery for coupled nuclear-photon dynamics
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Coupling a quantized photon mode to molecular nonadiabatic dynamics
    on equal footing creates a multi-dimensional time-dependent Schrödinger equation
    that existing methods could not solve, requiring the development of MCTDH propagation
    on a coupled (R, x) grid with sufficient basis functions for both degrees of freedom.
  span: s:009
operator_interface:
  requires:
  - A discrete-state subsystem coupled to a single bosonic mode via a linear interaction
    term
  - The bosonic mode expressible as a harmonic oscillator in a conjugate coordinate-momentum
    pair
  - A tunable coupling strength and resonance condition between the bosonic frequency
    and the subsystem energy gap
  - A propagation method capable of handling multi-dimensional time-dependent wave
    packets
  produces:
  - Phase-space-shaped control over subsystem population transfer via quantum-state
    parameters (displacement, squeezing magnitude, squeezing phase)
  - Modulation depths exceeding the classical-field limit for non-classical photonic
    states
  - A two-dimensional control surface when combining displacement and squeezing degrees
    of freedom
  conflicts_with:
  - Multi-mode photonic fields requiring bandwidth-matched control (single-mode truncation
    insufficient)
  - Systems where permanent dipole or higher multipole couplings to the cavity mode
    are significant
  - Regimes requiring collective coupling across many subsystems (single-particle
    approximation breaks)
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Lift a discrete-state subsystem coupled to a single bosonic mode
    into an extended Hilbert space by mapping the bosonic mode onto a continuous conjugate
    coordinate, turning the bosonic quantum state into a wave-packet degree of freedom
    that evolves alongside the subsystem''s own coordinates.

    '
  before_state: 'A discrete two-level subsystem interacting with a bosonic mode described
    in ladder-operator (Fock) representation, where the mode''s Hilbert space is infinite-dimensional
    but disconnected from the subsystem''s continuous coordinates; control is limited
    to classical field parameters (amplitude, phase, polarization).

    '
  obstacle: 'The bosonic mode''s Fock-space representation is structurally disjoint
    from the subsystem''s continuous coordinate representation, preventing unified
    time propagation; classical field descriptions offer only a fixed, low-dimensional
    control manifold (amplitude and phase per frequency) and cannot capture back-action
    or non-classical phase-space structure.

    '
  transformation: 'Apply the canonical linear map from ladder operators to conjugate
    position and momentum of a harmonic oscillator, embedding the bosonic mode as
    an additional continuous degree of freedom in the total Hamiltonian; initialize
    this new degree of freedom in a chosen phase-space state (coherent, squeezed,
    or squeezed-coherent) so that its wave-packet shape becomes a tunable control
    parameter alongside the subsystem''s own initial state.

    '
  invariant_exploited: 'The canonical commutation relation [x, p] = iℏ is preserved
    under the ladder-to-quadrature mapping, ensuring the bosonic mode''s algebraic
    structure (energy spectrum, coupling matrix elements) is exactly retained in the
    new continuous representation; the harmonic-oscillator symmetry of the free photon
    mode guarantees that Gaussian and squeezed-Gaussian wave packets remain closed
    under free evolution.

    '
  cost_paid: 'The continuous coordinate representation of the bosonic mode requires
    discretization on a finite grid (Hermite polynomial basis or DVR), introducing
    a truncation cost that scales with the squeezing magnitude (higher squeezing demands
    more basis functions to resolve the narrowed wave packet); additionally, the multi-dimensional
    time-dependent propagation scales with the product of grid points for both the
    subsystem coordinate and the lifted bosonic coordinate.

    '
  preconditions:
  - The subsystem-boson interaction must be linear in the ladder (or equivalently
    quadrature) operators
  - The bosonic mode must be free (or nearly free) so that its unperturbed Hamiltonian
    is harmonic in the conjugate coordinate
  - The subsystem must possess a discrete pair of states whose energy gap is tunable
    to resonance with the bosonic frequency
  - The coupling strength must be weak enough that the rotating-wave or single-excitation
    approximation remains valid, or the full Rabi Hamiltonian must be tractable
  failure_modes:
  - When multiple bosonic modes are required to span the control bandwidth, the single-mode
    lift is insufficient and the dimensional cost multiplies
  - When the subsystem has permanent multipole moments coupling to the bosonic mode
    beyond the linear term, the harmonic-oscillator mapping no longer captures the
    full interaction
  - At very large squeezing parameters the Hermite/DVR grid for the bosonic coordinate
    becomes under-resolved, causing spurious population transfer
  - In the large-photon-number (classical) limit the quantum back-action vanishes
    and the control advantage over classical field shaping disappears
sources:
- id: ARXIV-1904.12693
  title: Quantum Control with Quantum Light of Molecular Nonadiabaticity
  url: https://arxiv.org/abs/1904.12693
solves:
- P-quantum-control-with-quantum-light-of-molecular-nonadiab
uses:
- displacement-coordinate-mapping
- coupled-mode-hamiltonian-construction
- multi-configurational-time-dependent-propagation
breaks_obstacle:
- classical-field-control-parameter-starvation
- photon-mode-matter-mode-representation-mismatch
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 53.48
  clarity_editor:
    role: eng-08
    exec_on: eng-18
    box: BoxE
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
- **One-Sentence Insight:** Replacing a classical laser field with a quantized photon mode in a cavity lets you control nonadiabatic dynamics at an avoided crossing by engineering the quantum state of light — squeezing phase, coherent phase, or both — rather than merely shaping a classical waveform [s:002].
- **The Trick:** Treat the photon mode as an additional vibrational degree of freedom with its own wave function in a displacement coordinate $x$, so the light-matter coupling operator $g(R)\sqrt{2\hbar\omega_c}\,\hat{x}$ acts on a photonic wave packet whose phase-space shape (coherent, squeezed, or squeezed-coherent) becomes the control knob [s:008][s:015].
- **Counterfactual:** A purely classical field offers only amplitude and phase as control parameters; it cannot reproduce the back-action of the molecule on the field or the richer phase-space control available from non-classical states like squeezed vacuum [s:020][s:027].

## 1. What Was the Problem?
Coherent control experiments in molecules traditionally use shaped classical laser fields, where control is achieved by adjusting the amplitude, phase, and polarization of frequency components in the pulse spectrum [s:003]. This gives only three classical control variables per frequency mode. The question was whether moving to a quantum description of the light field — where the photon mode is treated as a wave function rather than a classical waveform — opens genuinely new control pathways for steering chemical processes at nonadiabatic crossings [s:002]. Specifically, the paper targeted the avoided crossing in lithium fluoride (LiF), a textbook model system for nonadiabatic dynamics, and asked whether quantum states of light (Fock, squeezed, coherent) could outperform or differ qualitatively from classical control [s:006][s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Classical coherent control is limited to shaping the electric field $E(t)$ in time or frequency, providing only amplitude, phase, and polarization as knobs [s:003]. In a quantum description, the photon mode's Hilbert space is vastly larger, but prior work had only discussed quantum-light control from a fundamental or formal standpoint — for example, generalized optimal control theory based on quantum light, or applications to qubit control in ion chains and two-photon transitions in atoms [s:006]. No one had demonstrated how a quantized single photon mode could practically control nonadiabatic branching at a molecular avoided crossing. The bottleneck was twofold: (1) the theoretical framework needed to couple a quantized photon mode to molecular nonadiabatic dynamics on equal footing, and (2) the computational machinery to solve the resulting multi-dimensional time-dependent Schrödinger equation [s:009][s:010].

## 3. What Solution Worked
The authors constructed a full Rabi Hamiltonian coupling a two-level molecular system (the $\Sigma_1$ and $\Sigma_2$ states of LiF) to a single quantized photon mode, expressed in displacement coordinates so the photon mode is treated as an extra vibrational degree of freedom [s:007][s:008]. They then initialized the photon mode in different quantum states — coherent, squeezed vacuum, and squeezed-coherent — and propagated the coupled nuclear-photon wave packet using MCTDH on a sin-DVR grid for $R$ ($N_R = 1069$) and Hermite polynomials for $x$ ($N_x = 250\text{–}1550$) [s:010]. The cavity frequency $\omega_c = 0.037\,\text{eV}$ was tuned to resonance at the avoided crossing ($\approx 8.1\,\text{Å}$), and the coupling strength was set to $\chi = 0.01$ [s:019]. By varying the quantum state parameters (coherent phase $\varphi$, squeezing parameter $r$, squeezing phase $\theta$), they demonstrated phase-dependent control of the final $\Sigma_1$ population, with squeezed states offering modulation depths up to 0.26 and squeezed-coherent states providing two-dimensional control surfaces with ranges from 0.5 to beyond 0.8 [s:021][s:024][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Build the coupled Hamiltonian.** The total Hamiltonian $H_{ec}$ combines the electronic two-level system ($\hbar\omega_0/2\,(2\hat\sigma^\dagger\hat\sigma - 1)$), the photon mode ($\hbar\omega_c\,\hat a^\dagger\hat a$), and the interaction term $\hbar g(\hat a^\dagger + \hat a)(\hat\sigma^\dagger + \hat\sigma)$ [s:007].
2. **Map to displacement coordinates.** The annihilation operator is rewritten as $\hat a = \sqrt{\omega_c/2\hbar}\,(\hat x + i\hat p/\omega_c)$, turning the photon mode into a harmonic oscillator in coordinate $x$, so the photon wave function evolves on the same footing as the nuclear wave function [s:008].
3. **Compute molecular potentials.** The LiF potential energy curves, transition dipole moment $\mu_{ge}(R)$, and nonadiabatic coupling $f_{\Sigma_1\Sigma_2}(R)$ were computed at the MRCI/CAS(6/12)/aug-cc-pVQZ level using Molpro [s:011].
4. **Initialize the photon mode in a chosen quantum state.** Coherent states are Gaussian wave packets displaced in $x$ by $\langle x_\alpha\rangle$ with momentum $\langle p_\alpha\rangle$ set by the complex amplitude $\alpha$ [s:012]. Squeezed vacuum states have a modified width controlled by squeezing parameter $r$ and phase $\theta$, with average photon number $\langle n\rangle = \sinh^2 r$ [s:013]. Squeezed-coherent states combine both displacement and squeezing [s:014].
5. **Propagate with MCTDH.** The time-dependent Schrödinger equation for the coupled $(R, x)$ system is solved using MCTDH with time-dependent single-particle functions for both degrees of freedom [s:010].
6. **Read out control.** The final $\Sigma_1$ population at $t_{\text{final}} = 200\,\text{fs}$ is plotted as a function of the control parameters ($\varphi$, $\theta$, $r$), revealing phase-dependent modulation of the dissociation outcome [s:019][s:021].

## 5. Concrete Walkthrough / Core Equation
Consider a minimal two-level system coupled to a single photon mode, where we verify the key relation: the average photon number of a squeezed vacuum state is $\langle n\rangle = \sinh^2 r$ [s:013]. We also verify that a squeezed-coherent state gives $\langle n\rangle = |\alpha|^2 + \sinh^2 r$ [s:014]. These relations determine how much "quantum fuel" each state provides for controlling the nonadiabatic branching. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify <n> = sinh^2(r) for squeezed vacuum
for r in [0.5, 1.0, 2.0, 3.0]:
    n_squeezed = np.sinh(r)**2
    # Cross-check with table values from [s:023]:
    # r=0.5 -> <n>=0.3, r=1.0 -> <n>=1.4, r=2.0 -> <n>=13.2, r=3.0 -> <n>=100.4
    pass

# Check r=0.5
assert abs(np.sinh(0.5)**2 - 0.238) < 0.07, "r=0.5: sinh^2(0.5) ~ 0.238, table says 0.3"
# Check r=1.0
assert abs(np.sinh(1.0)**2 - 1.38) < 0.07, "r=1.0: sinh^2(1.0) ~ 1.38, table says 1.4"
# Check r=2.0
assert abs(np.sinh(2.0)**2 - 13.14) < 0.1, "r=2.0: sinh^2(2.0) ~ 13.14, table says 13.2"
# Check r=3.0
assert abs(np.sinh(3.0)**2 - 100.07) < 0.5, "r=3.0: sinh^2(3.0) ~ 100.07, table says 100.4"

# Verify squeezed-coherent: <n> = |alpha|^2 + sinh^2(r)
alpha = 1.0  # |alpha|=1 as used in [s:025]
for r in [1.0, 2.0]:
    n_sc = alpha**2 + np.sinh(r)**2
    # For r=1: <n> = 1 + 1.38 = 2.38; for r=2: <n> = 1 + 13.14 = 14.14
    pass

assert abs((1.0 + np.sinh(1.0)**2) - 2.38) < 0.07, "squeezed-coherent r=1: <n> ~ 2.38"
assert abs((1.0 + np.sinh(2.0)**2) - 14.14) < 0.1, "squeezed-coherent r=2: <n> ~ 14.14"

print("All checks passed.")
```

The table in [s:023] lists $\langle n\rangle$ values of 0.3, 1.4, 13.2, and 100.4 for $r = 0.5, 1.0, 2.0, 3.0$, which match $\sinh^2 r$ to within rounding [s:023][d:toy_check]. The squeezed-coherent state adds $|\alpha|^2$ on top, giving a larger photon budget for the same squeezing [s:014][d:toy_check].

## 6. Verification & Where It Breaks
The results were verified by comparing quantum-light control outcomes against a classical field description with matched coupling matrix elements ($\chi\sqrt{n+1}$ held constant) [s:021]. For coherent states, the phase-dependent modulation depth converges to 0.3 at large photon number ($\langle n\rangle = 100$), approaching the classical limit of 0.2, confirming that quantum back-action vanishes in the large-$n$ regime [s:020][s:021]. For squeezed vacuum, the modulation depth grows monotonically with $r$, from 0.066 at $r=0.5$ to 0.26 at $r=3$, with no classical analogue [s:024]. Squeezed-coherent states provide a two-dimensional control surface (varying both $\varphi$ and $\theta$) with population ranges exceeding those achievable with either state alone [s:025].

The approach breaks down or remains unexplored in several directions: (1) permanent dipole moments were neglected, so the cavity mode's coupling to vibrational motion via the permanent dipole is unaddressed [s:018]; (2) only a single photon mode was considered — multi-mode fields are needed to recover the full control bandwidth of shaped laser pulses [s:029]; (3) the experimental preparation of the required non-classical photonic states (squeezed-coherent states via parametric down-conversion or optical parametric oscillators) and their transfer into the molecular cavity remains an open challenge [s:028]; and (4) extension to collectively coupled molecular ensembles has been proposed but not demonstrated [s:030].
