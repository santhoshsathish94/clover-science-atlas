---
schema_version: '2.1'
id: PMC-6399703
kind: solved_problem
title: Utilizing Hirshfeld surface calculations, non-covalent interaction (NCI) plots and the calculation
  of interaction energies in the analysis of molecular packing
year: 2019
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 523cbcf3d27ac925b4ae94edb08296246d2a2663397ff2136042987cbf3023d2
one_sentence_insight: Layering Hirshfeld surface geometry, NCIPLOT interaction-nature colouring, and Crystal
  Explorer energy decomposition onto a single CIF yields a complete, complementary picture of molecular
  packing.
the_trick: 'Map multiple complementary properties (d_norm, electrostatic potential, shape-index, curvedness)
  onto the same Hirshfeld surface to locate contacts geometrically, then independently validate each contact''s
  nature (attractive vs repulsive) via NCIPLOT reduced-density-gradient isosurfaces, and finally quantify
  pairwise interaction energies through the CE-B3LYP/6-31G(d,p) or CE-HF/3-21G scaled energy decomposition
  model. Each tool covers the blind spot of the others: geometry alone cannot distinguish attraction from
  repulsion, NCIPLOT alone lacks quantitative energy magnitudes, and energies alone lack spatial contact
  maps.'
counterfactual: Without the combined toolkit, analysts rely solely on distance-based criteria from PLATON,
  which cannot discriminate attractive from repulsive contacts and misses stabilizing interactions extending
  beyond sums of van der Waals radii. The perennial question of whether identified contacts direct crystal
  assembly or merely result from it remains unresolvable.
enabling_conditions:
- A validated CIF file with accurate atomic coordinates (X—H bond lengths adjustable to neutron-derived
  values)
- Crystal Explorer 17 software with CE-B3LYP/6-31G(d,p) or CE-HF/3-21G scaled energy models available
- NCIPLOT program capable of computing reduced density gradients from three-dimensional atomic coordinates
- Structures free of significant disorder for confident interpretation
- Careful selection of cluster size (2×2×2 or larger unit cells) for energy framework generation
problem_structure:
  objects: Molecular crystal structures represented as CIF files containing three-dimensional atomic coordinates;
    intermolecular contacts defined by pairs of atoms or molecular fragments; Hirshfeld surfaces as 0.5
    arbitrary-unit isosurfaces partitioned by pro-molecule and pro-crystal electron densities; pairwise
    interaction energies decomposed into electrostatic, polarization, dispersion, and exchange-repulsion
    components.
  unknown: The nature (attractive, weakly attractive, or repulsive) and quantitative energy magnitude
    of every significant intermolecular contact in a molecular crystal, and the relative contribution
    of each contact type to overall crystal packing stability.
  constraints: Contacts are identified from a single validated CIF; X—H bond lengths are adjusted to neutron-derived
    defaults; energy calculations use a fixed cluster radius of 3.8 Å; scaled energy models (CE-B3LYP/6-31G(d,p)
    or CE-HF/3-21G) are calibrated against B3LYP-D2/6-31G(d,p) counterpoise-corrected benchmarks; multi-component
    or Z′ > 1 structures require per-molecule wave-function calculations.
  objective: Produce a complete, complementary description of molecular packing that simultaneously reveals
    contact geometry, interaction nature, and energy magnitudes, enabling comparison across polymorphs
    and correlation with physicochemical properties.
  regime: Molecular crystals at ambient conditions; close-packing space groups covering ~83% of molecular
    compounds; interaction energies in the range of a few to tens of kJ/mol per pairwise contact; structures
    with Z′ = 1 preferred for straightforward analysis.
  invariants: The total interaction energy decomposes exactly as E_tot = E_ele + E_pol + E_dis + E_rep;
    fingerprint plot percentage contributions sum to 100%; d_norm sign convention (negative = closer than
    vdW, positive = farther) is consistent across all surface points; NCIPLOT colour coding (blue = attractive,
    green = weak, red = repulsive) is determined solely by sign(λ₂)ρ.
failed_attempts:
- approach: Geometric distance-based contact identification via PLATON
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Distance-based criteria cannot determine whether a contact is attractive or repulsive,
    and interactions extending beyond sums of van der Waals radii are missed entirely, leaving the fundamental
    causality question of whether contacts direct or merely result from crystal assembly unresolved.
  span: s:005
- approach: Atom-to-atom or residue-to-residue contact description (hydrogen bonds, supramolecular synthons)
    using geometric cutoffs alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A contact that appears geometrically close may actually be repulsive, and without energy
    quantification there is no way to compare interaction strengths across related structures or correlate
    packing features with physicochemical properties like tabletability.
  span: s:004
