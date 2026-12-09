---
schema_version: '2.1'
id: W3186755990
kind: solved_problem
title: Orthogonal-array dynamic molecular sieving of propylene/propane mixtures
year: 2021
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c7117d7c9f508c0366fb8bcc24fb4273ebec3fabc28b18927aacf0f1342587b4
one_sentence_insight: XXU-3 achieves polymer-grade propylene in a single cycle by placing dynamic gate-opening
  pockets perpendicular to a one-dimensional channel, so each molecule passes only one gate instead of
  many.
the_trick: The design arranges interaction-induced molecular pockets orthogonally (perpendicular) to the
  1D diffusion channel rather than in tandem along it, so a gas molecule encounters only a single pocket
  gate instead of a long series of sequential apertures. Because the pocket aperture opens at a pressure
  roughly five times lower for C₃H₆ than for C₃H₈ at 303 K, propylene preferentially triggers gate-opening
  and docks selectively while propane passes through unadsorbed at the same partial pressure, combining
  high selectivity with fast single-gate kinetics.
counterfactual: Without the orthogonal arrangement, dynamic gates placed in tandem along the channel force
  molecules to push through many independent apertures sequentially, leading to slow adsorption–desorption
  kinetics and reduced energy efficiency. Purely rigid size-exclusion sieves fail entirely because C₃H₆
  and C₃H₈ have nearly identical kinetic diameters (19.34 vs. 18.17 Å² cross-sectional area), making rigid
  apertures unable to discriminate between them.
enabling_conditions:
- Monoclinic Co-MOF framework (space group P2₁/c) with 1D channels of ~4.5 Å × 5.3 Å along the a-axis
  providing fast mass transport.
- Gourd-shaped molecular pockets with a 3.7 Å aperture that dynamically opens to 4.4 Å upon guest adsorption,
  enabling interaction-induced gate-opening.
- Differential gate-opening pressure between C₃H₆ and C₃H₈ (~5× lower for C₃H₆ at 303 K) arising from
  distinct binding interactions with carboxylate oxygens, triazole nitrogen, and C–H···π contacts with
  pyridine rings.
- Cooperative but low-barrier pocket opening confirmed by DFT, with pyridine–triazole dihedral rotation
  from 34° to 28° upon second C₃H₆ loading.
- Framework stability over 50 consecutive adsorption–desorption cycles and under 50% relative humidity.
problem_structure:
  objects: A crystalline porous coordination polymer (MOF) with one-dimensional channels and embedded
    dynamic molecular pockets; two guest species (C₃H₆ and C₃H₈) with nearly identical kinetic diameters
    but different adsorption interaction energies; gate-opening pressures as pressure-dependent step-function
    thresholds for each guest.
  unknown: The equilibrium and dynamic selectivity map—specifically, whether a single adsorption–desorption
    cycle can yield ≥ 99.5% purity propylene from an equimolar C₃H₆/C₃H₈ mixture, and what pocket geometry
    and gate-opening pressure differential are required to achieve it.
  constraints: C₃H₆ and C₃H₈ have very similar kinetic diameters (19.34 Å² vs. 18.17 Å² cross-sectional
    area), ruling out purely rigid size exclusion. The channel must remain one-dimensional for fast kinetics.
    Pocket aperture must be small enough (3.7 Å activated) to discriminate but large enough to open dynamically.
    Operating conditions are 303 K and moderate pressures; polymer-grade purity (≥ 99.5%) is a hard threshold.
  objective: Maximize single-cycle selectivity and productivity for C₃H₆/C₃H₈ separation, achieving polymer-grade
    purity (≥ 99.5%) with high throughput (L kg⁻¹) in a single adsorption–desorption cycle.
  regime: Moderate-pressure (sub-bar to few-bar) gas adsorption at 303 K in microporous crystalline solids;
    equimolar binary mixture; single-component and mixed-gas breakthrough conditions.
  invariants: The 1D channel topology and pocket geometry are fixed by the crystal structure (space group
    P2₁/c). The gate-opening pressure ratio (~5× for C₃H₆ vs. C₃H₈) is an intrinsic material property
    set by binding-site interaction energies. Framework topology and BET surface area (588 m² g⁻¹) remain
    stable across cycling and humidity exposure.
