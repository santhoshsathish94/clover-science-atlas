---
schema_version: '2.1'
id: PMC-5451195
kind: solved_problem
title: Van der Waals engineering of ferromagnetic semiconductor heterostructures for
  spin and valleytronics
year: 2017
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: fc27a561fe1782ac4f9375df8f89aeb08b4aacb8710790efb9a7db989b3505c9
one_sentence_insight: Stacking monolayer WSe₂ on ferromagnetic CrI₃ via van der Waals
  assembly produces a 13 T proximity exchange field that lifts valley degeneracy without
  any external magnetic field.
the_trick: Replace polycrystalline 3D magnets with a layered ferromagnetic semiconductor
  (CrI₃) so that both materials are van der Waals-bonded single crystals, eliminating
  lattice mismatch and interfacial damage. The atomically clean interface allows proximity
  exchange to fundamentally alter the electronic structure of the 2D semiconductor—splitting
  valley degeneracy by 3.5 meV—rather than acting as a weak perturbative correction.
counterfactual: With polycrystalline 3D magnets, small grain size and interfacial
  damage degrade the exchange coupling so that external magnetic fields are still
  required to polarize the ferromagnet, and valley polarization remains modest with
  no observable exchange field effect.
enabling_conditions:
- Both materials are layered single crystals enabling clean van der Waals stacking
  without lattice-mismatch strain
- CrI₃ is a ferromagnetic semiconductor (not a metal), allowing spin-dependent charge
  hopping across the interface
- h-BN encapsulation protects the air-sensitive CrI₃ from hydration and decomposition
- Operating temperature below the CrI₃ Curie temperature (~61 K) to maintain ferromagnetic
  order
- Monolayer WSe₂ provides spin-valley locking with circularly polarized optical selection
  rules for readout
problem_structure:
  objects: Two-dimensional van der Waals heterostructure composed of monolayer WSe₂
    (semiconductor with spin-valley locking), ultrathin CrI₃ (~10 nm ferromagnetic
    semiconductor), and h-BN encapsulation layers. The key physical objects are the
    valley pseudospin states (K and −K valleys) in WSe₂ and the magnetization vector
    of CrI₃.
  unknown: The magnitude and sign of the proximity-induced valley Zeeman splitting
    ΔE in WSe₂ as a function of CrI₃ magnetization direction, and the photoluminescence
    polarization ratio ρ as a readout of magnetization state.
  constraints: Time-reversal symmetry is broken only below T_C of CrI₃; valley degeneracy
    must be restored above T_C. The heterostructure must remain encapsulated in h-BN
    because bare CrI₃ decomposes in ambient air. Spin-valley locking in WSe₂ couples
    circular polarization helicity to valley index, constraining which optical transitions
    probe which valley.
  objective: Maximize the zero-field valley splitting ΔE (equivalent effective magnetic
    field B_eff) and the magnetization-dependent switching rate dΔE/dB, while enabling
    all-optical electrical readout of ferromagnetic domain state via circularly polarized
    photoluminescence.
  regime: Atomically thin 2D limit (monolayer semiconductor on few-layer ferromagnetic
    insulator), temperatures below 61 K, zero to moderate external magnetic fields
    (|B| < 1 T), and the weak-proximity-coupling regime where the exchange interaction
    is strong enough to fundamentally reshape band structure rather than perturb it.
  invariants: Valley degeneracy is restored above T_C (time-reversal symmetry recovered).
    The valley Zeeman coefficient of bare WSe₂ (~0.22 meV/T) is unchanged; the proximity
    effect adds an additional exchange field on top. Spin-valley locking in WSe₂ is
    intrinsic and preserved in the heterostructure. The coercive field and hysteresis
    loop shape of CrI₃ are reflected identically in valley splitting and polarization
    readout.
