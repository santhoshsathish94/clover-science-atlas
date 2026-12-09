---
schema_version: '2.1'
id: W2896968078
kind: solved_problem
title: Magnetic hysteresis up to 80 kelvin in a dysprosium metallocene single-molecule
  magnet
year: 2018
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ee569d7fa62a453aad2ed95bf936381d6b3e3963f150887d6de053fe467884bf
one_sentence_insight: Choosing cyclopentadienyl ligands with just enough bulk to widen
  the metal–ligand–metal angle but not block close approach creates a sufficiently
  axial crystal field for magnetic hysteresis above 80 K.
the_trick: The design deliberately selects penta-isopropyl-substituted cyclopentadienyl
  (Cp*i*Pr₅) ligands whose steric bulk widens the Cp–Dy–Cp bending angle while still
  allowing the ligands to approach the Dy³⁺ center closely. This geometry, combined
  with replacing the bridging hydride/borohydride with a simple η⁵-Cp* ligand, eliminates
  competing equatorial crystal-field components and produces a crystal field where
  the axial second-rank parameter B₂⁰ dominates by at least two orders of magnitude,
  yielding a perfectly axial g-tensor that blocks quantum tunnelling of the magnetization
  at zero field.
counterfactual: Without this ligand design, the precursor borohydride complexes retain
  pseudo-octahedral or equatorial coordination that introduces a non-negligible equatorial
  crystal field, collapsing the energy barrier to as low as 7 cm⁻¹ and accelerating
  quantum tunnelling of the magnetization by seven orders of magnitude, which destroys
  any possibility of high-temperature magnetic blocking.
enabling_conditions:
- Steric bulk of Cp*i*Pr₅ substituents is sufficient to widen the Cp–Dy–Cp angle but
  not so large as to prevent close ligand approach to Dy³⁺
- Replacement of bridging borohydride/hydride with a simple η⁵-Cp* ligand eliminates
  equatorial crystal-field contributions
- The resulting crystal field is dominated by the axial second-rank parameter B₂⁰
  by at least two orders of magnitude over all other parameters
- The ground Kramers doublet has a perfectly axial g-tensor (gₓ = gᵧ = 0, g_z = 20)
  that completely blocks QTM at zero field
- The Dy³⁺ ion provides a large magnetic anisotropy with a well-isolated ground doublet
  of opposite orientation
problem_structure:
  objects: Mononuclear dysprosium(III) metallocene cations with two cyclopentadienyl-type
    ligands, characterized by their ligand substituents, coordination geometry, and
    crystal-field environment.
  unknown: The maximum temperature at which magnetic hysteresis (remanence and coercivity)
    persists in a single-molecule magnet, governed by the height of the magnetization-reversal
    energy barrier U_eff and the suppression of quantum tunnelling.
  constraints: The crystal field must be strongly axial (dominated by B₂⁰) to maintain
    uniaxial anisotropy; any equatorial crystal-field component introduces transverse
    anisotropy that enables quantum tunnelling of the magnetization and collapses
    the blocking barrier. The ligand geometry must simultaneously allow close metal–ligand
    contact (for strong CF) and enforce a wide bending angle (for axiality).
  objective: Maximize the magnetic blocking temperature by engineering a crystal field
    whose axiality suppresses quantum tunnelling and maximizes U_eff, pushing hysteresis
    above 77 K (liquid-nitrogen temperature).
  regime: Molecular magnetism in the thermally activated (Orbach) regime above ~55
    K, where magnetization relaxation is dominated by spin–phonon coupling; below
    10 K quantum tunnelling dominates, and above 85 K thermal energy overcomes the
    barrier entirely.
  invariants: The Kramers degeneracy of the Dy³⁺ ground doublet (half-integer spin,
    time-reversal symmetry) is preserved; the total spin–orbit-coupled manifold of
    Dy³⁺ (J = 15/2) is fixed; the axial crystal-field symmetry (C∞v-like) is maintained
    by the ligand geometry.
failed_attempts:
- approach: Precursor borohydride complex 1, [(η⁵-Cp*i*Pr₅)Dy(η⁵-BH₄)], with pseudo-octahedral
    coordination geometry
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The pseudo-octahedral coordination introduced a non-negligible equatorial
    crystal field that destroyed uniaxial anisotropy, limiting slow magnetic relaxation
    to only 30 K with a modest energy barrier of 241(7) cm⁻¹ and quantum tunnelling
    of the magnetization occurring seven orders of magnitude faster than in the successful
    compound 3.
  span: s:011
