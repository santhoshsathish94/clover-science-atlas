---
schema_version: '2.1'
id: W3115838154
kind: solved_problem
title: Synergizing metal–support interactions and spatial confinement boosts dynamics of atomic nickel
  for hydrogenations
year: 2021
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: db4bc6c40818f0f6221908d7a6aff254968947cb2ecd1c189a2fb270cdccf5af
raw_observation:
  what_was_getting_in_the_way: 'Single-atom catalysts face a seesaw relationship: achieving high metal
    loading for activity causes sintering and coking, while low loading for stability sacrifices reactivity
    [s:004].'
  what_changed: The authors synergized strong metal-support interactions (SMSI) with spatial confinement
    by placing atomic Ni between two dense atomic Cu "grippers" on graphitic C₃N₄, enabling dynamic bond-breaking
    during catalysis [s:003].
  what_moved: Acetylene conversion temperature dropped from 260 °C (Ni₁ alone) to ~170 °C (Ni₁Cu₂), with
    90% ethylene selectivity maintained and 350 h stability with zero coke formation [s:005].
one_sentence_insight: Dynamic structural flexibility from reversible Ni-support bond breaking under reaction
  conditions solves the activity-stability paradox for single-atom catalysts.
the_trick: Use Cu atoms as spatial grippers that anchor the Ni site through bridging OH groups while allowing
  Ni-N/C bonds to break during reactant adsorption and reform during product desorption [s:010]. The Cu
  grippers remain locked to the support via Cu-N bonds with breakage energy exceeding 4 eV, preventing
  Cu migration, while the Ni center retains enough flexibility to dynamically adjust its coordination
  environment as acetylene adsorbs and ethylene desorbs.
counterfactual: Without Cu grippers, Ni atoms would either sinter at high loading or remain too rigidly
  bound to the support for facile acetylene adsorption [s:004]. The dynamic bond-breaking mechanism that
  enables both high activity and structural resilience would collapse into a static trade-off.
enabling_conditions:
- Graphitic C₃N₄ support providing pyridinic N coordination sites for strong Cu-N anchoring (>4 eV breakage
  energy)
- Bridging OH groups formed during reduction at 350 °C in H₂ to link Ni and Cu into a dynamic trimer
- Preferential acetylene adsorption at Ni top site (-1.00 eV) over Cu sites (-0.55 eV), ensuring the active
  center is Ni
- Spatial confinement geometry that suppresses C-C bond scission by leaving cleaved CH* fragments without
  adjacent recombination sites
problem_structure:
  objects: Atomically dispersed metal centers (Ni) anchored to a nitrogen-doped carbon support (g-C₃N₄)
    via metal-nitrogen coordination bonds, with secondary metal atoms (Cu) acting as spatial anchors bridged
    through hydroxyl groups.
  unknown: The optimal coordination geometry and dynamic bond-breaking behavior of the metal-support interface
    that simultaneously maximizes reactant adsorption energy and prevents catalyst deactivation (sintering,
    coking) at industrially relevant metal loadings.
  constraints: Metal-support bonds must be strong enough to prevent atom migration (sintering) yet weak
    enough to allow reactant access during catalysis. Spatial confinement must suppress C-C bond scission
    pathways leading to coke. Bridging OH groups must survive reduction conditions and reform after product
    desorption.
  objective: Maximize acetylene conversion at the lowest temperature while maintaining ≥90% ethylene selectivity
    and zero deactivation over 350 h, without coke formation.
  regime: 'Industrial selective hydrogenation regime: dilute acetylene in excess ethylene at moderate
    temperatures (150–260 °C), high metal loading (3–8 wt%), and long-term operational stability (>100
    h).'
  invariants: The Cu-N coordination bonds remain intact throughout the catalytic cycle (breakage energy
    >4 eV). The overall trimeric Cu-OH-Ni-OH-Cu geometry persists under reaction conditions as confirmed
    by in situ XAFS. The spatial separation between Ni active site and Cu anchoring sites is maintained,
    preventing over-hydrogenation.
failed_attempts:
- approach: Single-atom Ni catalyst on graphitic C₃N₄ (Ni₁/g-C₃N₄) at low loading
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The catalyst achieved only 33% acetylene conversion at 260 °C with 85% ethylene selectivity,
    and the rigid Ni-N/C bonds prevented facile acetylene adsorption, leaving too few active sites accessible
    for industrial throughput [s:005].
  span: s:005
