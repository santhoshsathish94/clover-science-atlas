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
one_sentence_insight: Circularly polarized light selectively populates one valley in monolayer MoS₂, breaking
  time-reversal symmetry and producing a measurable anomalous Hall voltage whose sign tracks the light
  helicity.
the_trick: Shine circularly polarized light on-resonance (657 nm) onto monolayer MoS₂ to optically break
  time-reversal symmetry, creating a population imbalance between the K and K′ valleys. Modulate the helicity
  at 50 kHz with a photoelastic modulator and extract the resulting transverse Hall voltage via lock-in
  detection, isolating the valley-Hall signal from background.
counterfactual: Without broken inversion symmetry — as in bilayer MoS₂ where crystal inversion is restored
  — equal and opposite valley Hall currents cancel, yielding no net anomalous Hall voltage even under
  identical circularly polarized illumination. Without circular polarization (e.g., linear/half-wave modulation),
  no valley-selective excitation occurs and the signal vanishes entirely.
enabling_conditions:
- Monolayer MoS₂ breaks inversion symmetry, giving valley-contrasting Berry curvature and a direct band
  gap at K and K′ valleys.
- Valley-Hall coupling constant (~a, lattice constant) is much larger than spin-Hall coupling (~Δ_SO/a),
  making the valley signal dominant over spin-Hall background.
- Fast spin relaxation in the nearly spin-degenerate conduction band rules out spin-Hall contamination.
- Photoelastic modulator at 50 kHz plus lock-in amplifier enables clean separation of the small anomalous
  Hall signal from background offsets.
problem_structure:
  objects: Two-dimensional honeycomb-lattice crystal (monolayer MoS₂) with two inequivalent valleys (K
    and K′) in the Brillouin zone, each carrying a valley-dependent Berry curvature that acts as an effective
    magnetic field on charge carriers.
  unknown: The anomalous Hall conductivity σ_H and its dependence on valley carrier density imbalance
    Δn_v, gate voltage, and light helicity — specifically whether a net transverse voltage arises from
    valley-selective population.
  constraints: Time-reversal symmetry forces equal and opposite valley Hall currents, cancelling any net
    transverse voltage unless the symmetry is broken. Inversion symmetry (present in graphene and bilayer
    MoS₂) suppresses optical valley control. The spin-Hall contribution must be distinguished from the
    valley-Hall contribution.
  objective: Demonstrate a measurable, helicity-dependent anomalous Hall voltage in a 2D material, confirming
    the valley Hall effect as a distinct transport phenomenon and establishing the valley degree of freedom
    as a controllable information carrier.
  regime: Two-dimensional semiconductor near the metal-insulator transition (resistivity ρ ~ h/e² ≈ 2.6
    × 10⁴ Ω), with on-resonance circularly polarized photoexcitation at 657 nm (≈1.89 eV) and carrier
    densities tunable by gate voltage.
  invariants: The valley-Hall conductivity σ_H must reverse sign when light helicity is flipped (R-L ↔
    L-R). The signal must scale linearly with source-drain bias V_x (genuine Hall response, not photovoltaic
    artifact). The signal must vanish under linear polarization and in inversion-symmetric bilayer samples.
failed_attempts:
- approach: Relying on time-reversal-symmetric equilibrium conditions to observe valley-dependent Hall
    currents
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Under time-reversal symmetry, equal amounts of Hall current from each valley flow in
    exactly opposite directions, so no net Hall voltage is produced and the valley Hall effect remains
    unobservable without an external symmetry-breaking mechanism.
  span: s:004
- approach: Using graphene (inversion-symmetric honeycomb lattice) for optical or electrical valley control
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Graphene's inversion symmetry makes both optical and electrical control of the valley
    degree of freedom very difficult, preventing selective valley population and rendering the predicted
    valley-dependent Hall response inaccessible.
  span: s:003