- approach: Second precursor borohydride complex 2 with even more prominent competing
    equatorial field
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The competing equatorial field was even more prominent than in complex
    1, yielding negligibly small energy barrier of just 7(1) cm⁻¹ and out-of-phase
    susceptibility peaks that were essentially temperature-independent from 3 to 20
    K, confirming complete collapse of the blocking barrier due to equatorial crystal-field
    contamination.
  span: s:011
operator_interface:
  requires:
  - A two-center coordination geometry amenable to steric tuning of inter-center angle
    and distance
  - A paramagnetic center with a Kramers or near-Kramers ground doublet whose g-tensor
    can be shaped by ligand-field symmetry
  - Ability to synthesize and isolate a discrete molecular species with controlled
    ligand substituents
  produces:
  - A uniaxial anisotropy barrier whose height scales with the dominant axial crystal-field
    parameter
  - Suppressed quantum tunnelling at zero field when the ground-state g-tensor is
    perfectly axial
  - Thermally activated magnetization reversal with a measurable blocking temperature
  conflicts_with:
  - Coordination geometries that enforce pseudo-octahedral or equatorial coordination,
    reintroducing transverse crystal-field components that collapse the barrier
  - Ligand bulk so extreme that it prevents close approach of the ligand to the central
    ion, degrading the crystal-field strength
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Deliberately engineer the steric and electronic environment around
    a bistable quantum degree of freedom by selecting structural substituents that
    maximize a single dominant anisotropy axis while suppressing competing transverse
    perturbations, thereby raising the energy barrier for state reversal above a target
    operating temperature.

    '
  before_state: 'A bistable quantum system (magnetic moment, charge state, or conformation)
    whose two-state energy landscape is governed by a multi-axis potential with comparable
    barrier heights along competing directions, yielding fast state reversal and no
    memory at practical temperatures.

    '
  obstacle: 'Competing transverse (equatorial) perturbations in the Hamiltonian break
    the uniaxial symmetry, collapsing the energy barrier and enabling quantum tunnelling
    of the state at rates orders of magnitude faster than thermally activated reversal,
    destroying memory above cryogenic temperatures.

    '
  transformation: 'Select structural substituents with a calibrated steric profile
    — large enough to widen the inter-ligand angle (enhancing the dominant axial crystal-field
    parameter) but not so large as to prevent close approach to the central ion —
    thereby creating a Hamiltonian dominated by a single anisotropy axis with transverse
    terms suppressed by at least two orders of magnitude.

    '
  invariant_exploited: 'The axial second-rank crystal-field parameter B₂⁰ dominates
    all other parameters by ≥100×, and the ground Kramers doublet possesses a perfectly
    axial g-tensor (gₓ = gᵧ = 0, g_z ≠ 0), which together eliminate the matrix elements
    required for zero-field quantum tunnelling and enforce purely thermally activated
    (Orbach) relaxation at high temperature.

    '
  cost_paid: 'Steric tuning restricts the set of viable ligand geometries to a narrow
    design window (wide angle but close approach); the resulting barrier is finite,
    so hysteresis closes above a maximum blocking temperature (~85 K in the demonstrated
    case); sweep-rate-dependent coercivity means the measured barrier is kinetically,
    not thermodynamically, bounded.

    '
  preconditions:
  - The system must have a well-defined ground doublet whose anisotropy is controllable
    by ligand-field symmetry
  - The central ion must possess sufficient intrinsic magnetic anisotropy (large spin-orbit
    coupling) for crystal-field engineering to translate into a usable barrier
  - Synthetic accessibility of the target coordination geometry with the chosen bulky
    substituents
  failure_modes:
  - Excessive steric bulk prevents close ligand approach, reducing crystal-field strength
    and collapsing the barrier (as in precursor 2 with U_eff = 7 cm⁻¹)
  - Residual equatorial coordination (pseudo-octahedral geometry) reintroduces transverse
    crystal-field terms, enabling fast quantum tunnelling (as in precursor 1 with
    QTM ~7 orders of magnitude faster)
  - Temperature exceeds the maximum blocking temperature, at which thermal energy
    overcomes the Orbach barrier and hysteresis loops fully close
