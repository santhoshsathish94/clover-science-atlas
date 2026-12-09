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
one_sentence_insight: Combining Hirshfeld surface geometry, NCIPLOT interaction classification, and pair-wise
  energy frameworks gives a complete picture of whether molecular contacts are attractive or repulsive.
the_trick: 'Map the normalized contact distance d_norm on a Hirshfeld surface to geometrically locate
  close contacts, then overlay NCIPLOT''s sign(λ₂)ρ criterion to classify each contact as attractive (blue),
  weakly attractive (green), or repulsive (red), and finally quantify interaction energies via scaled
  CE-B3LYP/6-31G(d,p) or CE-HF/3-21G models to rank contact strengths numerically. The three tools are
  complementary: geometry finds contacts, NCIPLOT classifies their nature, and energy frameworks measure
  their magnitude.'
counterfactual: Without NCIPLOT and energy frameworks, a crystallographer relying solely on distance criteria
  from PLATON would identify contacts but could not distinguish stabilizing from destabilizing interactions,
  nor compare interaction strengths across polymorphs or analogues for crystal engineering purposes.
enabling_conditions:
- Validated CIF file with accurate atomic coordinates as input
- Crystal Explorer 17 software for Hirshfeld surfaces and energy framework calculation
- NCIPLOT software for reduced density gradient analysis
- Scaled energy models (CE-B3LYP/6-31G(d,p) or CE-HF/3-21G) validated against counterpoise-corrected benchmark
  energies
- X—H bond lengths adjusted to neutron-derived values by default in Crystal Explorer 17
problem_structure:
  objects: Molecular crystal structures represented as CIF files containing atomic coordinates; intermolecular
    contacts between molecules in the packing; Hirshfeld surfaces defined by pro-molecule density weight
    functions; reduced density gradient fields; pair-wise interaction energies decomposed into electrostatic,
    polarization, dispersion, and exchange-repulsion components.
  unknown: The nature (attractive vs. repulsive) and energetic magnitude of each intermolecular contact
    in a molecular crystal, and how these contacts collectively determine the packing arrangement.
  constraints: Contacts are identified from crystallographic coordinates; van der Waals radii provide
    geometric reference distances; energy calculations use a 3.8 Å cluster radius for Z′ = 1 structures;
    structures with disorder reduce confidence; multi-component crystals require wave-functions for each
    unique molecule.
  objective: Classify every intermolecular contact as attractive or repulsive, quantify its interaction
    energy, and visualize the resulting energy framework to enable comparison across polymorphs and analogues
    for crystal engineering.
  regime: Molecular crystals under ambient conditions where molecules assemble to optimize attractive
    interactions while minimizing repulsive ones; approximately 83% of molecular compounds crystallize
    in one of six close-packing space groups.
  invariants: Relative percentage contributions of all contact types on a Hirshfeld surface sum to 100%;
    the decomposition of interaction energy into electrostatic, polarization, dispersion, and exchange-repulsion
    components is conserved across the scaled model; the total surface area and contact distribution are
    fixed by the crystal structure.
failed_attempts:
- approach: PLATON distance-based contact identification
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: PLATON provides geometric parameters characterizing close contacts but cannot discriminate
    between attractive and repulsive interactions; a contact that appears geometrically plausible could
    be either stabilizing or destabilizing, and this critical information is simply not observable from
    distance criteria alone.
  span: s:005
- approach: Atom-to-atom or residue-to-residue contact description with supramolecular synthons
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The traditional approach of describing specific contacts relies on distance criteria
    that cannot determine whether an identified contact is actually attractive or repulsive, and interactions
    can extend beyond sums of van der Waals radii, making simple geometric cutoffs insufficient to resolve
    the nature of packing interactions.
  span: s:004
- approach: Geometric analysis alone to resolve the egg causality dilemma
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The perennial question of whether identified intermolecular interactions direct crystal
    assembly or result from it could not be resolved by geometry alone, because geometric criteria cannot
    distinguish stabilizing from destabilizing contacts and thus cannot establish causal directionality.
  span: s:006
- approach: Pre-Crystal Explorer 17 energy analysis without integrated frameworks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior to Crystal Explorer 17, there was no straightforward way to calculate pair-wise
    interaction energies within a crystal structure and visualize them as energy frameworks, making it
    impossible to directly compare topological differences between polymorphs or to correlate interaction
    energies with physicochemical properties like tabletability.
  span: s:027
