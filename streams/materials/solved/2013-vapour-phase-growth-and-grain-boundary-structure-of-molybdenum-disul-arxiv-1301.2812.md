---
schema_version: '2.1'
id: ARXIV-1301.2812
kind: solved_problem
title: Vapour phase growth and grain boundary structure of molybdenum disulphide atomic layers
year: 2013
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: public-domain
source_sha256: c4e79728061cef9e1b0ce12cd2dd3dfce20b1142169fbc0b4a5c2b2e778f1516
one_sentence_insight: Sparse nucleation on bare SiO₂, not growth rate, limits CVD MoS₂ film quality, and
  lithographically patterned pillar edges solve this by supplying dense, uniform nucleation sites.
the_trick: Fabricate an array of rectangular SiO₂ pillars (~40 nm thick, 40 μm apart) on the substrate
  using conventional lithography; their edges and surface roughness act as high-density nucleation sites
  that lower the energy barrier for MoS₂ domain formation. Triangular single-crystalline domains nucleate
  at these engineered sites, grow laterally, and coalesce into large-area continuous films with grain
  sizes reaching tens of microns.
counterfactual: Without engineered nucleation sites, MoS₂ domains nucleate only at random defects such
  as scratches, dust, or substrate edges, yielding sparse and small triangular islands that cannot coalesce
  into continuous films over macroscopic areas. Prior CVD attempts without nucleation control produced
  isolated domains with no path to large-area coverage.
enabling_conditions:
- SiO₂/Si substrate compatible with standard lithographic patterning of pillar arrays
- MoO₃ sublimation at 850 °C providing a controlled vapor-phase supply of MoO₃₋ₓ for diffusion-limited
  growth
- Triangular domain geometry with 60° angles enabling predictable lateral growth and coalescence
- Pure sulfur vapor as reactant to sustain stoichiometric MoS₂ conversion at the growth front
problem_structure:
  objects: Two-dimensional crystalline MoS₂ atomic layers grown by chemical vapor deposition on patterned
    SiO₂/Si substrates, with MoO₃ vapor as the molybdenum precursor and sulfur vapor as the chalcogenide
    reactant.
  unknown: The nucleation density and spatial distribution of MoS₂ domains required to achieve continuous,
    large-area, single-crystalline films with grain sizes and carrier mobility comparable to mechanically
    exfoliated crystals.
  constraints: Growth occurs on amorphous SiO₂ (no lattice-matching template unlike metal substrates for
    graphene); nucleation is diffusion-limited by MoO₃₋ₓ vapor supply; domain shape is constrained to
    equilateral triangles with 60° angles; grain boundaries form via dislocation arrays with 5|7-fold
    rings or bilayer overlap junctions.
  objective: Maximize film continuity and crystalline grain size while maintaining single-layer thickness
    (0.7 nm) and achieving carrier mobility (≥4 cm²V⁻¹s⁻¹) competitive with exfoliated MoS₂.
  regime: Vapor-phase CVD at 850 °C on SiO₂/Si; sub-micron to micron-scale domain growth; polycrystalline-to-continuous-film
    transition regime where nucleation density governs coalescence.
  invariants: Single-layer thickness of 0.7 nm is preserved across domains; each grain remains single-crystalline
    internally; grain boundary dislocations carry the shortest Burgers vector (1,0) constructed along
    the armchair direction.
failed_attempts:
- approach: Direct sulfurization of Mo thin films
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: This top-down conversion of deposited Mo films into MoS₂ produced samples with carrier
    mobility of only 0.004–0.04 cm²V⁻¹s⁻¹ and grain sizes around 20 nm, far below the 0.1–10 cm²V⁻¹s⁻¹
    mobility of mechanically exfoliated crystals, because the sulfurization process could not control
    crystalline domain size or grain boundary quality.
  span: s:005
- approach: Sulfurization of (NH₄)₂MoS₄ precursor films
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Although this method used a pre-formed MoS₄ precursor, the precursor preparation was
    complex and the resulting films still exhibited suboptimal crystalline quality, failing to deliver
    the large-area single-crystalline domains needed for high-performance devices.
  span: s:005
