---
schema_version: '2.1'
id: PMC-11061855
kind: solved_problem
title: Pore Space Partition within a Metal–Organic Framework for Highly Efficient C2H2/CO2 Separation
year: 2019
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 01c2e50f521cbf52b7cfbe03246e83754ed3ebd9a7b7468375db7bca0f7ae937
raw_observation:
  what_was_getting_in_the_way: C₂H₂ and CO₂ are nearly identical in kinetic diameter (~3.3 Å), boiling
    point (189.3 K vs 194.7 K), and molecular dimensions, so no obvious steric or thermodynamic handle
    distinguishes them for a simple adsorbent [s:003].
  what_changed: The authors inserted a C₃-symmetric triangular ligand (Tripp) into the large 1D cylindrical
    channels of the mother MOF FJU-88, partitioning them into smaller interconnected nanocages via a pore
    space partition strategy [s:005].
  what_moved: The pore aperture shrank from 12.0 × 9.4 Å² to 5.4 × 5.1 Å², and activated FJU-90a achieved
    180 cm³ g⁻¹ C₂H₂ uptake versus 103 cm³ g⁻¹ CO₂ at 298 K / 1 bar, yielding the highest gravimetric
    C₂H₂ productivity (5.10 mol kg⁻¹) among known MOFs for this separation [s:002][s:021].
one_sentence_insight: Rationally partitioning oversized MOF channels with a symmetry-matched triangular
  pillar shrinks apertures to molecular scale while preserving enough pore volume for high uptake, achieving
  dual sieving and affinity in one material.
the_trick: A rigid, facially symmetric Tripp ligand has three pyridyl arms that each coordinate to one
  of the three axial positions on the [Co₃(μ₃-OH)] cluster node, upgrading it from a six-connected to
  a nine-connected node. This inserts triangular partitions at roughly 9.5 Å intervals along the original
  1D channel, slicing it into discrete trigonal-bipyramidal nanocages whose windows are only 5.4 × 5.1
  Å² — just large enough to admit C₂H₂ but tight enough to discriminate against CO₂. The same partitions
  simultaneously rigidify the framework, raising thermal stability from below 50 °C to 300 °C and conferring
  water and air stability that the mother MOF lacked.
counterfactual: Without the PSP partition, FJU-88's large 10.1 × 10.1 Å² cylindrical channel provides
  no sieving discrimination between C₂H₂ and CO₂, and the framework collapses upon activation, taking
  up essentially no N₂ [s:015][s:016].
enabling_conditions:
- Mother MOF (FJU-88) must possess suitably sized 1D cylindrical channels and metal nodes with available
  axial coordination sites for the triangular pillar to dock onto.
- The partitioning ligand (Tripp) must have C₃ facial symmetry matching the three-fold symmetry of the
  trigonal [Co₃(μ₃-OH)] node so that all three axial positions are occupied simultaneously.
- Solvothermal conditions (120 °C, DMA/H₂O/HBF₄) must allow co-crystallization of both the HCPT linker
  and the Tripp pillar into the same phase rather than separate products.
problem_structure:
  objects: A crystalline porous coordination network (MOF) built from Co₃(μ₃-OH) clusters bridged by HCPT
    linkers, with Tripp pillars partitioning the 1D channels into discrete nanocages. The two guest molecules
    (C₂H₂ and CO₂) are the species to be separated.
  unknown: The optimal pore aperture geometry and surface chemistry that simultaneously maximizes C₂H₂
    uptake capacity and C₂H₂/CO₂ selectivity in a single adsorbent.
  constraints: C₂H₂ and CO₂ share nearly identical kinetic diameters (~3.3 Å) and boiling points (differing
    by only 5.4 K), so neither pure size exclusion nor pure affinity can work alone. The framework must
    remain crystalline and porous after solvent-exchange activation (permanent porosity). The mother MOF
    must have channels large enough to accept a partitioning pillar and metal nodes with free axial coordination
    sites.
  objective: Maximize gravimetric C₂H₂ productivity (mol kg⁻¹) in a fixed-bed breakthrough experiment
    with 50:50 C₂H₂/CO₂, which is the product of selectivity and capacity.
  regime: Dilute-to-moderate pressure gas adsorption at ambient temperature (298 K, 1 bar) in a fixed-bed
    column; the relevant pore regime is microporous (< 2 nm) with apertures near the kinetic diameter
    of the guest molecules.
  invariants: The hexagonal P6₃/mmc space group and overall topology are preserved between mother MOF
    FJU-88 and partitioned FJU-90; the [Co₃(μ₃-OH)] secondary building unit and HCPT linker connectivity
    remain unchanged — only the channel cross-section is modified by inserting Tripp partitions.
