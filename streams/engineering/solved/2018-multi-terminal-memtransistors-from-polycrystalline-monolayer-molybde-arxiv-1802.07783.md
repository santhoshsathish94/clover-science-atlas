---
schema_version: '2.1'
id: ARXIV-1802.07783
kind: solved_problem
title: Multi-terminal memtransistors from polycrystalline monolayer molybdenum disulfide
year: 2018
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1410b3edb0ad99f4ef69754ff96ff996af5b8603f6d6a1e6f5da298a0b72da89
one_sentence_insight: Voltage-driven defect migration in polycrystalline monolayer MoS₂ dynamically shifts
  Schottky barrier heights at contacts, merging memristor and transistor into one multi-terminal device.
the_trick: Polycrystalline monolayer MoS₂ naturally forms Schottky barriers at its metal contacts, so
  applying voltage pulses drives charged defects (sulfur vacancies) to migrate near the source and drain,
  shifting the flat-band voltage from +2 V to −8 V and lowering the barrier height from 125 meV to 80
  meV. A gate electrode independently tunes the switching ratio from 300 down to 8, giving a third terminal
  that modulates resistance between any pair of electrodes without destroying the memristive state.
counterfactual: Without the gate terminal the device collapses into a conventional two-terminal memristor,
  losing the ability to perform heterosynaptic plasticity or gate-tunable conductance modulation between
  arbitrary electrode pairs. Without the defect-migration mechanism (e.g., relying on filament formation
  instead), the device would require electroforming and suffer irreversible Joule-heating breakdown, destroying
  endurance and multi-bit storage.
enabling_conditions:
- Polycrystalline monolayer MoS₂ with 3–5 μm average grain size grown by CVD, providing a 2D planar channel
  with native Schottky barriers at metal contacts.
- Defect (sulfur vacancy) migration under electric field rather than conductive filament formation, enabling
  reversible bipolar switching without electroforming.
- Gate electrode capacitively coupled to the channel, allowing independent modulation of switching ratio
  and barrier heights.
- Schottky-barrier-dominated transport (not bulk-channel-limited), so that barrier-height changes directly
  control device conductance.
problem_structure:
  objects: A two-dimensional polycrystalline semiconductor channel (monolayer MoS₂) with metallic source,
    drain, and gate electrodes, plus optional floating side electrodes. The physical state variable is
    the spatial distribution of charged defects (sulfur vacancies) near each contact, which determines
    local Schottky barrier height and flat-band voltage.
  unknown: The map from applied voltage-pulse history and gate voltage to the device conductance between
    any chosen pair of electrodes, mediated by defect position w(t) and the resulting barrier height Φb(w).
  constraints: Current transport is dominated by thermionic emission over Schottky barriers at source
    and drain, not by bulk channel resistance. Defect motion is field-driven and non-linear (dopant kinetics
    with a window-function exponent). The device must operate reversibly over many cycles without irreversible
    dielectric breakdown.
  objective: Achieve reversible, multi-bit, gate-tunable resistive switching with high switching ratios
    (>10²), long endurance (hundreds of cycles), and multi-terminal neuromorphic functionality (heterosynaptic
    plasticity, spike-timing-dependent plasticity).
  regime: Room-temperature, thin-film (monolayer) 2D semiconductor regime where Schottky barriers at metal–semiconductor
    interfaces dominate transport, and grain-boundary density in CVD films introduces spatial inhomogeneity
    in switching statistics.
  invariants: The total number of mobile defects near a contact is conserved during a switching cycle
    (defects redistribute, not annihilate). The Schottky barrier topology (forward-biased source, reverse-biased
    drain) is preserved. The gate voltage modulates but does not eliminate the memristive switching mechanism.
failed_attempts:
- approach: Filament-based resistive switching (conductive bridge formation in oxide or solid electrolyte)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Filament formation requires an irreversible electroforming step and suffers from Joule-heating-driven
    breakdown, which limits endurance and prevents reliable multi-bit storage within a single device.
  span: s:004
- approach: Three-terminal Widrow-Hoff memistor and field-effect transistors with nanoionic or floating
    gates
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior multi-terminal devices either lacked memristive switching entirely within the transistor
    channel or could not provide gate-tunable conductance between arbitrary electrode pairs, failing to
    achieve the seamless integration of resistive switching and transistor gating needed for complex neuromorphic
    operations.
  span: s:002