failed_attempts:
- approach: Rigid molecular sieving via size exclusion (e.g., SIFSIX-14-Cu-i / UTSA-200)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Rigid size exclusion works when molecules differ substantially in size (e.g., C₂H₄ at
    4.2 Å vs. C₂H₂ at 3.3 Å through a 3.4 Å aperture), but C₃H₆ and C₃H₈ have nearly identical kinetic
    diameters (19.34 Å² vs. 18.17 Å² cross-sectional area), making rigid apertures incapable of discriminating
    between them.
  span: s:005
- approach: Tandem-array of rigid apertures along a 1D channel
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Placing many rigid apertures in series along a 1D channel achieves high selectivity by
    size exclusion, but matching-sized molecules must sequentially push through many independent gates,
    causing slow adsorption–desorption kinetics and poor energy efficiency that scales unfavorably with
    the number of apertures.
  span: s:005
- approach: Flexible MOFs with interaction-induced dynamic sieving (e.g., MAF-41)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Flexible MOFs demonstrated that interaction-induced gate-opening can separate molecules
    of similar size by exploiting adsorption-energy differences, but the gates were still arranged in
    tandem along the channel, meaning molecules had to push through many independent gates sequentially,
    making low kinetics and associated energy penalties inevitable.
  span: s:007
operator_interface:
  requires:
  - A one-dimensional transport channel with well-defined cross-section
  - A set of gate sites whose opening thresholds differ by at least a factor of ~3 in the target pressure
    window
  - Guest species with sufficiently different interaction energies to trigger differential gate-opening
  - Operating pressure window that lies between the two gate-opening thresholds
  produces:
  - Selective admission of one species with near-infinite selectivity in the inter-threshold pressure
    window
  - Single-gate traversal per admission event, decoupling selectivity from sequential gate count
  - High productivity due to unimpeded 1D mass transport along the channel
  conflicts_with:
  - Operating pressures above both gate-opening thresholds, where co-admission of the slower species destroys
    selectivity
  - Species pairs with nearly identical adsorption thermodynamics, where differential gate-opening cannot
    be triggered
  - Non-1D or branched channel geometries, where orthogonal pocket placement cannot guarantee single-gate
    traversal
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: orthogonal_gated_selective_admission
  abstract_form: 'Arrange responsive gate sites perpendicular to a single transport channel so that each
    guest must traverse only one gate (not many in tandem), and exploit a differential opening-pressure
    threshold between two gate types to selectively admit one species while excluding the other.

    '
  before_state: 'A transport channel with multiple gate sites arranged in tandem along its length, where
    each gate independently admits or blocks a species based on size or energy, causing matched-size species
    to face sequential kinetic barriers at every gate.

    '
  obstacle: 'When two species have nearly identical dimensions, rigid size-exclusion gates cannot discriminate
    them; and when gates are placed in tandem along a 1D channel, even dynamic (flexible) gates impose
    a compounding kinetic penalty because each molecule must sequentially open many independent gates,
    degrading throughput and energy efficiency.

    '
  transformation: 'Relocate the responsive gate sites from positions in tandem along the channel to positions
    orthogonal (perpendicular) to it, so that a molecule encounters at most one gate per admission event;
    then engineer the gate-site interaction energies so that the two target species trigger gate-opening
    at substantially different pressures (e.g., ~5× ratio), creating a pressure window in which only the
    desired species is admitted.

    '
  invariant_exploited: 'The differential adsorption enthalpy between two similar-sized species, which
    shifts their respective gate-opening pressures; combined with the geometric orthogonality of gate
    placement relative to the transport axis, this ensures that selectivity is determined by a single
    thermodynamic threshold rather than compounding through N sequential gates.

    '
  cost_paid: 'The orthogonal pocket geometry reduces the effective channel cross-section at gate sites
    (aperture 3.7 Å in a ~4.5 × 5.3 Å channel), requiring framework flexibility to open dynamically; non-selective
    co-adsorption at secondary sites (channel walls, inter-particle voids) introduces a desorption tail
    that reduces effective productivity below the ideal single-site selectivity limit.

    '
  preconditions:
  - A 1D diffusion channel with cross-section large enough to admit both species through the non-gated
    pathway
  - Gate sites whose interaction energies with the two target species differ sufficiently to produce a
    pressure-threshold ratio of at least ~3×
  - An operating pressure window strictly between the two gate-opening thresholds
  - Framework flexibility (dynamic gate-opening) rather than purely rigid apertures
  failure_modes:
  - At pressures exceeding both gate-opening thresholds, the slower species also opens gates and co-adsorbs,
    collapsing selectivity
  - For species pairs with nearly identical adsorption thermodynamics, the gate-opening pressures converge
    and differential admission fails
  - Non-selective binding at secondary sites (channel surfaces, defects) introduces co-adsorption that
    degrades purity and requires extended purge steps
  - Framework rigidity or pore blockage (e.g., by moisture or defects) prevents dynamic gate-opening,
    reverting to rigid sieving with poor matched-size discrimination
