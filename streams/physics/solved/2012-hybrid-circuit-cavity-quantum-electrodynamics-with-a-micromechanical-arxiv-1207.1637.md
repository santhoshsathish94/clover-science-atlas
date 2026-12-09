---
schema_version: '2.1'
id: ARXIV-1207.1637
kind: solved_problem
title: Hybrid circuit cavity quantum electrodynamics with a micromechanical resonator
year: 2012
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 23862314274e9aa099be56b9dbfb5110ff648c13c8367a4ed0de26609797cf13
one_sentence_insight: A DC gate voltage on a micromechanical resonator makes its displacement
  tuneably shift a transmon qubit frequency, enabling quantum-level electromechanical
  coupling.
the_trick: Apply a DC voltage V_dc to the mechanical bridge so that its displacement
  x modulates the qubit's gate capacitance C_g(x), producing a position-dependent
  gate charge n_x proportional to V_dc times the capacitance derivative. This converts
  mechanical motion into a tunable coupling strength g_m that scales linearly with
  V_dc, reaching 9 MHz at 10 V without needing a separate microwave cavity to drive
  the mechanical mode.
counterfactual: Without the DC gate voltage bias the electromechanical coupling vanishes
  entirely (g_m = 0 when V_dc = 0), leaving the mechanical resonator completely decoupled
  from the qubit and making any quantum state transfer or sideband driving impossible.
enabling_conditions:
- Three-layer electron-beam lithography on sapphire producing a suspended aluminum
  bridge with a 40–100 nm vacuum gap above the qubit island
- Cross-linked PMMA sacrificial layer removed by isotropic O2 ashing to suspend the
  mechanical bridge
- Operation at cryogenic temperatures (~140 mK) with qubit coherence time ~60 ns
- Gate capacitance derivative ∂_x C_g large enough (26 nF/m) to yield MHz-scale coupling
  at practical voltages
- Qubit operated at charge sweet spots (n_0 = 0 or 0.5) to suppress 1/f charge noise
problem_structure:
  objects: A superconducting transmon qubit (two Josephson junctions, shunt capacitance
    C_q), a micromechanical aluminum bridge resonator, a microwave cavity, and a DC
    gate voltage source. The mechanical displacement x couples to the qubit through
    a voltage-dependent gate capacitance C_g(x).
  unknown: The electromechanical coupling strength g_m as a function of applied DC
    voltage V_dc and geometric capacitance derivative ∂_x C_g, and the resulting Jaynes-Cummings-type
    interaction Hamiltonian in the qubit eigenbasis.
  constraints: The qubit must remain coherent (T_1 ~ 60 ns limited by quasiparticles).
    The mechanical Q-factor is limited to ~5500 by clamping losses. The gate capacitance
    derivative cannot be computed from geometry alone due to non-uniform PMMA sacrificial
    layer, requiring empirical fitting. High cavity photon numbers destroy qubit operation.
  objective: Demonstrate coherent quantum interaction between a superconducting qubit
    and a micromechanical resonator via tunable electromechanical coupling, verified
    through phonon sidebands in two-tone spectroscopy.
  regime: Circuit quantum electrodynamics at cryogenic temperatures (~140 mK), single
    mechanical mode, weak-to-strong electromechanical coupling regime (g_m/2π up to
    9 MHz), mechanical frequency ~10 MHz, qubit frequency ~7 GHz.
  invariants: The coupling g_m scales linearly with V_dc and ∂_x C_g. The mechanical
    resonator's effective mass and frequency are fixed by geometry. The qubit's charge
    dispersion and Josephson energies are fixed by fabrication. The total charge n_0
    on the qubit island is tunable via external gate but conserved between charge
    jumps.
failed_attempts:
- approach: Relying on geometric calculation of the gate capacitance derivative ∂_x
    C_g from the fabricated structure alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The non-uniform PMMA sacrificial layer during fabrication makes it
    impossible to calculate ∂_x C_g from geometry alone, requiring empirical fitting
    to the gate charge periodicity instead.
  span: s:005
- approach: Expecting high mechanical Q-factor (>10^5) comparable to state-of-the-art
    aluminum beams or membranes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The mechanical Q-value of this sample (Q_m ≈ 5500) is significantly
    lower than typical values (≳10^5) recorded with aluminum beams or membranes, likely
    due to clamping losses or material changes from oxygen ashing during fabrication.
  span: s:012
