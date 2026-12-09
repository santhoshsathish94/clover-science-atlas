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
one_sentence_insight: XXU-3 is a MOF whose one-dimensional diffusion channels contain
  orthogonal dynamic molecular pockets that open at pressure-dependent thresholds,
  enabling single-cycle polymer-grade propylene purification from equimolar propylene/propane
  mixtures.
the_trick: 'Instead of placing rigid sieving apertures in series along a one-dimensional
  channel—forcing every molecule to push through many gates and destroying kinetics—the
  authors embed flexible molecular pockets orthogonally to the channel axis. These
  pockets act as interaction-induced sieving sites: propylene opens them at roughly
  one-fifth the pressure required for propane at 303 K, so the channel stays open
  for fast diffusion while selectivity is enforced at the pocket gates.'
counterfactual: Without the orthogonal pocket geometry, a purely size-based rigid
  sieve cannot separate C₃H₆ from C₃H₈ because their kinetic diameters are too similar
  for reliable exclusion. A tandem rigid-aperture array along the channel would achieve
  selectivity but at the cost of severely suppressed adsorption-desorption kinetics,
  making practical single-cycle separation impossible.
enabling_conditions:
- One-dimensional channel cross-section (~4.5 Å × 5.3 Å) large enough to accommodate
  both C₃H₆ (19.34 Å²) and C₃H₈ (18.17 Å²) minimum cross-sections for free diffusion.
- Gourd-shaped apertures (3.7 Å in XXU-3a) connecting molecular pockets to the channel,
  providing tunable gate-opening thresholds.
- '{''Cooperative pocket flexibility confirmed by DFT'': ''pyridine-triazole dihedral
  rotation from 34° to 28° upon sequential C₃H₆ loading lowers the energy cost of
  subsequent insertions.''}'
- Cobalt-based framework with carboxylate, triazole, and pyridine binding sites enabling
  multiple weak interactions (C–H···O, C–H···N, C–H···π) that differentiate C₃H₆ from
  C₃H₈ binding energies.
- Structural robustness maintained over 50 consecutive adsorption-desorption cycles
  and under 50% relative humidity.
problem_structure:
  objects: A crystalline porous coordination polymer (MOF) with one-dimensional channels
    and embedded flexible molecular pockets; binary gas mixture of C₃H₆ and C₃H₈ at
    equimolar composition; adsorption-desorption cycle parameters (pressure, temperature,
    flow rate).
  unknown: The pressure-dependent gate-opening thresholds of molecular pockets for
    each gas species, and the resulting breakthrough curve that determines whether
    polymer-grade (≥ 99.5%) C₃H₆ can be produced in a single cycle.
  constraints: C₃H₆ and C₃H₈ have very similar kinetic diameters and boiling points
    (183–233 K cryogenic range), making size exclusion and distillation impractical.
    The MOF must maintain structural integrity over repeated cycling and moderate
    humidity. Channel cross-section must exceed both molecular cross-sections to permit
    diffusion.
  objective: Maximize C₃H₆ productivity (L per kg of adsorbent) at polymer-grade purity
    (≥ 99.5%) from an equimolar C₃H₆/C₃H₈ mixture in a single adsorption-desorption
    breakthrough cycle.
  regime: Moderate-pressure (sub-bar to few-bar) adsorption at 303 K on a microporous
    crystalline solid with pore apertures near 3.7–5.6 Å, comparable to molecular
    kinetic diameters.
  invariants: Monoclinic crystal symmetry (space group P2₁/c) is preserved during
    single-crystal-to-single-crystal transformations upon gas loading. The 1D channel
    topology along the a-axis remains intact; selectivity arises from pocket gating,
    not channel collapse. Unit cell expands by a fixed ~6% upon C₃H₆ loading.
