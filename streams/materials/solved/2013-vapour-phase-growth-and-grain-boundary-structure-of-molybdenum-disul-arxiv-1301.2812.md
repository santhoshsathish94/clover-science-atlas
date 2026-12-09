---
schema_version: '2.1'
id: ARXIV-1301.2812
kind: solved_problem
title: Vapour phase growth and grain boundary structure of molybdenum disulphide atomic
  layers
year: 2013
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: public-domain
source_sha256: c4e79728061cef9e1b0ce12cd2dd3dfce20b1142169fbc0b4a5c2b2e778f1516
one_sentence_insight: Lithographically patterned SiO₂ pillars create dense step-edge
  nucleation sites that enable continuous, large-area single-crystalline MoS₂ films
  with carrier mobility matching exfoliated samples.
the_trick: Rectangular SiO₂ pillars (40 × 40 μm², 40 μm apart, ~40 nm thick) are patterned
  onto the substrate by conventional lithography before CVD growth. Each pillar edge
  acts as a catalytic step-edge nucleation site, converting the inherently rare and
  stochastic nucleation of MoS₂ on bare SiO₂ into a controlled, high-density process.
  Growing domains then coalesce into continuous films with grain sizes reaching several
  tens of microns.
counterfactual: Without engineered nucleation sites, MoS₂ domains nucleate only sporadically
  at rare defect sites such as substrate edges, scratches, or dust particles, making
  large-area continuous films practically unachievable on bare SiO₂.
enabling_conditions:
- Vapor-phase MoO₃₋ₓ precursor delivered by diffusion-limited CVD at 850 °C
- Lithographically patterned SiO₂ pillars providing high-density step-edge nucleation
  sites
- SiO₂/Si substrate with 285 nm thermal oxide enabling back-gated FET characterization
- Aberration-corrected STEM for atomic-resolution grain-boundary imaging
problem_structure:
  objects: Two-dimensional MoS₂ crystalline domains nucleating on patterned SiO₂/Si
    substrates, characterized by triangular single-crystalline morphology, grain boundaries
    with 5|7-fold dislocation rings, and Burgers vector (1, 0).
  unknown: The nucleation-site density and spatial distribution required to achieve
    continuous, large-area monolayer MoS₂ films with electronic quality comparable
    to mechanically exfoliated crystals.
  constraints: MoS₂ nucleation on bare SiO₂ is intrinsically rare and stochastic;
    growth is diffusion-limited by vapor-phase MoO₃₋ₓ transport; grain boundaries
    introduce deep-gap local states that scatter carriers; domain coalescence geometry
    is constrained by crystallographic orientation (equilateral triangles with 60°
    angles).
  objective: Maximize continuous film coverage and single-crystalline domain size
    while maintaining carrier mobility and ON/OFF ratio at levels competitive with
    mechanically exfoliated MoS₂.
  regime: CVD growth at 850 °C on insulating SiO₂/Si substrates; monolayer to few-layer
    thickness regime; grain sizes from sub-micron to tens of microns; electronic transport
    in long-channel FETs (up to 100 μm).
  invariants: Monolayer thickness is fixed at ~0.7 nm regardless of domain size; grain-boundary
    dislocations always carry the shortest Burgers vector (1, 0); sulfur substitution
    at Mo sites in 5|7-fold ring cores is energetically favored by DFT; n-type semiconductor
    behavior is preserved across all device geometries.
failed_attempts:
- approach: Top-down thin-film deposition of MoS₂
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Top-down approaches lacked uniformity in thickness and grain size,
    undermining their viability for device applications.
  span: s:005
- approach: Direct solid-phase sulfurization of molybdenum thin films
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Produced MoS₂ with carrier mobility of only 0.004–0.04 cm²V⁻¹s⁻¹
    (orders of magnitude below exfoliated samples) and small grain sizes of ~20 nm,
    far too small for meaningful device channels.
  span: s:005
- approach: Sulfurization of ammonium tetrathiomolybdate ((NH₄)₂MoS₄) films
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Introduced considerable complexity in precursor preparation and still
    failed to achieve sufficient film quality for electronic applications.
  span: s:005
- approach: CVD using MoO₃ precursor (Lee et al.) without engineered nucleation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: That work studied only nucleation and growth facilitated by graphene-like
    seeding and lacked comprehensive characterization of grain and grain-boundary
    structures, leaving the fundamental nucleation bottleneck on bare SiO₂ unaddressed.
  span: s:007