operator_interface:
  requires:
  - A validated crystallographic coordinate file (CIF) with assigned atomic species and fractional coordinates
  - Electron density or wavefunction data sufficient to compute pro-molecular and promolecular density
    weights
  - A cluster radius or unit-cell supercell size chosen to capture all energetically relevant pairwise
    contacts
  produces:
  - A geometrically complete contact decomposition (fingerprint plot summing to 100%) with each contact
    classified as attractive, weakly attractive, or repulsive
  - Quantitative pairwise interaction energies decomposed into electrostatic, polarization, dispersion,
    and exchange-repulsion components, visualizable as energy frameworks
  conflicts_with:
  - Structures with severe static or dynamic disorder where atomic positions are unreliable
  - Systems where the ambient-temperature packing assumption (attractive interactions optimized, repulsive
    minimized) does not hold, e.g., high-pressure phases or kinetically trapped amorphous solids
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a many-body inter-element interaction landscape to a triad of complementary scalar
    fields — a normalized geometric contact map, a sign-of-Laplacian-based interaction classifier, and
    a decomposed pairwise energy sum — each computed from the same coordinate input and jointly resolving
    the attractive-versus-repulsive ambiguity that any single field cannot.

    '
  before_state: 'A set of discrete elements (atoms/molecules) with known positions and species, where
    pairwise contacts are identified solely by distance thresholds, yielding a list of geometrically plausible
    contacts with no information about whether each contact stabilizes or destabilizes the assembly.

    '
  obstacle: 'Distance-based contact identification is inherently ambiguous: a short inter-element distance
    may correspond to a stabilizing interaction or a destabilizing clash, and no single geometric criterion
    can discriminate between the two, leaving the energetic character of each contact undetermined.

    '
  transformation: '(1) Partition space via a density-weight isosurface to produce a normalized contact-distance
    scalar field d_norm on the surface, encoding all pairwise contacts as a 2D fingerprint plot. (2) Compute
    the reduced density gradient s and its sign(λ₂)ρ scalar to classify each spatial region as attractive
    (negative sign(λ₂)ρ), weakly attractive (near zero), or repulsive (positive sign(λ₂)ρ). (3) Decompose
    each pairwise interaction energy into four physically distinct components (electrostatic, polarization,
    dispersion, exchange-repulsion) using pre-calibrated scale factors, then aggregate into a spatial
    energy framework.

    '
  invariant_exploited: 'The completeness of the Hirshfeld surface partition: every point on the molecular
    boundary belongs to exactly one contact region, so the fingerprint plot decomposes the total surface
    area into mutually exclusive contributions that sum to 100%, guaranteeing no contact is missed.

    '
  cost_paid: 'Requires electron-density or wavefunction computation (DFT or semi-empirical) for energy
    decomposition; fixed cluster-radius cutoff (e.g., 3.8 Å) truncates long-range contributions; scale
    factors are calibrated on a training set and may not transfer to chemically novel element pairs; X—H
    bond lengths are adjusted to neutron-derived values, introducing a model-dependent correction.

    '
  preconditions:
  - Reliable atomic coordinates with correct species assignment (low disorder)
  - Electron density or wavefunction accessible for density-weight surface construction and energy decomposition
  - Cluster or supercell size large enough to capture all significant pairwise interactions within the
    chosen cutoff
  failure_modes:
  - Disordered or partially occupied atomic sites corrupt the density-weight partition and energy decomposition
  - Chemically unusual element pairs outside the calibration training set yield unreliable scale factors
    for energy decomposition
  - Systems where packing is kinetically trapped rather than thermodynamically optimized violate the assumption
    that attractive interactions dominate, making the energy framework misleading
sources:
- id: PMC-6399703
  title: Utilizing Hirshfeld surface calculations, non-covalent interaction (NCI) plots and the calculation
    of interaction energies in the analysis of molecular packing
  url: https://doi.org/10.1107/s2056989019001129
solves:
- P-utilizing-hirshfeld-surface-calculations-non-covalent-in
uses:
- hirshfeld-surface-partitioning
- reduced-density-gradient-interaction-classification
- scaled-pairwise-energy-decomposition
breaks_obstacle:
- geometric-contact-ambiguity
depends_on:
- id: PMC-2864795
  span: s:023
  reason: NCIPLOT reduced-density-gradient classification of contacts as attractive or repulsive is built
    on the Revealing Noncovalent Interactions method.
- id: PMC-8202033
  span: s:008
  reason: Hirshfeld surface generation and d_norm mapping implemented via CrystalExplorer program.
- id: PMC-5600021
  span: s:027
  reason: CE-B3LYP/6-31G(d,p) and CE-HF/3-21G scaled energy models with recalibrated scale factors for
    pairwise interaction energies.