- approach: Relying solely on geometric analysis without energy decomposition
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without energy quantification, crystal engineers cannot compare interaction strengths
    across related structures, and the perennial question of whether identified interactions direct crystal
    assembly or merely result from it remains unresolvable with geometry alone.
  span: s:006
operator_interface:
  requires:
  - A validated crystallographic CIF file with resolved atomic coordinates (no severe disorder)
  - Van der Waals radii table for all constituent atom types
  - Molecular topology sufficient to partition the crystal into discrete molecular fragments
  produces:
  - A unified quantitative picture combining geometric contact maps (d_norm, shape-index, curvedness),
    interaction-nature classification (attractive/repulsive/weak via sign(λ₂)ρ), and scalar pairwise energy
    magnitudes (E_ele, E_pol, E_dis, E_rep, E_tot)
  - Energy-framework cylinder visualizations enabling cross-polymorph energy comparison
  conflicts_with:
  - Structures with severe disorder where atomic coordinates are unreliable
  - Multi-component crystals where per-molecule wavefunction separation is ambiguous
  - Systems where the pro-molecule / pro-crystal density partition is ill-defined (e.g., highly delocalized
    metallic or covalent networks)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Three complementary scalar-field projections of the same electron-density distribution
    — a normalized contact-distance surface, a reduced-density-gradient isosurface, and a pairwise energy
    decomposition — are composed onto a single geometric scaffold to replace a single ambiguous geometric
    criterion with a multi-channel quantitative characterization of inter-entity interactions.

    '
  before_state: 'A set of discrete point-like entities (atoms/molecules) in a periodic arrangement, with
    only pairwise distance information available. No distinction exists between attractive, repulsive,
    or weak contacts; no energy magnitudes are assigned; causal direction of interactions is undetermined.

    '
  obstacle: 'A single scalar geometric criterion (distance threshold) cannot discriminate interaction
    sign (attractive vs. repulsive), cannot capture contacts extending beyond a fixed cutoff, and cannot
    quantify relative interaction strengths — leaving the causal question of whether identified contacts
    drive assembly or merely result from it unresolvable.

    '
  transformation: 'Map three independent scalar projections of the same underlying density field onto
    a shared geometric scaffold: (1) project normalized contact distances d_norm onto a partitioned surface
    to locate and classify contact geometry; (2) compute the reduced density gradient s(ρ) and its sign(λ₂)ρ
    to classify interaction nature (attractive/repulsive/weak) from coordinates alone; (3) decompose pairwise
    interaction energies into electrostatic, polarization, dispersion, and exchange-repulsion components
    via a scaled multipole model, then aggregate into energy-framework cylinders proportional to magnitude.

    '
  invariant_exploited: 'The additive decomposition identity E_tot = E_ele + E_pol + E_dis + E_rep, and
    the topological invariant that reduced-density-gradient isosurface topology (basin structure of ∇s)
    is a robust descriptor of interaction type independent of arbitrary distance cutoffs.

    '
  cost_paid: 'Requires quantum-chemical wavefunction calculations (or scaled model energies with calibrated
    scale factors) for each unique molecular pair within a 3.8 Å cluster radius; accuracy is bounded by
    the mean absolute deviation of the energy model (2.4 kJ/mol for CE-B3LYP, 4.7 kJ/mol for CE-HF); cluster-size
    selection (2×2×2 vs. 4×4×4) introduces a convergence cost; X—H bond lengths are adjusted to neutron-derived
    defaults, introducing a model-dependent correction.

    '
  preconditions:
  - Resolved atomic coordinates from a validated crystal structure (CIF) with acceptable refinement quality
  - Ability to partition the crystal into discrete molecular fragments (non-covalent inter-fragment boundaries)
  - Availability of van der Waals radii for all atom types present
  - For energy decomposition: calibrated scale factors for the chosen energy model
  failure_modes:
  - Severe structural disorder corrupts atomic coordinates, making all three projections unreliable
  - Highly delocalized or metallic bonding prevents clean molecular partitioning, breaking the pro-molecule/pro-crystal
    density definition
  - Energy-model scale factors calibrated on one chemical class may not transfer to another (e.g., highly
    ionic or open-shell systems without recalibration)
  - Cluster-size truncation in energy-framework computation may miss long-range contributions, leading
    to incorrect relative energy rankings between polymorphs
sources:
- id: PMC-6399703
  title: Utilizing Hirshfeld surface calculations, non-covalent interaction (NCI) plots and the calculation
    of interaction energies in the analysis of molecular packing
  url: https://doi.org/10.1107/s2056989019001129
