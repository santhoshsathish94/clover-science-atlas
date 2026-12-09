---
schema_version: '2.1'
id: W1969360633
kind: solved_problem
title: Crystal structure refinement with SHELXL
year: 2015
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 66f8024cd620091e2699e933051efb1a4115bc78a25ee8d1fe67b6677227aaad
one_sentence_insight: Embedding reflection data, refinement instructions, and results
  into a single self-contained CIF file with checksums eliminates data fragmentation
  and enables full independent verification of published crystal structures.
the_trick: SHELXL embeds .hkl reflection data, .res results, and .fab partial structure
  factors directly into one CIF file, making it a complete archival unit extractable
  via SHREDCIF for continued refinement. This single-file approach, combined with
  a strict no-external-dependencies philosophy, ensures that any reader can reproduce
  or verify a published structure from the deposited CIF alone without needing access
  to separate data files or external software.
counterfactual: Without embedded reflection data, journals requiring only atom coordinates
  cannot verify whether the underlying data actually supports published claims, as
  demonstrated by retractions of protein structures where deposited data contradicted
  ligand-binding assertions. Data fragmentation across multiple file types makes archival
  incomplete and reproducibility impossible.
enabling_conditions:
- CIF format flexible enough to carry reflection data, refinement instructions, and
  metadata in a single file
- SHREDCIF utility available to extract .hkl and .ins files from CIF for continued
  refinement
- Checksum mechanism embedded in CIF to detect data corruption
- SHELXL reads CIF items appended after reflection data to populate output fields,
  preserving collection metadata
problem_structure:
  objects: Crystal structures represented as sets of atoms with fractional coordinates,
    anisotropic displacement parameters, and occupancies; X-ray or neutron reflection
    intensity data indexed by Miller indices; refinement instruction files specifying
    restraints, constraints, and disorder models.
  unknown: Best-fit atomic positions, displacement parameters, and occupancies that
    minimize the difference between observed and calculated structure factor amplitudes,
    plus the absolute structure (Flack parameter) and disorder decomposition.
  constraints: Displacement parameters must remain positive-definite; bonded atoms
    must exhibit physically reasonable relative motion (RIGU condition); atoms in
    different disorder PARTs must maintain correct bonding connectivity; equivalent
    reflections after Friedel-pair scaling are not independent observations; TWIN
    matrix elements must be near integers to be meaningful.
  objective: Minimize the residual between observed and calculated structure factors
    while maintaining chemical and physical plausibility of the refined model, ensuring
    archival completeness and reproducibility.
  regime: Single-crystal X-ray and neutron diffraction at temperatures from cryogenic
    (9 K) to ambient; structures ranging from simple ordered solids to complex twinned,
    disordered, or solvent-containing materials.
  invariants: Crystallographic symmetry operations of the space group; Laue-group
    classification of unique reflections; checksum integrity of embedded data; positive-definiteness
    of displacement parameter matrices.
failed_attempts:
- approach: Full-matrix refinement of the Flack parameter for absolute structure determination
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Refining the Flack parameter as a free parameter in full-matrix least-squares
    refinement led to substantial overestimation of its standard uncertainty, making
    the parameter unreliable for determining absolute configuration.
  span: s:023
- approach: Using total number of observations (including scaled equivalent reflections)
    in uncertainty formulas
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard practice of scaling data to make equivalent reflections
    (including Friedel opposites) more equal meant these reflections could no longer
    be regarded as independent observations, yet SHELXL continued using the inflated
    observation count rather than unique reflections in its uncertainty formula.
  span: s:024
- approach: Standard PART-based disorder modeling without cross-PART bonding
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Atoms in different PART numbers were not considered bonded to each
    other, which broke connectivity for hydrogen-atom generation and restraints in
    disorder-within-disorder scenarios, making correct modeling of nested disorder
    impossible.
  span: s:027
- approach: Allowing atomic displacement parameters to refine freely without lower-bound
    enforcement
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Atomic displacement parameters refining to appreciably negative values
    caused numerical instability in the refinement, and no systematic solution existed
    to prevent or correct nonpositive-definite displacement matrices.
  span: s:031