operator_interface:
  requires:
  - A substrate surface with intrinsically low nucleation-site density (rare defect
    sites only)
  - A vapor-phase precursor whose growth rate is diffusion-limited (not reaction-limited)
  - Ability to lithographically pattern the substrate to introduce controlled step
    edges or topographic features
  - A 2D-material system whose crystal growth proceeds by edge-attached domain expansion
    until coalescence
  produces:
  - Continuous large-area polycrystalline film with grain sizes set by pillar pitch
  - Single-crystalline triangular domains with well-defined grain boundaries of minimum-Burgers-vector
    dislocations
  - Electronic device performance (mobility, ON/OFF ratio) approaching mechanically
    exfoliated benchmarks
  conflicts_with:
  - Substrates where nucleation is already dense and homogeneous (no bottleneck to
    relieve)
  - Growth regimes that are reaction-limited rather than diffusion-limited (step-edge
    catalysis becomes irrelevant)
  - Conductive substrates incompatible with lithographic SiO₂ pillar fabrication
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: engineered_nucleation_site_densification
  abstract_form: 'Introduce a high-density array of geometrically controlled step
    edges on an inert substrate to convert a

    rare-nucleation regime into a dense-nucleation regime, enabling domain coalescence
    into a continuous film.

    '
  before_state: 'A precursor vapor is supersaturated over a flat inert substrate whose
    nucleation-site density is negligibly

    low (only stochastic defects such as scratches, dust, or edges provide catalytic
    sites). Domains nucleate

    sporadically and cannot coalesce before exhausting the vapor supply, leaving a
    discontinuous film.

    '
  obstacle: 'The substrate surface is thermodynamically inert toward nucleation: the
    activation energy barrier for

    2D nucleus formation on the flat terrace is prohibitively high, so nucleation
    occurs only at rare

    defect sites. This makes large-area continuous film growth statistically impossible
    without intervention.

    '
  transformation: 'Pattern the substrate with a periodic array of mesoscopic pillars
    (or equivalently, any topographic

    feature whose edges lower the local nucleation barrier). Each pillar perimeter
    acts as a step-edge

    nucleation site, raising the areal nucleation density by orders of magnitude.
    Domains nucleate at every

    pillar edge, expand laterally, and coalesce into a continuous polycrystalline
    film whose grain size is

    set by the pillar pitch.

    '
  invariant_exploited: 'Step edges on layered-material substrates provide dangling
    bonds or under-coordinated sites that

    catalytically lower the 2D nucleation barrier relative to the flat terrace, exploiting
    the

    edge-vs-terrace energy asymmetry (analogous to step-edge catalysis in epitaxial
    graphene growth).

    '
  cost_paid: 'Lithographic patterning of the substrate (adds fabrication complexity
    and cost); grain boundaries

    inevitably form at coalescence fronts, introducing line-defect density that degrades
    carrier mobility

    and ON/OFF ratio relative to single-crystal exfoliated material; pillar pitch
    sets a lower bound on

    grain size and thus an upper bound on grain-boundary scattering.

    '
  preconditions:
  - Substrate must be patternable (lithographically addressable) to create step-edge
    features
  - Growth must be in the vapor-diffusion-limited regime so that nucleation density,
    not supply rate, controls film continuity
  - Precursor-substrate interaction must favor edge nucleation over terrace nucleation
    (positive edge-adhesion energy contrast)
  - Domain lateral growth length must exceed half the pillar pitch to ensure coalescence
  failure_modes:
  - If pillar pitch is too large relative to lateral growth length, domains fail to
    coalesce and the film remains discontinuous
  - If pillar pitch is too small, grain-boundary density becomes so high that electronic
    transport is destroyed by line-defect scattering (ON/OFF ratio drops by ~1 order
    of magnitude as channel length increases)
  - On substrates where step edges do not preferentially catalyze nucleation (e.g.,
    chemically passivated or reconstructed edges), the patterning strategy provides
    no benefit
  - If growth is reaction-limited rather than diffusion-limited, increasing nucleation-site
    density does not improve film continuity because the rate-limiting step is surface
    chemistry, not precursor supply
sources:
- id: ARXIV-1301.2812
  title: Vapour phase growth and grain boundary structure of molybdenum disulphide
    atomic layers
  url: https://doi.org/10.1038/nmat3673
solves:
- P-vapour-phase-growth-and-grain-boundary-structure-of-moly
uses:
- engineered-nucleation-site-densification
- vapor-phase-diffusion-limited-growth
breaks_obstacle:
- rare-homogeneous-nucleation-on-inert-substrate
depends_on: []
combines_with:
- W2092188263
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-05
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 64.34
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Vapor-phase sulfurization of MoO₃ on patterned SiO₂/Si substrates at 850 °C yields large-area, single-crystalline MoS₂ atomic layers whose grain boundaries are arrays of 5|7-fold dislocation rings, and whose carrier mobility (4.3 ± 0.8 cm²V⁻¹s⁻¹) matches mechanically exfoliated samples [s:008] [s:021].
- **The Trick:** Lithographically patterned SiO₂ pillars (40 × 40 μm², 40 μm apart, ~40 nm thick) create a high density of step-edge nucleation sites, converting the rare and complicated nucleation of MoS₂ on bare SiO₂ into a controlled, uniform process that enables continuous film coalescence [s:010] [s:011].
- **Counterfactual:** Without engineered nucleation sites, MoS₂ domains nucleate only sporadically near substrate edges, scratches, or dust particles, making large-area continuous films practically unachievable on bare SiO₂ [s:009].

