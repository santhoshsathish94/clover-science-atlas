---
schema_version: '2.1'
id: PMC-5298202
kind: solved_problem
title: The Phyre2 web portal for protein modeling, prediction and analysis
year: 2015
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 6c75b4ee890e072c87b07e00e29829cf82b78d6d203dcd78ebdf9f1adcd8941c
one_sentence_insight: Protein structure is more conserved than sequence, so matching
  evolutionary profiles against a fold library bridges the gap between 80 million
  known sequences and 100,000 solved structures.
the_trick: Convert a query sequence into a hidden Markov model via profile-profile
  matching heuristics, then scan it against a pre-compiled HMM fold library of known
  structures using HHsearch to produce ranked template alignments. Fill backbone gaps
  with 2–15 residue structural fragments fitted by cyclic coordinate descent, and
  optionally complete full-length models with a simplified folding simulator (Poing)
  that adds distance restraints as linear inelastic springs.
counterfactual: Without HMM-HMM matching, one falls back on sequence-profile matching
  (PSI-Blast), which is less sensitive for detecting remote homologues, or on simulated
  folding from physics alone, which is more complex and error-prone with no reliable
  pure-from-sequence predictor.
enabling_conditions:
- Protein structure is more conserved in evolution than sequence, enabling profile-profile
  matching to detect remote homology
- A pre-compiled fold library of HMMs built from known structures exists and can be
  scanned efficiently
- Profile-profile matching heuristics make large-scale HMM database searches computationally
  tractable
- A library of 2–15 residue structural fragments provides building blocks for gap-filling
- Shared compute infrastructure (~300 CPU cores) supports high-throughput serving
  to tens of thousands of users
problem_structure:
  objects: Protein amino-acid sequences, evolutionary profiles (HMMs/PSSMs), known
    3D structural templates, structural fragments (2–15 residues), backbone dihedral
    angles, sidechain rotamers, and distance restraints modelled as springs.
  unknown: The three-dimensional conformation (backbone and sidechain coordinates)
    of a query protein sequence of unknown structure, plus a confidence/quality assessment
    for the predicted model.
  constraints: The query must share detectable evolutionary homology with at least
    one known structural template; backbone geometry must respect physical dihedral-angle
    constraints; sidechain placement must avoid steric clashes; template coverage
    may be partial with insertions and deletions requiring fragment fitting.
  objective: Maximize structural accuracy (measured by GDT_TS) of the predicted 3D
    model relative to the native structure, while maximizing the fraction of the sequence
    confidently modelled.
  regime: Large-scale regime where sequence space (~80 million) vastly exceeds structure
    space (~100,000); typical domain targets share <30% sequence identity with identified
    templates; proteins average ~200 residues.
  invariants: Protein fold topology is more conserved than sequence identity; secondary
    structure propensity is partially predictable from sequence; correct backbone
    geometry constrains sidechain placement to ~80% accuracy via rotamer libraries.
failed_attempts:
- approach: Physics-based or fragment-based simulated folding from sequence alone
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Pure simulated folding is more complex and error-prone than template-based
    approaches, and no reliable methods exist to predict structure purely from sequence
    without reference to known structures, causing accuracy to break down outside
    narrow regime boundaries.
  span: s:004
- approach: Sequence-profile matching via PSI-Blast for homology detection
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Sequence-profile matching methods like PSI-Blast are less sensitive
    than profile-profile matching for detecting remote homology, limiting the ability
    to find structural templates for distantly related sequences.
  span: s:017
- approach: Profile-profile matching applied directly to large sequence databases
    without heuristics
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Applying profile-profile matching to large sequence databases was
    computationally prohibitive until recent heuristics overcame much of the scaling
    burden, making exhaustive search infeasible at genome-wide scale.
  span: s:017
- approach: Homology-based modelling when no detectable homologues exist
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: When homology cannot be detected due to insufficient homologous sequences,
    excessive evolutionary distance, or a genuinely novel fold, modelling becomes
    impossible or extremely unreliable because the required template signal is absent.
  span: s:011
