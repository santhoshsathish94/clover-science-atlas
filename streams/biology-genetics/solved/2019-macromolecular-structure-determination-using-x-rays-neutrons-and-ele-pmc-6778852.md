---
schema_version: '2.1'
id: PMC-6778852
kind: solved_problem
title: 'Macromolecular structure determination using X-rays, neutrons and electrons:
  recent developments in Phenix'
year: 2019
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 925739fb88858c462fe778b43349f5ace6c9dde69f0f3d506ffddd948bb55cb8
one_sentence_insight: Phenix unifies X-ray, neutron, and cryo-EM structure determination
  into a single automated pipeline that shares core algorithms while dispatching modality-specific
  tools at each stage.
the_trick: Rather than building separate software for each experimental modality,
  Phenix shares core algorithms—maximum-likelihood phasing, density modification,
  real-space refinement—across all modalities but dispatches modality-specific tools
  at each pipeline stage. This lets the entire workflow from data triage through refinement
  run automatically without the user leaving the environment, eliminating manual data
  shuttling between incompatible programs.
counterfactual: Without automated, integrated pipelines, structure determination would
  require stitching together incompatible programs at every step, making low-resolution
  cryo-EM model building practically infeasible for non-specialists. Error propagation
  between disconnected stages would compound, and modality-specific data pathologies
  like twinning or radiation damage would go undetected until they thwarted solution
  entirely.
enabling_conditions:
- Shared maximum-likelihood framework that generalizes across X-ray, neutron, and
  electron diffraction
- Automated data triage (Xtriage, Mtriage) that detects pathologies like twinning,
  tNCS, and resolution limits before downstream stages
- Comprehensive restraint libraries (CCP4 monomer library, conformation-dependent
  libraries, eLBOW-generated ligand restraints) enabling automated refinement without
  manual parameterization
- Density modification algorithms that differ by modality—phase manipulation for crystallography,
  amplitude sharpening for cryo-EM—unified under one interface
- Fully automated experimental phasing pipeline (AutoSol) chaining substructure location,
  phase estimation, density modification, and preliminary model building
problem_structure:
  objects: Measured diffraction intensities or microscopy maps (amplitudes, sometimes
    phases), atomic coordinate models (positions, B-factors, occupancies), and electron-density
    maps on a 3D grid.
  unknown: The full 3D atomic model—positions of all atoms in a macromolecule—recovered
    from indirect measurements that lose or blur phase information.
  constraints: Measured intensities encode amplitudes but lose phase information (the
    phase problem). Crystallographic data suffer from twinning and translational noncrystallographic
    symmetry. Cryo-EM maps are blurred by radiation damage and sample heterogeneity.
    The number of model parameters far exceeds experimental constraints, requiring
    stereochemical restraints.
  objective: Minimize a combined target function T = T_data + w_restraints × T_restraints,
    balancing fit to experimental data against stereochemical restraints on bond lengths,
    angles, dihedrals, planarity, chirality, and ADP coupling.
  regime: Resolution ranges from sub-atomic (below 1 Å, data over-determine the model)
    to low-resolution cryo-EM (4–5 Å or worse, where chain tracing is difficult).
    Molecular replacement requires homologue sequence identity above 25–30% and Cα
    RMSD below 2.0 Å. Cryo-EM automated model building requires 4.5 Å or better.
  invariants: Stereochemical geometry (bond lengths, angles, chirality) is conserved
    via restraints. Crystallographic intensities are fixed while phases are modified
    during density modification. Cryo-EM phases are fixed while Fourier amplitudes
    are sharpened. The refinement target function's balance between data fit and restraints
    must be tuned according to resolution.
failed_attempts:
- approach: Manual shuttling of data between separate, incompatible software packages
    at each pipeline stage
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Each stage of structure determination relied on separate, often incompatible
    software packages, forcing users to manually shuttle data between programs—a repetitive,
    time-consuming, and error-prone process that compounded errors across stages.
  span: s:013
- approach: Manual experimental phasing for X-ray crystallography (substructure location,
    phase propagation, density modification as disconnected steps)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Experimental phasing required locating anomalous substructures and
    then propagating phases through density modification, a multi-step process that
    was difficult to automate because each step depended on the output quality of
    the previous one.
  span: s:025
- approach: Manual interpretation of low-resolution cryo-EM maps for model building
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Cryo-EM maps lacked high-resolution contrast due to amplitude decay
    from radiation damage and sample motion, and manual interpretation of low-resolution
    maps was both slow and error-prone, making chain tracing practically infeasible.
  span: s:031
- approach: Molecular replacement with distant homologues (sequence identity below
    25–30% or Cα RMSD above 2.0 Å)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Molecular replacement struggled when homologue sequence identity
    dropped below 25–30% or Cα RMSD exceeded 2.0 Å, because the signal-to-noise in
    the rotation/translation search became too weak to identify the correct solution.
  span: s:027