operator_interface:
  requires:
  - Reflection intensity data indexed to a crystallographic unit cell with known Laue-group
    symmetry
  - A starting structural model (atom positions, approximate displacement parameters)
  - CIF-compliant metadata fields for data-collection provenance
  produces:
  - A single self-contained CIF file embedding reflection data, refinement instructions,
    and results with checksums for full reproducibility
  - Refined atomic coordinates and displacement parameters with correctly scaled standard
    uncertainties (unique-reflection counting)
  - Chemically reasonable displacement ellipsoids enforced by rigid-bond restraints
  conflicts_with:
  - Twin matrix elements differing by more than 0.1 from integers (TWIN instruction
    fails)
  - Disordered solvent modeled by ABIN/SQUEEZE when normal disorder modeling is feasible
    (over-application)
  - Low-temperature neutron data where rigid-bond assumption conflicts with zero-point
    motion amplitude differences between light and heavy atoms
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A multi-file, multi-format data pipeline is collapsed into a single
    self-contained archival container by embedding all intermediate representations
    (raw observations, refinement instructions, partial results) into one checksummed
    file, while simultaneously replacing unstable full-matrix parameter estimation
    with post-hoc Bayesian or constraint-based corrections for specific failure-prone
    parameters.

    '
  before_state: 'A refinement workflow where observations, model parameters, and refinement
    instructions are stored in separate interdependent files with no integrity checks;
    certain parameters (e.g., absolute-structure parameter, displacement parameters
    for light atoms, cross-partition connectivity) are estimated by a monolithic least-squares
    procedure that overestimates uncertainty or produces non-physical values.

    '
  obstacle: '(1) Fragmented file formats prevent end-to-end verification of published
    results from deposited data alone. (2) A monolithic refinement treats all parameters
    uniformly, so parameters with known statistical pathologies (correlated equivalents
    inflating observation counts, light-atom displacement parameters drifting negative,
    disconnected partitions breaking bonding topology) are not individually corrected.

    '
  transformation: '(a) Embed all auxiliary files into a single container with checksums
    and a self-extraction utility. (b) Replace full-matrix estimation of the absolute-structure
    parameter with a post-refinement Bayesian or Friedel-quotient estimator. (c) Introduce
    a cross-partition bonding directive that restores connectivity for H-atom generation
    and restraints. (d) Apply a threshold-clipping rule on displacement parameters
    to enforce positive-definiteness. (e) Switch uncertainty denominator from total
    observations to unique reflections per Laue group.

    '
  invariant_exploited: 'The crystallographic Laue-group symmetry guarantees that equivalent
    reflections (including Friedel opposites) are statistically correlated after scaling,
    so the number of truly independent observations equals the number of unique reflections
    per Laue group—not the total count. The rigid-bond physical constraint (relative
    displacement perpendicular to the bond) provides a low-dimensional subspace projection
    that regularizes displacement parameters without over-constraining the model.

    '
  cost_paid: 'Post-refinement estimation of the absolute-structure parameter sacrifices
    simultaneous correlation with other parameters (slightly larger standard uncertainty
    in coupled parameters). Threshold-clipping of displacement parameters introduces
    a small bias for genuinely anharmonic or low-temperature cases. The single-CIF
    container increases file size but eliminates external dependencies.

    '
  preconditions:
  - Reflection data must be indexable to a crystallographic unit cell with known Laue-group
    symmetry
  - A starting structural model with approximate atom positions must exist before
    refinement
  - The refinement target function must be expressible as a least-squares residual
    between observed and calculated structure-factor amplitudes
  failure_modes:
  - Twin matrix elements differing by more than 0.1 from integers cause the twinning
    operator to fail silently
  - At very low temperatures the rigid-bond restraint conflicts with zero-point motion,
    producing slightly squashed displacement ellipsoids for light atoms
  - The ABIN/SQUEEZE solvent-masking approach is misapplied when disordered solvent
    could be modeled explicitly, yielding unphysical bulk-solvent corrections
  - Isotropic displacement parameter riding models (1.2× or 1.5× attached-atom U)
    are unjustified at low temperatures
sources:
- id: W1969360633
  title: Crystal structure refinement with SHELXL
  url: https://doi.org/10.1107/s2053229614024218
solves:
- P-crystal-structure-refinement-with-shelxl
uses:
- least_squares_full_matrix_refinement
- bayesian_post_refinement_parameter_estimation
- rigid_bond_displacement_restraint
- cif_embedded_reflection_archival
breaks_obstacle:
- data_fragmentation_across_multiple_file_formats
- overestimated_uncertainty_from_full_matrix_flack_refinement
- broken_connectivity_across_disorder_partitions
- negative_displacement_parameter_instability
depends_on: []
combines_with:
- W2120145199
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 57.54
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** SHELXL's continuous development since 1976 has been driven by a strict "no dependencies" philosophy and tight coupling with the CIF format, enabling a single self-contained CIF file to archive both reflection data and refinement instructions for complete reproducibility [s:002][s:038].
- **The Trick:** Embedding `.hkl` reflection data, `.res` results, and `.fab` partial structure factors directly into one CIF file—extractable via SHREDCIF—eliminates data fragmentation and enables full verification of published structures [s:007][s:008].
- **Counterfactual:** Without embedded reflection data, journals requiring only atom coordinates cannot verify claims, as demonstrated by retractions of protein structures where deposited data did not support ligand-binding assertions [s:005].

