---
schema_version: '2.1'
id: ARXIV-2210.10943
kind: solved_problem
title: Dissociation slowdown by collective optical response under strong coupling
  conditions
year: 2022
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: ce3700da431ed17251a0f5f48d7dad6b38903a42b1bec58df5d5f8638bcf24b2
one_sentence_insight: Driving molecules at polaritonic frequencies inside a cavity
  slows photodissociation because nuclear motion destroys the collective Rabi splitting,
  creating an effective barrier.
the_trick: Couple finite-difference time-domain Maxwell's equations self-consistently
  to ro-vibrationally resolved Schrödinger equations on Morse potential surfaces (bound
  ground, repulsive excited) inside a 1D metal-cavity geometry. This allows the collective
  optical response—including Rabi splitting and local field enhancement—to emerge
  from first principles and interact with dissociating nuclear wavepackets, revealing
  that decoherence from the polariton creates a local barrier on the effective nuclear
  potential.
counterfactual: Without the cavity, the average internuclear distance in the excited
  state increases linearly with pump frequency and is independent of molecular density—no
  dissociation slowdown occurs. Prior harmonic-oscillator models cannot describe bond-breaking
  at all, since a repulsive potential surface is required for dissociation.
enabling_conditions:
- Cavity tuned so its fundamental mode matches the maximum of the Franck-Condon distribution,
  confirming strong coupling with resolvable Rabi splitting
- Morse (anharmonic) potential surfaces used for both ground (bound) and excited (repulsive)
  electronic states, enabling dissociation dynamics
- Self-consistent feedback loop between macroscopic polarization and Maxwell's equations,
  allowing collective decoherence to modify the effective potential
- R-grid of at least 100 a.u. to avoid spurious wavepacket reflections over 500 fs
  simulation timescales
- Mean-field treatment valid when intermolecular interactions beyond collective polarization
  are negligible
problem_structure:
  objects: An ensemble of N diatomic molecules modeled as ro-vibrationally resolved
    quantum systems on Morse potential surfaces, coupled to a single-mode optical
    cavity described by Drude-metal parallel plates. The nuclear wavepacket on the
    repulsive excited surface and the collective photonic field (polariton modes)
    are the primary dynamical objects.
  unknown: The steady-state ensemble-averaged internuclear distance as a function
    of driving frequency, and whether driving at polaritonic frequencies accelerates
    or retards dissociation relative to the bare molecular transition.
  constraints: Molecules are confined to a slab at the cavity center; the cavity supports
    one fundamental mode at normal incidence; the mean-field approximation holds (no
    intermolecular correlations beyond collective polarization); the single-excitation
    subspace is assumed for the polariton manifold; the R-grid must be large enough
    to prevent boundary reflections.
  objective: Determine whether collective strong coupling modifies photodissociation
    rates and identify the mechanism by which polaritonic driving frequencies alter
    dissociation dynamics compared to bare-molecule behavior.
  regime: Strong light-matter coupling regime (Rabi splitting scales as g√N), finite
    molecular density, femtosecond-to-picosecond timescales, 1D nuclear coordinate
    with Morse potentials, room-temperature CW driving field at normal incidence.
  invariants: Total probability is conserved under unitary Schrödinger propagation;
    the cavity geometry and Drude dielectric function are fixed; the Franck-Condon
    overlap distribution is determined by the ground-state ro-vibrational wavefunction
    and the excited-state potential; in vacuum (no cavity), the average internuclear
    distance is linear in pump frequency and density-independent.
failed_attempts:
- approach: Tavis-Cummings Hamiltonian combined with Holstein polaron model using
    harmonic nuclear potentials
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The harmonic oscillator restriction on nuclear motion makes it fundamentally
    impossible to describe photodissociation, which requires a repulsive upper potential
    surface where the bond breaks. Harmonic potentials confine nuclei to bounded oscillations
    and cannot support the continuum of free-fragment states that define a reactive
    process.
  span: s:005