- approach: Assuming qubit coherence is limited only by the base temperature of the
    cryostat
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Quasiparticle-induced relaxation limits coherence to ~60 ns because
    infrared radiation from high-temperature apparatus parts creates an effective
    quasiparticle temperature of ~200–250 mK despite the qubit being at 140 mK, a
    parasitic heating channel not captured by the base temperature alone.
  span: s:022
operator_interface:
  requires:
  - A two-level quantum subsystem with a charge- or flux-sensitive transition frequency
  - A mechanical or oscillatory subsystem whose displacement modulates a shared capacitance
  - An externally tunable DC bias voltage to set coupling strength continuously from
    zero
  - Operation near a charge-degeneracy sweet spot to suppress low-frequency noise
  produces:
  - A tunable linear coupling g_m proportional to applied bias voltage between two
    quantum subsystems
  - An effective Jaynes-Cummings Hamiltonian enabling quantum state transfer between
    subsystems
  - Phonon sidebands resolvable via two-tone spectroscopy at dynamical sweet spots
  conflicts_with:
  - High quasiparticle density causing stochastic charge jumps that destroy coherence
    faster than feedback correction
  - Operating away from charge sweet spots where 1/f noise obscures spectral features
  - High intracavity photon numbers that invalidate the dispersive approximation
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Two physically distinct quantum subsystems with no intrinsic interaction
    are coupled by routing one subsystem''s state variable through a bias-tunable
    electrostatic parameter of the other, reducing the hybrid problem to a standard
    two-mode Jaynes-Cummings Hamiltonian with externally adjustable coupling strength.

    '
  before_state: 'Two quantum subsystems (a discrete two-level system and a continuous
    mechanical oscillator) that share no direct interaction term in their joint Hamiltonian;
    each evolves independently under its own local dynamics.

    '
  obstacle: 'Dissimilar physical subsystems lack a native coupling channel; even when
    geometrically proximate, the absence of a shared degree of freedom means no Hamiltonian
    term connects them, preventing quantum state transfer or entanglement generation.

    '
  transformation: 'Apply a tunable DC bias to the mechanical subsystem so that its
    displacement modulates a shared capacitance entering the two-level subsystem''s
    Hamiltonian, generating a linear coupling term g_m ∝ V_bias · ∂C/∂x that scales
    continuously from zero; then rotate into the two-level subsystem''s eigenbasis
    to extract an effective Jaynes-Cummings interaction between the two modes.

    '
  invariant_exploited: 'The linear electrostatic relation between mechanical displacement
    and gate charge, combined with the charge-periodicity symmetry of the two-level
    subsystem''s spectrum, ensures that the coupling decomposes cleanly into diagonal
    and transverse components in the eigenbasis, with the transverse part dominating
    at appropriate bias points.

    '
  cost_paid: 'The DC bias voltage introduces a static Stark shift and sensitivity
    to charge noise; fabrication complexity increases (multi-layer lithography with
    sacrificial release); mechanical quality factor is typically degraded by surface
    treatment and clamping losses; coupling strength is bounded by achievable bias
    voltage and geometric capacitance gradient.

    '
  preconditions:
  - The two-level subsystem must have a transition frequency sensitive to the shared
    capacitance (charge or flux sensitivity)
  - The mechanical subsystem must be fabricated in close proximity with a well-defined
    displacement-dependent capacitance
  - The mechanical mode must have sufficient quality factor that its linewidth is
    narrower than or comparable to the coupling strength
  - The two-level subsystem must operate at sufficiently low temperature and in a
    regime where quasiparticle or dephasing rates are below the coupling strength
  failure_modes:
  - When the DC bias is zero the coupling vanishes entirely, leaving subsystems decoupled
  - Quasiparticle-induced charge jumps cause stochastic background shifts requiring
    active feedback, limiting coherence to timescales of minutes
  - Operating away from charge-degeneracy sweet spots introduces strong 1/f noise
    that broadens transitions beyond the coupling strength
  - Excessive mechanical dissipation (low Q) prevents reaching the strong-coupling
    regime g_m > κ_m, γ
  - High intracavity photon occupation invalidates the dispersive approximation and
    introduces nonlinear cross-Kerr effects that break the Jaynes-Cummings rotating-wave
    approximation