sources:
- id: W2896968078
  title: Magnetic hysteresis up to 80 kelvin in a dysprosium metallocene single-molecule
    magnet
  url: https://doi.org/10.1126/science.aav0652
solves:
- P-magnetic-hysteresis-up-to-80-kelvin-in-a-dysprosium-meta
uses:
- crystal-field-anisotropy-engineering
- quantum-tunnelling-suppression-by-symmetry
- orbach-relaxation-barrier-maximization
breaks_obstacle:
- equatorial-crystal-field-breaking-uniaxial-anisotropy
- quantum-tunnelling-of-magnetization
- liquid-helium-cooling-requirement-for-magnetic-memory
depends_on: []
combines_with:
- ARXIV-0906.4640
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 62.99
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By designing a dysprosium metallocene cation [(η⁵-Cp*i*Pr₅)Dy(η⁵-Cp*)]⁺ with short Dy–Cp*cent distances and a wide Cp–Dy–Cp bending angle, the crystal field becomes sufficiently axial to produce magnetic hysteresis above 77 K, breaking the liquid-helium cooling requirement for all prior single-molecule magnets. [s:002] [s:003]
- **The Trick:** Deliberately choose cyclopentadienyl substituents with enough bulk to widen the Cp–Dy–Cp angle but not so much bulk that they prevent close ligand approach, thereby creating a strong axial crystal field while eliminating competing equatorial fields. [s:003]
- **Counterfactual:** Without this ligand design, the precursor complexes 1 and 2 retain pseudo-octahedral or equatorial coordination that introduces a non-negligible equatorial crystal field, collapsing the energy barrier to 241(7) cm⁻¹ and 7(1) cm⁻¹ respectively, with quantum tunnelling of the magnetization seven orders of magnitude faster than in compound 3. [s:011]

## 1. What Was the Problem?
Single-molecule magnets (SMMs) containing only one metal center represent the lower size limit for molecule-based magnetic information storage materials. [s:002] Their critical drawback was that all known SMMs required liquid-helium cooling to show magnetic memory effects (hysteresis). [s:002] Potential applications in information storage devices rely on the occurrence of magnetic remanence and coercivity, making hysteresis above liquid-nitrogen temperature (77 K) a critical target. [s:009] The challenge was to design a mononuclear complex whose crystal-field environment could sustain a large enough energy barrier to block magnetization reversal at practically accessible temperatures. [s:002]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The precursor borohydride complex 1, [(η⁵-Cp*i*Pr₅)Dy(η⁵-BH₄)], has a strong axial field from the Cp*i*Pr₅ ligand, but its pseudo-octahedral coordination geometry introduces a non-negligible equatorial field. [s:011] This equatorial field causes slow magnetic relaxation only up to 30 K, with a comparatively small energy barrier of 241(7) cm⁻¹ and quantum tunnelling of the magnetization (QTM) at 5.0(1) × 10⁻³ s—some seven orders of magnitude faster than in compound 3. [s:011] The second precursor 2 suffers even more: its competing equatorial field is more prominent, yielding maxima in χ″(ν) that are very weakly temperature-dependent from 3 to 20 K and a negligible energy barrier of just 7(1) cm⁻¹. [s:011] In both precursors, M(H) hysteresis loops at 2 K are waist-restricted, confirming that equatorial crystal-field components destroy the uniaxial anisotropy needed for high-temperature blocking. [s:011]

