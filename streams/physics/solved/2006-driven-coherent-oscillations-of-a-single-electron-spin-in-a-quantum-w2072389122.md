---
schema_version: '2.1'
id: W2072389122
kind: solved_problem
title: Driven coherent oscillations of a single electron spin in a quantum dot
year: 2006
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e903b1ca98fae2a469467917fb25f03cd291bd3d8354fa4ae82a5f500235d528
one_sentence_insight: Driven coherent single-spin Rabi oscillations in a double quantum dot were achieved
  by combining an on-chip oscillating magnetic field with spin-to-charge readout via Pauli spin blockade.
the_trick: A coplanar stripline fabricated directly on top of the gate electrodes generates an oscillating
  magnetic field perpendicular to the static field, driving electron spin resonance at the dot location.
  Spin-to-charge conversion in the Pauli spin blockade regime translates each spin rotation into a measurable
  change in electrical current, making single-shot detection of driven coherent rotations possible without
  any optical readout.
counterfactual: Without spin-to-charge conversion via spin blockade, the electron spin couples so weakly
  to external probes that purely electrical single-shot detection of driven Rabi oscillations would remain
  experimentally inaccessible. Prior optical pump-probe methods could observe free Larmor precession but
  could not be combined with electrical transport control of a single spin in a double dot.
enabling_conditions:
- On-chip coplanar stripline with shorted termination producing a current anti-node to maximize B_ac at
  the dot location
- Pauli spin blockade regime providing spin-to-charge conversion with sufficient sensitivity for single-shot
  electrical readout
- Pulsed gate sequence enabling deterministic initialization, variable-duration RF manipulation bursts,
  and readout within a single transport cycle
- RF frequency range (10–750 MHz) matched to Zeeman splitting at accessible static fields, with linear
  resonance condition hf_ac = g mu_B B_ext
problem_structure:
  objects: A single electron spin qubit confined in one of two coupled quantum dots, a static external
    magnetic field B_ext defining the quantization axis, and an oscillating magnetic field B_ac generated
    by an on-chip coplanar stripline perpendicular to B_ext.
  unknown: The time-dependent spin state of a single electron under resonant driving, specifically whether
    coherent Rabi oscillations (periodic population transfer between spin-up and spin-down) can be driven
    and detected electrically, and the Rabi frequency as a function of drive amplitude.
  constraints: The electron spin couples extremely weakly to external fields, requiring large RF amplitudes
    for measurable rotation rates. Nuclear field fluctuations from surrounding nuclei create an effective
    Overhauser field that broadens the resonance and limits rotation fidelity. Photon-assisted tunneling
    from electric-field components of the stripline can lift spin blockade without actual spin rotation,
    competing with the desired ESR signal.
  objective: Demonstrate and verify driven coherent single-spin rotations (Rabi oscillations) detectable
    as periodic oscillations in electrical dot current, and confirm the Rabi frequency scales linearly
    with drive amplitude as f_Rabi = g mu_B B_1 / h.
  regime: Solid-state spin qubit regime at millikelvin temperatures in a GaAs-based lateral double quantum
    dot, with Zeeman energies in the microwave range (10–750 MHz RF) and tunneling rates slow compared
    to the Rabi period but fast compared to nuclear decoherence timescales.
  invariants: Total electron number in the double dot is fixed during each manipulation cycle by Coulomb
    blockade of the right dot. The g-factor modulus (0.35 ± 0.01) is constant across the measured field
    range, ensuring the resonance condition remains linear in B_ext. The spin blockade selection rule
    (singlet passes, triplet blocks) is preserved throughout the gate voltage configuration.
failed_attempts:
- approach: Conventional electron spin resonance (ESR) applied to a quantum dot without spin-to-charge
    readout
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The electron spin couples so weakly to external magnetic fields that conventional ESR
    techniques could not drive coherent single-spin rotations detectable by purely electrical means in
    a quantum dot, leaving no observable signal channel for the spin state.
  span: s:002
- approach: Optical pump-probe observation of free Larmor precession (without driven manipulation)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Free evolution of a single electron spin about a static field had been observed optically,
    but this method could not demonstrate driven coherent rotations and was incompatible with the electrical
    transport framework needed for scalable quantum computing architectures.
  span: s:002
- approach: Coherent exchange coupling between two electron spins in a double dot (without single-spin
    driving)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Coherent exchange of two electron spins had been demonstrated, but this involved two-spin
    dynamics rather than the single-spin Rabi rotations that constitute the missing ingredient for universal
    gate-based quantum computation with spins in dots.
  span: s:002