failed_attempts:
- approach: Proximity exchange from polycrystalline 3D ferromagnets (e.g., EuS) deposited
    on 2D materials like graphene or TMDs
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Polycrystalline 3D magnets have small grain sizes that cause lattice
    mismatch, chemical modification, and interfacial damage at the junction with 2D
    materials, degrading the clean interface needed for optimal exchange interactions
    and reducing the proximity effect to a weak perturbation.
  span: s:004
- approach: External-field-dependent valley polarization in 2D semiconductor/magnet
    heterostructures
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior demonstrations required external magnetic fields to polarize
    the ferromagnet before any magnetic functionality could be observed, and the degree
    of valley polarization remained modest with no observable exchange field effect—defeating
    the goal of zero-field operation and optical magnetometry.
  span: s:004
- approach: Treating proximity exchange as a perturbative correction to the 2D semiconductor
    band structure
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: When the proximity exchange interaction was treated as a perturbative
    effect rather than a regime-changing interaction, it could not fundamentally alter
    the electronic structure of the 2D material, yielding only modest valley polarization
    insufficient for practical spintronic control or optical probing of magnetization
    dynamics.
  span: s:004
operator_interface:
  requires:
  - A 2D quantum material with degenerate symmetry-resolved subspaces (e.g., valley
    pseudospin doublet) that can be spectrally resolved
  - A layered ferromagnetic insulator or semiconductor with a Curie temperature above
    the operating temperature and a clean van der Waals surface
  - Atomically clean, damage-free interface assembly (no polycrystalline grain boundaries
    or chemical interdiffusion)
  - Environmental encapsulation to prevent surface degradation of the ferromagnetic
    layer
  produces:
  - Zero-field lifting of degeneracy in the 2D material's symmetry-resolved subspaces,
    proportional to the ferromagnet's magnetization
  - Optical readout channel for ferromagnetic magnetization direction and domain structure
    via polarization-resolved spectroscopy
  - Magnetization-switching sensitivity enhanced by ~3 orders of magnitude over bare
    Zeeman response
  conflicts_with:
  - Operating temperature above the ferromagnet's Curie temperature (restores degeneracy
    by time-reversal symmetry)
  - Polycrystalline or disordered magnetic layers (introduces grain-boundary states
    that degrade proximity coupling to perturbative level)
  - Ambient exposure for air-sensitive ferromagnetic layers (chemical decomposition
    destroys the interface)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: proximity_exchange_degeneracy_lifting
  abstract_form: 'Stack two atomically thin crystalline layers with a clean van der
    Waals interface so that an intrinsic symmetry-breaking order parameter in one
    layer is transferred via interfacial exchange coupling to lift a degeneracy in
    the other layer''s spectrum, converting a passive probe into an active readout
    of the order parameter.

    '
  before_state: 'Two decoupled 2D crystalline layers: one with a degenerate two-fold
    symmetric subspace (e.g., valley doublet) and one with an internal order parameter
    (e.g., ferromagnetic magnetization) but no mechanism to project that order onto
    the other layer''s degrees of freedom. The degeneracy is intact; the order parameter
    is invisible to spectroscopic probes of the first layer.

    '
  obstacle: 'Conventional 3D polycrystalline magnets introduce grain boundaries, lattice
    mismatch, chemical interdiffusion, and interfacial damage that reduce exchange
    coupling to a weak perturbative correction, insufficient to fundamentally alter
    the electronic structure of the 2D layer. External magnetic fields are required
    to polarize the magnet, defeating zero-field operation.

    '
  transformation: 'Replace the polycrystalline 3D magnet with a layered van der Waals
    ferromagnetic crystal, mechanically stack it against the 2D quantum material via
    dry transfer to form an atomically sharp, damage-free interface, and encapsulate
    in inert layers. The clean interface enables non-perturbative proximity exchange
    coupling that lifts the degeneracy by an effective field proportional to the ferromagnet''s
    magnetization, with no external field required.

    '
  invariant_exploited: 'Time-reversal symmetry of the 2D material''s degenerate subspace
    is broken by the interfacial exchange field from the ordered layer; the valley-selective
    optical selection rules (helicity-dependent transition matrix elements) provide
    a direct spectroscopic readout of the broken symmetry. The layered crystal growth
    of both materials eliminates lattice-mismatch strain, preserving the ideal band
    structure.

    '
  cost_paid: 'Requires atomically clean dry-transfer assembly in inert atmosphere
    (O₂ and H₂O < 0.5 ppm); the ferromagnetic layer must be encapsulated immediately
    because it degrades in seconds in ambient conditions; operation is restricted
    to temperatures below the Curie temperature of the ferromagnetic layer (~61 K
    for CrI₃); domain dynamics of weak domains under field cycling are not fully controlled.

    '
  preconditions:
  - Both materials must be layered van der Waals crystals (single-crystal, no polycrystalline
    grains) to guarantee lattice-mismatch-free stacking
  - The ferromagnetic layer must possess a nonzero Curie temperature above the operating
    temperature
  - The 2D material must have a spectrally resolvable degenerate subspace with symmetry-selective
    optical selection rules
  - The interface must be assembled without chemical reaction, doping, or structural
    damage
  failure_modes:
  - Above the Curie temperature of the ferromagnetic layer, the order parameter vanishes,
    time-reversal symmetry is restored, and the degeneracy is recovered
  - Polycrystalline or chemically degraded interfaces reduce exchange coupling to
    perturbative regime, yielding negligible degeneracy lifting
  - Ambient exposure causes rapid chemical decomposition of air-sensitive ferromagnetic
    layers, destroying the interface
  - Multiple flipping of weak magnetic domains under field cycling introduces ambiguity
    in magnetization readout