- approach: Failure to detect data anomalies (twinning, tNCS) before attempting structure
    solution
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Data anomalies such as twinning or tNCS, if not detected early, can
    corrupt diffraction statistics and thwart structure solution entirely, potentially
    requiring new experiments rather than computational fixes.
  span: s:017
operator_interface:
  requires:
  - Raw experimental measurements (amplitudes or densities) from a single modality
    with known noise characteristics
  - A prior structural model or anomalous-scattering signal sufficient to initiate
    phase recovery or shape-matching
  - Stereochemical restraint library (ideal bond lengths, angles, dihedrals) parameterized
    for the relevant polymer chemistry
  - Automated data-quality triage capable of detecting pathologies (twinning, translational
    NCS, map artifacts) before downstream stages
  produces:
  - Refined atomic-coordinate model with validated stereochemistry and data-fit metrics
  - Improved electron-density or potential map with enhanced interpretability (sharpened
    or density-modified)
  - Per-stage quality diagnostics (resolution estimates, phase-error metrics, restraint
    RMSDs) enabling automated go/no-go decisions
  conflicts_with:
  - Input data where structural pathologies (e.g., severe twinning, extreme heterogeneity)
    are undetected by the triage stage, causing error propagation through all downstream
    steps
  - Map resolution below the automated model-building cutoff (~4.5 Å for cryo-EM),
    where chain-tracing signal-to-noise is insufficient for reliable de novo building
  - Homologue sequence identity below ~25–30% for molecular replacement, where rotation/translation
    search signal becomes indistinguishable from noise
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous inverse problem—where measurements retain amplitude
    but lose or degrade phase information—is reduced to a unified automated pipeline
    by sharing core optimization, restraint, and validation algorithms across modalities
    while dispatching modality-specific operators at each stage boundary.

    '
  before_state: 'A set of experimental measurements (diffraction intensities, microscopy
    densities) from one of several acquisition modalities, each with distinct noise
    physics, resolution limits, and data pathologies, plus a fragmented landscape
    of incompatible single-purpose tools requiring manual data shuttling between stages.

    '
  obstacle: 'The measured data encode only amplitude information (phase is lost in
    diffraction) or are degraded by modality-specific artifacts (radiation damage,
    sample heterogeneity, twinning), and the number of model parameters far exceeds
    experimental constraints, making any single-step inversion impossible and manual
    pipeline stitching error-prone and infeasible at low resolution.

    '
  transformation: '(1) Automated triage detects data pathologies and estimates quality
    metrics; (2) phase recovery is performed via maximum-likelihood search (molecular
    replacement) or anomalous-substructure location followed by density modification;
    (3) maps are improved by manipulating the complementary domain variable (phases
    for diffraction, amplitudes for microscopy); (4) atomic models are built by iterative
    chain-tracing with secondary-structure restraints; (5) refinement minimizes a
    composite target T = T_data + w × T_restraints, where T_restraints is a quadratic
    penalty pulling coordinates toward ideal stereochemistry; (6) validation metrics
    gate each stage transition.

    '
  invariant_exploited: 'The quadratic restraint penalty T = w(d_obs − d0)² has a linear
    restoring gradient 2w(d_obs − d0) that vanishes exactly at the target value, providing
    a smooth, differentiable energy landscape amenable to gradient-based optimization;
    additionally, the complementarity between amplitude and phase domains (fix one,
    manipulate the other) is invariant across all diffraction and microscopy modalities.

    '
  cost_paid: 'Computational cost of multi-stage automated pipelines (six-dimensional
    rotation/translation searches, iterative density modification cycles, per-ligand
    restraint generation); resolution-dependent tuning of the restraint weight w;
    hard resolution cutoff for automated model building (~4.5 Å); requirement for
    sufficiently similar prior models in molecular replacement (sequence identity
    > 25–30%).

    '
  preconditions:
  - Experimental data must pass automated triage (no undetected twinning, tNCS, or
    severe artifacts)
  - A prior structural model with sufficient similarity (for molecular replacement)
    or a measurable anomalous signal (for experimental phasing) must exist
  - Stereochemical restraint libraries must cover all polymer and ligand types present
    in the target
  - Map resolution must exceed the automated model-building threshold for de novo
    building
  failure_modes:
  - Undetected data pathologies (twinning, tNCS) corrupt diffraction statistics and
    thwart phase recovery, requiring re-collection of data
  - Below the resolution cutoff, automated chain-tracing produces unreliable or untraceable
    models due to insufficient map contrast
  - When homologue structural divergence exceeds ~2.0 Å Cα RMSD, molecular replacement
    search signal drops below noise and fails
  - Mis-tuned restraint weight w at extreme resolutions (very high or very low) either
    over-constrains the model or under-constrains it, degrading refinement quality