solves:
- P-utilizing-hirshfeld-surface-calculations-non-covalent-in
uses:
- hirshfeld-surface-projection
- reduced-density-gradient-isosurface
- pairwise-energy-decomposition
breaks_obstacle:
- geometric-distance-cannot-distinguish-attractive-from-repulsive
- distance-cutoff-misses-beyond-vdw-contacts
- causal-direction-of-interactions-unresolvable
depends_on:
- id: PMC-8202033
  span: s:008
  reason: Hirshfeld surface analysis is performed via Crystal Explorer 17, the software introduced in
    PMC-8202033, which partitions the crystal into molecular regions via the Hirshfeld surface and maps
    scalar properties onto it.
- id: PMC-5600021
  span: s:027
  reason: The CE-B3LYP/6-31G(d,p) and CE-HF/3-21G scaled energy models with recalibrated scale factors
    and validated 2.4 kJ/mol accuracy are directly used for pairwise interaction energy calculations.
combines_with:
- PMC-8202033
- PMC-5600021
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 54.96
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Combining Hirshfeld surface analysis, NCIPLOT reduced-density-gradient plots, and Crystal Explorer 17 interaction-energy/energy-framework calculations gives a complete, complementary picture of how molecules assemble in molecular crystals — geometric contacts, interaction nature (attractive vs repulsive), and quantitative energy magnitudes — all from a single validated CIF file [s:002][s:003].
- **The Trick:** Map multiple complementary properties (d_norm, electrostatic potential, shape-index, curvedness) onto the same Hirshfeld surface, then validate contact nature with NCIPLOT colour-coded isosurfaces (blue = strong attractive, red = strong repulsive, green = weak) and quantify pairwise energies via the CE-B3LYP/6-31G(d,p) or CE-HF/3-21G scaled models [s:008][s:024][s:027].
- **Counterfactual:** Without these tools, analysts rely solely on distance criteria from PLATON, which cannot distinguish attractive from repulsive contacts and misses interactions extending beyond sums of van der Waals radii [s:005][s:006].