- approach: Single-exciton subspace restriction of the Tavis-Cummings model
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior work was limited to single-exciton dynamics, ignoring multi-excitation
    effects that become significant at finite field intensity. This restriction breaks
    down when the field is strong enough to populate higher exciton manifolds, and
    it also prevents capturing the full collective decoherence mechanism that arises
    as nuclear wavepackets move away from the Franck-Condon region.
  span: s:005
- approach: Assumed timescale separation between fast electronic-photonic dynamics
    and slower nuclear motion without rigorous verification
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The separation of timescales between electronic-photonic and nuclear
    dynamics was assumed but never rigorously tested in a full Maxwell-Schrödinger
    simulation with explicit ro-vibrational degrees of freedom. Without direct simulation,
    it is impossible to verify whether the collective polariton response adiabatically
    follows nuclear motion or whether non-adiabatic effects (such as the transient
    barrier) dominate the dissociation dynamics.
  span: s:006
operator_interface:
  requires:
  - An ensemble of two-level (or few-level) subsystems coupled to a shared resonant
    mode with collective coupling strength scaling as g*sqrt(N)
  - A dissociative (repulsive) potential surface accessible via external driving,
    with a bound ground-state potential
  - A cavity geometry supporting a well-defined mode frequency tunable to match the
    Franck-Condon maximum
  - Mean-field (no direct inter-subsystem interaction beyond the shared mode) approximation
    valid
  produces:
  - A transient effective potential barrier on the nuclear coordinate whose height
    scales with the lost collective coupling energy (proportional to sqrt(N))
  - Frequency-selective dissociation slowdown when driving at polaritonic rather than
    bare-transition frequencies
  - Self-consistent modification of the effective potential from collective optical
    response feedback
  conflicts_with:
  - When nuclear motion propagates far enough that all collective coherence is lost,
    the barrier vanishes and dynamics revert to bare-molecule behavior
  - When inter-subsystem interactions beyond mean-field polarization become significant,
    the self-consistent feedback model breaks down
  - When field intensity populates higher exciton manifolds beyond the single-excitation
    picture
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'A self-consistent feedback loop between a collective mode of an
    N-element ensemble and individual element dynamics creates a transient effective
    barrier that retards a driven escape process, with barrier height proportional
    to the collective coupling energy lost as elements decohere from the shared mode.

    '
  before_state: 'N coupled subsystems (each with internal degrees of freedom on a
    bound potential and a repulsive potential) driven by an external field at a frequency
    matching a collective eigenmode of the coupled system; the collective mode provides
    an energy splitting of order g*sqrt(N) above the bare subsystem transition.

    '
  obstacle: 'Prior models restricted internal dynamics to harmonic potentials (precluding
    escape/dissociation) and to single-excitation subspaces (ignoring multi-element
    collective effects), making it impossible to capture how collective coupling modifies
    reactive dynamics on anharmonic, dissociative surfaces.

    '
  transformation: 'Couple the macroscopic polarization of the ensemble self-consistently
    to the shared resonant field (solving field equations and subsystem Schrödinger
    equations iteratively), so that nuclear motion away from the initial configuration
    reduces the coherent collective coupling, which in turn modifies the effective
    potential experienced by each subsystem—creating a transient barrier whose height
    equals the lost collective energy.

    '
  invariant_exploited: 'The collective Rabi splitting scales as g*sqrt(N), so partial
    decoherence of a fraction f of subsystems reduces the effective splitting to g*sqrt(N(1-f)),
    producing a strictly positive barrier proportional to the energy deficit—this
    monotonic scaling with N is the invariant exploited to slow the escape process.

    '
  cost_paid: 'Full real-space grid propagation of ro-vibrationally resolved wavepackets
    coupled to finite-difference field equations; computational cost scales with spatial
    grid size (must exceed wavepacket spread over simulation time) and ensemble size
    N; mean-field approximation neglects direct inter-subsystem correlations.

    '
  preconditions:
  - Subsystems must share a single dominant collective mode with coupling strength
    g such that g*sqrt(N) exceeds the relevant spectral width
  - The repulsive potential must be accessible from the initial bound-state Franck-Condon
    region
  - The driving frequency must be tuned to a polaritonic eigenfrequency (not the bare
    transition) to activate the barrier mechanism
  - The simulation grid must be large enough to avoid spurious boundary reflections
    over the relevant timescale
  failure_modes:
  - Once subsystems propagate far enough that collective coherence is fully destroyed,
    the barrier vanishes and dynamics become indistinguishable from the uncoupled
    case
  - If direct inter-subsystem interactions (beyond the shared mode) are significant,
    the mean-field self-consistency assumption fails
  - At very high field intensities, multi-excitation manifolds become populated, invalidating
    the single-excitation collective picture
  - If the grid is too short relative to wavepacket spread, artificial reflections
    corrupt the dynamics