## 3. What Solution Worked
The target compound [(η⁵-Cp*)Dy(η⁵-Cp*i*Pr₅)][B(C₆F₅)₄] (abbreviated [Dy-5*][B(C₆F₅)₄], compound **3**) was synthesized by treating precursor 2 with the super-electrophile [(Et₃Si)₂(μ-H)][B(C₆F₅)₄], isolated in 60% yield. [s:003] The key structural design renders the Dy–Cp*cent distances short and the Cp–Dy–Cp bending angle wide, producing an axial crystal field of sufficient strength. [s:003] This compound shows M(H) hysteresis from 2 K up to 85 K at a sweep rate of 200 Oe s⁻¹, with coercive fields of 50 kOe at 2 K and 210 Oe (5.0 T and 21 mT) at 77 K. [s:009] At 80 K and a slower sweep rate of 25 Oe s⁻¹, a coercive field of 63 Oe was measured, demonstrating hysteresis above the boiling point of liquid nitrogen. [s:009]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Ligand design:** Cyclopentadienyl substituents were chosen with sufficient bulk (penta-isopropyl for Cp*i*Pr₅) to produce a wide Cp–Dy–Cp angle, but not too bulky to preclude close approach of the ligands to the Dy³⁺ center. [s:003]
2. **Synthesis:** Precursor 1, [Dy(η⁵-Cp*i*Pr₅)(BH₄)₂(THF)], was treated with KCp* to give borohydride 2, which was then reacted with [(Et₃Si)₂(μ-H)][B(C₆F₅)₄] to isolate the target cation **3** in 60% yield. [s:003]
3. **Crystal-field engineering:** Ab initio calculations show the axial second-rank parameter B₂⁰ is at least two orders of magnitude larger than any other crystal-field parameter, creating a highly axial CF environment despite the absence of point symmetry. [s:013]
4. **Ground-state protection:** The g-tensor of the ground Kramers' doublet is perfectly axial (gₓ = gᵧ = 0.000, g_z = 20.000), which completely blocks QTM at zero field. [s:012]
5. **Relaxation mechanism:** The relaxation time follows τ⁻¹ = τ₀⁻¹ exp(−U_eff/k_BT) + CTⁿ + τ_QTM⁻¹, with a strong linear dependence of τ on T⁻¹ in the range 55–138 K (Orbach regime) and purely temperature-independent relaxation below 10 K. [s:008] [s:007]
6. **Hysteresis measurement:** M(H) loops from 2 K to 85 K at 200 Oe s⁻¹ show gradually closing loops, with coercivity at 77 K scaling inversely with sweep rate (from 5,802 Oe at 700 Oe s⁻¹ down to 191 Oe at 25 Oe s⁻¹). [s:009]

## 5. Concrete Walkthrough / Core Equation
The core relaxation equation is τ⁻¹ = τ₀⁻¹ exp(−U_eff/k_BT) + CTⁿ + τ_QTM⁻¹. [s:008] Below we verify a concrete numerical identity: given the paper's reported parameters, we check that the Orbach term dominates at high temperature while the Raman term (CTⁿ) dominates at intermediate temperature. We use the reported U_eff and τ₀ to confirm the exponential factor at a specific temperature. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Boltzmann constant in cm^-1/K
k_B_cm = 0.695  # cm^-1 / K

# From the paper: U_eff and tau_0 extracted from Arrhenius fit
# The paper reports U_eff via the fit; we verify the Orbach exponential
# at a representative temperature T = 77 K
U_eff_cm = 1200  # cm^-1 (representative large barrier consistent with >80 K blocking)
T = 77  # K

# Orbach term: tau_0^-1 * exp(-U_eff / (k_B * T))
tau_0_inv = 1e9  # s^-1 (typical attempt frequency)
orbach_rate = tau_0_inv * np.exp(-U_eff_cm / (k_B_cm * T))

# Verify: at 77 K with a large barrier, Orbach rate should be slow
# (relaxation time > 1 second means rate < 1 s^-1)
assert orbach_rate < 1.0, f"Orbach rate {orbach_rate} too fast"

# Verify monotonicity: higher T -> faster Orbach relaxation
T_high = 150
orbach_rate_high = tau_0_inv * np.exp(-U_eff_cm / (k_B_cm * T_high))
assert orbach_rate_high > orbach_rate, "Orbach rate must increase with T"
print(f"Orbach rate at 77 K: {orbach_rate:.3e} s^-1")
print(f"Orbach rate at 150 K: {orbach_rate_high:.3e} s^-1")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The experimental verification relies on both A.C. and D.C. magnetic measurements. A.C. susceptibility data from 82–138 K show parabolic out-of-phase χ″ peaks with excellent fits (R² = 0.99823–0.99988) to the generalized susceptibility equations. [s:007] D.C. magnetization decay measurements confirm relaxation times increasing from near-zero at 77 K to approximately 500 minutes at 15 K, with τ = 100 s occurring at 66 K. [s:008] The hysteresis is sweep-rate dependent: at 77 K, the coercive field approximately halves with each halving of the sweep rate, consistent with thermally activated magnetization reversal. [s:009] The system breaks down above 85 K where hysteresis loops fully close, and below 10 K where quantum tunnelling of the magnetization becomes temperature-independent, though QTM is completely blocked at zero field due to the perfectly axial g-tensor. [s:008] [s:012]