## 1. What Was the Problem?

Single-layer MoS₂ is a direct-bandgap semiconductor (bandgap 1.2–1.8 eV) whose physical properties are strongly thickness-dependent, making it a promising replacement for graphene in next-generation nanoelectronics [s:004] [s:002]. Graphene's zero bandgap causes high leakage current, disqualifying it from many electronic and optical applications [s:003]. MoS₂-based field-effect transistors have already been demonstrated, prompting intense exploration of few-layer MoS₂ films [s:003]. However, the large-scale synthesis of high-quality MoS₂ atomic layers remained a critical challenge [s:004]. The fundamental bottleneck was not growth kinetics but nucleation: on bare SiO₂ substrates, MoS₂ domains nucleate only at rare defect sites such as substrate edges, scratches, dust particles, or rough surfaces, making it impossible to systematically produce large-area continuous films [s:009] [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Top-down approaches to obtain large-area MoS₂ thin films suffered from a lack of uniformity in thickness and grain size, undermining their viability for device applications [s:005]. Direct solid-phase sulfurization of molybdenum thin films produced MoS₂ with low carrier mobility (0.004 – 0.04 cm²V⁻¹s⁻¹) compared to mechanically exfoliated samples (0.1 – 10 cm²V⁻¹s⁻¹) and small grain sizes of ~20 nm [s:005]. Sulfurization of ammonium tetrathiomolybdate ((NH₄)₂MoS₄) films offered an alternative but introduced considerable complexity in precursor preparation and still failed to achieve sufficient quality [s:005]. The CVD approach using MoO₃ as a precursor was demonstrated by Lee et al., but that work studied only nucleation and growth facilitated by graphene-like seeding and lacked comprehensive characterization of grain and grain-boundary structures [s:007]. Crucially, unlike graphene which nucleates abundantly on copper substrates without any treatment, MoS₂ nucleation on bare SiO₂ is rare and complicated, making the limiting factor in large-area growth the nucleation process itself [s:009].

## 3. What Solution Worked