- approach: High-loading single-atom Ni catalysts prone to particle aggregation
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Increasing metal loading to boost activity caused particle aggregation (sintering) and
    carbon deposition (coking), with benchmark catalysts like Na-Ni@CHA deactivating at 0.28%/h with coke
    formation within 50 hours [s:006].
  span: s:006
- approach: Static single-atom catalysts with rigid metal-support bonds on conventional supports
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Static single-atom sites cannot dynamically adjust their coordination environment during
    catalysis—reactants need temporary bond weakening for adsorption, but rigid bonds either block reactant
    access (too strong) or permit atom migration (too weak), creating an inseparable trade-off [s:003].
  span: s:003
operator_interface:
  requires:
  - A support with specific high-affinity anchoring sites (binding energy >> thermal fluctuation) for
    at least one structural component
  - A secondary component whose support bonds are breakable under reaction conditions (binding energy
    comparable to reactant adsorption energy)
  - Bridging ligand groups that mediate connectivity between strong-anchor and dynamic sites
  - Reactant species with differential affinity across the two site types (preferential adsorption at
    dynamic site)
  produces:
  - A catalytic site that dynamically adjusts coordination during reaction while maintaining structural
    integrity
  - Suppression of side-reaction pathways through spatial confinement geometry
  - Sustained activity over extended operation without degradation
  conflicts_with:
  - Feedstock species with stronger affinity for the anchor component than the dynamic component (poisons
    active site)
  - Supports lacking the specific coordination sites needed for high-breakage-energy anchoring
  - Conditions that prevent formation or maintenance of bridging ligand groups (e.g., incomplete reduction,
    re-oxidation)
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A multi-component relay architecture where one component is rigidly anchored (preventing
    migration) while another component''s bonds reversibly break and reform under operating conditions,
    enabling dynamic coordination adjustment that decouples activity from stability.

    '
  before_state: 'Dispersed active sites on a support face a binary tradeoff: bonds to the support are
    either rigid (blocking reactant access and forcing high-temperature operation) or weak (permitting
    site migration, aggregation, and degradation). No mechanism exists to simultaneously achieve high
    reactivity and long-term structural integrity.

    '
  obstacle: 'The activity-stability seesaw: increasing site density or reactivity requires conditions
    that trigger aggregation or coking, while conditions preserving stability render sites too inert.
    Rigid coordination cannot dynamically adapt to reactant binding and product release cycles.

    '
  transformation: 'Introduce a second component with anchoring bonds far stronger than thermal/chemical
    perturbation energies (preventing its migration), then position the active component between these
    anchors via bridging ligands. The active component''s support bonds are tuned to be breakable by reactant
    adsorption (enabling temporary coordination flexibility) but reformable upon product desorption (restoring
    structural integrity). Spatial confinement by the anchor geometry additionally suppresses undesired
    bond-breaking pathways.

    '
  invariant_exploited: 'Asymmetric bond-strength hierarchy: anchor-component bonds (>>4 eV) remain invariant
    under all operating conditions while active-component bonds (comparable to reactant binding energy
    ~1 eV) reversibly cycle. The geometric confinement imposed by fixed anchor positions creates a constrained
    reaction volume that selectively permits desired reaction coordinates while sterically blocking undesired
    ones.

    '
  cost_paid: 'Requires precise atomic-level fabrication of multi-component anchored structures on specific
    supports; the dynamic component must have binding energy in a narrow window (weak enough to break
    under reactant adsorption, strong enough to reform); the anchor component occupies additional mass/loading
    budget; the mechanism is sensitive to bridging ligand availability and redox state.

    '
  preconditions:
  - Support must provide specific coordination sites with binding energy sufficient to immobilize the
    anchor component under all operating conditions
  - Active component bonds to support must be within ~1-2 eV of reactant adsorption energy to enable reversible
    breaking
  - Bridging ligand groups must be formable and stable under synthesis and operating conditions
  - Reactant must preferentially adsorb at the dynamic component rather than the anchor component
  failure_modes:
  - Feedstock with stronger affinity for anchor component poisons the active site by occupying it preferentially
  - Support lacking high-affinity anchoring sites allows anchor migration, collapsing the confinement
    geometry
  - Incomplete reduction or oxidative conditions destroy bridging ligands, disconnecting the dynamic component
    from the structure
  - Active component bond energy too far from reactant binding energy (either bonds never break, or structure
    permanently collapses)