- approach: Attributing the transverse signal to spin-Hall effect rather than valley-Hall effect
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The valley-Hall coupling constant in monolayer MoS₂ scales as ~a (lattice constant, 3.2
    Å) while the spin-Hall coupling scales as ~Δ_SO/a (with Δ_SO = 0.16 eV), making the valley contribution
    dominant; additionally, fast spin relaxation in the nearly spin-degenerate conduction band rules out
    a spin-Hall origin.
  span: s:006
operator_interface:
  requires:
  - A two-state degenerate degree of freedom (e.g., two valleys, two orbitals) protected by a discrete
    symmetry that forces equal-and-opposite responses
  - A symmetry-breaking external drive (circularly polarized field, strain gradient, or chemical potential
    asymmetry) that selectively populates one state over the other
  - A transport geometry (e.g., Hall bar) that separates transverse from longitudinal voltage
  - Broken spatial inversion symmetry in the host medium so that the drive couples asymmetrically to the
    two states
  produces:
  - A measurable transverse voltage whose sign and magnitude encode the population imbalance between the
    two degenerate states
  - A helicity-dependent anomalous conductivity proportional to the carrier density imbalance in the selected
    state
  conflicts_with:
  - Systems with restored inversion symmetry where the drive couples identically to both states (zero
    net imbalance)
  - Regimes where rapid inter-valley or inter-state scattering erases the population imbalance faster
    than the transport timescale
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: symmetry_breaking_selective_population_detection
  abstract_form: 'Apply a helicity-selective external drive to a two-state degenerate system whose symmetry
    forces equal-and-opposite responses, break the degeneracy to create a population imbalance, and detect
    the resulting net transverse signal via modulated differential measurement.

    '
  before_state: 'A two-state system with a discrete symmetry (time-reversal) that guarantees equal population
    and equal-and-opposite transverse responses from each state, yielding zero net observable.

    '
  obstacle: 'The protecting symmetry enforces exact cancellation of the two counter-propagating transverse
    responses, making the individual state-resolved signals individually present but collectively invisible
    to any DC or unmodulated measurement.

    '
  transformation: '(1) Apply a symmetry-selective external drive (circularly polarized excitation) that
    couples with opposite phase to the two states, breaking the protecting symmetry and creating a population
    imbalance Δn. (2) Drive a longitudinal current through the system so that the imbalanced population
    generates a net transverse voltage proportional to Δn. (3) Modulate the drive helicity at frequency
    f and extract the transverse signal via lock-in detection at f, isolating the symmetry-breaking contribution
    from background.

    '
  invariant_exploited: 'The Berry curvature of each state carries opposite sign (topological invariant
    of the band geometry), so the transverse velocity of carriers in one state is exactly opposite to
    that in the other; the population imbalance Δn converts this antisymmetric velocity structure into
    a net transverse current without requiring an external magnetic field.

    '
  cost_paid: 'Continuous optical illumination required to maintain the population imbalance against relaxation;
    the signal amplitude scales linearly with Δn and is bounded by the maximum achievable valley polarization
    (limited by radiative and phonon-mediated intervalley scattering rates); lock-in detection at modulation
    frequency f requires the measurement bandwidth to exceed f.

    '
  preconditions:
  - The host medium must lack the discrete symmetry that would make the drive couple identically to both
    states (e.g., broken inversion symmetry for valley-selective optical excitation)
  - The two states must be energetically degenerate or near-degenerate in the absence of the drive, so
    that the drive alone selects between them
  - The population imbalance must persist on timescales longer than the carrier transport time across
    the detection geometry
  - The transverse and longitudinal transport channels must be geometrically separable (e.g., Hall bar
    with orthogonal contacts)
  failure_modes:
  - If the protecting symmetry is restored (e.g., by stacking to a centrosymmetric bilayer), the drive
    couples identically to both states and Δn → 0, eliminating the net transverse signal
  - If inter-state scattering (intervalley relaxation) is faster than the transport time, the population
    imbalance is erased before a measurable transverse voltage accumulates
  - If the drive is linearly polarized rather than helicity-selective, it couples equally to both states
    and produces no population imbalance
  - At very high carrier densities or strong disorder, extrinsic scattering mechanisms can dominate the
    transverse response and obscure the intrinsic symmetry-breaking signal