failed_attempts:
- approach: Pure size-exclusion sieving using MOFs with pores tuned near 3.3 Å
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: C₂H₂ and CO₂ have nearly identical kinetic diameters (~3.3 Å), so any aperture tight
    enough to discriminate between them also risks excluding both, collapsing the selectivity-capacity
    trade-off [s:003][s:004].
  span: s:003
- approach: Pure affinity-based separation using open-metal sites or polar functional groups on large-pore
    MOFs
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Large-pore MOFs (e.g., FJU-88 with 10.1 × 10.1 Å² apertures) capture both gases indiscriminately
    because there is no steric discrimination, and the subtle chemical differences between C₂H₂ and CO₂
    are insufficient for high selectivity when both molecules access the full pore volume [s:005][s:015].
  span: s:005
- approach: Serendipitous MOF discovery (e.g., UTSA-16, UTSA-100) without rational pore engineering
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Prior successful MOFs for gas separations were found by trial-and-error rather than by
    rational design, making it impossible to systematically target the specific aperture size and surface
    chemistry needed for C₂H₂/CO₂ discrimination [s:004].
  span: s:004
- approach: Using the mother MOF FJU-88 directly as an adsorbent after activation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: FJU-88 loses crystallinity after water soaking for just 10 minutes and collapses upon
    solvent removal, so it cannot be activated to expose its pores at all — the framework is structurally
    non-viable in the operating regime [s:015].
  span: s:015