operator_interface:
  requires:
  - A planar thin-film channel with rectifying contacts forming tunable potential barriers at each terminal
  - At least three electrodes (two drive, one or more gate/modulatory) to enable independent conductance
    modulation between arbitrary electrode pairs
  - Applied voltage pulses of sufficient amplitude to drive defect migration near contacts without irreversible
    dielectric breakdown
  produces:
  - Gate-tunable, non-volatile, multi-bit conductance states between any designated pair of terminals
    in a single planar device
  - Spike-timing-dependent plasticity with programmable time constants emulating synaptic learning rules
  conflicts_with:
  - Bias voltages exceeding the irreversible breakdown threshold cause permanent device failure via electromigration
    and light emission
  - Films with extreme spatial inhomogeneity in grain structure yield log-normally distributed switching
    ratios with high variance, degrading uniformity
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: bias_driven_interfacial_defect_modulation
  abstract_form: 'Applied electric fields drive mobile defects toward or away from rectifying interfaces,
    monotonically shifting interfacial potential barrier heights and thereby switching the system between
    distinct conductance states whose ratio is independently tunable by a third control terminal.

    '
  before_state: 'A planar multi-terminal system with rectifying contacts exhibiting a fixed, high interfacial
    barrier height and a single stable conductance state per electrode pair.

    '
  obstacle: 'Reversible multi-state conductance switching requires a mechanism that does not depend on
    irreversible structural breakdown (e.g., filament formation), yet must remain compatible with a gate
    terminal that independently modulates switching amplitude without destroying the stored state.

    '
  transformation: 'Voltage pulses applied across a subset of terminals induce directed defect migration
    near rectifying contacts, dynamically reducing or restoring the interfacial barrier height (e.g.,
    from 125 meV to 80 meV) and shifting flat-band voltage (e.g., from +2 V to −8 V), while a gate electrode
    independently scales the conductance ratio between any two non-driven terminals.

    '
  invariant_exploited: 'The Schottky barrier height depends monotonically on defect position w through
    the electrostatic band-bending relation Φb(w), enabling deterministic, reversible barrier modulation
    by controlling w via drift under the applied field.

    '
  cost_paid: 'Finite endurance (demonstrated over 475 cycles before degradation); device-to-device variability
    in switching ratio following a log-normal distribution (mean 1.96, variance 0.54 in log ratio) due
    to spatial inhomogeneity in the polycrystalline film; hard upper bound on bias voltage beyond which
    irreversible breakdown occurs.

    '
  preconditions:
  - A thin-film planar channel with rectifying metal–semiconductor contacts forming tunable Schottky barriers
  - Mobile charged defects present near contacts that can be driven by electric fields without permanent
    lattice disruption at moderate bias
  - At least three electrodes to decouple gate modulation from drive-path switching
  failure_modes:
  - Excessive bias voltage causes irreversible electromigration and permanent device destruction rather
    than reversible switching
  - High spatial inhomogeneity in film microstructure produces unacceptably large variance in switching
    ratios across devices
  - Absence of a gate terminal collapses the device to a conventional two-terminal memristor, eliminating
    multi-terminal neuromorphic functionality
sources:
- id: ARXIV-1802.07783
  title: Multi-terminal memtransistors from polycrystalline monolayer molybdenum disulfide
  url: https://doi.org/10.1038/nature25747
solves:
- P-multi-terminal-memtransistors-from-polycrystalline-monol
uses:
- thin-dielectric-gated-contact-engineering
breaks_obstacle:
- filamentary-switching-irreversibility
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 8ec7726d4122
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 66.75
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Bias-induced defect motion in polycrystalline monolayer MoS₂ dynamically varies Schottky barrier heights at source and drain contacts, enabling gate-tunable resistive switching that merges memristor and transistor functionality into a single multi-terminal device. [s:003]
- **The Trick:** Using a 2D planar MoS₂ channel with metal contacts that form Schottky barriers, voltage pulses drive defect migration near contacts, shifting flat-band voltage from 2 V (HRS) to −8 V (LRS) and barrier height from 125 meV to 80 meV, while the gate electrode independently tunes the switching ratio from 300 down to 8. [s:006]
- **Counterfactual:** Without the gate terminal, the device reverts to a conventional 2-terminal memristor incapable of heterosynaptic plasticity or gate-tunable conductance modulation between arbitrary electrode pairs. [s:003]

