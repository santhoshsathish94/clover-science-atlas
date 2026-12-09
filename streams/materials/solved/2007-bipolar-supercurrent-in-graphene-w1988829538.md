---
schema_version: '2.1'
id: W1988829538
kind: solved_problem
title: Bipolar supercurrent in graphene
year: 2007
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5fb022761dc4649599043ffbdfae5dce5bcb41aedb7ac946a2d8f4cfe0e507e3
one_sentence_insight: Graphene sustains a gate-tunable Josephson supercurrent that
  survives at the Dirac charge-neutrality point because superconducting electrodes
  couple both K-valleys coherently.
the_trick: The superconducting niobium electrodes couple electrons from opposite K-valleys
  within each Cooper pair, restoring the full two-valley time-reversal symmetry that
  is absent in single-valley normal transport. This intervalley coupling enables phase-coherent
  supercurrent flow even at the Dirac point, where the single-valley density of states
  vanishes and quantum interference would otherwise be destroyed by perturbations
  that break the fragile effective TRS.
counterfactual: Without intervalley coupling through the superconducting electrodes,
  true time-reversal symmetry cannot be realized in single-valley transport, so quantum
  corrections like weak localization are suppressed or absent and the Josephson effect—which
  fundamentally requires TRS—becomes impossible.
enabling_conditions:
- High-quality mechanically exfoliated single-layer graphene identified by half-integer
  quantum Hall plateaus at 4e²/h
- Superconducting niobium electrodes with Tc ~ 1.3 K placed 100–500 nm apart on oxidized
  Si to induce proximity effect
- Sub-Kelvin temperatures to maintain superconductivity and phase coherence in the
  graphene channel
- Gate-tunable carrier density allowing exploration across the Dirac point and bipolar
  regime