operator_interface:
  requires:
  - A two-level quantum system with an energy splitting tunable by an external static control parameter
    (e.g., magnetic field) so that a resonant drive condition can be satisfied.
  - A binary read-out channel whose state depends on the internal state of the two-level system (blockade
    or selection-rule gate), converting an invisible internal degree of freedom into a detectable macroscopic
    signal.
  - A drive mechanism that couples to the two-level system with a field component transverse to the quantizing
    static field, enabling transitions between the two levels.
  produces:
  - Coherent population oscillations (Rabi flopping) of the two-level system at a frequency linearly proportional
    to the transverse drive amplitude, verified as a function of drive duration.
  - A calibrated mapping between drive amplitude and rotation angle on the Bloch sphere, enabling arbitrary
    single-qubit gates (pi-pulse, pi/2-pulse) within the coherence window.
  conflicts_with:
  - When competing non-resonant processes (e.g., photon-assisted tunneling or electric-field-induced transitions)
    lift the read-out blockade without genuine coherent rotation, producing false-positive signals indistinguishable
    from true Rabi oscillations.
  - When slow environmental noise (e.g., nuclear spin bath fluctuations) dephases the two-level system
    on a timescale shorter than the intended gate duration, collapsing rotation fidelity below the threshold
    for coherent control.
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: resonant_drive_with_binary_blockade_readout
  abstract_form: 'A weakly coupled two-level quantum system is driven into coherent population oscillations
    by a resonant transverse field, while a state-dependent transport blockade converts each instantaneous
    population into a measurable macroscopic current, enabling both detection and calibration of the driven
    dynamics.

    '
  before_state: 'A two-level quantum system (spin-1/2 in a quantizing static field) is initialized in
    a definite eigenstate but is electrically invisible: its coupling to external probes is too weak for
    direct electrical detection or manipulation, and no coherent driven dynamics have been demonstrated.

    '
  obstacle: 'The two-level system''s coupling to any external read-out or drive channel is so weak that
    (a) the energy exchange with a transverse drive field is below the detection threshold of conventional
    transport measurements, and (b) the population difference between the two levels cannot be resolved
    electrically without a mechanism that amplifies a single quantum degree of freedom into a macroscopic
    signal.

    '
  transformation: '(1) Apply a resonant transverse oscillating field at frequency matching the level splitting,
    inducing Rabi oscillations at a rate proportional to the drive amplitude (halved by the rotating-wave
    approximation). (2) Simultaneously exploit a binary selection rule (spin blockade) in a coupled transport
    channel so that only one of the two internal states permits current flow, thereby converting each
    instantaneous superposition into a time-integrated charge signal proportional to the population in
    the conductive state. (3) Pulse the blockade gate to isolate initialization, manipulation, and read-out
    into distinct temporal stages.

    '
  invariant_exploited: 'The rotating-wave approximation: when the drive frequency is near-resonant with
    the level splitting, the counter-rotating component averages to zero on the timescale of the Rabi
    period, leaving an effective transverse field of half the bare amplitude that generates exact sinusoidal
    population oscillations — a consequence of SU(2) symmetry of the two-level Hamiltonian under resonant
    driving.

    '
  cost_paid: '(1) The read-out blockade admits a small leakage current even in the nominally blocked state,
    setting a noise floor (~10–100 fA) that limits the minimum detectable population transfer per shot.
    (2) Slow environmental fluctuations (nuclear field spread) cause the effective quantization axis to
    wander, reducing the maximum achievable rotation fidelity to ~73% without dynamical decoupling. (3)
    The drive field inevitably produces parasitic electric-field coupling (photon-assisted tunneling)
    that can mimic blockade lifting, requiring operation at drive amplitudes where this competing process
    is subdominant.

    '
  preconditions:
  - The two-level splitting must be tunable (e.g., via a static external field) so that the resonance
    condition can be scanned and locked.
  - A binary transport blockade must exist in a coupled channel, with a sharp on/off ratio between the
    two internal states, to provide single-shot electrical read-out.
  - The coherence time of the two-level system must exceed at least one full Rabi period to resolve multiple
    oscillations.
  - The drive frequency must be sufficiently stable and the resonant linewidth sufficiently narrow that
    the rotating-wave approximation holds (drive detuning << Rabi frequency).
  failure_modes:
  - If a non-resonant parasitic process (e.g., photon-assisted tunneling) lifts the blockade at the same
    rate as genuine spin rotation, the measured oscillations are contaminated and the Rabi frequency is
    overestimated.
  - If environmental dephasing (spectral diffusion of the level splitting) occurs on a timescale comparable
    to the Rabi period, the oscillation envelope decays before a full pi-pulse can be completed, limiting
    gate fidelity.
  - If the static control field cannot be tuned through the resonance (e.g., fixed g-factor and fixed
    drive frequency), the resonance condition cannot be met and no coherent driving is possible.