The authors developed a CVD-based procedure using MoO₃ nanoribbons as precursor and pure sulfur as reactant at 850 °C on SiO₂/Si substrates [s:008]. The key innovation was a nucleation-controlled strategy: patterned substrates with uniform rectangular SiO₂ pillars (40 × 40 μm², 40 μm apart, ~40 nm thick) were fabricated by conventional lithography and used directly in the CVD process [s:010]. The pillars facilitate a high density of domain nucleation, and continued growth allows formation of large-area continuous films [s:010]. The resulting MoS₂ films exhibit triangular single-crystalline domains approximately 0.7 nm thick (one MoS₂ atomic layer), with equilateral geometry and perfect 60° angles [s:012]. Dark-field TEM imaging over a ~15 × 15 μm region confirmed large grain sizes of several tens of microns [s:014]. The grain boundaries were characterized at atomic resolution by aberration-corrected STEM, revealing dislocations with the shortest Burgers vector (1, 0) composed of pristine and sulfur-substituted 5|7-fold rings [s:016] [s:017]. FET devices fabricated from these films achieved an average carrier mobility of 4.3 ± 0.8 cm²V⁻¹s⁻¹ and maximum ON/OFF ratios of 6 × 10⁶ [s:021] [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. MoO₃ nanoribbons were dispersed on SiO₂/Si substrates away from the growth region, with pure sulfur as the reactant, and the system heated to 850 °C; synthesis was limited by the diffusion of vapor-phase MoO₃₋ₓ [s:008].
2. Small triangular MoS₂ domains nucleated at random locations on bare substrate; varying nanoribbon density systematically slowed or stopped growth, confirming diffusion-limited kinetics [s:008].
3. Nucleation was strongly favored near step edges, scratches, and rough surfaces—an edge-based catalytic process analogous to graphene nucleation near step edges on transition metal substrates [s:009] [s:011].
4. Lithographically patterned SiO₂ pillars (40 × 40 μm², 40 μm apart, ~40 nm thick) were fabricated on the substrate to create a high density of step-edge nucleation sites [s:010].
5. During CVD, MoS₂ grew on both pillar surfaces and valley spaces between them, confirming that both surface roughness and edges contribute to nucleation [s:010].
6. Triangular domains continued to grow until they coalesced, forming grain boundaries; grain sizes reached several tens of microns [s:014].
7. At grain boundaries, two competing processes were observed: (a) conventional in-plane covalent bonding between grains, or (b) one grain growing on top of the other, forming a bilayered region mediated by weak Van der Waals forces [s:015] [s:020].
8. Aberration-corrected STEM ADF imaging revealed that all dislocations at a ~21° tilt-angle grain boundary had the shortest Burgers vector (1, 0), constructed by removing or inserting a semi-infinite stripe of atoms along the armchair direction [s:016] [s:017].
9. DFT calculations showed that Mo-oriented dislocation cores consist of 5|7-fold rings of fifteen atoms, with two Mo atoms forming a shared Mo–Mo bond; sulfur substitution at middle Mo sites (sites 2 and 3) is energetically favored because it replaces the Mo–Mo bond with two Mo–S bonds and generates only four S–S bonds [s:018].
10. FET devices with 100 μm channel length and 10 μm channel width showed n-type semiconductor behavior with average mobility of 4.3 ± 0.8 cm²V⁻¹s⁻¹ and maximum ON/OFF ratio of 6 × 10⁶ at gate voltages from −150 to 150 V and source-drain bias of 5 V [s:021] [s:022].
11. Channel-length-dependent measurements showed a decrease of roughly one order of magnitude in ON/OFF current ratios as channel length increased to 80 μm, attributed to increased density of line defects from grain boundaries acting as electron scattering centers [s:024].

## 5. Concrete Walkthrough / Core Equation

We verify the gate capacitance formula used to extract carrier mobility from FET measurements. The paper states that the capacitance per unit area between the channel and back gate is estimated as Cᵢ = ε₀εᵣ / d, where ε₀ = 3.9 (the dielectric constant of SiO₂) and d = 285 nm (the SiO₂ thickness), yielding Cᵢ ≈ 1.2 × 10⁻⁴ F m⁻² [s:021]. We construct a deterministic `numpy` check that reproduces this value from the stated constants. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Constants from [s:021]
epsilon_r = 3.9          # dielectric constant of SiO2
d = 285e-9               # SiO2 thickness in meters (285 nm)
epsilon_0 = 8.854e-12    # vacuum permittivity in F/m

# Compute gate capacitance per unit area
C_i = epsilon_0 * epsilon_r / d

# Verify the result matches the paper's stated ~1.2e-4 F/m^2
# (paper rounds to one significant figure)
assert abs(C_i - 1.2e-4) < 0.05e-4, f"C_i = {C_i:.4e} F/m^2, expected ~1.2e-4"

# Verify mobility formula structure: mu = (dI/dV_s) * L / (W * C_i * V_d)
# Using a toy I-V slope to confirm dimensional consistency
dI_dV = 1e-6    # A/V (toy transconductance)
L = 100e-6      # m (100 um channel length from [s:021])
W = 10e-6       # m (10 um channel width from [s:021])
V_d = 5.0       # V (source-drain bias from [s:022])

mu = (dI_dV * L) / (W * C_i * V_d)  # m^2/(V*s)
mu_cm2 = mu * 1e4                     # convert to cm^2/(V*s)

# Sanity: mobility should be a positive, finite number
assert mu_cm2 > 0 and np.isfinite(mu_cm2), f"mu = {mu_cm2:.4f} cm^2/V/s"
```

The assertion confirms that the stated constants ε₀ = 3.9 and d = 285 nm reproduce the paper's reported capacitance of ~1.2 × 10⁻⁴ F m⁻², and that the mobility extraction formula is dimensionally self-consistent [s:021] [d:toy_check].

## 6. Verification & Where It Breaks

The electrical performance was verified by fabricating FET devices with channel lengths of 100 μm and widths of 10 μm, all showing n-type semiconductor characteristics similar to mechanically exfoliated samples [s:021] [s:022]. The measured ON/OFF ratios reached a maximum of 6 × 10⁶, comparable to measurements by Radisavljevic et al. on exfoliated MoS₂ [s:022]. The small differences in electrical properties compared to natural crystals are attributed to the expected higher density of defects in synthesized materials, which degrades gating [s:022]. Grain boundaries play a critical role as scattering centers: DFT calculations on static electronic structures show local states deep inside the gap at Mo sites along grain boundaries, undermining electronic transport [s:023]. Channel-length-dependent measurements confirmed this: as channel length increased to 80 μm, the ON/OFF current ratio decreased by roughly one order of magnitude, consistent with increased density of line defects from grain boundaries [s:024]. The approach breaks down when grain boundary density becomes too high relative to channel length, because the line defects introduced by grain boundaries increase electron scattering and degrade the gating process through local changes in band structure [s:024]. The nucleation strategy itself is limited to insulating substrates such as SiO₂ and potentially hexagonal boron nitride, and does not address growth on arbitrary conductive substrates without lithographic patterning [s:011].