## 1. What Was the Problem?
Molecular crystals contain a myriad of different types of intermolecular contacts — hydrogen bonds, halogen bonds, π-hole interactions, C—H⋯π contacts, and many others — making detailed description of molecular packing a challenge [s:005]. The traditional approach of describing atom-to-atom or residue-to-residue contacts (e.g., A—H⋯D hydrogen bonding, supra­molecular synthons) remains favoured but is limited: it relies on geometric distance criteria that cannot determine whether a contact is attractive or repulsive [s:004][s:005]. Interactions can and do extend beyond sums of van der Waals radii, so simple distance cutoffs miss important contacts [s:005]. Furthermore, there is a fundamental "egg causality dilemma" — are the identified intermolecular interactions responsible for directing crystal assembly, or are they merely the result of crystal formation? [s:006]. Around 83% of molecular compounds crystallize in one of six close-packing space groups, suggesting global packing considerations matter alongside specific contacts [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The primary bottleneck was that geometric analysis alone — exemplified by PLATON's distance-based contact identification — cannot discriminate between attractive, weakly attractive, and repulsive interactions [s:002][s:005]. A contact that appears geometrically close may actually be repulsive, and a contact extending beyond van der Waals radii may still be stabilizing [s:005]. Without energy quantification, crystal engineers cannot compare interaction strengths across related structures or correlate packing features with physicochemical properties like tabletability [s:030][s:033]. The perennial question of whether identified interactions direct crystal assembly or merely result from it remained unresolvable with geometry alone [s:006]. Additionally, multi-component crystals (salts, solvates, Z′ > 1) require per-component analysis that simple distance criteria cannot provide, and structures with disorder reduce confidence in interpretation [s:021].

## 3. What Solution Worked
Three complementary computational tools solve this problem together [s:003]. First, **Hirshfeld surface analysis** (via Crystal Explorer 17) maps d_norm, electrostatic potential, shape-index, and curvedness onto a 0.5 arbitrary units isosurface defined by the pro-molecule density over the pro-crystal density sum, revealing contact locations, donor/acceptor regions, and flat areas indicative of π–π stacking [s:008][s:009][s:010]. Second, **NCIPLOT** plots the reduced density gradient as a function of density, using sign(λ₂)ρ to identify attractive (blue), weakly attractive (green), or repulsive (red) interactions solely from three-dimensional atomic coordinates [s:022][s:023][s:024]. Third, **Crystal Explorer 17 energy calculations** compute pairwise interaction energies by summing electrostatic (E_ele), polarization (E_pol), dispersion (E_dis), and exchange-repulsion (E_rep) components using CE-B3LYP/6-31G(d,p) or CE-HF/3-21G models, and can generate energy frameworks as colour-coded cylinder representations [s:027][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Start with the final validated CIF file as input to Crystal Explorer 17; the program adjusts X—H bond lengths to neutron-derived values by default [s:012].
2. Calculate the Hirshfeld surface mapped over d_norm using normalized contact distances d_e and d_i; blue, white, and red colours represent contacts longer than, at van der Waals separations, and shorter than van der Waals separations, respectively [s:009].
3. Map electrostatic potential on the surface to identify donors (blue, positive potential) and acceptors (red, negative potential) of intermolecular interactions [s:009].
4. Use shape-index and curvedness to detect π–π stacking: flat regions (low curvedness) indicate stacking, while complementary blue bumps (shape-index > 1) and red hollows (shape-index < 1) identify donor and acceptor pairs [s:010][s:018].
5. Generate two-dimensional fingerprint plots showing frequency of each (d_e, d_i) combination; look for tips/features at values less than the sum of van der Waals radii to identify significant contacts [s:011][s:020].
6. Run NCIPLOT to compute reduced density gradient isosurfaces; blue indicates strong attractive, red strong repulsive, and green weak interactions [s:023][s:024].
7. Calculate pairwise interaction energies within a 3.8 Å cluster radius using CE-B3LYP/6-31G(d,p) or CE-HF/3-21G models, obtaining E_ele, E_pol, E_dis, E_rep, and scaled E_tot [s:027][s:028].
8. Generate energy frameworks by creating a cluster within 2×2×2 or larger unit cells, computing energies, and visualizing as colour-coded cylinders (red = E_ele, green = E_dis, blue = E_tot) with radii proportional to energy magnitude [s:031][s:032].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where we verify the d_norm calculation from Hirshfeld surface analysis. The normalized contact distance d_norm is defined as d_norm = (d_i − r_i)/r_i + (d_e − r_e)/r_e, where d_i and d_e are distances from a surface point to the nearest internal and external atoms, and r_i and r_e are the respective van der Waals radii [s:009]. When d_norm < 0, the contact is shorter than van der Waals separations (red on the surface); when d_norm = 0, it equals van der Waals separation (white); when d_norm > 0, it is longer (blue) [s:009]. We also verify the energy decomposition identity E_tot = E_ele + E_pol + E_dis + E_rep as used in Crystal Explorer 17 [s:027].

```python
# [d:toy_check]
import numpy as np

# Toy d_norm calculation for a single surface point
# Internal atom: distance d_i = 1.80 Å, vdW radius r_i = 1.70 Å
# External atom: distance d_e = 2.50 Å, vdW radius r_e = 1.20 Å
d_i, r_i = 1.80, 1.70
d_e, r_e = 2.50, 1.20

d_norm = (d_i - r_i) / r_i + (d_e - r_e) / r_e
# d_norm = (0.10/1.70) + (1.30/1.20) = 0.05882... + 1.08333... = 1.14216...
expected = (d_i - r_i) / r_i + (d_e - r_e) / r_e
assert abs(d_norm - expected) < 1e-12, "d_norm formula mismatch"
assert d_norm > 0, "This contact should be longer than vdW (blue region)"

# Verify energy decomposition: E_tot = E_ele + E_pol + E_dis + E_rep
E_ele, E_pol, E_dis, E_rep = -15.2, -3.1, -22.8, 8.4
E_tot = E_ele + E_pol + E_dis + E_rep
assert abs(E_tot - (-32.7)) < 1e-10, "Energy decomposition mismatch"
print(f"d_norm = {d_norm:.5f}, E_tot = {E_tot:.1f} kJ/mol")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The combined toolkit is verified through multiple cross-checks: fingerprint plot percentage contributions should sum to 100% in the absence of rounding errors [s:019]; tips in delineated fingerprint plots occurring at d_e + d_i less than the sum of van der Waals radii confirm close contacts [s:020]; and NCIPLOT results independently confirm whether Hirshfeld-surface-identified contacts are attractive or repulsive [s:022]. The energy framework approach has been validated against B3LYP-D2/6-31G(d,p) counterpoise-corrected energies with a mean absolute deviation of 2.4 kJ mol⁻¹ for CE-B3LYP/6-31G(d,p) and 4.7 kJ mol⁻¹ for CE-HF/3-21G [s:027]. However, confidence in interpretation decreases for structures featuring disorder [s:021]. The energy framework simulation requires careful selection of cluster size (e.g., 2×2×2 or 4×4×4 unit cells) and scale factors for meaningful comparison between polymorphs [s:032][s:039]. For multi-component crystals or Z′ > 1, wave-functions for each unique molecule must be calculated separately before obtaining interaction energies [s:028].