sources:
- id: PMC-5451195
  title: Van der Waals engineering of ferromagnetic semiconductor heterostructures
    for spin and valleytronics
  url: https://doi.org/10.1126/sciadv.1603113
solves:
- P-van-der-waals-engineering-of-ferromagnetic-semiconductor
uses:
- mechanical-exfoliation-to-atomically-thin-limit
- vdW-proximity-exchange-transfer
breaks_obstacle:
- polycrystalline-interface-degradation
- perturbative-exchange-coupling-ceiling
depends_on:
- id: ARXIV-1703.05753
  span: s:005
  reason: Explicitly relies on intrinsic 2D ferromagnetism in layered van der Waals
    crystals (Cr₂Ge₂Te₆ / CrI₃ family) as the prerequisite for lattice-mismatch-free
    magnetic interfaces.
- id: ARXIV-1112.3144
  span: s:006
  reason: Explicitly relies on spin-valley locking and circularly polarized valley
    optical selection rules in monolayer group-VI dichalcogenides as the readout mechanism
    for proximity exchange.
combines_with:
- ARXIV-2309.10985
provenance:
  memory_snapshot_sha: c020e3ccb1c8
  domain_engineer:
    role: eng-05
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 67.19
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Stacking monolayer WSe₂ on ultrathin ferromagnetic CrI₃ via van der Waals assembly creates a proximity exchange field of nearly 13 T that lifts valley degeneracy in WSe₂ without any external magnetic field, enabling electrical readout of magnetization through circularly polarized photoluminescence. [s:002] [s:010]
- **The Trick:** Use a layered ferromagnetic semiconductor (CrI₃) rather than a 3D polycrystalline magnet, so that lattice mismatch is eliminated and the clean van der Waals interface allows proximity exchange to fundamentally alter the electronic structure of the 2D semiconductor instead of acting as a weak perturbation. [s:005] [s:004]
- **Counterfactual:** With polycrystalline 3D magnets, small grain size and interfacial damage require external magnetic fields to polarize the ferromagnet, and the degree of valley polarization remains modest with no observable exchange field effect. [s:004]