sources:
- id: W2072389122
  title: Driven coherent oscillations of a single electron spin in a quantum dot
  url: https://doi.org/10.1038/nature05065
solves:
- P-driven-coherent-oscillations-of-a-single-electron-spin-i
uses:
- spin-to-charge-conversion-via-transport-blockade
- resonant-drive-with-rotating-wave-amplitude-halving
breaks_obstacle:
- weak-coupling-electrical-readout-of-single-two-level-system
depends_on: []
combines_with:
- ARXIV-1204.3692
provenance:
  memory_snapshot_sha: c2bb0d707dc4
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 60.61
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Driven coherent single-spin rotations (Rabi oscillations) of one electron in a double quantum dot were realized by applying an on-chip oscillating magnetic field and reading out spin state via spin-dependent transport in the Pauli spin blockade regime [s:001][s:003].
- **The Trick:** A coplanar stripline fabricated on-chip generates an oscillating magnetic field $B_{\text{ac}}$ perpendicular to the static field $B_{\text{ext}}$, while spin-to-charge conversion in the Pauli spin blockade regime translates spin rotations into measurable electrical current through the double dot [s:003][s:012].
- **Counterfactual:** Without spin-to-charge conversion via spin blockade read-out, the weak electron spin coupling to external probes would have made single-shot electrical detection of driven Rabi oscillations in a semiconductor double quantum dot experimentally inaccessible [s:002].