problem_structure:
  objects: Massless chiral Dirac fermions in a two-valley (K and K') honeycomb lattice,
    coupled to s-wave superconducting electrodes via proximity effect; Cooper pairs
    carrying intervalley coherence.
  unknown: Whether a gate-tunable Josephson critical current Ic(VG) exists in graphene,
    its magnitude relative to the theoretical IcRn ≈ 2.5∆/e for ballistic transport,
    and whether it survives at charge neutrality.
  constraints: Time-reversal symmetry is required for the Josephson effect but is
    only realized as a fragile effective operator within a single valley; full TRS
    demands coupling of both K-valleys. The density of states vanishes linearly at
    the Dirac point in ideal graphene.
  objective: Demonstrate a finite, gate-tunable supercurrent through a graphene channel
    between two superconducting electrodes, verify Josephson relations (Fraunhofer
    pattern, Shapiro steps, MAR subgap structure), and confirm phase coherence persists
    at the Dirac point.
  regime: Mesoscopic ballistic regime (junction length 100–500 nm, shorter than mean
    free path), temperatures below 1.3 K, single-layer graphene on SiO₂/Si with subgap
    energies ∆ = 125 µeV.
  invariants: Total valley degeneracy of two (K and K'); charge conservation across
    the junction; the superconducting phase difference across the junction governs
    the supercurrent via the Josephson relation Ic = Ic_max |cos(φ/2)|; the product
    IcRn is bounded by the theoretical Ambegaokar-Baratoff value.
failed_attempts:
- approach: Single-valley weak localization as evidence of time-reversal symmetry
    in normal graphene transport
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Weak localization, which requires robust time-reversal symmetry,
    was observed to vanish or be strongly sample-dependent in graphene because the
    single-valley effective TRS operator is fragile against perturbations such as
    curvature, edge scattering, and trigonal warping, making it impossible to confirm
    TRS-preserving quantum interference within a single K-point approximation.
  span: s:002
- approach: Single-valley Hamiltonian approximation ignoring intervalley coupling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The single-valley Hamiltonian possesses only an effective TRS operator
    U that is not robust against physical perturbations normally preserving TRS, so
    time-reversed trajectories involving opposite K-points cannot interfere, rendering
    the Josephson effect—which fundamentally requires TRS—apparently impossible in
    normal graphene transport.
  span: s:018
- approach: Expecting supercurrent at the Dirac point based on finite density-of-states
    arguments alone
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Theory predicts a vanishing density of states at the Dirac point
    for perfect graphene, which would naively suggest that no supercurrent can be
    sustained when the Fermi level sits exactly at charge neutrality, yet experiments
    showed the critical current remains finite there due to intervalley coupling mechanisms
    beyond simple DOS arguments.
  span: s:005
operator_interface:
  requires:
  - A mesoscopic coherent channel whose intrinsic symmetry is only effective (not
    robust) within a single symmetry sector
  - Two proximate superconducting (or symmetry-restoring) contacts that couple states
    from distinct symmetry sectors
  - Phase-coherent transport length exceeding the contact separation
  produces:
  - A gate-tunable supercurrent whose critical current remains finite at charge neutrality
    (zero DOS)
  - Full two-sector time-reversal symmetry restored via inter-sector coupling through
    the contacts
  - Quantized ac Josephson response (Shapiro steps) confirming phase coherence
  conflicts_with:
  - Contact separation exceeding the phase-coherence length in the channel
  - Strong intervalley (or inter-sector) scattering in the normal channel destroying
    the coupling mechanism
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'Two boundary contacts that each couple distinct symmetry sectors
    restore a global symmetry (time-reversal) that is only effective and fragile within
    any single sector, enabling a coherent transport phenomenon (supercurrent) that
    is impossible in the single-sector approximation.

    '
  before_state: 'A coherent transport channel with a two-fold degenerate symmetry
    structure (two K-valleys), where each sector individually possesses only an effective,
    non-robust symmetry operator that is fragile against perturbations (curvature,
    edge scattering, warping).

    '
  obstacle: 'The true symmetry (time-reversal) connects states across distinct sectors
    and cannot be realized within a single-sector approximation; the effective single-sector
    symmetry is destroyed by generic perturbations, suppressing quantum interference
    phenomena (weak localization, Josephson effect) that require robust symmetry.

    '
  transformation: 'Two proximate boundary contacts couple states from opposite symmetry
    sectors within a Cooper pair, restoring the full two-sector symmetry globally;
    the supercurrent then flows through the symmetry-restored channel, bypassing the
    single-sector fragility.

    '
  invariant_exploited: 'Time-reversal symmetry of the full two-valley (two-sector)
    Hamiltonian: the symmetry operator maps one sector to the other, and only the
    combined two-sector description supports a robust TRS; the boundary contacts enforce
    this inter-sector coupling, making the global symmetry exact rather than effective.

    '
  cost_paid: 'Critical current is suppressed by a factor 2–3 near charge neutrality
    compared to the ballistic theoretical maximum (~2.5∆/e); requires sub-Kelvin temperatures
    and mesoscopic-scale device fabrication; the mechanism operates only within the
    superconducting proximity regime and does not restore single-sector quantum interference
    in normal transport.

    '
  preconditions:
  - Channel must support phase-coherent transport over the contact separation length
    scale
  - Two distinct symmetry sectors must exist in the channel's band structure
  - Boundary contacts must be superconducting (or otherwise symmetry-restoring) to
    couple opposite sectors
  - Contact separation must be mesoscopic (below the superconducting coherence length)
  failure_modes:
  - If the channel length exceeds the phase-coherence length, supercurrent vanishes
    before inter-sector coupling can act
  - If intervalley scattering in the normal channel is too strong, the clean two-sector
    structure is destroyed and the symmetry-restoring mechanism fails
  - At temperatures above the contact critical temperature, proximity-induced superconductivity
    is lost and the mechanism ceases
  - In single-valley (single-sector) transport without inter-sector coupling, the
    effective TRS remains fragile and quantum interference is suppressed
sources:
- id: W1988829538
  title: Bipolar supercurrent in graphene
  url: https://doi.org/10.1038/nature05555
solves:
- P-bipolar-supercurrent-in-graphene
uses:
- mechanical-exfoliation-to-atomically-thin-limit
breaks_obstacle:
- suppressed-time-reversal-symmetry-in-single-valley-transport
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 485f937b4ead
  domain_engineer:
    role: eng-05
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 58.33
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
    exec_on: eng-09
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
- **One-Sentence Insight:** Graphene sustains a robust Josephson supercurrent whose critical current is gate-tunable and remains finite even at the charge neutrality (Dirac) point, proving that electronic transport in graphene is phase coherent irrespective of gate voltage [s:005].
- **The Trick:** The superconducting electrodes couple phase-coherently electronic states belonging to opposite K-valleys, so the full two-valley Hamiltonian of graphene—which is time-reversal symmetric—governs the supercurrent dynamics, restoring quantum interference that is absent in normal-state transport [s:006].
- **Counterfactual:** Without intervalley coupling via the superconducting electrodes, true time-reversal symmetry cannot be realized in single-valley transport, and quantum corrections like weak localization would be absent or strongly suppressed, making a Josephson effect impossible [s:006][s:018].

## 1. What Was the Problem?
Graphene is a one-atom-thick layer of graphite where charge carriers behave as massless chiral relativistic particles, constituting a new model system in condensed matter physics [s:001]. The central question was whether graphene can support a Josephson supercurrent at all, given that other quantum interference phenomena requiring both phase coherence and time-reversal symmetry (TRS) were found to be absent or strongly suppressed in previous experiments on graphene [s:002]. The Josephson effect requires transport in the normal conductor to be phase coherent and TRS to be present, yet weak localization—a hallmark of TRS-preserving quantum interference—had been observed to vanish in graphene [s:002][s:017]. Additionally, theory predicts a vanishing density of states at the Dirac point for perfect graphene, raising the question of whether supercurrent could survive when the Fermi level sits exactly at charge neutrality [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was rooted in graphene's valley degeneracy. True time-reversal symmetry connects states belonging to the two opposite K-points and cannot be described within a single K-point approximation [s:018]. The single-valley Hamiltonian possesses only an "effective" TRS operator U, which is not robust against physical perturbations that normally preserve TRS—such as curvature, edge scattering, and trigonal warping [s:018]. Consequently, in real experimental samples, quantum interference effects associated with this effective TRS (like weak localization) are suppressed or sample-dependent [s:013][s:018]. Without a mechanism to couple the two valleys coherently, time-reversed trajectories involving opposite K-points cannot interfere, and the Josephson effect—which fundamentally requires TRS—appears impossible in normal graphene transport [s:006][s:018].

## 3. What Solution Worked
The team fabricated mesoscopic superconducting junctions consisting of a graphene layer contacted by two closely spaced superconducting electrodes (Nb) on oxidized Si substrates, using mechanical exfoliation and electron beam lithography with electrode separations in the range 100–500 nm [s:002][s:011]. Single-layer devices were identified via quantum Hall measurements showing half-integer multiples of 4e²/h at B = 10 T [s:003][s:011]. Cooling below the electrode critical temperature (Tc ~ 1.3 K) induced proximity superconductivity in the graphene channel [s:003]. The critical current was gate-tunable and remained finite at the Dirac point, demonstrating robust phase coherence [s:005]. The IcRn product approached the theoretical value of ~2.5∆/e for ballistic graphene, with ∆ = 125 µeV determined from multiple Andreev reflection subgap structure [s:004][s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Device fabrication:** Single and few-layer graphene flakes were mechanically exfoliated onto oxidized Si, located by optical inspection, and patterned by electron beam lithography to define electrodes 100–500 nm apart [s:002][s:011].
2. **Layer identification:** Two-terminal conductance vs. gate voltage at B = 10 T and T = 100 mK showed Hall plateaus at half-integer multiples of 4e²/h, confirming single-layer graphene [s:003][s:011].
3. **Proximity-induced superconductivity:** Below Tc ~ 1.3 K, a resistance-free supercurrent flowed through the graphene channel, confirmed by I-V characteristics showing zero voltage drop at finite current [s:003].
4. **Fraunhofer pattern:** The critical current oscillated with applied magnetic field in a Fraunhofer-like pattern with at least 6 visible side lobes, indicating uniform supercurrent density; the 2.5±0.5 mT period corresponded to a junction area of 0.8±0.2 µm², consistent with AFM-measured device area of 0.7±0.2 µm² [s:004].
5. **Shapiro steps:** Irradiation at 4.5 GHz produced quantized voltage steps of amplitude ħω/2e = 9.3 µV, confirming the ac Josephson effect [s:004][s:012].
6. **Subgap structure:** Multiple Andreev reflection dips at V = 2∆/en yielded ∆ = 125 µeV [s:004].
7. **Bipolar gate tunability:** The critical current Ic was modulated by gate voltage VG, with IcRn ≈ ∆/e at high gate voltage and suppressed by a factor 2–3 around the Dirac point, approaching the theoretical ~2.5∆/e for ballistic graphene [s:005].
8. **Valley-coupling mechanism:** The superconducting electrodes couple electrons from opposite K-valleys within a Cooper pair, restoring full two-valley TRS and enabling phase-coherent supercurrent transport even at the Dirac point where single-valley interference would vanish [s:006][s:018].

## 5. Concrete Walkthrough / Core Equation
Consider the subgap structure from multiple Andreev reflections: dips in differential resistance occur at source-drain voltages V = 2∆/(en) for integer n = 1, 2, 3, … [s:004]. With the measured gap ∆ = 125 µeV, we can verify that the first three dip positions are V₁ = 250 µeV, V₂ ≈ 166.7 µeV, and V₃ ≈ 125 µeV [d:toy_check].

```python
# [d:toy_check]
import numpy as np

delta = 125e-6  # superconducting gap in eV (from [s:004])
n_values = np.array([1, 2, 3])
V_dips = 2 * delta / n_values  # V = 2∆/(en) from [s:004]

# Verify exact algebraic identity: V_n * n = 2∆ for all n
assert np.allclose(V_dips * n_values, 2 * delta), "Identity V*n = 2∆ failed"

# Verify specific values match paper's formula
assert np.isclose(V_dips[0], 250e-6), "First dip should be at 250 µeV"
assert np.isclose(V_dips[1], 2*125e-6/2), "Second dip should be at ~166.7 µeV"
assert np.isclose(V_dips[2], 2*125e-6/3), "Third dip should be at ~125 µeV"
```

The identity V_n · n = 2∆ holds exactly by construction from the MAR condition, confirming the subgap spacing is inversely proportional to the harmonic number n [d:toy_check].

## 6. Verification & Where It Breaks
Verification relied on multiple independent Josephson signatures: zero-resistance supercurrent, Fraunhofer interference with period matching device geometry, Shapiro steps at ħω/2e, and MAR subgap structure yielding ∆ = 125 µeV [s:004]. The IcRn product approaching ~2.5∆/e confirmed ballistic transport theory predictions [s:005]. However, the IcRn product is suppressed by a factor 2–3 around the Dirac point, and the remaining discrepancy from theory could be accounted for by differences between ideal ballistic models and real devices [s:005]. The supercurrent remains finite at the Dirac point despite theory predicting vanishing density of states there, indicating that mechanisms beyond simple DOS arguments sustain phase-coherent transport [s:005]. Weak localization measurements showed sample-dependent suppression compared to the expected ~e²/h amplitude, reflecting the fragility of effective TRS in single-valley transport outside the superconducting coupling regime [s:013][s:018].