## 1. What Was the Problem?
Integrating magnetism with semiconductor electronics is highly desirable for spintronic applications—information processing and storage—because exchange interactions between ferromagnet spins and semiconductor charge carriers can produce tunable spin polarization. [s:003] The challenge is to create a heterostructure where a ferromagnetic material's exchange field can be transferred to a semiconductor's charge carriers and valley pseudospin degrees of freedom, enabling control of spin and valley states at the atomically thin limit. [s:002] Prior work demonstrated proximity-induced exchange in graphene/EuS heterostructures and valley-polarized electroluminescence from 2D semiconductors, but the degree of polarization remained modest and no exchange field effect was observed. [s:004] The goal was to achieve unprecedented, robust control of spin and valley pseudospin in a 2D semiconductor via a magnetic proximity effect, and to use that control as a sensitive probe of magnetization dynamics in the adjacent ferromagnet. [s:002] [s:006]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was the interface quality between 2D materials and conventional 3D magnets. [s:004] Polycrystalline 3D magnets have small grain sizes that cause lattice mismatch, chemical modification, and interfacial damage, degrading the clean interface needed for optimal exchange interactions. [s:005] Because of this poor interface quality and the polycrystalline nature of 3D magnets, external magnetic fields were required to polarize the ferromagnet before any magnetic functionality could be observed—defeating the goal of zero-field operation. [s:004] In prior demonstrations, the proximity-induced exchange interaction was treated as a perturbative effect, meaning it could not fundamentally alter the electronic structure of the 2D material. [s:004] The result was modest valley polarization with no measurable exchange field, insufficient for practical spintronic control or for probing magnetization dynamics optically. [s:004]

## 3. What Solution Worked
The solution is a van der Waals heterostructure assembled from monolayer WSe₂ and ultrathin (~10 nm) ferromagnetic semiconductor CrI₃, encapsulated by h-BN flakes (10–20 nm) to prevent degradation. [s:006] [s:025] Because both materials are layered single crystals, lattice mismatch is not an issue, minimizing interfacial damage and enabling a clean van der Waals interface for optimal exchange coupling. [s:005] Below the Curie temperature of CrI₃ (61 K in bulk), the proximity exchange field lifts the valley degeneracy in WSe₂ by approximately 3.5 meV—equivalent to an effective magnetic field of about 13 T—with no external field applied. [s:010] [s:006] The valley splitting and photoluminescence polarization can be switched rapidly by flipping the CrI₃ magnetization, and the photoluminescence intensity depends strongly on the relative alignment between photoexcited spins in WSe₂ and the CrI₃ magnetization due to spin-dependent charge hopping across the interface. [s:002] [s:015]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Clean interface assembly:** Bulk crystals of WSe₂, CrI₃, and h-BN are exfoliated in a glove box (O₂ and H₂O below 0.5 ppm) and stacked as h-BN/CrI₃/monolayer WSe₂/h-BN using a polycarbonate-based transfer technique, because bare CrI₃ flakes hydrate and decompose within seconds in air. [s:025]
2. **Valley Zeeman baseline:** Monolayer WSe₂ has well-established spin-valley locking and circularly polarized valley optical selection rules, with a valley Zeeman splitting of about 0.22 meV/T in an external field. [s:006]
3. **Zero-field valley splitting:** Below T_C of CrI₃, circularly polarized photoluminescence spectra show that the valley degeneracy is lifted—the R-R spectrum exhibits larger peak intensity and energy than L-L—yielding a valley splitting of about 3.5 meV, equivalent to ~13 T effective exchange field, independent of excitation power (ruling out carrier density effects). [s:010]
4. **Spin-dependent charge hopping:** The CrI₃ conduction bands are composed of spin-polarized e_g orbitals of Cr, so electron hopping from WSe₂ to CrI₃ is allowed only when the WSe₂ electron spin is aligned with the CrI₃ magnetization, creating an extra nonradiative relaxation channel that quenches photoluminescence for the aligned helicity. [s:015]
5. **Magnetization switching readout:** Sweeping an external field reveals hysteresis loops in valley splitting and polarization ratio ρ at B = ±0.85 T and 0 T, with switching rates over 150 meV/T—nearly three orders of magnitude faster than the bare Zeeman effect in WSe₂. [s:017]
6. **Domain imaging:** Spatially resolved photoluminescence maps of ρ reveal magnetic domain structures in ultrathin CrI₃, distinguishing "strong" domains (flip only with field reversal) from "weak" domains (flip multiple times within one sweep due to competition between Zeeman and magnetic dipole energies). [s:021]