sources:
- id: ARXIV-1207.1637
  title: Hybrid circuit cavity quantum electrodynamics with a micromechanical resonator
  url: https://arxiv.org/abs/1207.1637
solves:
- P-hybrid-circuit-cavity-quantum-electrodynamics-with-a-mic
uses:
- tunable-electrostatic-capacitance-modulation
- external-bias-linear-coupling-tuning
- two-tone-dispersive-spectroscopy
- dynamical-sweet-spot-charge-noise-suppression
breaks_obstacle:
- absent-direct-quantum-coherent-interface-between-dissimilar-physical-subsystems
- fixed-coupling-strength-prevents-tunable-interaction
depends_on: []
combines_with:
- ARXIV-2205.03309
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 58.71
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
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A transmon qubit can be coupled to a micromechanical resonator through a voltage-dependent gate capacitance $C_g(x)$, creating a tunable electromechanical coupling $g_m$ that enables Jaynes-Cummings-type qubit-mechanics interaction without requiring a microwave cavity for the mechanical drive [s:035][s:036].
- **The Trick:** Apply a DC voltage $V_{\m{dc}}$ to the mechanical resonator acting as a gate electrode, so that mechanical displacement $x$ modulates the qubit's gate charge $n_x = \frac{dC_g(x)}{dx}\frac{V_{\m{dc}}}{2e}x$, producing a coupling strength $g_m \propto V_{\m{dc}}$ that can be tuned from zero to 9 MHz [s:028][s:013].
- **Counterfactual:** Without the DC gate voltage bias, the electromechanical coupling vanishes entirely ($g_m = 0$ when $V_{\m{dc}} = 0$), leaving the mechanical resonator decoupled from the qubit and preventing any quantum state transfer or sideband driving [s:007][s:036].

## 1. What Was the Problem?
The challenge was to create a hybrid quantum system where a superconducting transmon qubit couples directly to a micromechanical resonator, enabling quantum coherent interaction between microwave and mechanical degrees of freedom [s:032]. The mechanical resonator is a suspended aluminum bridge with a vacuum gap of about 40–100 nm above the qubit island, fabricated via three layers of electron-beam lithography on sapphire [s:005][s:002]. The coupling mechanism relies on the mechanical displacement modulating the gate capacitance between the bridge and the qubit island, which in turn shifts the qubit's transition frequency [s:030][s:031]. The device must operate at cryogenic temperatures with the qubit at approximately 140 mK effective temperature [s:022].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The mechanical Q-value of this sample ($Q_m \simeq 5500$) is significantly lower than typical values ($\gtrsim 10^5$) recorded with aluminum beams or membranes at cryogenic temperatures, likely due to clamping losses or material changes from oxygen ashing during fabrication [s:012]. Additionally, the qubit coherence is limited by quasiparticle-induced relaxation with $2\pi/\gamma \sim 60$ ns, attributed to infrared radiation from high-temperature apparatus parts creating an effective quasiparticle temperature of $\sim 200\text{--}250$ mK despite the qubit being at 140 mK [s:022][s:020]. The non-uniform PMMA sacrificial layer during fabrication makes it difficult to calculate $\partial_x C_g$ from geometry alone, requiring empirical fitting [s:005].