combines_with: []
provenance:
  memory_snapshot_sha: db0a67b22061
  domain_engineer:
    role: eng-12
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 57.73
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Combining Hirshfeld surface analysis, NCIPLOT reduced-density-gradient plots, and pair-wise interaction energy calculations within Crystal Explorer 17 gives a complete, complementary picture of how molecules assemble in molecular crystals — geometric contacts alone are insufficient to determine whether those contacts are attractive or repulsive [s:002][s:003].
- **The Trick:** Map the normalized contact distance d_norm on a Hirshfeld surface to identify close contacts geometrically, then use NCIPLOT's sign(λ₂)ρ criterion to classify each contact as attractive (blue), weakly attractive (green), or repulsive (red), and finally quantify interaction energies via the scaled CE-B3LYP/6-31G(d,p) or CE-HF/3-21G models to rank contact strengths numerically [s:023][s:024][s:027].
- **Counterfactual:** Without NCIPLOT and energy frameworks, a crystallographer relying solely on distance criteria from PLATON would identify contacts but could not distinguish stabilizing from destabilizing interactions, nor compare interaction strengths across polymorphs or analogues for crystal engineering purposes [s:005][s:030][s:033].

## 1. What Was the Problem?

Molecular crystals contain a myriad of different types of intermolecular contacts — hydrogen bonds, halogen bonds, π-hole interactions, C—H⋯π contacts, and many others — making detailed description of molecular packing a significant challenge [s:005]. The traditional approach of describing specific atom-to-atom or residue-to-residue contacts, including supramolecular synthons, remains widely employed but has a fundamental limitation: it relies on distance criteria that cannot determine whether an identified contact is actually attractive or repulsive [s:004][s:005]. Interactions can and do extend beyond sums of van der Waals radii, so simple geometric cutoffs are insufficient [s:005]. Furthermore, the "egg causality dilemma" — whether identified interactions direct crystal assembly or are merely a consequence of it — remains unresolved, and around 83% of molecular compounds crystallize in one of six close-packing space groups, suggesting that global packing considerations dominate [s:006]. Crystallographers needed complementary tools that go beyond geometry to characterize the nature and energetic magnitude of intermolecular contacts [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The primary bottleneck was that geometric analysis alone — exemplified by PLATON's distance-based contact identification — cannot discriminate between attractive and repulsive interactions [s:005]. PLATON provides geometric parameters characterizing close contacts, but a contact that appears geometrically plausible (e.g., a short H⋯H approach) could be either stabilizing or destabilizing [s:020][s:022]. The perennial question of whether identified intermolecular interactions direct crystal assembly or result from it could not be resolved by geometry alone [s:006]. Additionally, prior to Crystal Explorer 17, there was no straightforward way to calculate pair-wise interaction energies within a crystal structure and visualize them as energy frameworks, making it impossible to directly compare topological differences between polymorphs or to correlate interaction energies with physicochemical properties like tabletability [s:027][s:031][s:033]. The bottleneck was thus twofold: (1) lack of a rapid method to classify contact nature (attractive vs. repulsive) from atomic coordinates alone, and (2) lack of integrated energy decomposition and framework visualization tools [s:022][s:027].

## 3. What Solution Worked

The solution integrates three complementary free tools: Crystal Explorer 17 for Hirshfeld surface analysis and energy framework calculation, NCIPLOT for non-covalent interaction classification, and PLATON for geometric contact identification [s:002][s:003]. Hirshfeld surfaces, defined by the density weight function of the pro-molecule over the sum of densities of its nearest neighbours (yielding a 0.5 arbitrary units isosurface), are mapped over d_norm, electrostatic potential, shape-index, and curvedness to visualize contact locations and types [s:008][s:009][s:010]. Two-dimensional fingerprint plots summarize the frequency of each (d_e, d_i) combination, with delineated plots isolating specific interatomic contacts [s:011]. NCIPLOT plots the reduced density gradient as a function of density, using sign(λ₂)ρ to identify attractive (blue), weakly attractive (green), or repulsive (red) interactions [s:023][s:024]. Crystal Explorer 17 calculates pair-wise interaction energies decomposed into electrostatic (E_ele), polarization (E_pol), dispersion (E_dis), and exchange-repulsion (E_rep) components using scaled models (CE-B3LYP/6-31G(d,p) with mean absolute deviation of 2.4 kJ mol⁻¹ or CE-HF/3-21G with 4.7 kJ mol⁻¹) [s:027]. Energy frameworks visualize these as colour-coded cylinders proportional to interaction magnitude [s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Start with the final validated CIF file as input to Crystal Explorer 17; the program adjusts X—H bond lengths to neutron-derived values by default [s:012].
2. Generate Hirshfeld surfaces mapped over d_norm using normalized contact distances d_e and d_i (distances from a surface point to the nearest atom outside and inside, respectively); blue, white, and red colours indicate contacts longer than, at van der Waals separations, and shorter than vdW sums, respectively [s:009].
3. Map electrostatic potential on the Hirshfeld surface to identify donors (blue, positive potential) and acceptors (red, negative potential) of intermolecular interactions [s:009].
4. Use shape-index and curvedness to detect π–π stacking: low curvedness indicates flat regions suggestive of stacking, while shape-index reveals complementary bumps (donor, index > 1) and hollows (acceptor, index < 1) [s:010][s:018].
5. Generate two-dimensional fingerprint plots and delineated versions for specific contacts; look for tips at d_e + d_i values less than the sum of van der Waals radii (e.g., H⋯H < 2.40 Å) to identify close contacts [s:011][s:020].
6. Run NCIPLOT on the crystal structure to plot reduced density gradient vs. sign(λ₂)ρ; blue isosurfaces indicate strong attraction, green indicates weak attraction, and red indicates strong repulsion [s:023][s:024].
7. Calculate pair-wise interaction energies in Crystal Explorer 17 using CE-B3LYP/6-31G(d,p) or CE-HF/3-21G models within a 3.8 Å cluster radius for Z′ = 1 structures [s:027][s:028].
8. Generate energy frameworks by computing energies within a cluster of unit cells (e.g., 2×2×2 or 4×4×4), then visualize E_ele, E_dis, and E_tot as colour-coded cylinders with radii proportional to energy magnitude and a set cut-off threshold [s:031][s:032].

## 5. Concrete Walkthrough / Core Equation

Consider the fingerprint plot analysis for structure (IV), where relative percentage contributions of close contacts to the Hirshfeld surface are tabulated [s:019][s:039]. The key identity to verify is that, in the absence of rounding errors, the relative percentage contributions of all contact types should sum to 100% [s:019]. We construct a toy check using the exact values from Table 1 of the paper: H⋯H = 45.1, C⋯H/H⋯C = 25.6, S⋯H/H⋯S = 16.8, N⋯H/H⋯N = 8.8, C⋯S/S⋯C = 2.1, S⋯N/N⋯S = 0.9, C⋯C = 0.7 [s:039]. The sum should equal 100.0 exactly (within floating-point tolerance), confirming the completeness of the contact decomposition [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Relative percentage contributions from Table 1, structure (IV) [s:039]
contributions = np.array([45.1, 25.6, 16.8, 8.8, 2.1, 0.9, 0.7])

# The sum must equal 100% (paper states: "should sum to 100%") [s:019]
total = contributions.sum()
assert np.isclose(total, 100.0, atol=0.05), f"Sum = {total}, expected 100.0"

# Verify H...H is the dominant contact type (largest single contribution) [s:039]
assert contributions.max() == 45.1, "H...H should be the largest contribution"

# Verify all contributions are positive (physical constraint) [s:039]
assert np.all(contributions > 0), "All contributions must be positive"
```

## 6. Verification & Where It Breaks

The method is verified through multiple cross-checking layers: Hirshfeld surface d_norm mapping identifies close contacts geometrically, NCIPLOT independently classifies their nature as attractive or repulsive, and interaction energy calculations quantify their magnitude [s:002][s:023][s:027]. The energy models (CE-B3LYP/6-31G(d,p) and CE-HF/3-21G) are validated against B3LYP-D2/6-31G(d,p) counterpoise-corrected energies with mean absolute deviations of 2.4 and 4.7 kJ mol⁻¹, respectively, across a diverse set of crystal structures including neutral organic molecules, organic salts, solvates, coordination compounds, and radicals [s:027]. The method breaks down or requires caution in structures featuring disorder, where less confidence in interpretation is likely [s:021]. For multi-component crystals or crystals with Z′ > 1, wave-functions for each unique molecule must be calculated prior to obtaining interaction energies to ensure all pair-wise energies (homo- and hetero-molecular) are captured [s:028]. Energy frameworks require careful selection of cluster size (number of unit cells) and scale factors for meaningful comparison between structures [s:032][s:039]. The approach assumes that under ambient conditions, molecules assemble to optimize attractive interactions while minimizing repulsive ones — a reasonable but not universal assumption [s:022].