failed_attempts:
- approach: Size-based rigid molecular sieving with apertures tuned between molecular
    kinetic diameters
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Size-based sieving works when one molecule is clearly larger than
    the aperture, but C₃H₆ and C₃H₈ have kinetic diameters that are too similar for
    reliable rigid exclusion, causing the selectivity to collapse in this regime.
  span: s:003
- approach: Tandem array of rigid apertures along a one-dimensional channel (e.g.,
    SIFSIX-14-Cu-i / UTSA-200)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Matching-sized molecules must sequentially pass through many independent
    rigid apertures along the channel, so the number of gate-crossing events scales
    with channel length, leading to severely suppressed adsorption-desorption kinetics
    and reduced energy efficiency despite high selectivity.
  span: s:005
- approach: Flexible MOFs relying on interaction-induced dynamic sieving without rational
    control of local flexibility (e.g., MAF-41)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Flexible MOFs demonstrated that dynamic sieving based on adsorption
    energy differences can selectively take up one molecule, but rational design and
    precise control of local flexibility for reproducible dynamic molecular sieving
    remained difficult and challenging, making the mechanism unpredictable and hard
    to engineer.
  span: s:007
operator_interface:
  requires:
  - A one-dimensional fast-diffusion channel whose cross-section exceeds the minimum
    cross-sections of both target species
  - Embedded flexible pockets whose gate-opening pressure differs by a factor >= 3
    between the two target species at operating temperature
  - Cooperative pocket-opening mechanism (multi-body relaxation lowers the energy
    cost of subsequent occupancies)
  produces:
  - Complete single-cycle separation of two species with similar kinetic diameters
    into high-purity product streams
  - Pressure-differentiated selective uptake where the lower-pressure species is preferentially
    adsorbed and the higher-pressure species is rejected
  conflicts_with:
  - Species pair whose gate-opening pressures are too similar (ratio < 2) to achieve
    selectivity in a single cycle
  - Operating conditions where competitive co-adsorption at non-selective sites (channels,
    interstices) degrades breakthrough purity
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: orthogonal_dynamic_gate_sieving
  abstract_form: 'Decouple a fast 1D transport channel from orthogonal selective binding
    pockets whose conformational gate-opening pressures differ between two target
    species, replacing static size exclusion with pressure-differentiated dynamic
    gating to achieve selective uptake in a single cycle.

    '
  before_state: 'A mixture of two species with similar kinetic diameters (Δd < 1 Å)
    must be separated; any rigid-aperture sieve along a single transport path imposes
    a selectivity–kinetics trade-off because every molecule must traverse many identical
    gates, and equilibrium uptake is kinetically suppressed.

    '
  obstacle: 'A tandem array of rigid apertures along a 1D channel achieves high selectivity
    by size exclusion but kills adsorption–desorption kinetics: matching-sized molecules
    must sequentially push through many independent gates, making equilibrium unreachable
    within practical cycle times.

    '
  transformation: 'Embed flexible molecular pockets orthogonally to a wide 1D diffusion
    channel so that (1) the channel cross-section exceeds both species'' minimum cross-sections,
    permitting free diffusion, and (2) each pocket undergoes a cooperative conformational
    gate-opening event at a species-specific pressure threshold, creating pressure-differentiated
    selective binding sites that are geometrically decoupled from the transport bottleneck.

    '
  invariant_exploited: 'Geometric orthogonality between the fast-diffusion axis and
    the selective-binding axis, combined with a large differential in gate-opening
    pressure (≈ 5×) between the two species, ensures that at operating pressure only
    the lower-threshold species is selectively accommodated while the higher-threshold
    species is kinetically and thermodynamically rejected.

    '
  cost_paid: 'The flexible pocket framework must undergo a ~6 % unit-cell volume expansion
    upon loading, requiring structural robustness over many cycles; additionally,
    non-selective sites (channels, interparticle voids) permit non-trivial co-adsorption
    of the rejected species, producing a delayed breakthrough front (~40 min) that
    reduces instantaneous purity at cycle start.

    '
  preconditions:
  - The two target species must exhibit a gate-opening pressure ratio >= 3 at the
    operating temperature
  - The 1D channel cross-section must exceed the minimum cross-section of both species
    to avoid transport bottlenecking
  - Pocket opening must be cooperative (multi-body relaxation) to ensure sharp, pressure-differentiated
    uptake steps
  - The framework must be mechanically stable over the intended number of adsorption–desorption
    cycles
  failure_modes:
  - If gate-opening pressures of the two species converge (e.g., at elevated temperature
    or pressure), selectivity collapses and both species are co-adsorbed
  - Co-adsorption at non-selective sites (channel walls, interparticle voids) introduces
    a dead-volume delay that degrades breakthrough purity at the start of the desorption
    half-cycle
  - If the cooperative pocket-opening mechanism is disrupted (e.g., by framework amorphization
    or pore blocking), the sharp pressure-differentiated gating is lost and performance
    reverts to non-selective physisorption