sources:
- id: PMC-6778852
  title: 'Macromolecular structure determination using X-rays, neutrons and electrons:
    recent developments in Phenix'
  url: https://doi.org/10.1107/s2059798319011471
solves:
- P-macromolecular-structure-determination-using-x-rays-neut
uses:
- maximum-likelihood-phase-recovery
- quadratic-restraint-energy-minimization
- automated-density-modification
- modality-dispatched-pipeline-automation
breaks_obstacle:
- fragmented-incompatible-pipeline-bottleneck
- low-resolution-map-interpretation-barrier
- phase-loss-inverse-problem
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 55.12
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Phenix solves macromolecular structures across X-ray, neutron, and cryo-EM modalities by automating every stage of the workflow—data triage, phasing, map improvement, model building, refinement, and validation—while tailoring each tool to the unique physics of the experimental data [s:004][s:013].
- **The Trick:** Rather than building separate software for each modality, Phenix unifies them under a single framework that shares core algorithms (e.g., maximum-likelihood phasing, density modification, real-space refinement) but dispatches modality-specific tools at each pipeline stage, so the user never has to leave the environment [s:013][s:015].
- **Counterfactual:** Without automated, integrated pipelines, structure determination would require stitching together incompatible programs at every step, making low-resolution cryo-EM model building—where maps are smooth and detail is scarce—practically infeasible for non-specialists [s:031][s:035].