- approach: Predicting structural effects of point mutations beyond sidechain placement
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Predicting the structural effects of point mutations beyond sidechain
    placement remains unsolved across all widely used methods, as backbone conformational
    changes induced by mutations cannot be captured by current approaches.
  span: s:012
operator_interface:
  requires:
  - A query sequence of unknown structure with sufficient evolutionary signal to build
    a profile
  - A pre-compiled fold library of HMMs derived from known structures
  - A structural fragment library (2–15 residue segments) for gap filling
  produces:
  - A ranked list of template alignments with posterior probabilities
  - A full-length 3D backbone model with fitted fragments and placed sidechains
  - Per-residue confidence scores and quality metrics
  conflicts_with:
  - Query sequences with no detectable homologues in the fold library (novel folds)
  - Targets requiring backbone-altering mutation effect prediction
  - Multimeric complex assembly with inter-chain interface modelling
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce an unknown-target reconstruction problem to a profile-profile
    matching search against a pre-compiled library of known solutions, then fill residual
    gaps with constrained fragment fitting and optional physics-based completion.

    '
  before_state: 'A query element of unknown structure with no direct mapping to any
    known solution; the space of possible structures vastly exceeds the space of known
    solutions.

    '
  obstacle: 'Direct search over the full solution space is computationally intractable
    and physics-based simulation from first principles is unreliable; the gap between
    known solutions and unknown queries grows over time, making brute-force approaches
    increasingly insufficient.

    '
  transformation: '(1) Convert the query into a probabilistic profile via profile-profile
    matching heuristics against large databases. (2) Scan the profile against a pre-compiled
    library of known-solution profiles, producing ranked alignments. (3) Fill alignment
    gaps with short structural fragments fitted by cyclic coordinate descent (minimizing
    dihedral-angle changes subject to endpoint constraints). (4) Optionally complete
    the model via a simplified physics simulator that adds distance restraints as
    linear inelastic springs and models unconstrained regions ab initio.

    '
  invariant_exploited: 'The structural solution space is more conserved under evolution
    than the input representation space; therefore profile-profile matching (HMM-HMM)
    detects remote correspondences that sequence-level matching (sequence-profile)
    misses, effectively reducing the search to a tractable library scan.

    '
  cost_paid: 'Requires a pre-compiled fold library (finite coverage of known solutions);
    accuracy degrades sharply when no library entry is within detectable evolutionary
    distance; multi-template combination may yield incorrect relative orientations;
    sidechain placement is ~80% accurate conditional on correct backbone; ~300 CPU
    cores for server-scale deployment.

    '
  preconditions:
  - At least one detectable homologous match exists in the pre-compiled fold library
  - The query sequence is long enough to produce a statistically meaningful profile
  - The fold library covers the relevant structural classes for the query
  failure_modes:
  - No detectable homology exists (novel fold or excessive evolutionary distance)
    — modelling is impossible or extremely unreliable
  - Point mutation effects requiring backbone alterations cannot be predicted (sidechain
    placement only)
  - Multi-domain models may have incorrect relative domain orientations when combining
    separate templates
  - Multimeric complex interfaces are not modelled
  - Approximately 25% of submissions have less than a quarter of their sequence confidently
    modelled
sources:
- id: PMC-5298202
  title: The Phyre2 web portal for protein modeling, prediction and analysis
  url: https://doi.org/10.1038/nprot.2015.053