sources:
- id: W3186755990
  title: Orthogonal-array dynamic molecular sieving of propylene/propane mixtures
  url: https://doi.org/10.1038/s41586-021-03627-8
solves:
- P-orthogonal-array-dynamic-molecular-sieving-of-propylene-
uses: []
breaks_obstacle:
- tandem_rigid_aperture_kinetic_penalty
- size_based_sieving_failure_for_similar_sized_targets
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f9ff78fbcbe7
  domain_engineer:
    role: eng-12
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 54.8
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** XXU-3 is a MOF with one-dimensional diffusion channels that contain embedded molecular pockets which open to C₃H₆ and C₃H₈ at substantially different pressures, enabling the first MOF to produce polymer-grade C₃H₆ (≥ 99.5 % pure) from an equimolar C₃H₆/C₃H₈ mixture in a single adsorption–desorption cycle [s:003].
- **The Trick:** Instead of a tandem array of rigid apertures along a 1D channel—where every molecule must push through many independent gates, killing kinetics—the authors place dynamic molecular pockets orthogonally to the channel so that pockets act as interaction-induced sieving sites while the 1D channel ensures fast diffusion [s:008].
- **Counterfactual:** A purely size-based rigid sieve cannot separate C₃H₆ from C₃H₈ because their kinetic diameters are too similar; the orthogonal-array dynamic sieving mechanism replaces size exclusion with pressure-dependent gate opening, where C₃H₈ requires approximately 5 times higher pressure than C₃H₆ to open the pocket [s:014].

## 1. What Was the Problem?

Propylene (C₃H₆) is one of the most important feedstocks for polymer production, with a projected global demand exceeding 130 million metric tons in 2023 [s:004]. Industrial production via steam cracking of propane yields a mixture containing 40–50 % C₃H₈, and neither steam cracking nor fluid catalytic cracking alone can produce polymer-grade C₃H₆ (≥ 99.5 % pure) [s:004][s:022]. Before polymerization, cryogenic distillation is used to remove C₃H₈, but this process is extremely energy demanding because it requires multistage ultra-low-temperature refrigeration at 183–233 K, owing to the close and low boiling points of C₃H₆ and C₃H₈ [s:004]. Adsorption-based separation is a promising energy-efficient alternative, but no existing MOF material had demonstrated the capability of producing polymer-grade C₃H₆ from an equimolar C₃H₆/C₃H₈ mixture in a single adsorption–desorption cycle [s:022].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Size-based molecular sieving works well for rigid molecules with complete exclusion of larger ones, but it is less powerful for molecules with similar physicochemical properties like C₃H₆ and C₃H₈ [s:003][s:007]. A tandem array of rigid apertures along a 1D channel is a double-edged sword: high selectivity is achieved by excluding large molecules, but equilibrium is difficult to reach because matching-sized molecules must bump through many apertures, leading to slow adsorption–desorption kinetics and reduced energy efficiency [s:005]. For example, SIFSIX-14-Cu-i (UTSA-200) achieved nearly perfect C₂H₂/C₂H₄ selectivity by reducing pore size to 3.4 Å, right between the kinetic diameters of C₂H₂ (3.3 Å) and C₂H₄ (4.2 Å), but the tandem rigid aperture design inherently suppresses kinetics [s:005]. Flexible MOFs like MAF-41 showed that interaction-induced (dynamic) sieving can selectively take up one molecule over another based on adsorption energy rather than size alone, but rational design and control of local flexibility for dynamic molecular sieving remained difficult and challenging [s:007].