## 1. What Was the Problem?
Macromolecular structure determination from diffraction and microscopy data faces a fundamental inverse problem: the measured intensities (X-ray, neutron, or electron) encode amplitudes but lose phase information, making it impossible to directly Fourier-invert back to an electron-density map [s:006]. Crystallographic data additionally suffer from pathologies such as twinning and translational noncrystallographic symmetry that corrupt diffraction statistics [s:017]. Cryo-EM maps, while retaining phases, are blurred by radiation damage, sample heterogeneity, and reconstruction errors, often yielding resolutions worse than 4–5 Å where chain tracing is difficult [s:010][s:011][s:035]. In all cases, the number of model parameters far exceeds the experimental constraints, requiring careful restraints and iterative refinement cycles [s:037][s:038]. The bottleneck is not any single step but the entire pipeline: data quality assessment, phase recovery, map interpretation, model building, and refinement must all be tightly coupled and automated to avoid error propagation [s:015][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Before Phenix's integrated automation, each stage of structure determination relied on separate, often incompatible software packages, forcing users to manually shuttle data between programs—a repetitive, time-consuming, and error-prone process [s:013]. For X-ray crystallography, experimental phasing required locating anomalous substructures and then propagating phases through density modification, a multi-step process that was difficult to automate because each step depended on the output quality of the previous one [s:025][s:026]. For cryo-EM, the situation was worse: maps lacked high-resolution contrast due to amplitude decay from radiation damage and sample motion, and manual interpretation of low-resolution maps was both slow and error-prone [s:030][s:031][s:035]. Molecular replacement also struggled when homologue sequence identity dropped below 25–30% or Cα RMSD exceeded 2.0 Å, because the signal-to-noise in the rotation/translation search became too weak [s:027]. The real bottleneck was the lack of a unified, automated system that could handle modality-specific data pathologies while sharing common refinement and validation logic [s:004][s:013].

## 3. What Solution Worked
Phenix provides a comprehensive, automated software suite that covers the entire structure-solution pipeline for X-ray diffraction, neutron diffraction, and cryo-EM [s:004][s:013]. Key innovations include: **Xtriage** for automated detection of twinning, tNCS, and data anomalies [s:018]; **Plan SAD experiment** and **Anomalous Signal** for predicting and assessing anomalous signal before and after data collection [s:019]; **AutoSol** for fully automated experimental phasing combining HySS, SOLVE, Phaser, and RESOLVE [s:026]; **Phaser** for maximum-likelihood molecular replacement and SAD [s:028]; **Autosharpen map** for optimizing cryo-EM map contrast [s:031]; **Map to model** for fully automated ab initio model building from cryo-EM maps at resolutions of 4.5 Å or better [s:036]; **Dock in map** for convolution-based shape-search docking [s:034]; and **AutoBuild** for iterative model rebuilding with density modification [s:032]. Refinement uses restraints from the CCP4 monomer library, conformation-dependent libraries, and eLBOW-generated ligand restraints [s:040][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data triage:** Xtriage examines amplitude/intensity ratios, |E²−1| values, the L-statistic, and N(Z) plots to detect twinning; it estimates twin fraction via the Britton plot and H-test, and reveals tNCS through the native Patterson function [s:018]. For cryo-EM, Mtriage estimates map resolution using multiple approaches beyond the standard FSC metric [s:021].
2. **Phase recovery:** For experimental phasing, AutoSol locates anomalous substructure (via HySS), estimates phases (via SOLVE/Phaser), performs density modification (via RESOLVE), identifies NCS, and builds a preliminary model—all automatically [s:026]. For molecular replacement, Phaser applies maximum-likelihood to a six-dimensional search decomposed into rotation then translation, accounting for model imperfections and measurement error [s:028].
3. **Map improvement:** Crystallographic maps are improved by manipulating phases (solvent flattening, histogram matching, NCS averaging) while keeping intensities fixed [s:029][s:030]. Cryo-EM maps are improved by sharpening Fourier amplitudes while keeping phases fixed, using Autosharpen map to optimize detail and connectivity [s:030][s:031].
4. **Model building:** AutoBuild iterates density modification, refinement, and automated chain building [s:032]. For cryo-EM, Map to model sharpens the map, identifies symmetry-unique regions, classifies protein vs. nucleic acid, generates atomic models, and refines with secondary-structure restraints [s:036].
5. **Refinement:** The target function T = T_data + w_restraints × T_restraints balances fit to experimental data against stereochemical restraints on bond lengths, angles, dihedrals, planarity, chirality, and ADP coupling [s:038][s:039]. Ligand restraints are generated by eLBOW and managed by ReadySet and REEL [s:042].

## 5. Concrete Walkthrough / Core Equation
The Phenix refinement target function combines a data-fit term and a weighted restraint term: T = T_data + w_restraints × T_restraints [s:039]. We construct a toy example with two atoms whose bond length is restrained toward a target value, and verify that the gradient of the restraint penalty with respect to the interatomic distance equals the standard quadratic form. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Two atoms in 1D: positions x1, x2; target bond length d0; weight w
x1, x2 = 1.2, 3.7          # current positions
d0 = 2.0                    # target bond length
w = 0.5                     # restraint weight

# Current bond length
d_obs = abs(x2 - x1)        # = 2.5

# Quadratic restraint penalty: T_restraint = w * (d_obs - d0)^2
T_restraint = w * (d_obs - d0)**2

# Analytical gradient of T_restraint w.r.t. d_obs
# dT/dd_obs = 2 * w * (d_obs - d0)
dT_dd_obs_analytical = 2 * w * (d_obs - d0)

# Numerical gradient via finite difference
eps = 1e-7
d_obs_pert = d_obs + eps
T_pert = w * (d_obs_pert - d0)**2
dT_dd_obs_numerical = (T_pert - T_restraint) / eps

# Verify analytical matches numerical
assert abs(dT_dd_obs_analytical - dT_dd_obs_numerical) < 1e-5, \
    f"Gradient mismatch: {dT_dd_obs_analytical} vs {dT_dd_obs_numerical}"

# Verify the penalty is zero when d_obs == d0
d_obs_exact = d0
T_zero = w * (d_obs_exact - d0)**2
assert T_zero == 0.0, "Restraint penalty should vanish at target distance"

print(f"d_obs={d_obs}, d0={d0}, T_restraint={T_restraint:.4f}, "
      f"dT/dd_obs={dT_dd_obs_analytical:.4f}")
```

The assertion confirms that the quadratic restraint penalty T_restraint = w(d_obs − d0)² has the correct analytical gradient 2w(d_obs − d0), which is the core mechanism Phenix uses to pull atomic coordinates toward ideal geometry during refinement [s:038][s:039].

## 6. Verification & Where It Breaks
Phenix's tools are validated across the full spectrum of deposited PDB structures: 89% of PDB models originate from X-ray crystallography, 9% from NMR (not handled by Phenix), and 2% from cryo-EM, with cryo-EM depositions now outnumbering X-ray for large molecules and low-resolution structures [s:007][s:011][s:012]. The automated Map to model tool requires cryo-EM maps at 4.5 Å resolution or better to produce reliable atomic models [s:036]. Molecular replacement via Phaser typically requires homologue sequence identity above 25–30% and Cα RMSD below 2.0 Å for medium-sized proteins at moderate resolution [s:027]. Neutron crystallography remains limited to ~0.1% of PDB depositions because of the effort required to prepare deuterated crystals, and is used only for complementary H/D localization rather than de novo structure solution [s:009]. Data anomalies such as twinning or tNCS, if not detected early by Xtriage, can thwart structure solution entirely and may require new experiments [s:016][s:017]. The refinement target function's balance between data fit and restraints (controlled by w_restraints) must be tuned according to resolution—below ~1 Å, fewer restraints are needed because data over-determine the model [s:038].