## 1. What Was the Problem?
Two-terminal memristors demonstrated basic neural functions but cannot perform complex operations like heterosynaptic plasticity because synapses in the human brain outnumber neurons by more than a factor of 1000, requiring multi-terminal devices. [s:002] Previous attempts to build multi-terminal memristive devices included the 3-terminal Widrow-Hoff memistor and field-effect transistors with nanoionic or floating gates, but none achieved memristive switching within the transistor itself. [s:002] The challenge was to seamlessly integrate resistive switching with transistor gating in a scalable platform that supports gate-tunable, multi-terminal neuromorphic functionality with high endurance and long-term retention. [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Filament-based resistive switching requires an electroforming process and suffers from irreversible breakdown via Joule heating, limiting endurance and multi-bit storage. [s:004] Prior multi-terminal devices either lacked memristive switching entirely in the transistor channel or could not provide gate-tunable conductance between arbitrary electrode pairs. [s:002] The bottleneck was finding a material system where defect motion—not filament formation—drives reversible resistance switching, and where a gate electrode can dynamically modulate the switching ratio and barrier heights without destroying the memristive state. [s:006]

## 3. What Solution Worked
Polycrystalline monolayer MoS₂ films with 3–5 μm average grain size, grown by chemical vapor deposition, were patterned into multi-terminal devices with floating side electrodes. [s:003] The MoS₂ memtransistor exhibits bipolar resistive switching with switching ratios exceeding 10², gate-tunable from 300 to 8 by varying VG from 50 to −50 V, without requiring electroforming. [s:004] Devices demonstrate 475 consecutive sweep cycles of endurance and projected retention on the order of years. [s:014] In 6-terminal configurations, conductance between any pair of floating electrodes is varied by ~10× by applying voltage pulses to modulatory terminals, enabling heterosynaptic plasticity unachievable with 2-terminal memristors. [s:003]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. CVD-grown polycrystalline monolayer MoS₂ forms Schottky barriers at metal contacts, with reverse-biased diodes at source (forward bias) and drain (reverse bias) dominating current transport. [s:006]
2. Electrostatic force microscopy reveals band-bending near source and drain electrodes that changes between HRS and LRS states, confirming dynamic Schottky barrier tuning as the switching mechanism. [s:015]
3. Variable temperature charge transport measurements extract effective barrier heights Φb from the slope of ln(I/T³/²) versus 1/T, showing Φsb decreases from 125 meV (HRS) to 80 meV (LRS) with flat-band voltage shifting from 2 V to −8 V. [s:006]
4. Device modeling using equations for barrier height Φb(w) and defect velocity ∂w/∂t captures non-linear dopant kinetics near contacts, where w represents defect position and the window function with exponent p controls non-linearity. [s:007]
5. The 2D planar geometry enables multi-terminal neural circuits where gate voltage VG modulates conductance between side electrodes by 2–10 fold, and paired voltage pulses induce spike-timing dependent plasticity with time constants of ~2 and 6 msec. [s:009]

## 5. Concrete Walkthrough / Core Equation
Consider the Schottky barrier height model from Equation (2): Φb(w) = Φb0 − eεs√(Δn·w)/(4π) + √(e/(4πεs)) · (2e·n(Φb0+A|Vd|)/εs)^(1/4). [s:007] For a toy check, verify that when defect position w increases linearly with time under constant electric field E, the barrier height decreases monotonically, consistent with HRS-to-LRS switching. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from paper context
phi_b0 = 0.15  # eV, initial barrier height (HRS ~125 meV)
e = 1.6e-19    # electronic charge
epsilon_s = 1.0  # dielectric constant (normalized)
delta_n = 1e12  # doping level change
A = 0.01       # fitting parameter
Vd = 5.0       # drain voltage (V)
n = 1e11       # doping level

# Defect positions (increasing with time)
w = np.array([0.0, 0.1, 0.2, 0.3])  # normalized defect positions

# Calculate barrier height (simplified from Eq. 2)
term1 = e * epsilon_s * np.sqrt(delta_n * w) / (4 * np.pi)
term2 = np.sqrt(e / (4 * np.pi * epsilon_s)) * (2 * e * n * (phi_b0 + A * abs(Vd)) / epsilon_s)**0.25
phi_b = phi_b0 - term1 + term2

# Verify monotonic decrease
assert np.all(np.diff(phi_b) < 0), "Barrier height should decrease with defect motion"
assert phi_b[0] > phi_b[-1], "Final barrier should be lower than initial"
```
[d:toy_check]

## 6. Verification & Where It Breaks
EFM phase imaging directly visualizes band-bending changes at source and drain contacts between HRS and LRS states, confirming the Schottky barrier switching mechanism. [s:015] Variable temperature transport measurements independently extract barrier heights, showing 125 meV (HRS) versus 80 meV (LRS) with flat-band voltage shifts of 15 V. [s:006] Device statistics from 62 fabricated devices show log-normal distribution of switching ratios with mean 1.96 and variance 0.54 in log(ILRS/IHRS), attributed to spatial inhomogeneity in CVD MoS₂ films. [s:014] The device breaks irreversibly at high bias (±120 V) with light emission during subsequent sweeps, contrasting the reversible breakdown at lower biases where electromigration occurs at the source contact. [s:008]