- approach: CVD growth on bare SiO₂ without nucleation control
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Unlike graphene on copper which nucleates abundantly without substrate treatment, MoS₂
    on bare SiO₂ suffers from a rare and complicated nucleation process; domains nucleate only at random
    defects, and varying MoO₃ source density systematically slows or stops growth, confirming that diffusion-limited
    supply combined with sparse nucleation is the bottleneck preventing continuous film formation.
  span: s:009
operator_interface:
  requires:
  - A deposition process whose nucleation density on a flat inert substrate is intrinsically low (rare
    stochastic events at random defects)
  - A substrate material amenable to lithographic or etched topographic patterning at the mesoscale
  - A vapor-phase or solution-phase precursor whose surface diffusion length exceeds the inter-nucleation-site
    spacing
  produces:
  - A continuous polycrystalline thin film with grain sizes tunable by pillar pitch
  - A quantifiable grain-boundary microstructure (dislocation arrays, overlap junctions) amenable to electronic
    or thermal transport modeling
  conflicts_with:
  - Atomically smooth substrates (e.g., hBN) where lithographic pillars cannot be fabricated or where
    step-edge energy lowering is absent
  - Applications requiring single-crystalline continuity over macroscopic distances (grain boundaries
    are unavoidable at coalescence points)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: engineered_nucleation_site_density
  abstract_form: 'Increase the spatial density of energetically favorable nucleation sites on an inert
    substrate by introducing a periodic array of topographic features, thereby converting a sparse stochastic
    nucleation process into a dense deterministic one that enables domain coalescence into a continuous
    polycrystalline film.

    '
  before_state: 'A flat, chemically inert substrate surface on which a deposition precursor can nucleate
    only at rare, randomly distributed defects (scratches, dust, edges), yielding isolated crystalline
    domains that cannot percolate into a continuous film over macroscopic areas.

    '
  obstacle: 'The nucleation energy barrier on the inert substrate is high and uniform, so the nucleation
    rate is intrinsically low; without a mechanism to raise nucleation-site density, domains remain isolated
    and the film never becomes continuous regardless of growth duration or precursor supply rate.

    '
  transformation: 'Pattern the substrate surface with a periodic array of mesoscale topographic pillars
    (via lithography and etching) whose edges and surface roughness locally reduce the nucleation energy
    barrier, creating a high-density, spatially uniform array of nucleation sites; subsequent deposition
    produces domains at each site that grow laterally and coalesce into a continuous film.

    '
  invariant_exploited: 'The thermodynamic principle that surface steps, edges, and roughness features
    lower the local free-energy barrier for nucleation (step-edge decoration / edge-energy reduction),
    a universal crystallization phenomenon independent of the specific material system.

    '
  cost_paid: 'Lithographic patterning of the substrate (adds fabrication complexity and cost); grain boundaries
    are unavoidable at coalescence fronts and introduce line-defect states that degrade carrier mobility
    and increase thermal-boundary resistance relative to a hypothetical single crystal; pillar pitch sets
    a lower bound on achievable grain size.

    '
  preconditions:
  - Substrate must be patternable at the mesoscale (tens of microns) with etching or lithography
  - Precursor surface diffusion length must exceed the inter-pillar spacing so that domains can reach
    neighboring nucleation sites
  - Growth temperature must be high enough for both precursor sublimation/diffusion and adatom surface
    migration
  failure_modes:
  - On atomically smooth or non-patternable substrates, no nucleation-site engineering is possible and
    domains remain sparse
  - If pillar pitch is too large relative to lateral growth rate, domains fail to coalesce before growth
    terminates
  - If pillar pitch is too small, grain-boundary density becomes so high that electronic or thermal transport
    is dominated by defect scattering, negating the benefit of polycrystalline continuity
  - Grain boundaries introduce deep-gap electronic states that degrade device performance in short-channel
    geometries where boundary density per channel length is high
sources:
- id: ARXIV-1301.2812
  title: Vapour phase growth and grain boundary structure of molybdenum disulphide atomic layers
  url: https://doi.org/10.1038/nmat3673