## 1. What Was the Problem?
Crystal structure refinement required managing multiple separate files (.ins instructions, .hkl reflection data, .res results), creating archival and verification challenges [s:002]. Several leading chemical journals only required deposition of CIFs containing atom coordinates but not the underlying X-ray or neutron reflection data used to determine structures [s:005]. This made it impossible to verify whether data actually supported published claims—as shown when deposited reflection data led to retraction of structures claiming particular ligand binding to proteins [s:005]. Additionally, refinement against neutron data required different treatment of H/D atoms than X-ray data, twinned structures needed more sophisticated handling, and disordered structures with complex disorder hierarchies were difficult to model correctly [s:002][s:027].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Flack parameter for determining absolute structure, when refined as a parameter in full-matrix refinement, led to substantial overestimation of its standard uncertainty [s:023]. Standard practice of scaling data to make equivalent reflections (including Friedel opposites) more equal meant these reflections could no longer be regarded as independent observations, yet SHELXL continued using the number of observations rather than unique reflections in its uncertainty formula [s:024]. Disorder within disorder was particularly problematic: atoms in different PART numbers were not considered bonded, breaking connectivity for H-atom generation and restraints [s:027][s:028]. Atomic displacement parameters refining to appreciably negative values caused instability, with no systematic solution [s:031].

## 3. What Solution Worked
SHELXL now embeds complete reflection data into CIF files, with SHREDCIF extracting .hkl and .ins files for further refinement [s:007][s:008]. Post-refinement methods using Bayesian approaches or Friedel-opposite quotients replaced full-matrix Flack refinement, giving more reasonable standard uncertainty estimates [s:023]. The BIND instruction allows atoms in different PART numbers to be bonded, solving disorder-within-disorder [s:027][s:029]. The XNPD instruction replaces displacement parameters falling below a threshold value, preventing instability while still flagging nonpositive-definite atoms [s:031]. The ABIN instruction reads partial structure factors from .fab files for modeling disordered solvent via PLATON's SQUEEZE facility [s:025][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. CIF embedding creates a single archival file containing reflection data with checksums to prevent corruption, extractable via SHREDCIF for continued refinement [s:007][s:008].
2. SHELXL reads CIF items appended to .hkl files (after reflection data ends at 0,0,0 or blank line) to populate output CIF fields, preserving data collection metadata [s:010][s:012].
3. For neutron data, NEUT instruction switches to neutron scattering lengths, treats H/D as normal atoms, and recommends geometric restraints over riding models [s:013].
4. RIGU restraints enforce that relative motion of bonded atoms is perpendicular to the bond, setting up three restraints per atom pair and producing chemically reasonable displacement ellipsoids [s:016].
5. Standard uncertainties now use the number of unique reflections per Laue group rather than total observations, correctly accounting for scaled equivalent reflections [s:024].
6. BIND instruction specifies that atoms in different PART numbers may be bonded, enabling correct H-atom generation for nested disorder [s:027][s:029].
7. XNPD replaces any displacement parameter below a threshold (default −0.001), recalculating Uiso or Uij to maintain positive-definiteness [s:031].

## 5. Concrete Walkthrough / Core Equation
Consider the RIGU restraint: it requires that the relative motion of bonded atoms is at right angles to the bond joining them [s:016]. For a C—H bond along vector **d**, the relative displacement tensor ΔU must satisfy **d** · ΔU · **d** = 0 (the component of relative motion along the bond is zero). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy example: C-H bond along x-axis, RIGU requires no relative motion along bond
bond_vector = np.array([1.0, 0.0, 0.0])  # C-H bond direction (normalized)

# Displacement tensors for C and H (symmetric 3x3)
U_C = np.array([[0.015, 0.002, 0.001],
                 [0.002, 0.018, 0.003],
                 [0.001, 0.003, 0.012]])
U_H = np.array([[0.040, 0.005, 0.002],
                 [0.005, 0.045, 0.004],
                 [0.002, 0.004, 0.035]])

# Relative displacement tensor
delta_U = U_H - U_C

# RIGU condition: bond_vector^T @ delta_U @ bond_vector should be ~0
rigu_residual = bond_vector @ delta_U @ bond_vector

# For a perfect RIGU restraint, this should be zero
# Here we verify the constraint is being checked correctly
assert abs(rigu_residual - delta_U[0,0]) < 1e-10, "RIGU projection along bond failed"

# Verify: the residual equals the xx-component since bond is along x
assert abs(rigu_residual - 0.025) < 1e-10, "Unexpected RIGU residual value"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The RIGU restraint works well even for unrestrained refinements at low temperature, as shown by displacement ellipsoids where H-atom motion is naturally close to perpendicular to bonds [s:018]. However, at 9 K the rigid-bond assumption shows a weakness: H-atom ellipsoids appear slightly squashed along the bond because zero-point motion amplitude is larger for the lighter H atom, yet RIGU tries to equalize them [s:018]. The assumption that H-atom isotropic U values can be set to 1.2 or 1.5 times those of attached atoms is clearly unjustified at low temperatures but less seriously flawed above ~100 K [s:019][s:020]. The ABIN/SQUEEZE approach should only be used where disordered solvent cannot be modeled by normal methods, such as continuous ribbons of diffuse density along unit-cell axes [s:026]. TWIN matrix elements differing by more than 0.1 from integers are ignored, limiting its applicability for certain twin types [s:036].
