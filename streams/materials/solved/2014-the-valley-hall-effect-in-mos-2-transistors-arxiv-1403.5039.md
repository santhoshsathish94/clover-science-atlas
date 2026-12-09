---
schema_version: '2.1'
id: ARXIV-1403.5039
kind: solved_problem
title: The valley Hall effect in MoS 2 transistors
year: 2014
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: df84ba987fe61c4fe6a15e2040ea8ef132570ddfb61e9624f81143c68a065d4d
one_sentence_insight: Circularly polarized light selectively populates one valley in monolayer MoS₂, producing
  a measurable anomalous Hall voltage without any external magnetic field.
the_trick: Monolayer MoS₂ breaks inversion symmetry (staggered honeycomb lattice), so circularly polarized
  light at 657 nm can preferentially excite electrons into one valley (K or K′), creating a controlled
  population imbalance. This valley polarization drives a net transverse Hall voltage whose sign flips
  with the light's helicity, and the effect vanishes in bilayer MoS₂ where inversion symmetry is restored.
counterfactual: Without broken inversion symmetry (as in graphene or bilayer MoS₂), the Berry curvatures
  at the two valleys remain equal and opposite under time-reversal symmetry, so any valley-dependent Hall
  currents cancel exactly and no net anomalous Hall voltage can be observed regardless of optical excitation
  helicity.
enabling_conditions:
- Monolayer MoS₂ with broken inversion symmetry (staggered honeycomb lattice)
- Direct band gap located at K and K′ valleys of the Brillouin zone
- Circularly polarized light at photon energy matching the A-exciton resonance (~1.89 eV / 657 nm)
- High-quality Hall bar device with clean ohmic contacts (Ti/Au) enabling sensitive transverse voltage
  measurement
- Photoelastic modulator for fast (50 kHz) helicity switching with lock-in detection
problem_structure:
  objects: Two-dimensional electron gas in a honeycomb-lattice crystal with two inequivalent valleys (K
    and K′), each carrying opposite Berry curvature; circularly polarized photons that couple selectively
    to one valley; a Hall bar geometry with source-drain and transverse contacts.
  unknown: The anomalous Hall conductivity σ_H as a function of valley polarization Δn_v and total carrier
    density n_e, and its dependence on optical helicity and gate voltage.
  constraints: Time-reversal symmetry must be explicitly broken (via optical excitation) to allow a net
    valley current; crystal inversion symmetry must be broken (monolayer, not bilayer) to prevent cancellation
    of valley-Hall responses; the spin Hall effect must be distinguished from the valley Hall effect as
    a competing confounding mechanism.
  objective: Demonstrate and quantify a finite anomalous Hall voltage arising purely from valley polarization,
    confirm its helicity dependence, and rule out spin-Hall origin.
  regime: Two-dimensional degenerate semiconductor regime at low temperature; carrier densities in the
    range 10¹¹–10¹² cm⁻²; photon energy near the direct A-exciton gap of monolayer MoS₂.
  invariants: The sum of valley populations is conserved under excitation; the Berry curvature magnitudes
    at K and K′ are equal (only their relative sign matters); the Hall voltage must scale linearly with
    source-drain bias in the ohmic regime; the signal must reverse sign under helicity reversal.
failed_attempts:
- approach: Optical or electrical valley control in graphene (centrosymmetric honeycomb lattice)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Graphene's inversion symmetry forces the Berry curvatures at K and K′ to be exactly equal
    and opposite, so under time-reversal symmetry any valley-dependent Hall currents from the two valleys
    cancel perfectly, making both optical and electrical valley control extremely difficult and preventing
    any net valley polarization from being established.
  span: s:003
- approach: Attributing anomalous Hall signals in 2D materials to the spin Hall effect without controlling
    for valley contributions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A net spin polarization can also produce a finite anomalous Hall effect, so without a
    control experiment (bilayer MoS₂ where inversion symmetry is restored) the valley-Hall signal cannot
    be unambiguously distinguished from a spin-Hall signal.
  span: s:006