sources:
- id: W3115838154
  title: Synergizing metal–support interactions and spatial confinement boosts dynamics of atomic nickel
    for hydrogenations
  url: https://doi.org/10.1038/s41565-021-00951-y
solves:
- P-synergizing-metal-support-interactions-and-spatial-confi
uses:
- spatial-confinement-with-asymmetric-anchor-strengths
- reversible-bond-breaking-for-dynamic-coordination
breaks_obstacle:
- activity-stability-seesaw-in-dispersed-sites
- rigid-support-prevents-reactant-access
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6d2568f28720
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 62.15
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-16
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
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Single-atom catalysts face a seesaw relationship: achieving high metal loading for activity causes sintering and coking, while low loading for stability sacrifices reactivity [s:004].
- **What Changed:** The authors synergized strong metal-support interactions (SMSI) with spatial confinement by placing atomic Ni between two dense atomic Cu "grippers" on graphitic C₃N₄, enabling dynamic bond-breaking during catalysis [s:003].
- **What Moved:** Acetylene conversion temperature dropped from 260 °C (Ni₁ alone) to ~170 °C (Ni₁Cu₂), with 90% ethylene selectivity maintained and 350 h stability with zero coke formation [s:005].
- **One-Sentence Insight:** Dynamic structural flexibility from reversible Ni-support bond breaking under reaction conditions solves the activity-stability paradox for single-atom catalysts [s:003].
- **The Trick:** Use Cu atoms as spatial grippers that anchor the Ni site through bridging OH groups while allowing Ni-N/C bonds to break during reactant adsorption and reform during product desorption [s:010].
- **Counterfactual:** Without Cu grippers, Ni atoms would either sinter at high loading or remain too rigidly bound to the support for facile acetylene adsorption [s:004].

## 1. What Was the Problem?