sources:
- id: ARXIV-2210.10943
  title: Dissociation slowdown by collective optical response under strong coupling
    conditions
  url: https://arxiv.org/abs/2210.10943
solves:
- P-dissociation-slowdown-by-collective-optical-response-und
uses:
- self_consistent_field_backreaction
- split_operator_wavepacket_propagation
- collective_mode_energy_barrier
breaks_obstacle:
- harmonic_potential_blocks_dissociation
- single_exciton_limit_misses_collective_dynamics
depends_on: []
combines_with:
- ARXIV-1810.03122
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.97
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
- **One-Sentence Insight:** When an ensemble of diatomic molecules is strongly coupled to an optical cavity, driving the system at its polaritonic frequencies (rather than the bare molecular transition frequency) significantly slows down photodissociation because nuclear motion away from the Franck-Condon region destroys the collective Rabi splitting, creating an effective local barrier on the nuclear potential surface [s:002][s:038].
- **The Trick:** Couple Maxwell's equations (finite-difference time-domain) to ro-vibrationally resolved Schrödinger equations for each molecule in a 1D metal-cavity geometry, allowing the collective optical response to self-consistently modify the effective potential experienced by dissociating nuclear wavepackets [s:006][s:017].
- **Counterfactual:** Without the cavity, the average internuclear distance in the excited state increases linearly with pump frequency and is independent of molecular density—no dissociation slowdown occurs [s:032].