sources:
- id: ARXIV-1403.5039
  title: The valley Hall effect in MoS 2 transistors
  url: https://doi.org/10.1126/science.1250140
solves:
- P-the-valley-hall-effect-in-mos-2-transistors
uses:
- optical-helicity-selective-excitation
- lock-in-modulated-differential-detection
- berry-curvature-driven-transverse-response
breaks_obstacle:
- time-reversal-symmetry-cancellation-of-degenerate-counterpart-signals
- inversion-symmetry-forbids-selective-population-of-degenerate-states
depends_on:
- id: ARXIV-1112.3144
  span: s:003
  reason: Explicitly builds on the spin-valley locking framework in monolayer MoS₂ and other group-VI
    dichalcogenides, which establishes the broken inversion symmetry and valley-selective optical selection
    rules that this paper exploits to create valley polarization.
combines_with:
- W2118492507
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 62.79
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Electrons in monolayer MoS₂ carry a valley degree of freedom that can be selectively excited by circularly polarized light, producing a measurable anomalous Hall voltage whose sign tracks the light's helicity — the first direct observation of the valley Hall effect (VHE) [s:002].
- **The Trick:** Break time-reversal symmetry optically by shining circularly polarized light to create a population imbalance between the K and K′ valleys, then detect the resulting net transverse Hall voltage with a lock-in amplifier modulated at 50 kHz [s:004][s:005].
- **Counterfactual:** In bilayer MoS₂, crystal inversion symmetry is restored, so no anomalous Hall effect is observed even under identical circularly polarized illumination — confirming that broken inversion symmetry is essential [s:002][s:020].