sources:
- id: W3186755990
  title: Orthogonal-array dynamic molecular sieving of propylene/propane mixtures
  url: https://doi.org/10.1038/s41586-021-03627-8
solves:
- P-orthogonal-array-dynamic-molecular-sieving-of-propylene-
uses:
- differential-threshold-gated-selective-admission
- orthogonal-gate-array-parallelization
breaks_obstacle:
- tandem-gate-sequential-kinetic-penalty
- rigid-size-exclusion-fails-near-matched-sizes
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 51.95
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** XXU-3 achieves polymer-grade propylene from an equimolar C₃H₆/C₃H₈ mixture in a single adsorption–desorption cycle by embedding dynamic molecular pockets along a one-dimensional diffusion channel, where the pockets open to C₃H₆ and C₃H₈ at substantially different pressures, enabling selective docking of C₃H₆ while the 1D channel ensures fast mass transport [s:003][s:008].
- **The Trick:** The "orthogonal-array dynamic molecular sieving" design places interaction-induced gate-opening pockets perpendicular to (not in tandem along) the 1D channel, so gas molecules need only pass through a single pocket gate rather than many sequential rigid apertures, combining high selectivity with fast kinetics [s:008].
- **Counterfactual:** A purely rigid tandem-array sieve (e.g., SIFSIX-14-Cu-i style) achieves high selectivity by size exclusion but forces molecules to push through many independent gates, leading to slow adsorption–desorption kinetics and reduced energy efficiency [s:005].

## 1. What Was the Problem?