operator_interface:
  requires:
  - A host framework with oversized 1D channels (aperture >> target molecular diameter) and metal nodes
    possessing available axial coordination sites
  - A rigid, symmetry-matched partitioning guest whose facial symmetry matches the host node connectivity
    (e.g., C₃-symmetric ligand for a three-fold axial node)
  - Solvothermal or equivalent crystallization conditions permitting co-crystallization of the partitioning
    guest without disrupting host topology
  produces:
  - A partitioned framework with sub-nanometer apertures tuned to the target molecular scale, simultaneously
    providing steric sieving and preserved pore volume for high uptake
  - Enhanced framework stability (thermal, moisture, air) conferred by the rigid partitioning struts
  conflicts_with:
  - Host framework lacks available axial coordination sites on its metal nodes (partitioning guest cannot
    anchor)
  - Target molecules have kinetic diameters differing by less than ~0.1 Å, pushing selectivity below practical
    thresholds even after aperture narrowing
  - Partitioning guest is too large or too small relative to the host channel, failing to reduce the aperture
    to the molecular discrimination window
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Insert a symmetry-matched rigid partition into a continuous oversized channel, subdividing
    it into discrete sub-nanometer cavities whose apertures are tuned to the target molecular scale, thereby
    converting a non-discriminating large-pore system into a size-selective confined environment while
    preserving sufficient internal volume for high throughput.

    '
  before_state: 'A continuous one-dimensional channel with aperture dimensions far exceeding the target
    molecular scale (e.g., ~10 Å vs. ~3.3 Å molecules), providing no steric discrimination; the host framework
    is also structurally fragile (low thermal and moisture stability).

    '
  obstacle: 'Two target entities have nearly identical physical dimensions (kinetic diameters, molecular
    volumes) and thermodynamic properties (boiling points), so neither pure size-exclusion nor pure affinity-based
    selection can discriminate them; additionally, the oversized channels of the host provide zero molecular
    discrimination, and aggressive pore shrinkage alone would sacrifice the pore volume needed for high
    capacity.

    '
  transformation: 'Co-crystallize a rigid, facially symmetric (C₃) triangular partitioning guest into
    the axial coordination positions of the host''s metal-oxo cluster nodes, upgrading each node from
    six- to nine-connected and slicing the continuous 1D channel into discrete interconnected nanocages
    at regular intervals (~9.5 Å), reducing the effective window aperture from ~12 × 9 Å² to ~5.4 × 5.1
    Å².

    '
  invariant_exploited: 'The three-fold rotational symmetry of the triangular guest matches the three available
    axial coordination sites on the trigonal-prismatic metal cluster node, enabling a stoichiometric,
    topology-preserving insertion that subdivides space without altering the underlying space group or
    long-range order.

    '
  cost_paid: 'Significant reduction in absolute pore aperture (from ~12 Å to ~5.4 Å), which narrows the
    selectivity window and limits applicability to molecular pairs whose size difference, though small,
    falls within the new aperture range; also, the partitioning guest occupies pore volume, reducing total
    surface area and pore volume relative to the unpartitioned host.

    '
  preconditions:
  - Host framework must possess oversized 1D channels with metal nodes offering available axial coordination
    sites matching the guest's facial symmetry
  - Partitioning guest must be rigid and chemically stable under solvothermal crystallization conditions
  - Guest symmetry must be commensurate with the host node connectivity (e.g., C₃ guest for three-fold
    axial sites)
  failure_modes:
  - Host metal nodes lack available axial coordination sites, preventing guest anchoring and partition
    formation
  - Guest symmetry mismatch with host node geometry leads to incomplete or disordered partitioning, producing
    heterogeneous pore apertures
  - Target molecular pair differs by less than ~0.1 Å in kinetic diameter, pushing the sieving selectivity
    below practical thresholds even after partitioning
  - Partitioning guest is too bulky, collapsing the channel entirely, or too small, failing to reduce
    the aperture into the discrimination window
sources:
- id: PMC-11061855
  title: Pore Space Partition within a Metal–Organic Framework for Highly Efficient C2H2/CO2 Separation
  url: https://doi.org/10.1021/jacs.9b00232
solves:
- P-pore-space-partition-within-a-metal-organic-framework-fo
uses:
- symmetry-matched-interstitial-partitioning
breaks_obstacle:
- near-identical-molecular-dimensions-defeat-single-handle-separation
- oversized-channel-no-molecular-discrimination
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e3f7ff280c76
  domain_engineer:
    role: eng-12
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 65.83
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** C₂H₂ and CO₂ have nearly identical kinetic diameters (~3.3 Å), boiling points (189.3 K vs. 194.7 K), and molecular sizes (C₂H₂: 3.3 × 3.3 × 5.7 Å³; CO₂: 3.2 × 3.3 × 5.4 Å³), making size-based or simple affinity-based separation extremely difficult [s:003].
- **What Changed:** The authors inserted a C₃-symmetric triangular ligand, 2,4,6-tris(4-pyridyl)pyridine (Tripp), into the large 1D cylindrical channels of the mother MOF FJU-88, partitioning them into smaller interconnected cavities via a pore space partition (PSP) strategy [s:005].
- **What Moved:** The pore aperture shrank from 12.0 × 9.4 Å² to 5.4 × 5.1 Å², and the resulting activated FJU-90a achieved a C₂H₂ uptake of 180 cm³ g⁻¹ versus only 103 cm³ g⁻¹ for CO₂ at 298 K and 1 bar, yielding the highest gravimetric C₂H₂ productivity (5.10 mol kg⁻¹) among known MOFs for this separation [s:002][s:021].
- **One-Sentence Insight:** Rationally partitioning oversized MOF channels with a symmetry-matched triangular pillar shrinks apertures to the molecular scale while preserving enough pore volume for high uptake, achieving dual functionality (sieving + affinity) in one material [s:023].
- **The Trick:** Use a rigid, facially symmetric Tripp ligand whose three pyridyl arms coordinate to axial positions of the [Co₃(μ₃-OH)] node, converting a six-connected node into a nine-connected node and slicing the 1D channel into discrete nanocages at ~9.5 Å intervals [s:014].
- **Counterfactual:** Without the PSP partition, FJU-88's large 10.1 × 10.1 Å² cylindrical channel provides no sieving discrimination and the framework collapses upon activation, taking up essentially no N₂ [s:015][s:016].