Atomically dispersed metal catalysts (SADCs) maximize atom efficiency but face a fundamental challenge: maintaining high reactivity while preserving stability at practical metal loadings [s:003]. For selective hydrogenation of acetylene in excess ethylene—a critical industrial purification step—conventional single-atom catalysts show poor performance. The Ni₁/g-C₃N₄ catalyst achieved only 33% acetylene conversion at 260 °C with 85% ethylene selectivity, while requiring temperatures that promote side reactions [s:005]. Literature benchmarks show single-atom Ni catalysts typically deactivate at 0.71%/h with coke formation within 50 hours [s:006]. The bottleneck is that high metal loading needed for activity causes particle aggregation and carbon deposition, while low loading for stability sacrifices the active site density required for industrial throughput [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The seesaw relationship between activity and stability in SADCs arises from rigid metal-support bonds that either lock atoms in place (preventing reactant access) or allow migration (causing sintering) [s:004]. Previous approaches could not decouple these failure modes. Single-atom catalysts on conventional supports lack structural flexibility: the Ni-N/C bonds are either too strong (blocking acetylene adsorption) or too weak (permitting atom migration) [s:010]. Literature comparison shows benchmark catalysts like Na-Ni@CHA (3.5 wt% loading) achieved 97% selectivity but deactivated at 0.28%/h with coke formation [s:006]. The fundamental issue is that static single-atom sites cannot dynamically adjust their coordination environment during catalysis—reactants need temporary bond weakening for adsorption, but the catalyst must resist thermal and chemical degradation [s:003].

## 3. What Solution Worked

The authors fabricated a trimeric Ni₁(OH)₂Cu₂ complex on graphitic C₃N₄ where atomic Ni (3.1 wt%) is spatially confined by dense atomic Cu grippers (8.1 wt%) [s:003]. This structure enables dynamic bond breaking: Ni-N/C support bonds break when acetylene adsorbs, enhancing adsorption energy, then reform when ethylene desorbs, maintaining structural integrity [s:010]. The Cu grippers anchor to the support through strong Cu-N bonds (breakage energy >4 eV), preventing Cu migration while allowing Ni flexibility [s:010]. The catalyst achieved 100% acetylene conversion at ~170 °C with ≥90% ethylene selectivity and 350 h stability with zero deactivation and zero coke formation [s:005]. This represents an 11-fold activity enhancement over Ni₁/g-C₃N₄ alone while solving the stability problem [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Structural assembly:** Atomic Cu atoms were first deposited on graphitic C₃N₄ via ALD, then NiCp₂ was exposed to bridge existing Cu atoms, forming linear Cu-OH-Ni-OH-Cu trimers with 5.66 ± 0.20 Å overall length and two unequal Ni-Cu distances of 2.61 ± 0.14 and 3.04 ± 0.13 Å [s:007].

2. **Coordination environment:** EXAFS revealed Ni-O/N/C coordination number of 3.3 at 1.95 Å and Ni-Cu coordination of 0.6 at 2.90 Å, while Cu showed Cu-O/N coordination of 1.7 at 1.87 Å and Cu-Cu/Ni coordination of 0.5 at 2.83 Å [s:008].

3. **Dynamic mechanism:** Acetylene adsorbs preferentially at the Ni top site with -1.00 eV binding energy (vs. -0.07 eV for H₂), causing Ni-N/C bonds to break and enabling structural flexibility [s:011]. The bridging OH proton attacks adsorbed acetylene with a 1.23 eV barrier to form C₂H₃*, then H₂ dissociates on Ni to complete hydrogenation to C₂H₄* [s:011].

4. **Stability mechanism:** Cu grippers remain anchored through Cu-N bonds with breakage energy >4 eV, preventing Cu migration [s:010]. The spatial confinement suppresses C-C bond breaking (required for coke formation) because cleaved CH* fragments lack adjacent sites for recombination [s:010].

5. **Selectivity mechanism:** After initial acetylene adsorption at Ni, additional acetylene or ethylene binds only weakly to Cu sites (-0.55 and -0.51 eV respectively), preventing over-hydrogenation [s:010].

## 5. Concrete Walkthrough / Core Equation

Let's verify the EXAFS-derived coordination geometry matches the DFT-optimized structure. The paper reports experimental Ni-Cu distances of 2.61 ± 0.14 Å and 3.04 ± 0.13 Å from STEM, while DFT optimization yields 2.74 Å and 3.10 Å [s:007][s:009]. We can check that these pairs are consistent within experimental uncertainty.

```python
# [d:toy_check]
import numpy as np

# Experimental STEM distances (Å) [s:007]
exp_dist_1, exp_err_1 = 2.61, 0.14
exp_dist_2, exp_err_2 = 3.04, 0.13

# DFT optimized distances (Å) [s:009]
dft_dist_1 = 2.74
dft_dist_2 = 3.10

# Check if DFT values fall within experimental error bars
assert abs(dft_dist_1 - exp_dist_1) <= exp_err_1, "First Ni-Cu distance mismatch"
assert abs(dft_dist_2 - exp_dist_2) <= exp_err_2, "Second Ni-Cu distance mismatch"

# Verify overall trimer length consistency
# Experimental: 5.66 ± 0.20 Å [s:007]
# DFT: 5.84 Å [s:009]
exp_total, exp_total_err = 5.66, 0.20
dft_total = 5.84
assert abs(dft_total - exp_total) <= exp_total_err, "Total trimer length mismatch"

print("✓ DFT geometry consistent with STEM measurements within experimental uncertainty")
```

## 6. Verification & Where It Breaks

**Verification methods:** Atomic-resolution HAADF-STEM confirmed three structural motifs with linear trimers dominating at 71% population in Ni₁Cu₂/g-C₃N₄ versus 20% in Cu₁/g-C₃N₄ alone [s:007]. In situ XAFS at both Ni and Cu K-edges tracked structural changes during reduction and reaction, confirming the Ni-OH-Cu coordination persists under operating conditions [s:015]. SVUV-PIMS detected C₇₊ species accumulation on Ni₁/g-C₃N₄ during temperature-programmed desorption, confirming coke formation absent in Ni₁Cu₂/g-C₃N₄ [s:006]. DFT calculations with optB86b-vdW functional and CI-NEB transition state searches provided the mechanistic pathway [s:017].

**Where it breaks:** The catalyst requires graphitic C₃N₄ support with specific N-pyridinic coordination sites for Cu anchoring; alternative supports lacking these sites would not enable the >4 eV Cu-N bond stability [s:010]. The mechanism depends on bridging OH groups formed during reduction at 350 °C in H₂; incomplete reduction or re-oxidation would disrupt the dynamic Ni-OH-Cu structure [s:014]. The spatial confinement strategy assumes acetylene preferentially adsorbs at Ni rather than Cu; feedstocks with stronger Cu affinity would poison the active site [s:011].