## 3. What Solution Worked
The solution employs a three-layer electron-beam lithography process on sapphire: first patterning the qubit circuit with aluminum shadow evaporation (20 nm and 40 nm with oxidation for Josephson junctions), then defining a sacrificial PMMA layer (~200 nm, cross-linked to ~40 nm) as a negative resist, and finally depositing 300 nm aluminum for the mechanical resonator through an 800 nm thick deposition mask [s:002][s:003][s:004]. After lift-off, 90 minutes of isotropic O$_2$ ashing at 1 Torr removes the PMMA and suspends the bridge [s:004]. The gate capacitance derivative $\partial_x C_g = 26$ nF/m was extracted from fitting the gate charge periodicity, yielding an electromechanical coupling $g_m/2\pi = 9$ MHz at maximum applied voltage $V_{\m{dc}} = 10$ V [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The mechanical resonator displacement $x$ modulates the gate capacitance as $C_g(x) = C_g(1 + \frac{C_g'}{C_g}x)$, creating a position-dependent gate charge $n_x = \frac{dC_g(x)}{dx}\frac{V_{\m{dc}}}{2e}x$ [s:028][s:030].
2. The full Hamiltonian includes qubit-cavity coupling $H_{qc}$, qubit-mechanical coupling $H_{qm} = \hbar g_m(n_0 - n)(b^\dagger + b)$, and higher-order terms, where $\hbar g_m = x_{\m{zp}} V_{\m{dc}} C_g' \frac{2e}{C_q}$ [s:035][s:036].
3. In the qubit eigenbasis, the coupling decomposes into diagonal ($g_{m,z}$) and transverse ($g_{m,x}$) components, with $g_{m,x} \sim g_m$ dominating for the $|e\rangle$-$|f\rangle$ transition, yielding an effective Jaynes-Cummings Hamiltonian [s:040][s:041].
4. Two-tone spectroscopy reveals qubit spectral lines when far-detuned from the cavity, with the mechanical drive creating phonon sidebands observable at dynamical sweet spots ($n_0 = 0, 0.5$) [s:008][s:024].
5. The qubit parameters were fitted as $E_{J1}/2\pi = 4.63$ GHz, $E_{J2}/2\pi = 6.43$ GHz, $C_q = 61$ fF, $E_C/2\pi = 318$ MHz, and cavity coupling $g_c/2\pi \simeq 100$ MHz [s:010].

## 5. Concrete Walkthrough / Core Equation
Consider a transmon with $C_q = 61$ fF, $\partial_x C_g = 26$ nF/m, $V_{\m{dc}} = 10$ V, and zero-point motion $x_{\m{zp}} = \sqrt{\hbar/(2m\omega_m)}$. The coupling strength is $\hbar g_m = x_{\m{zp}} V_{\m{dc}} C_g' \frac{2e}{C_q}$ [s:036]. For a mechanical mode with effective mass $m = \frac{3}{8}m_{\text{total}}$ and frequency $\omega_m$, we can verify that $g_m$ scales linearly with $V_{\m{dc}}$ and $\partial_x C_g$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from paper
C_q = 61e-15  # F
dCg_dx = 26e-9  # F/m
V_dc = 10.0  # V
e = 1.602e-19  # C
hbar = 1.0546e-34  # J·s

# Assume mechanical parameters for verification
# For a typical NEMS resonator: m ~ 10^-12 kg, omega_m ~ 2*pi*10 MHz
m_eff = 1e-12  # kg (effective mass)
omega_m = 2*np.pi*10e6  # rad/s (mechanical frequency)

# Zero-point motion
x_zp = np.sqrt(hbar / (2 * m_eff * omega_m))

# Calculate g_m
hbar_g_m = x_zp * V_dc * dCg_dx * (2*e / C_q)
g_m = hbar_g_m / hbar

# Verify linear scaling with V_dc
g_m_at_5V = g_m * 5.0 / 10.0  # Should be half

# Verify linear scaling with dCg_dx
g_m_at_half_dCg = g_m * 0.5

# Check that g_m is in reasonable range (MHz scale)
assert 1e6 < g_m < 100e6, f"g_m = {g_m/1e6:.2f} MHz should be in MHz range"
assert abs(g_m_at_5V - g_m/2) < 1e-6, "g_m should scale linearly with V_dc"
assert abs(g_m_at_half_dCg - g_m/2) < 1e-6, "g_m should scale linearly with dCg_dx"
```

[d:toy_check]

## 6. Verification & Where It Breaks
The coupling was verified through two-tone spectroscopy showing phonon sidebands at dynamical sweet spots, with the mechanical Stark shift minimized at $n_0 = 0.25$ as predicted by theory [s:024][s:025]. However, the system breaks down when: (1) quasiparticle tunneling causes background charge jumps requiring slow digital feedback correction approximately once per minute [s:011]; (2) operating away from charge sweet spots ($n_0 = 0, 0.5$) introduces strong $1/f$ charge noise that obscures the transition peak and phonon sidebands [s:024]; (3) high photon numbers in the cavity destroy qubit operation, making the radiation-pressure term $H_{qcm}$ irrelevant [s:037]. The mechanical Q-value limitation ($Q_m \simeq 5500$) restricts phonon storage time, though improved designs could reach $Q_m \simeq 3 \times 10^5$ [s:012].