operator_interface:
  requires:
  - A two-state (bistable) degree of freedom whose symmetric coupling to an external drive is forbidden
    by a structural symmetry of the medium
  - An explicit symmetry-breaking drive (external field, illumination, or perturbation) that can selectively
    populate one state over the other
  - A readout channel that responds to the net population imbalance and is distinguishable from competing
    effects of the same magnitude
  produces:
  - A measurable transverse (or equivalent non-dissipative) response whose sign is controlled by the helicity
    or chirality of the symmetry-breaking drive
  - A quantitative conductivity or transport coefficient proportional to the population imbalance ratio
    Δn_v / n_e
  conflicts_with:
  - Restoration of the protecting symmetry (e.g., doubling the layer count, adding a compensating sublattice)
    which causes the two-state responses to cancel identically
  - Competing effects with comparable coupling constants that produce the same observable signature, making
    attribution ambiguous without a symmetry-based control experiment
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'Break a discrete symmetry of a bistable system by an external chiral drive to create
    a controlled population imbalance between two degenerate states, then read out a transverse response
    proportional to the imbalance, whose sign flips with the drive chirality; restore the symmetry and
    the response annihilates to zero.

    '
  before_state: 'A two-state system protected by a discrete symmetry (inversion or time-reversal) in which
    both states are exactly degenerate and couple identically to any external probe, yielding zero net
    transverse response under equilibrium or achiral driving.

    '
  obstacle: 'The protecting symmetry forces the two state-resolved responses to be exactly equal and opposite,
    so any net observable cancels identically regardless of drive intensity — the symmetry acts as an
    exact annihilation channel for the desired signal.

    '
  transformation: 'Apply a chiral (helicity-selective) external drive that couples asymmetrically to the
    two states due to the broken structural symmetry of the medium, creating a population imbalance Δn
    between them; measure the transverse transport coefficient σ ∝ Δn / n_total, and verify sign reversal
    under drive-chirality reversal and signal annihilation under symmetry restoration.

    '
  invariant_exploited: 'The broken structural symmetry (absence of inversion) permits a non-zero Berry-phase-like
    geometric coupling of opposite sign at the two degenerate states, so that a chiral drive couples with
    opposite efficiency to each state — the two-state responses are anti-symmetric under the drive-chirality
    group action, enabling selective population and a net non-cancelling transverse signal.

    '
  cost_paid: 'Continuous optical or electrical energy input to maintain the non-equilibrium population
    imbalance; the signal amplitude is bounded by the maximum achievable valley (state) polarization Δn_v
    / n_total < 1, and extrinsic disorder-induced scattering introduces a gate-dependent deviation from
    the ideal linear scaling.

    '
  preconditions:
  - The medium must lack the discrete symmetry that would enforce exact degeneracy and identical coupling
    of the two states to the external drive
  - The two states must be energetically accessible at the drive frequency (resonant or near-resonant
    coupling)
  - Competing effects with the same observable signature must be distinguishable by a symmetry-restoration
    control (e.g., a bilayer or centrosymmetric reference)
  failure_modes:
  - Restoration of the protecting symmetry (e.g., even-layer stacking, centrosymmetric phase transition)
    causes exact cancellation of the two-state responses, annihilating the net signal to zero
  - A competing effect with a comparable coupling constant produces the same observable, making attribution
    to the intended two-state mechanism ambiguous without a dedicated symmetry-based control
  - Excessive disorder or decoherence relaxes the population imbalance back to the symmetric equilibrium
    faster than the measurement timescale, suppressing the transverse response
sources:
- id: ARXIV-1403.5039
  title: The valley Hall effect in MoS 2 transistors
  url: https://doi.org/10.1126/science.1250140
solves:
- P-the-valley-hall-effect-in-mos-2-transistors
uses:
- mechanical-exfoliation-to-atomically-thin-limit
breaks_obstacle:
- inversion-symmetry-restored-valley-cancellation
depends_on:
- id: ARXIV-1112.3144
  span: s:003
  reason: '[s:003] explicitly cites the spin-valley locking framework in monolayer MoS₂ and other group-VI
    dichalcogenides as the theoretical foundation for why broken inversion symmetry enables valley-selective
    optical excitation.'