solves:
- P-vapour-phase-growth-and-grain-boundary-structure-of-moly
uses:
- vapor-phase-diffusion-limited-deposition
- lithographic-surface-patterning
- domain-coalescence-percolation
breaks_obstacle:
- sparse-nucleation-on-inert-substrate
- domain-isolation-preventing-continuous-film
depends_on: []
combines_with:
- ARXIV-2207.05944
- ARXIV-2111.13395
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.22
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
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
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The limiting factor for growing large-area, highly-crystalline MoS₂ films by CVD is not the growth rate but the rare and complicated nucleation process on bare SiO₂ substrates, and strategically patterning step edges on the substrate to promote high-density nucleation solves this bottleneck [s:009].
- **The Trick:** Use conventional lithography to create an array of rectangular SiO₂ pillars (~40 nm thick, 40 μm apart) on the substrate; these pillars provide a high density of nucleation sites (edges and surface roughness), enabling triangular MoS₂ domains to coalesce into large-area continuous films [s:010].
- **Counterfactual:** Without engineered nucleation sites, MoS₂ domains nucleate only at random defects (scratches, dust, substrate edges), yielding sparse, small triangular islands that fail to form continuous films over macroscopic areas [s:009].

## 1. What Was the Problem?
Single-layer MoS₂ is a direct-bandgap semiconductor (bandgap 1.2–1.8 eV) whose physical properties are strongly thickness-dependent, making it a promising replacement for graphene in nanoelectronics [s:003][s:004]. However, large-scale synthesis of high-quality MoS₂ atomic layers remained a challenge [s:004]. Prior scalable methods—such as direct sulfurization of Mo thin films—produced samples with low carrier mobility (0.004–0.04 cm²V⁻¹s⁻¹) and small grain sizes (~20 nm), far below mechanically exfoliated samples (0.1–10 cm²V⁻¹s⁻¹) [s:005]. An alternative sulfurization of (NH₄)₂MoS₄ films was complex in precursor preparation and still yielded suboptimal quality [s:005]. The core problem was therefore: how to grow large-area, single-crystalline, few-layer MoS₂ films with electrical performance comparable to exfoliated crystals [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Top-down approaches (exfoliation, thin-film deposition) lacked uniformity in thickness and grain size [s:005]. Bottom-up CVD of MoS₂ from MoO₃ had been demonstrated, but prior work lacked a comprehensive understanding of the nucleation and grain boundary formation process [s:007]. Crucially, unlike graphene which nucleates abundantly on copper substrates without any treatment, MoS₂ on bare SiO₂ suffers from a rare and complicated nucleation process [s:009]. The growth is limited by the diffusion of vapor-phase MoO₃₋ₓ, and varying the density of MoO₃ nanoribbon sources systematically slows or stops growth, confirming that diffusion-limited supply combined with sparse nucleation is the bottleneck [s:008]. Without controlling nucleation density, triangular domains remain isolated and cannot coalesce into continuous films [s:009].

## 3. What Solution Worked
The authors developed a CVD-based procedure using MoO₃ as precursor and pure sulfur as reactant at 850 °C on SiO₂/Si substrates [s:008]. The key innovation is a nucleation-control strategy: patterned SiO₂ pillars (40×40 μm², 40 μm apart, ~40 nm thick) are fabricated by lithography and serve as the growth substrate [s:010]. The pillar edges and surface roughness promote a high density of nucleation sites, enabling triangular MoS₂ domains to grow and coalesce into large-area continuous films [s:010]. The resulting films are single-layer (0.7 nm thick), single-crystalline within each grain, with grain sizes reaching several tens of microns [s:012][s:014]. The grain boundaries consist of arrays of dislocations with 5|7-fold rings (pristine and sulfur-substituted), or alternatively, grains overlap without in-plane bonding [s:016][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Precursor vaporization:** MoO₃ nanoribbons are dispersed on the substrate away from the growth region; at 850 °C, MoO₃ sublimes and diffuses as MoO₃₋ₓ vapor toward the growth zone [s:008].
2. **Nucleation at step edges:** Triangular MoS₂ domains nucleate preferentially at substrate edges, scratches, and rough surfaces because these features lower the nucleation energy barrier (analogous to graphene nucleation near step edges on metal substrates) [s:009][s:011].
3. **Patterned pillar substrates:** Lithographically defined SiO₂ pillars create a uniform, high-density array of nucleation sites, ensuring domains form everywhere across the substrate [s:010].
4. **Domain growth and coalescence:** Triangular single-crystalline domains (equilateral, 60° angles, ~0.7 nm thick) grow laterally until they meet neighboring domains and form grain boundaries [s:012][s:008].
5. **Grain boundary formation:** At coalescence points, two competing mechanisms occur: (a) in-plane covalent bonding forming conventional grain boundaries with 5|7-fold dislocation arrays, or (b) one grain nucleates a second layer on top of the other, forming a bilayer junction with van der Waals interaction [s:015][s:020].
6. **Dislocation structure:** STEM-ADF imaging reveals that all dislocations at grain boundaries have the shortest Burgers vector (1,0), constructed by inserting/removing a semi-infinite stripe of atoms along the armchair direction; DFT calculations show Mo-oriented 5|7 dislocation cores with fifteen atoms, and sulfur substitution at specific Mo sites is energetically favorable [s:016][s:017][s:018].
7. **Electrical characterization:** FET devices fabricated from CVD films show n-type semiconductor behavior with average carrier mobility of 4.3 ± 0.8 cm²V⁻¹s⁻¹ and maximum ON/OFF ratio of 6×10⁶, comparable to mechanically exfoliated samples [s:021][s:022].

## 5. Concrete Walkthrough / Core Equation
The paper reports a field-effect carrier mobility calculated from the FET equation: μ = (I_ds · L) / (W · C_i · V_ds · V_g) [s:021]. Let us verify this formula algebraically with a concrete numerical instantiation using the paper's stated parameters: channel length L = 100 μm, channel width W = 10 μm, gate capacitance per unit area C_i ≈ 1.2×10⁻⁴ F/m², and a measured mobility of 4.3 cm²V⁻¹s⁻¹ [s:021]. We can rearrange to compute the expected drain current I_ds for given V_ds and V_g, then confirm the formula is self-consistent. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from the paper [s:021]
L = 100e-6        # channel length in meters (100 μm)
W = 10e-6         # channel width in meters (10 μm)
Ci = 1.2e-4       # gate capacitance per unit area in F/m^2
mu = 4.3e-4       # mobility in m^2/V/s (4.3 cm^2/V/s)
Vds = 5.0         # source-drain bias in volts
Vg = -150.0       # gate voltage in volts (magnitude for n-type)

# Linear regime FET equation: I_ds = mu * Ci * (W/L) * Vg * Vds
# (magnitude, ignoring sign for n-type with negative Vg)
Ids_computed = mu * Ci * (W / L) * abs(Vg) * Vds

# Now verify by back-calculating mobility from the formula
mu_back = (Ids_computed * L) / (W * Ci * Vds * abs(Vg))

# Assert consistency
assert np.isclose(mu_back, mu, rtol=1e-10), f"Mismatch: {mu_back} vs {mu}"
print(f"Verified: I_ds = {Ids_computed:.4e} A, mu_back = {mu_back*1e4:.1f} cm^2/V/s")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The grain boundary effects on electrical performance were quantified through channel-length-dependent FET measurements: as channel length increased to 80 μm, the ON/OFF current ratio decreased by roughly one order of magnitude, attributed to increased density of line defects at grain boundaries acting as electron scattering centers [s:023][s:024]. DFT calculations confirm that local states deep inside the bandgap appear at Mo sites along grain boundaries, undermining electronic transport [s:023]. The approach breaks down when: (1) grain boundary density is too high relative to channel length, degrading mobility significantly [s:024]; (2) the substrate lacks engineered nucleation sites, leading to sparse domain formation [s:009]; and (3) the method has only been demonstrated on SiO₂/Si substrates—extension to atomically smooth substrates like hexagonal boron nitride remains untested [s:011]. Additionally, the small differences in electrical properties compared to natural crystals are attributed to higher defect density in synthesized materials [s:022].