## 1. What Was the Problem?
Photodissociation dynamics of molecules inside optical cavities under strong light-matter coupling had not been examined with full ro-vibrational resolution [s:002]. Prior theoretical treatments were restricted to the single-exciton subspace of the Tavis-Cummings model, valid only for weak fields, and used harmonic nuclear potentials that cannot describe reactive processes like bond breaking [s:005]. The question was whether the collective polaritonic coupling—which produces a Rabi splitting scaling as $g\sqrt{N}$—would survive nuclear motion on a dissociative surface, and whether driving at polaritonic frequencies would accelerate or retard dissociation [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing models combined the Tavis-Cummings Hamiltonian with a Holstein polaron model, restricting nuclear motion to harmonic oscillators [s:003][s:004]. This harmonic restriction makes it impossible to describe photodissociation, which requires a repulsive upper potential surface [s:005]. Furthermore, prior work was limited to single-exciton dynamics, ignoring multi-excitation effects that matter at finite field intensity [s:005]. The timescale separation between fast electronic-photonic dynamics and slower nuclear motion was assumed but never rigorously tested in a full Maxwell-Schrödinger simulation with explicit ro-vibrational degrees of freedom [s:005][s:006].

## 3. What Solution Worked
The authors built a semiclassical model coupling FDTD-solved Maxwell's equations to split-operator-propagated Schrödinger equations for ro-vibrationally resolved diatomic molecules on Morse potential surfaces (ground bound, excited repulsive) [s:006][s:017][s:021][s:022]. The cavity is modeled as two parallel gold plates described by a Drude dielectric function, with molecules placed as a slab at the center [s:018][s:020]. The macroscopic polarization from the mean-field molecular response feeds back into Maxwell's equations via the polarization current, creating a fully self-consistent light-matter dynamics [s:016][s:017][s:024]. This allows the collective optical response—including Rabi splitting and local field enhancement—to emerge self-consistently and interact with dissociating nuclear wavepackets [s:026][s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Molecules are initialized in the ground ro-vibrational state and driven by a continuous-wave (CW) field at normal incidence through one gold mirror [s:025][s:020].
2. The cavity is tuned so its fundamental mode matches the maximum of the Franck-Condon distribution, producing a Rabi splitting that confirms strong coupling [s:026][s:039].
3. When driven at the bare molecular transition frequency, the nuclear wavepacket on the repulsive excited surface develops a large wavefront early, reaching $R = 15$ a.u. within ~100 fs and peaking flux at ~180 fs [s:030].
4. When driven at polaritonic frequencies (lower or upper), the probability flux rise time is significantly longer—the dissociation is slowed [s:030][s:031].
5. The mechanism: nuclear motion away from the Franck-Condon region causes each excited molecule to decohere from the collective polariton, losing the $g\sqrt{N}$ Rabi splitting energy [s:036][s:037].
6. This loss of collectivity creates a local barrier on the effective nuclear potential—a local maximum for lower polariton excitation and a local minimum for upper polariton—retarding dissociation [s:038].
7. The effect is transient: once dissociation proceeds far enough that collectivity is fully lost, dynamics revert to bare-molecule behavior [s:002][s:038].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a simplified two-level collective model: $N$ molecules coupled to a cavity mode with coupling strength $g$. The Rabi splitting is $\Omega_R = 2g\sqrt{N}$. When nuclear motion on the dissociative surface causes a fraction $f$ of molecules to decohere from the collective mode, the effective remaining splitting scales as $\Omega_{\text{eff}} = 2g\sqrt{N(1-f)}$. The barrier height is proportional to the lost splitting energy $\Delta\Omega = \Omega_R - \Omega_{\text{eff}}$. We verify that $\Delta\Omega > 0$ for any $0 < f < 1$ and that it increases with $N$.

```python
# [d:toy_check]
import numpy as np

# Parameters
g = 0.1  # single-molecule coupling (arb. units)
N_values = [10, 50, 100, 500]
f = 0.3  # fraction of molecules that have decohered

for N in N_values:
    omega_R = 2 * g * np.sqrt(N)           # full collective Rabi splitting
    omega_eff = 2 * g * np.sqrt(N * (1 - f))  # reduced splitting after decoherence
    delta_omega = omega_R - omega_eff       # barrier height proxy

    # Barrier must be positive (slowing down dissociation)
    assert delta_omega > 0, f"Barrier should be positive for N={N}"

# Barrier grows with N (more collective energy to lose)
barriers = [2*g*np.sqrt(N) - 2*g*np.sqrt(N*(1-f)) for N in N_values]
assert all(barriers[i] < barriers[i+1] for i in range(len(barriers)-1)), \
    "Barrier should increase with N"

print("All checks passed: collective decoherence creates a positive barrier scaling with sqrt(N).")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The dissociation slowdown is verified by computing the ensemble-averaged internuclear distance $\bar{R}_e$ at steady state (450 fs) as a function of driving frequency: inside the cavity, $\bar{R}_e$ dips near polaritonic frequencies compared to the linear-in-frequency baseline seen in vacuum [s:032][s:042]. The effect strengthens with increasing molecular density [s:032][s:042]. However, the slowdown is transient—it vanishes once the wavepacket has propagated far enough that all collective coupling is lost [s:002][s:038]. The model breaks down if: (1) the R-grid is too short, causing spurious wavepacket reflections at the boundary (the authors verify 100 a.u. is safe for 500 fs simulations) [s:023][s:024]; (2) intermolecular interactions beyond the mean-field polarization are significant, which this model neglects [s:007]; or (3) the field is strong enough to populate higher exciton manifolds beyond the single-excitation picture [s:005].