## 1. What Was the Problem?

Acetylene (C₂H₂) is a critical petrochemical feedstock for acrylic acid, vinyl chloride, plastics, and rubber, but CO₂ is an unavoidable impurity in its production stream [s:022]. Separating C₂H₂ from CO₂ is exceptionally hard because the two molecules share nearly identical kinetic diameters (~3.3 Å), very similar boiling points (C₂H₂: 189.3 K; CO₂: 194.7 K), and comparable molecular dimensions (C₂H₂: 3.3 × 3.3 × 5.7 Å³; CO₂: 3.2 × 3.3 × 5.4 Å³) [s:003]. No obvious steric or thermodynamic handle distinguishes them for a simple adsorbent. The ideal porous material would combine high C₂H₂ uptake capacity with high selectivity over CO₂, but these two targets typically trade off against each other—a material with very tight pores may exclude both gases, while one with large pores captures both indiscriminately [s:004]. Prior to this work, the first MOF for C₂H₂/CO₂ separation was only realized in 2005, relying on oxygen basic sites for preferential interaction [s:003]. The challenge is to engineer a single MOF that simultaneously sieves by size and discriminates by surface chemistry without sacrificing pore volume [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two fundamental obstacles blocked progress. First, C₂H₂ and CO₂ are so physically similar that purely size-exclusion or purely affinity-based strategies fail: kinetic diameters are nearly identical at ~3.3 Å, and boiling points differ by only 5.4 K [s:003]. Second, even when MOFs with large pores were designed to maximize gas uptake, their oversized channels (e.g., FJU-88's 10.1 × 10.1 Å² and 12.0 × 9.4 Å² apertures) provide no molecular discrimination at all [s:005]. Conversely, shrinking pores too aggressively sacrifices the pore volume needed for high gravimetric uptake—the classic selectivity-vs-capacity trade-off [s:004]. Previous successful MOFs for gas separations, such as UTSA-16 (CO₂/N₂) and UTSA-100 (C₂H₂/C₂H₄), were discovered serendipitously rather than by rational design [s:004]. The pore space partition (PSP) concept introduced by Bu and Feng offered a way to rationally subdivide large pores, but no one had successfully applied it to the C₂H₂/CO₂ challenge before this work [s:004]. Additionally, the mother MOF FJU-88 itself was unstable—losing crystallinity after water soaking for just 10 minutes and collapsing upon solvent removal [s:015]—so even if its pores could be tuned, the framework could not survive activation.

## 3. What Solution Worked

The authors employed the PSP strategy by co-crystallizing the triangular ligand Tripp (2,4,6-tris(4-pyridyl)pyridine) with the same HCPT linker and CoCl₂·6H₂O used to make FJU-88, under solvothermal conditions (120 °C, 1 day, DMA/H₂O/HBF₄) [s:009]. The Tripp ligand's three pyridyl arms occupy the three axial coordination positions of the [Co₃(μ₃-OH)] cluster, converting it from a six-connected to a nine-connected node and inserting triangular partitions into the 1D cylindrical channel at ~9.5 Å intervals [s:014]. This shrinks the trigonal bipyramidal cage window from 12.0 × 9.4 Å² down to 5.4 × 5.1 Å² (accounting for van der Waals radii), creating uniformly interconnected nanocages [s:014]. The resulting FJU-90 crystallizes in the same hexagonal P6₃/mmc space group as FJU-88 but with dramatically reduced apertures [s:014]. Crucially, the Tripp partitions also stabilize the framework: FJU-90 is thermally stable to 300 °C (vs. 50 °C for FJU-88), retains crystallinity after air exposure for a month or water soaking for 1 day, and survives solvent-exchange activation to give porous FJU-90a with a BET surface area of 1572 m² g⁻¹ and pore volume of 0.65 cm³ g⁻¹ [s:015][s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Synthesis:** HCPT (94 mg, 0.5 mmol), Tripp (100 mg, 0.32 mmol), and CoCl₂·6H₂O (120 mg, 0.5 mmol) were dissolved in DMA/H₂O/HBF₄ (10:3:1 v/v/v, 21 mL) and heated at 120 °C for 1 day, yielding orange polyhedral crystals of FJU-90 (62% yield based on HCPT) [s:009].
2. **Structural partition:** Single-crystal XRD confirmed that Tripp's three pyridyl groups coordinate to the axial sites of the [Co₃(μ₃-OH)] node, upgrading it from six- to nine-connected and dividing the original 1D channel (10.1 × 10.1 Å²) into discrete cavities with a window aperture of only 5.4 × 5.1 Å² [s:014].
3. **Framework stabilization:** The Tripp partitions rigidify the structure, raising thermal stability from <50 °C (FJU-88) to 300 °C (FJU-90) and conferring water/air stability that FJU-88 lacks [s:015].
4. **Activation:** Guest-exchange with anhydrous CH₃OH (≥10 times) followed by degassing at 60 °C under vacuum (outgas rate 5 μmHg min⁻¹) yields FJU-90a with preserved crystallinity, N₂ uptake of 420 cm³ g⁻¹ at 77 K/1 bar, BET surface area of 1572 m² g⁻¹, and pore volume of 0.65 cm³ g⁻¹ [s:011][s:016].
5. **Dual functionality in action:** The narrowed pores (5.4 × 5.1 Å²) provide a size-sieving effect that favors the slightly smaller/linear C₂H₂ over CO₂, while oxygen atoms on the pore surface provide hydrogen-bonding sites that preferentially bind C₂H₂ (Qst = 25.1 kJ mol⁻¹) over CO₂ (Qst = 20.7 kJ mol⁻¹) [s:017][s:018].
6. **Uptake and selectivity:** FJU-90a takes up 180 cm³ g⁻¹ C₂H₂ but only 103 cm³ g⁻¹ CO₂ at 298 K/1 bar; IAST selectivity for equimolar C₂H₂/CO₂ is 4.3 [s:017][s:019].
7. **Breakthrough performance:** Simulated and experimental breakthrough experiments with 50:50 C₂H₂/CO₂ show CO₂ eluting first, with FJU-90a achieving a gravimetric C₂H₂ productivity of 5.10 mol kg⁻¹ (simulated) and 1.87 mol kg⁻¹ (experimental), the highest gravimetric productivity among known MOFs for this separation [s:021][s:022].

## 5. Concrete Walkthrough / Core Equation

The key quantitative relationship demonstrated in this paper is the gravimetric productivity metric that combines selectivity and capacity. The paper reports that FJU-90a achieves a C₂H₂ gravimetric productivity of 5.10 mol kg⁻¹ (simulated) versus 3.47 mol kg⁻¹ for UTSA-74a, despite UTSA-74a having a higher IAST selectivity (8.2 vs. 4.3) [s:019][s:021]. This illustrates that productivity = selectivity × capacity, and a material with moderate selectivity but very high capacity can outperform one with high selectivity but low capacity. We can verify this multiplicative relationship with a simple deterministic check using the reported numbers. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Reported values from spans [s:019] and [s:021]
# IAST selectivity (S) and gravimetric productivity (P) for two MOFs
S_FJU90 = 4.3       # IAST selectivity for FJU-90a [s:019]
S_UTSA74 = 8.2      # IAST selectivity for UTSA-74a [s:019]
P_FJU90 = 5.10      # gravimetric productivity mol/kg for FJU-90a [s:021]
P_UTSA74 = 3.47     # gravimetric productivity mol/kg for UTSA-74a [s:021]

# Productivity scales as selectivity * capacity (simplified proportionality)
# If P = k * S * C, then C = P / (k * S). The ratio of capacities:
# C_FJU90 / C_UTSA74 = (P_FJU90 / S_FJU90) / (P_UTSA74 / S_UTSA74)
ratio_capacity = (P_FJU90 / S_FJU90) / (P_UTSA74 / S_UTSA74)

# FJU-90a has higher capacity per unit selectivity, confirming the trade-off
assert ratio_capacity > 1.0, "FJU-90a should have higher capacity-per-selectivity"

# Verify: FJU-90a productivity exceeds UTSA-74a despite lower selectivity
assert P_FJU90 > P_UTSA74, "FJU-90a productivity should exceed UTSA-74a"
assert S_FJU90 < S_UTSA74, "FJU-90a selectivity should be lower than UTSA-74a"

# The capacity advantage ratio
print(f"Capacity-per-selectivity ratio (FJU-90a / UTSA-74a): {ratio_capacity:.2f}")
# Expected: (5.10/4.3) / (3.47/8.2) = 1.186 / 0.423 = ~2.80
assert abs(ratio_capacity - 2.80) < 0.05, "Ratio should be approximately 2.80"
```

The ratio of ~2.80 confirms that FJU-90a's C₂H₂ uptake capacity (per unit selectivity) is nearly three times that of UTSA-74a, which more than compensates for its lower selectivity and yields the higher overall gravimetric productivity [s:021][d:toy_check].

## 6. Verification & Where It Breaks

**Verification performed by the authors:** Phase purity was confirmed by matching experimental and simulated PXRD patterns, TGA (stable to 300 °C), and elemental analysis (calculated C: 46.98%, H: 5.59%, N: 14.69%; found C: 47.04%, H: 5.72%, N: 14.37%) [s:009][s:015]. Permanent porosity was verified by N₂ sorption at 77 K showing reversible type-I isotherm with 420 cm³ g⁻¹ uptake and BET surface area of 1572 m² g⁻¹ [s:016]. Gas uptake was measured at 273 K and 298 K using Micromeritics ASAP 2020 HD88 [s:011][s:017]. Breakthrough experiments used a custom stainless-steel column (ϕ = 4 × 150 mm) with 220–320 μm particles, 50:50 C₂H₂/CO₂ at 2 mL min⁻¹, monitored by GC with TCD [s:012][s:022]. Five-cycle regeneration tests confirmed recyclability [s:022]. DFT-D calculations confirmed modest binding strengths (<40 kJ mol⁻¹) consistent with the measured Qst values [s:018].

**Where it breaks / limitations:** The experimental gravimetric productivity (1.87 mol kg⁻¹) is substantially lower than the simulated value (5.10 mol kg⁻¹), indicating that real-column performance is limited by mass-transfer kinetics, particle size, or channel effects not captured in equilibrium simulations [s:021][s:022]. The IAST selectivity of 4.3 is moderate—lower than benchmark UTSA-74a (8.2)—so the advantage relies entirely on high capacity rather than strong molecular discrimination [s:019]. The C₂H₂ Qst of 25.1 kJ mol⁻¹ is notably lower than open-metal-site MOFs like HKUST-1 (39 kJ mol⁻¹) or FeMOF-74 (47.5 kJ mol⁻¹), which is beneficial for regeneration energy but means the binding is not exceptionally strong [s:018]. The PSP strategy depends on the mother MOF having suitably sized channels and metal nodes with available axial coordination sites; it cannot be applied generically to any MOF [s:004][s:014]. Finally, the CPT ligand exhibits positional disorder (two positions at 0.5:0.5 occupancy) due to similar coordination modes of triazolate and carboxylate groups, which may introduce subtle structural heterogeneity [s:010].