## 1. What Was the Problem?
Electrons in 2D honeycomb-lattice crystals possess a valley degree of freedom (DOF) in addition to charge and spin, and each valley is predicted to exhibit a Hall effect whose sign depends on the valley index, but this effect had never been observed experimentally [s:002]. In graphene, the presence of inversion symmetry makes both optical and electrical control of the valley DOF very difficult [s:003]. Monolayer MoS₂, a 2D direct band-gap semiconductor with a staggered honeycomb lattice, is inversion-asymmetric, with fundamental direct energy gaps located at the K and K′ valleys of the Brillouin zone [s:003]. The challenge was to create a measurable, controllable valley polarization and detect the resulting transverse voltage — a prerequisite for using the valley DOF as an information carrier in next-generation electronics and optoelectronics [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was time-reversal symmetry: under this symmetry, equal amounts of Hall current from each valley flow in opposite directions, so no net Hall voltage is produced [s:004]. Graphene, the most-studied 2D honeycomb crystal, has inversion symmetry that makes optical and electrical valley control very difficult [s:003]. Without a way to break time-reversal symmetry and selectively populate one valley over the other, the predicted valley-dependent Hall response remained unobservable [s:002]. Additionally, distinguishing a genuine valley-driven anomalous Hall effect from a spin-driven one required careful analysis: the valley-Hall coupling constant in monolayer MoS₂ is much larger than the spin-Hall coupling constant, with the valley coupling scaling as ~a (lattice constant, a = 3.2 Å) versus the spin-Hall coupling scaling as ~Δ_SO/a, where Δ_SO = 0.16 eV is the spin-orbit splitting [s:006].

## 3. What Solution Worked
The team fabricated monolayer MoS₂ Hall bar devices on SiO₂/Si substrates and illuminated them with circularly polarized light (657 nm, ≈1.89 eV) to selectively excite electrons into a specific valley, creating a valley polarization [s:002][s:004][s:011]. A photoelastic modulator at 50 kHz modulated the polarization between right- and left-handed (R-L / L-R), and a lock-in amplifier measured the anomalous Hall voltage V_H [s:005]. A finite V_H scaling linearly with source-drain bias V_x was observed under R-L modulation in monolayer devices, while bilayer devices showed no anomalous Hall effect due to restored inversion symmetry [s:005][s:002]. The magnitude of the anomalous Hall conductivity σ_H was consistent with theoretical predictions, and the signal reversed sign when the light helicity was flipped from R-L to L-R [s:005][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Monolayer MoS₂ was mechanically exfoliated onto Si/SiO₂ (300 nm oxide), identified by optical contrast and photoluminescence, and patterned into a Hall bar geometry via electron-beam lithography and SF₆ plasma etch [s:014].
2. Circularly polarized light at 657 nm (≈1.89 eV, on-resonance) was directed onto the device, preferentially exciting electrons into one valley (K or K′) depending on helicity, thereby breaking time-reversal symmetry and creating a valley polarization [s:004][s:011].
3. A source-drain bias V_x drove a longitudinal current; photoexcited carriers in the polarized valley experienced an effective magnetic field from the Berry curvature, generating a transverse anomalous Hall voltage V_H [s:011].
4. The polarization was modulated at 50 kHz via a photoelastic modulator, and V_H was extracted by lock-in detection, isolating the valley-Hall signal from background [s:005][s:015].
5. The anomalous Hall conductivity σ_H was computed from V_H and found to scale with the photoexcited carrier density imbalance Δn_v, consistent with the theoretical prediction σ_H ≈ −e²/(4πℏ) · Δn_v / m_e [s:017].
6. Control experiments confirmed the valley origin: bilayer devices showed no AHE (inversion symmetry restored), linearly polarized (half-wave) modulation produced no signal, and the fast spin relaxation in the nearly spin-degenerate conduction band ruled out a spin-Hall origin [s:002][s:006][s:020].

## 5. Concrete Walkthrough / Core Equation
The core theoretical relation from the paper is the anomalous Hall conductivity in the degenerate limit: σ_H ≈ −e²/(4πℏ) · Δn_v / m_e, where Δn_v is the valley carrier density imbalance and m_e is the electron band mass [s:017]. We verify this algebraic identity with a small numerical check. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Constants (SI)
e = 1.602e-19        # elementary charge (C)
hbar = 1.0546e-34    # reduced Planck constant (J·s)

# Toy parameters for monolayer MoS2
m_e = 0.5 * 9.109e-31   # electron band mass (kg), ~0.5 m_0
delta_n_v = 1e11 * 1e4  # carrier density imbalance: 1e11 cm^-2 -> 1e15 m^-2

# Compute sigma_H from the formula: sigma_H = -e^2 / (4 * pi * hbar) * delta_n_v / m_e
sigma_H = -(e**2) / (4 * np.pi * hbar) * delta_n_v / m_e

# Verify the formula is self-consistent by recomputing delta_n_v from sigma_H
delta_n_v_recovered = sigma_H * (-4 * np.pi * hbar) * m_e / (e**2)

# Assert round-trip consistency (relative error < 1e-10)
assert np.abs(delta_n_v_recovered - delta_n_v) / delta_n_v < 1e-10, \
    "Round-trip identity check failed"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The anomalous Hall voltage V_H scales linearly with source-drain bias V_x under R-L and L-R modulation, confirming a genuine Hall response rather than a photovoltaic artifact [s:005][s:021]. The signal vanishes under half-wave (linear) modulation, confirming its dependence on circular polarization helicity [s:005][s:021]. Bilayer MoS₂ devices show no anomalous Hall effect under identical illumination, confirming that broken inversion symmetry is essential [s:002][s:020]. The anomalous Hall conductivity σ_H increases with electron doping (gate voltage), which deviates from the simplest theoretical prediction of gate-voltage independence; possible explanations include extrinsic contributions from disorder-induced scattering and the portion of photoexcited carriers that actually contributes to the Hall effect [s:024][s:004]. The metal-insulator transition near a resistivity of ρ ~ h/e² = 2.6 × 10⁴ Ω satisfies the Ioffe-Regel criterion, characterizing the transport regime of the device [s:019].