Propylene (C₃H₆) is a critical petrochemical feedstock with global production projected to exceed 130 million metric tons in 2023 [s:004]. Industrial steam cracking and fluid catalytic cracking produce crude C₃H₆ that still contains 40–50 % propane (C₃H₈), which must be removed before polymerization [s:004][s:022]. The standard purification method—cryogenic distillation—operates at ultra-low temperatures (183–233 K) because C₃H₆ and C₃H₈ have close and low boiling points, making it extremely energy-intensive [s:004]. Adsorption-based separation is a promising energy-efficient alternative, but achieving polymer-grade purity (≥ 99.5 %) from an equimolar C₃H₆/C₃H₈ mixture in a single adsorption–desorption cycle had not been demonstrated with any MOF material prior to this work [s:022]. The challenge is that C₃H₆ and C₃H₈ have very similar kinetic diameters (19.34 Å² vs. 18.17 Å² cross-sectional area), making size-based sieving alone insufficient [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Rigid molecular sieving works well for molecules with distinctly different sizes, as demonstrated by SIFSIX-14-Cu-i (UTSA-200) which excluded C₂H₄ (4.2 Å) while admitting C₂H₂ (3.3 Å) through a 3.4 Å aperture [s:005]. However, for C₃H₆ and C₃H₈ whose sizes are nearly matched, rigid size exclusion cannot discriminate effectively [s:007]. The tandem-array of rigid apertures along a 1D channel is a double-edged sword: high selectivity is achieved by excluding larger molecules, but matching-sized molecules must bump through many apertures, leading to slow adsorption–desorption kinetics and poor energy efficiency [s:005]. Flexible MOFs like MAF-41 showed that interaction-induced (dynamic) sieving can separate molecules of similar size by exploiting differences in adsorption energy to trigger gate-opening, but rational design and control of local flexibility for dynamic molecular sieving remained difficult [s:007]. Prior dynamic MOFs still placed gates in tandem along the channel, meaning gas molecules had to push through many independent gates sequentially, making low kinetics and associated energy penalties inevitable [s:008].

## 3. What Solution Worked

The team synthesized XXU-3, a cobalt-based MOF with a monoclinic structure (space group P2₁/c) featuring 1D channels (~4.5 Å × 5.3 Å) along the crystallographic a-axis with embedded "gourd-shaped" molecular pockets that open to the channel [s:010][s:011]. The key design innovation is orthogonal-array dynamic molecular sieving: the molecular pockets sit perpendicular to the 1D diffusion channel, so a gas molecule only needs to pass through one pocket gate (rather than many tandem gates) to be selectively adsorbed [s:008]. The pocket aperture in the activated framework is 3.7 Å, but it dynamically opens to 4.4 Å upon C₃H₈ adsorption and further upon C₃H₆ adsorption, with the gate-opening pressure for C₃H₈ approximately 5 times higher than for C₃H₆ at 303 K [s:014][s:018]. This pressure differential means C₃H₆ preferentially opens the pockets and is selectively adsorbed, while C₃H₈ largely passes through unadsorbed at the same partial pressure [s:014]. Breakthrough experiments confirmed that XXU-3a is the first MOF to produce polymer-grade C₃H₆ (≥ 99.5 %) from an equimolar C₃H₆/C₃H₈ mixture in a single adsorption–desorption cycle, with record-high productivity [s:003][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Synthesis:** Solvothermal reaction of H₂MPTBDC linker with Co(II) chloride in DMA/methanol at 120 °C for 12 h yields XXU-3 crystals; activation at 150 °C under vacuum for 24 h removes solvent to give XXU-3a with a BET surface area of 588 m² g⁻¹ and narrow pore size distribution centered at 5.6 Å [s:010][s:011].
2. **Structural design:** The framework contains 1D channels (~4.5 Å × 5.3 Å cross-section, 23.85 Å²) along the a-axis, with "gourd-shaped" apertures (3.7 Å in the activated state) connecting to molecular pockets [s:011][s:009].
3. **Differential gate-opening:** Single-crystal-to-single-crystal transformations upon C₃H₆ or C₃H₈ exposure reveal that pockets are preferential binding sites; the aperture opens from 3.7 Å to 4.4 Å upon C₃H₈ loading, and further upon C₃H₆ loading, with C₃H₆ triggering gate-opening at ~5× lower pressure than C₃H₈ at 303 K [s:017][s:018][s:014].
4. **Selective binding interactions:** C₃H₆ in the pocket forms weak interactions with carboxylate oxygens (2.45 Å, 3.38 Å), a triazole nitrogen (2.91 Å), and a C–H···π interaction with a pyridine ring (2.87 Å); C₃H₈ forms analogous but energetically less favorable contacts requiring higher pressure to open the gate [s:018].
5. **DFT confirmation:** DFT calculations show that loading a second C₃H₆ into an already-opened pocket requires rotation of the pyridine–triazole dihedral angle from 34° to 28°, with a small energy difference between relaxed and fixed geometries, indicating cooperative but low-barrier pocket opening [s:020].
6. **Breakthrough performance:** At 1.0 mL min⁻¹ and 303 K, XXU-3a completely separates equimolar C₃H₆/C₃H₈, with C₃H₈ eluting first at high purity (no detectable C₃H₆) and C₃H₆ breaking through later at ≥ 99.5 % purity; productivity reaches 34.2 L kg⁻¹ at 1.0 mL min⁻¹ and 53.5 L kg⁻¹ at 6.0 mL min⁻¹ [s:022][s:025].
7. **Stability and recyclability:** XXU-3a retains performance over 50 consecutive C₃H₆ adsorption–desorption cycles and 8 mixed-gas cycles, and maintains separation under 50 % relative humidity [s:027].

## 5. Concrete Walkthrough / Core Equation

The core selectivity mechanism relies on the differential gate-opening pressure: C₃H₆ opens the molecular pocket at a pressure ~5× lower than C₃H₈ at 303 K [s:014]. We can model the selectivity as a ratio of uptake capacities at a given partial pressure, where the gate-opening threshold acts as a step function. Below, we verify the IAST-based selectivity concept using a simple two-component Langmuir model with different saturation thresholds, consistent with the stepwise isotherm behavior reported [s:014][s:015].

```python
# [d:toy_check]
import numpy as np

# Gate-opening pressures at 303 K (from paper: C3H8 ~5x higher than C3H6)
P_gate_C3H6 = 0.05   # bar (approximate threshold from stepwise isotherm)
P_gate_C3H8 = 0.25   # bar (~5x higher)

# Saturation uptakes (mmol/g) from paper: C3H6 ~2.6, C3H8 much lower at same P
q_sat_C3H6 = 2.6
q_sat_C3H8 = 0.5  # approximate from low-pressure uptake scaling

# Step-function selectivity model at equimolar partial pressure P = 0.5 bar
P = 0.5  # bar, partial pressure of each in equimolar mixture at 1 bar total

# Uptake: zero below gate-opening, saturation above (simplified step model)
q_C3H6 = q_sat_C3H6 if P >= P_gate_C3H6 else 0.0
q_C3H8 = q_sat_C3H8 if P >= P_gate_C3H8 else 0.0

# Selectivity = (q_C3H6 / x_C3H6) / (q_C3H8 / x_C3H8) where x = mole fraction
x_C3H6 = 0.5
x_C3H8 = 0.5
selectivity = (q_C3H6 / x_C3H6) / (q_C3H8 / x_C3H8)

# At P=0.5 bar, both gates are open, but C3H6 uptake is ~5x higher
assert q_C3H6 > q_C3H8, "C3H6 uptake must exceed C3H8 at equimolar P"
assert selectivity > 1.0, "Selectivity must favor C3H6"
# Verify the ratio matches uptake ratio since mole fractions cancel
assert np.isclose(selectivity, q_C3H6 / q_C3H8), "Selectivity equals uptake ratio for equimolar feed"
# At P=0.1 bar (below C3H8 gate but above C3H6 gate), selectivity is infinite
P_low = 0.1
q_C3H6_low = q_sat_C3H6 if P_low >= P_gate_C3H6 else 0.0
q_C3H8_low = q_sat_C3H8 if P_low >= P_gate_C3H8 else 0.0
assert q_C3H6_low > 0 and q_C3H8_low == 0, "Below C3H8 gate: perfect selectivity"
```

This toy model captures the essential physics: at partial pressures between the two gate-opening thresholds, only C₃H₆ is adsorbed, yielding effectively infinite selectivity [d:toy_check].

## 6. Verification & Where It Breaks

The orthogonal-array dynamic sieving mechanism is verified through multiple complementary techniques: single-crystal-to-single-crystal X-ray diffraction confirms pocket binding and aperture opening (3.7 Å → 4.4 Å for C₃H₈) [s:017][s:018]; DSC measurements show weak heat flux for C₃H₈ in mixed-component experiments, corroborating preferential C₃H₆ adsorption [s:015]; and breakthrough experiments demonstrate complete separation with ≥ 99.5 % purity in a single cycle [s:022]. The material retains performance over 50 cycles and under 50 % relative humidity [s:027]. However, the breakthrough desorption curve shows a lower initial slope, indicating some co-adsorption of C₃H₆/C₃H₈ at less selective sites (channels and inter-particle voids), which takes ~40 min to purge before high-purity C₃H₆ is recovered during desorption [s:023]. This co-adsorption at non-pocket sites slightly reduces effective productivity compared to ideal single-site selectivity. The mechanism relies on the specific pressure window: at very high total pressures where both gate-opening thresholds are exceeded, C₃H₈ co-adsorption increases and selectivity drops [s:015]. The approach is also specific to C₃H₆/C₃H₈ pairs with sufficiently different interaction energies to trigger differential gate-opening; it may not generalize to pairs with nearly identical adsorption thermodynamics [s:029].