combines_with: []
provenance:
  memory_snapshot_sha: 01ec39efadb9
  domain_engineer:
    role: eng-05
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 64.42
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Electrons in monolayer MoS₂ possess a valley degree of freedom that can be selectively excited by circularly polarized light, producing a measurable anomalous Hall voltage without any external magnetic field, because the broken inversion symmetry of the staggered honeycomb lattice generates a valley-dependent Berry curvature that acts as an effective magnetic field on each valley [s:002][s:003].
- **The Trick:** The experiment breaks time-reversal symmetry by illuminating a monolayer MoS₂ Hall bar with circularly polarized light at 657 nm, creating a population imbalance between the K and K′ valleys; the resulting net valley polarization drives a transverse anomalous Hall voltage whose sign flips with the helicity of the light (R-L vs. L-R), and crucially no such signal appears in bilayer devices where inversion symmetry is restored [s:002][s:004][s:005].
- **Counterfactual:** If the crystal had retained inversion symmetry (as in bilayer MoS₂ or graphene), equal and opposite valley Hall currents would cancel under time-reversal symmetry, and no net anomalous Hall voltage would be observable regardless of the optical excitation helicity [s:002][s:004].

## 1. What Was the Problem?
Electrons in 2D honeycomb-lattice crystals carry a valley degree of freedom in addition to charge and spin, and theory predicted that each valley should exhibit a Hall effect whose sign depends on the valley index, even in the absence of a magnetic field [s:002]. This valley Hall effect (VHE) had never been observed experimentally prior to this work [s:002]. The challenge was that in pristine graphene, the presence of inversion symmetry in the crystal structure makes both optical and electrical control of the valley degree of freedom very difficult, preventing any net valley polarization from being established [s:003]. Monolayer MoS₂, a 2D direct band gap semiconductor with a staggered honeycomb lattice, breaks inversion symmetry and has its fundamental direct energy gaps located at the K and K′ valleys of the Brillouin zone, making it a promising platform for realizing the VHE [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was the restoration of inversion symmetry in centrosymmetric 2D materials like graphene, which forces the Berry curvatures at the two valleys to be equal and opposite, so that under time-reversal symmetry equal amounts of Hall current from each valley flow in opposite directions and no net Hall voltage is produced [s:003][s:004]. Without a way to selectively populate one valley over the other, any valley-dependent transverse response cancels out. Graphene's inversion symmetry made both optical and electrical control of the valley degree of freedom very difficult, blocking the path to observing the VHE [s:003]. Even in materials where valley-selective excitation was theoretically possible, the competing spin Hall effect (SHE) posed a confounding factor, since a net spin polarization could also give rise to a finite anomalous Hall effect [s:006].

## 3. What Solution Worked
The solution was to use monolayer MoS₂ — which lacks inversion symmetry due to its staggered honeycomb lattice — and to break time-reversal symmetry optically by shining circularly polarized light onto a Hall bar device, thereby creating a controlled population imbalance (valley polarization) between the K and K′ valleys [s:002][s:004]. Under a finite source-drain bias, both photoconduction and a net transverse Hall voltage arise, and the anomalous Hall conductivity σ_H can be quantified [s:004]. The polarization state of the incident light was modulated at 50 kHz using a photoelastic modulator, and the anomalous Hall voltage V_H was measured with a lock-in amplifier, enabling sensitive detection of the helicity-dependent signal [s:005]. The key control was that bilayer MoS₂ devices showed no anomalous Hall effect, confirming that the signal originates from broken inversion symmetry and is genuinely a valley Hall effect rather than a spin Hall effect [s:002][s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Monolayer MoS₂ was mechanically exfoliated onto Si/SiO₂ substrates, and Hall bar devices were fabricated using electron beam lithography and SF₆ plasma etching, with 0.5 nm Ti / 50 nm Au contacts deposited by electron beam evaporation [s:014].
2. The crystal structure of monolayer MoS₂ is inversion-asymmetric (staggered honeycomb lattice), so the Berry curvature at the K and K′ valleys has opposite signs but the broken symmetry allows a net valley-polarized Hall response when time-reversal symmetry is explicitly broken [s:003][s:004].
3. Circularly polarized light at 657 nm (photon energy ≈ 1.89 eV) was used to preferentially excite electrons into a specific valley, creating a valley polarization — a population imbalance between the two valleys [s:002][s:011].
4. The polarization was modulated at 50 kHz via a photoelastic modulator (quarter-wave Δλ = 1/4 for R-L or L-R helicity switching; half-wave Δλ = 1/2 as a linear-polarization control), and the anomalous Hall voltage V_H was detected by lock-in amplification [s:005][s:015].
5. A finite V_H scaling linearly with source-drain bias V_x was observed under R-L modulation, and the sign reversed under L-R modulation, confirming the valley-Hall origin of the signal [s:005][s:020].
6. The anomalous Hall conductivity σ_H was extracted and found to scale with the photoexcited carrier density Δn_ph, consistent with the theoretical prediction σ_H ≈ e²/(4πℏ) · Δn_v / n_e in the degenerate limit [s:013][s:017].
7. The coupling constant for the valley Hall effect (∝ a, where a = 3.2 Å is the lattice constant) is much larger than that for the spin Hall effect (∝ Δ_SO, where Δ_SO = 0.16 eV is the spin-orbit splitting), confirming that the signal is valley-driven, not spin-driven [s:006].
8. Bilayer MoS₂ control devices showed no anomalous Hall effect under identical circularly polarized illumination, because bilayer MoS₂ restores crystal inversion symmetry, confirming the essential role of broken inversion symmetry [s:002][s:020].

## 5. Concrete Walkthrough / Core Equation
The core theoretical relation for the anomalous Hall conductivity in the degenerate limit is σ_H ≈ e² / (4πℏ) · Δn_v / n_e, where Δn_v is the carrier density imbalance between the two valleys generated by photoexcitation and n_e is the total electron density at the relevant valley [s:017]. We verify this algebraic identity with a small fixed numerical example: suppose Δn_v = 1 × 10¹¹ cm⁻² and n_e = 5 × 10¹¹ cm⁻², giving a ratio Δn_v / n_e = 0.2, and we confirm that σ_H scales linearly with this ratio as the formula demands [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Constants (SI)
e = 1.602e-19        # elementary charge (C)
hbar = 1.0546e-34    # reduced Planck constant (J·s)

# Prefactor: e^2 / (4 * pi * hbar)
prefactor = e**2 / (4 * np.pi * hbar)

# Valley imbalance and total electron density (cm^-2 -> m^-2)
delta_nv_cm2 = 1e11   # cm^-2
n_e_cm2 = 5e11        # cm^-2
delta_nv_m2 = delta_nv_cm2 * 1e4  # convert to m^-2
n_e_m2 = n_e_cm2 * 1e4

# Compute sigma_H from the degenerate-limit formula
sigma_H = prefactor * delta_nv_m2 / n_e_m2

# Verify linearity: doubling delta_nv should double sigma_H
sigma_H_double = prefactor * (2 * delta_nv_m2) / n_e_m2
assert np.isclose(sigma_H_double, 2 * sigma_H), "Linearity check failed"

# Verify ratio: sigma_H / prefactor should equal delta_nv / n_e
ratio = sigma_H / prefactor
assert np.isclose(ratio, delta_nv_cm2 / n_e_cm2), "Ratio identity check failed"
```

## 6. Verification & Where It Breaks
The anomalous Hall voltage V_H was verified to scale linearly with the source-drain bias V_x under circularly polarized (R-L and L-R) modulation, and to vanish under half-wave (linear-polarization) modulation, confirming the helicity dependence expected for a valley-selective excitation [s:005][s:021]. The sign of V_H reversed when the helicity switched from R-L to L-R, and scanning Hall voltage microscopy confirmed that the finite Hall voltage is produced at the center of the device where photocurrent generation is most efficient [s:020]. The anomalous Hall conductivity σ_H was measured as a function of gate voltage and found to increase with electron doping, which deviates from the simplest theoretical prediction of gate-voltage independence; possible explanations include extrinsic contributions from disorder-induced scattering and the portion of Δn_ph that does not contribute to the Hall effect [s:013][s:024]. The effect breaks down in bilayer MoS₂, where restoration of crystal inversion symmetry causes the valley Hall signals to cancel, and the Hall voltage in bilayer devices is much smaller than in monolayer devices [s:002][s:020].