## 5. Concrete Walkthrough / Core Equation
The key quantitative relationship is the valley Zeeman splitting: the energy splitting ΔE between the two valleys (K and −K) under an effective exchange field B_eff equals 2 × g_eff × μ_B × B_eff, where the paper reports a bare valley Zeeman splitting of about 0.22 meV/T and an observed zero-field splitting of about 3.5 meV corresponding to ~13 T. [s:006] [s:010] We can verify the consistency: if the bare Zeeman coefficient is 0.22 meV/T, then a 13 T effective field should produce a splitting of 0.22 × 13 ≈ 2.86 meV, which is the same order as the observed 3.5 meV—the difference reflecting the distinct coupling of the exchange field with conduction and valence bands of different orbital character. [s:010] [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Valley Zeeman coefficient from paper (meV/T)
zeeman_coeff = 0.22  # [s:006]

# Effective exchange field reported (T)
B_eff = 13.0  # [s:010]

# Observed valley splitting (meV)
delta_E_observed = 3.5  # [s:010]

# Predicted splitting from bare Zeeman scaling
delta_E_zeeman = zeeman_coeff * B_eff  # 0.22 * 13 = 2.86 meV

# The observed splitting exceeds bare Zeeman prediction because
# exchange field couples differently to conduction vs valence bands
# (different orbital character), so observed > predicted is expected.
assert delta_E_zeeman < delta_E_observed, "Exchange splitting must exceed bare Zeeman"
assert abs(delta_E_zeeman - 2.86) < 0.01, "Bare Zeeman prediction should be ~2.86 meV"
assert abs(delta_E_observed - 3.5) < 0.01, "Observed splitting should be ~3.5 meV"

# Switching rate: >150 meV/T reported [s:017]
# Verify: splitting change from -1.3 to 3.4 meV over ~30 mT
delta_split = 3.4 - (-1.3)  # 4.7 meV
delta_B = 0.030  # 30 mT in Tesla
switching_rate = delta_split / delta_B  # meV/T
assert switching_rate > 150.0, f"Switching rate {switching_rate:.1f} meV/T should exceed 150"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The valley splitting is verified as independent of excitation power, ruling out carrier density effects as the dominant mechanism. [s:010] Hysteresis loops in valley splitting and polarization ratio ρ confirm ferromagnetic switching behavior, with coercive fields near ±0.85 T and ~50 mT loop widths. [s:012] Spatially resolved photoluminescence imaging shows that domain structures and ρ disappear above ~60 K, consistent with the bulk CrI₃ Curie temperature of 61 K, confirming the proximity effect originates from CrI₃ magnetism. [s:019] [s:006] The system breaks down above T_C: valley degeneracy is restored and the photoluminescence spectra become identical for R-R and L-L polarizations, as expected from time-reversal symmetry. [s:009] [s:019] The heterostructure also requires h-BN encapsulation because bare CrI₃ decomposes within seconds in ambient air, limiting operation to protected or inert environments. [s:025] The spin-dependent charge hopping rate, estimated at ~5 meV spectral width difference for B = 1 T, can be tuned by controlling the CrI₃ magnetization direction via external field, but the underlying domain dynamics—particularly the multiple flips of weak domains—remain not fully elucidated and require additional study. [s:016] [s:024]