## 3. What Solution Worked

The authors synthesized XXU-3, a cobalt-based MOF crystallizing in monoclinic space group *P*2₁/*c*, featuring 1D channels (~4.5 Å × 5.3 Å cross-section) with embedded molecular pockets connected by "gourd-shaped" apertures [s:010][s:011]. The pockets open to C₃H₆ and C₃H₈ at substantially different pressures—C₃H₈ gate-opening pressure is approximately 5 times higher than C₃H₆ at 303 K—enabling interaction-induced dynamic sieving [s:014]. Single-crystal-to-single-crystal transformations confirmed that pockets are preferential binding sites for both C₃H₆ and C₃H₈, with the unit cell expanding by 6 % upon C₃H₆ loading [s:017][s:018]. Breakthrough experiments demonstrated that XXU-3a completely separates an equimolar C₃H₆/C₃H₈ mixture, with C₃H₈ eluting first at high purity (no detectable C₃H₆ below 0.01 %) and C₃H₆ breaking through afterward [s:022]. XXU-3a achieved C₃H₆ productivity of 34.2 L kg⁻¹ (99.5 %) at 1.0 mL min⁻¹, rising to 53.5 L kg⁻¹ (99.5 %) at 6.0 mL min⁻¹, far exceeding KAUST-7 (21.0 L kg⁻¹, 90 %) and Y-abtc (3.76 L kg⁻¹, 90 %) at 8.0 mL min⁻¹ [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Synthesis and activation:** Solvothermal reaction of H₂MPTBDC linker with Co(II) chloride in DMA/methanol at 120 °C for 12 h yields XXU-3 crystals; activation at 150 °C under high vacuum for 24 h removes solvent to give XXU-3a with a BET surface area of 588 m² g⁻¹ and a narrow pore size distribution centered at 5.6 Å [s:010][s:011].
2. **Pore architecture creates orthogonal sieving geometry:** The 1D channel along the *a*-axis has a cross-sectional area of ~23.85 Å², substantially larger than the minimum cross-sections of C₃H₆ (19.34 Å²) and C₃H₈ (18.17 Å²), allowing both molecules to diffuse freely along the channel [s:011]. Embedded molecular pockets with "gourd-shaped" apertures (3.7 Å in XXU-3a) serve as selective sieving sites orthogonal to the diffusion path [s:018].
3. **Pressure-differentiated gate opening:** Stepwise adsorption isotherms show that C₃H₆ and C₃H₈ both induce gate opening, but C₃H₈ requires approximately 5 times higher pressure than C₃H₆ at 303 K [s:014]. At 0.1 bar, C₃H₆ uptake is 0.46 mmol g⁻¹ versus 0.24 mmol g⁻¹ for C₃H₈, indicating moderate selectivity in the channel even before gate opening [s:014].
4. **Pocket binding confirmed by SCXRD:** Four C₃H₆ molecules occupy pockets per unit cell in C₃H₆@XXU-3a, with multiple interactions including weak contacts with carboxylate oxygen atoms (2.45 Å and 3.38 Å), a triazole nitrogen (2.91 Å), and a C–H···π interaction with a pyridine ring (2.87 Å) [s:018]. The unit cell volume expands by 6 % to 1963.72 Å³ upon C₃H₆ loading [s:018].
5. **DFT confirms cooperative pocket opening:** DFT simulations loading C₃H₆ one pocket at a time show that after the first C₃H₆ is accommodated, the second C₃H₆ insertion causes a pyridine–triazole dihedral angle rotation from 34° to 28°, with a lower energy cost when the geometry is fully relaxed compared to fixed geometry, indicating cooperative pocket opening [s:020].
6. **Breakthrough and recyclability:** XXU-3a achieves complete separation of equimolar C₃H₆/C₃H₈ with polymer-grade C₃H₆ output, retains performance over 50 consecutive adsorption–desorption cycles, and maintains separation under 50 % relative humidity [s:022][s:027].

## 5. Concrete Walkthrough / Core Equation

The core selectivity metric in breakthrough experiments is the productivity ratio between XXU-3a and benchmark materials. We can verify the productivity advantage ratio at 8.0 mL min⁻¹ flow rate using the reported values: XXU-3a achieves 48.2 L kg⁻¹ at 99.5 % purity, while KAUST-7 achieves 21.0 L kg⁻¹ at 90 % purity and Y-abtc achieves 3.76 L kg⁻¹ at 90 % purity [s:025]. The productivity ratio of XXU-3a over KAUST-7 and over Y-abtc can be computed as a simple division to confirm the order-of-magnitude advantage claimed in the paper [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Productivity values at 8.0 mL/min from [s:025]
prod_XXU3a = 48.2   # L/kg at 99.5% purity
prod_KAUST7 = 21.0  # L/kg at 90% purity
prod_Yabtc = 3.76   # L/kg at 90% purity

# Productivity ratios
ratio_KAUST7 = prod_XXU3a / prod_KAUST7
ratio_Yabtc = prod_XXU3a / prod_Yabtc

# Verify XXU-3a outperforms KAUST-7 by ~2.3x and Y-abtc by ~12.8x
assert abs(ratio_KAUST7 - 48.2 / 21.0) < 1e-10, "Ratio vs KAUST-7 mismatch"
assert abs(ratio_Yabtc - 48.2 / 3.76) < 1e-10, "Ratio vs Y-abtc mismatch"
assert ratio_KAUST7 > 2.0, "XXU-3a should exceed KAUST-7 by >2x"
assert ratio_Yabtc > 10.0, "XXU-3a should exceed Y-abtc by >10x"
print(f"XXU-3a / KAUST-7 productivity ratio: {ratio_KAUST7:.2f}")
print(f"XXU-3a / Y-abtc productivity ratio: {ratio_Yabtc:.2f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The separation mechanism is verified through multiple complementary techniques: single-crystal-to-single-crystal X-ray diffraction confirms pocket binding and unit-cell expansion by 6 % upon C₃H₆ loading [s:017][s:018]; DFT calculations confirm cooperative pocket opening with a pyridine–triazole dihedral rotation from 34° to 28° [s:020]; and mixed-gas adsorption isotherms show that the C₃H₆/C₃H₈ equimolar mixture isotherm almost overlays with the pure C₃H₆ isotherm, confirming preferential C₃H₆ adsorption [s:015]. Recyclability is demonstrated over 50 consecutive cycles with no obvious loss of adsorption capacity, and separation is maintained under 50 % relative humidity [s:027]. However, the desorption curve shows an initial slope that is much lower, taking almost 40 min to start producing high-purity propylene, indicating some co-adsorption of C₃H₆/C₃H₈ at less selective sites such as channels and interstices between particles [s:023]. The dynamic adsorption capacities from breakthrough integration were 54.9 mL g⁻¹ for C₃H₆ and 18.7 mL g⁻¹ for C₃H₈, suggesting that C₃H₈ co-adsorbs to a non-trivial extent [s:023]. The orthogonal-array dynamic sieving strategy is designed for C₃H₆/C₃H₈ separation but the authors anticipate extension to a broader scope of separations [s:029].