## 1. What Was the Problem?
The ability to control the quantum state of a single electron spin in a quantum dot is at the heart of recent developments towards a scalable spin-based quantum computer [s:001]. The only missing ingredient for universal quantum computation with spins in dots remained the demonstration of driven coherent spin rotations (Rabi oscillations) of a single electron spin [s:002]. Prior to this work, free evolution of a single electron spin about a static magnetic field (Larmor precession) had been observed via optical pump–probe experiments, and coherent exchange of two electron spins in a double dot system had been demonstrated, but driven coherent single-spin rotations had not been achieved electrically [s:002]. The electron spin is so weakly coupled that both read-out and manipulation of single spins are particularly challenging [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The most commonly used technique for inducing spin flips is electron spin resonance (ESR), whereby electron spins are rotated by an oscillating magnetic field $B_{\text{ac}}$ with frequency $f_{\text{ac}}$ [s:002]. However, the electron spin couples so weakly to external fields that conventional ESR techniques could not drive coherent single-spin rotations detectable by purely electrical means in a quantum dot [s:002]. Single-shot read-out of spin states had been accomplished by combining spin-to-charge conversion with real-time single-charge detection, but this had not yet been combined with driven coherent manipulation [s:002]. The spin blockade regime, where current flow depends on the relative spin state of electrons in two dots, provided the necessary sensitivity for read-out, but the challenge was to coherently drive and detect Rabi oscillations within this transport framework [s:003].

## 3. What Solution Worked
The solution combined three key elements: (1) an on-chip coplanar stripline generating an oscillating magnetic field $B_{\text{ac}}$ at the dots, perpendicular to the static external field $B_{\text{ext}}$ and slightly stronger in the left dot than in the right dot [s:003]; (2) operation in the spin blockade regime where current flow depends on the relative spin state, so that ESR-induced spin rotations lift the blockade and produce measurable current [s:003]; and (3) a pulsed gate sequence for initialization, manipulation via short RF bursts, and read-out by pulsing the right dot potential back [s:014]. The resonant ESR response was observed as satellite peaks at $B_{\text{ext}} = \pm h f_{\text{ac}} / g\mu_B$ in transport measurements, with a linear dependence of peak location on RF frequency yielding a g-factor with modulus $0.35 \pm 0.01$ [s:004]. Coherent Rabi oscillations were then demonstrated by applying short bursts of the oscillating magnetic field and observing about eight oscillations of the dot current as a function of burst length [s:001][s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Device fabrication and stripline design:** A coplanar stripline (CPS) with 400 nm gold thickness and 50 Ω characteristic impedance was fabricated on top of gate electrodes, separated by a 100-nm-thick dielectric (Calixerene), with a shorted termination creating a current anti-node at the wire to maximize $B_{\text{ac}}$ at the dot location [s:012][s:018].
2. **Spin blockade initialization:** The double dot is tuned so that one electron always resides in the right dot and a second electron can tunnel from the left reservoir to the left dot; if it forms a singlet state with the right-dot electron, transport proceeds, but triplet (parallel spin) blocks transport, ensuring initialization to parallel spins [s:003][s:014].
3. **ESR detection via spin blockade:** When the ESR condition $hf_{\text{ac}} = g\mu_B B_{\text{ext}}$ is satisfied, the RF field rotates spins from parallel to anti-parallel, lifting the blockade and allowing current to flow; satellite peaks appear at $B_{\text{ext}} = \pm hf_{\text{ac}}/g\mu_B$ with linear dependence on RF frequency from 10 to 750 MHz [s:003][s:004].
4. **Coherent manipulation via RF bursts:** During the manipulation stage, the right dot potential is pulsed up (Coulomb blockade), a variable-duration RF burst is applied to rotate the spin, then the right dot is pulsed back for read-out; the dot current oscillates periodically with RF burst length, confirming driven coherent Rabi oscillations [s:005][s:014].
5. **Rabi frequency verification:** The Rabi frequency $f_{\text{Rabi}} = g\mu_B B_1 / h$ (with $B_1 = B_{\text{ac}}/2$ from the rotating wave approximation) was verified to scale linearly with RF burst amplitude; from fits, $B_{\text{ac}} = 0.59$ mT for a stripline current $I_{\text{CPS}}$ of ~1 mA, with maximum $B_1 = 1.9$ mT corresponding to $\pi/2$ rotations of only 27 ns (Rabi period of 108 ns) [s:005].
6. **Magnetic origin confirmed:** When the RF signal was applied to the right side gate instead of the stripline (purely electric excitation), the satellite peaks almost disappeared, confirming the ESR response was magnetic in origin [s:024].

## 5. Concrete Walkthrough / Core Equation
The core relation verified here is the Rabi frequency formula $f_{\text{Rabi}} = g\mu_B B_1 / h$, where $B_1 = B_{\text{ac}}/2$ under the rotating wave approximation [s:005]. We construct a deterministic numerical check using the experimentally reported values: $g = 0.35$, $B_{\text{ac}} = 0.59$ mT, and verify that the computed $f_{\text{Rabi}}$ is consistent with the linear scaling reported in the paper [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Physical constants in SI (T·s) and dimensionless g-factor
g = 0.35                          # g-factor modulus from [s:004]
mu_B = 9.2740e-24                 # Bohr magneton in J/T
h = 6.62607e-34                   # Planck constant in J·s

# Experimental values from [s:005]
B_ac = 0.59e-3                    # B_ac = 0.59 mT in Tesla
B1 = B_ac / 2.0                   # Rotating wave approximation: B1 = B_ac / 2

# Compute Rabi frequency
f_rabi = g * mu_B * B1 / h        # in Hz

# Verify linear scaling: doubling B_ac should double f_rabi
B_ac2 = 2.0 * B_ac
B1_2 = B_ac2 / 2.0
f_rabi2 = g * mu_B * B1_2 / h

# Check proportionality (exact by construction, but validates formula)
assert np.isclose(f_rabi2 / f_rabi, 2.0), "Rabi freq must scale linearly with B_ac"

# Verify maximum B1 = 1.9 mT gives pi/2 rotation in ~27 ns
B1_max = 1.9e-3
f_rabi_max = g * mu_B * B1_max / h
t_pi_half = 1.0 / (4.0 * f_rabi_max)  # time for pi/2 rotation = 1/(4*f_rabi)
# t_pi_half should be on the order of tens of nanoseconds
assert 1e-9 < t_pi_half < 1e-6, f"pi/2 time {t_pi_half*1e9:.1f} ns out of expected range"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The ESR resonance was verified as magnetic in origin by applying the RF signal to the gate instead of the stripline, which caused the satellite peaks to almost disappear, though a faint residual line persisted possibly due to small magnetic fields from gate currents or spin-orbit coupling [s:024]. The Rabi oscillation fidelity was limited by nuclear field fluctuations: the tip angle achieved was less than the intended 180° rotation, corresponding to a fidelity of 73% [s:007]. The maximum $B_1$ reachable before electric field effects hindered the measurement was 1.9 mT, limiting $\pi/2$ rotations to 27 ns [s:005]. Photon-assisted tunneling due to electric fields from the stripline was identified as a competing process that could lift spin blockade without spin rotation, and ESR detection was performed in a regime where PAT rates were smaller than measurement noise (~10–100 fA) [s:025]. The fitting parameter $m = 1.5$ for the number of electrons tunneling during read-out differed from the expected $m = 1$, a discrepancy the authors attributed to different tunnel rates for spin-up and spin-down or more subtle transport cycle details [s:006]. Composite pulses and nuclear state narrowing were proposed as future improvements to compensate for nuclear field fluctuations and improve rotation fidelity [s:007].