solves:
- P-the-phyre2-web-portal-for-protein-modeling-prediction-an
uses:
- profile-profile-hmm-matching
- cyclic-coordinate-descent-fragment-fitting
- simplified-physics-folding-simulation
breaks_obstacle:
- sequence-to-structure-space-gap
- remote-homology-detection-insensitivity
- gap-region-backbone-incompleteness
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 53.14
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Phyre2 closes the widening gap between 80 million known protein sequences and only ~100,000 experimentally determined 3D structures by exploiting the principle that protein structure is more conserved in evolution than sequence, reducing structure prediction to a profile-profile matching problem against a fold library [s:003][s:004].
- **The Trick:** Convert a query sequence into a hidden Markov model via profile-profile matching (HHsearch), scan it against a pre-compiled HMM fold library of known structures, then fill gaps with structural fragments fitted by cyclic coordinate descent and optionally complete the model with a simplified folding simulator (Poing) [s:017][s:018][s:019][s:020].
- **Counterfactual:** Without HMM-HMM matching, one would fall back on sequence-profile matching (PSI-Blast), which is less sensitive for detecting remote homologues, or on simulated folding, which is described as "more complex and error-prone" [s:004][s:005][s:017].

## 1. What Was the Problem?
By September 2014, the UniProtKB/TrEMBL database contained over 80 million protein sequences, yet the Protein Data Bank held just over 100,000 experimentally determined 3D structures [s:003]. This ever-widening gap between sequence space and structure space posed serious challenges for researchers seeking the structure and function of a protein of interest [s:003]. On average, 50–70% of a typical genome can be structurally modelled using computational techniques, but only if those techniques can reliably match a sequence to a known structural template [s:004]. The core problem is therefore: given a protein sequence of unknown structure, find and align it to the most suitable known structure, build a 3D model, and assess its quality — all through a user-friendly interface accessible to biologists who are not bioinformaticians [s:002][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three fundamental bottlenecks limited earlier methods. First, purely physics-based or fragment-based simulated folding is "more complex and error-prone" than template-based approaches, and there are still no reliable methods to predict structure purely from sequence without reference to known structures [s:004][s:011]. Second, sequence-profile matching methods like PSI-Blast, while powerful, are less sensitive than profile-profile matching for detecting remote homology — and applying profile-profile matching to large sequence databases was computationally prohibitive until recent heuristics overcame much of that burden [s:017]. Third, when homology cannot be detected at all — because of insufficient homologous sequences, excessive evolutionary distance, or a genuinely novel fold — modelling becomes impossible or extremely unreliable [s:011][s:025]. Additionally, predicting the structural effects of point mutations beyond sidechain placement remains unsolved across all widely used methods [s:012].

## 3. What Solution Worked
Phyre2 implements a four-stage pipeline: (1) construct an evolutionary profile (HMM) for the query sequence using profile-profile matching heuristics against large sequence databases [s:017]; (2) scan that HMM against a pre-compiled fold library of HMMs built from known structures using HHsearch, producing ranked query-template alignments [s:018]; (3) build a crude backbone model from the alignment, filling insertions and deletions with a library of 2–15 residue structural fragments fitted by cyclic coordinate descent (CCD) [s:019]; and (3b, optional "intensive mode") complete full-length models by combining multiple template models with ab initio folding via Poing, a simplified protein-folding simulator that uses distance restraints modelled as linear inelastic springs [s:020]. Sidechains are then placed using the R3 protocol, which is approximately 80% accurate if the backbone is correct [s:021]. The entire system runs on a shared Linux farm of approximately 300 CPU cores and serves ~40,000 unique users per year [s:007][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Profile construction:** The query sequence is searched against large protein databases using profile-profile matching heuristics to gather diverse, true homologues and build a position-specific scoring matrix (PSSM) capturing residue preferences at each position [s:017][s:032].
2. **HMM-HMM fold library scan:** The profile plus predicted secondary structure is converted to a hidden Markov model and scanned against a pre-compiled fold library of known-structure HMMs using HHsearch, yielding alignments ranked by posterior probability [s:018].
3. **Indel handling:** Gaps in the crude backbone model are filled using a library of 2–15 residue structural fragments, selected by sequence-profile search and fitted via cyclic coordinate descent (CCD), then ranked by empirical energy terms [s:019].
4. **Intensive mode (optional):** Poing synthesises 5–100 models by slowly "folding" the query from a virtual ribosome, adding distance restraints from stage-2/3 models as linear inelastic springs and modelling unconstrained regions ab initio via solvent bombardment and secondary-structure springs [s:020].
5. **Sidechain placement:** The R3 protocol uses a fast graph-based technique and sidechain rotamer library to place sidechains in their most probable rotamer while avoiding steric clashes, achieving ~80% accuracy on correct backbones [s:021].
6. **Quality assessment and analysis:** Phyre Investigator integrates ProQ2 model quality, Molprobity clash/rotamer/Ramachandran analysis, CSA catalytic site detection, Jensen-Shannon conservation analysis, and SuSPect mutation effect prediction into a unified interface [s:027][s:033].

## 5. Concrete Walkthrough / Core Equation
We illustrate the cyclic coordinate descent (CCD) fragment-fitting step from stage 3 [s:019]. CCD fits a structural fragment to a crude backbone by minimising changes in dihedral angles while matching fragment endpoints to the model. Consider a toy 1D analogue: we have a crude backbone with three anchor points (residues at positions 0, 5, and 10 on the x-axis) and a fragment whose endpoints are at positions 1 and 11. CCD adjusts the fragment to minimise the sum of squared endpoint distances. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Crude backbone anchor positions (1D toy)
anchors = np.array([0.0, 5.0, 10.0])

# Fragment endpoints before fitting (misaligned by +1 at each end)
frag_start = np.array([1.0])
frag_end   = np.array([11.0])

# CCD: compute optimal rigid-body shift to minimise endpoint distances
shift_start = np.mean(anchors[0] - frag_start)   # 0.0 - 1.0 = -1.0
shift_end   = np.mean(anchors[-1] - frag_end)     # 10.0 - 11.0 = -1.0
shift = (shift_start + shift_end) / 2.0            # average = -1.0

# After fitting
fitted_start = frag_start + shift
fitted_end   = frag_end + shift

# Verify: total endpoint error is minimised
error_before = (frag_start[0] - anchors[0])**2 + (frag_end[0] - anchors[-1])**2
error_after  = (fitted_start[0] - anchors[0])**2 + (fitted_end[0] - anchors[-1])**2

assert error_after <= error_before, "CCD shift did not reduce error"
# Optimal shift is -1.0 (both endpoints are offset by +1)
assert np.isclose(shift, -1.0), f"Expected shift -1.0, got {shift}"
# After optimal shift, endpoints should match anchors exactly
assert np.isclose(fitted_start[0], anchors[0]), "Start endpoint mismatch"
assert np.isclose(fitted_end[0], anchors[-1]), "End endpoint mismatch"
# Error should be zero after perfect fit
assert np.isclose(error_after, 0.0), f"Expected zero error, got {error_after}"
print(f"Shift: {shift}, Error before: {error_before}, Error after: {error_after}")
```

[d:toy_check]

## 6. Verification & Where It Breaks
Phyre2 was benchmarked in CASP9, CASP10, and CASP11 blind trials, where it showed competitive accuracy with other top template-based modelling servers (i-TASSER, Swiss-Model, HHpred, Robetta, Raptor), with no significant difference in accuracy for the majority of modelling tasks [s:009]. In CASP9 (120 domain targets) and CASP10 (98 targets), where domains typically share <30% sequence identity with identified templates, Phyre2's average model quality (GDT_TS) was comparable to peers [s:009]. A 1% improvement in model quality in a typical 200-residue protein corresponds to roughly 2 extra residues within 4.5 Å of the native structure [s:010]. However, the method has clear limitations: (1) if no detectable homology exists, modelling is impossible or extremely unreliable [s:011]; (2) point mutation effects are limited to sidechain placement with no backbone alterations predicted [s:012]; (3) multi-domain models built by combining separate domain templates in intensive mode may have incorrect relative domain orientations [s:014]; and (4) multimeric complex modelling is not yet supported [s:013]. Over 50% of submitted proteins achieve >75% of their length modelled with >90% confidence, but 25% of submissions have less than a quarter of their sequence confidently modelled [s:025].
