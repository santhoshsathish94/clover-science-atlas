---
schema_version: '2.1'
id: PMC-2803126
kind: solved_problem
title: 'MolProbity: all-atom structure validation for macromolecular crystallography'
year: 2009
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: fcd7cf9d389129cde422aefca9976db04ed58dd133179adeeecad74163787f78
one_sentence_insight: Adding hydrogen atoms and rolling a probe ball over van der
  Waals surfaces exposes serious steric clashes invisible to refinement targets alone.
the_trick: MolProbity first uses REDUCE to add and optimize hydrogen positions—including
  correcting Asn/Gln/His 180° flips by evaluating all-atom steric overlaps and hydrogen-bond
  networks—then rolls a 0.5 Å diameter probe ball around van der Waals surfaces via
  PROBE to detect non-donor–acceptor overlaps exceeding 0.4 Å as serious clashes.
  The resulting clashscore (serious clashes per 1000 atoms) provides a sensitive,
  refinement-independent local quality metric that can be tracked, targeted, and improved
  over time.
counterfactual: Without all-atom contact analysis, the average clashscore remained
  essentially constant through 2002 because there was no feasible way to measure or
  target all-atom clashes, and incorrect Asn/Gln/His flips persisted or worsened despite
  improvements in refinement methods and Ramachandran/rotamer quality.
enabling_conditions:
- REDUCE program capable of adding and optimizing hydrogen positions including rotational
  optimization of OH, SH, NH3 groups and His protonation within local hydrogen-bond
  networks
- PROBE all-atom contact analysis using a 0.5 Å diameter probe ball rolling on van
  der Waals surfaces with a 0.4 Å overlap threshold for serious clashes
- Large curated reference distributions (100,000 residues from 500 quality-filtered
  files) for Ramachandran and rotamer contours
- Web-service architecture enabling broad community access to validation without local
  installation
problem_structure:
  objects: Macromolecular atomic coordinate sets (proteins and nucleic acids) with
    associated electron-density maps, hydrogen positions, and per-residue geometric
    descriptors (Ramachandran angles, rotamer states, Cβ deviations, ribose puckers).
  unknown: The set of local structural errors—serious steric clashes, backbone outliers,
    bad rotamers, backward-fitted side-chain flips, and Cβ deviations—that degrade
    biological interpretation of a crystal structure.
  constraints: Most deposited structures lack hydrogen atoms; electron density alone
    cannot distinguish 180° flips of Asn/Gln/His side chains; global refinement targets
    (R free, resolution) are insensitive to local model accuracy; reference distributions
    must be periodically updated as the PDB expands.
  objective: Identify and quantify all local geometric and steric errors at the residue
    or atom level, independent of refinement targets, and combine them into a single
    resolution-equivalent composite score (MolProbity score) for ranking and tracking.
  regime: X-ray crystal structures at resolutions from ~0.5 Å to ~3.5 Å; at ~2.5 Å
    or better, correcting most outliers yields order-of-magnitude improvement in composite
    scores.
  invariants: Van der Waals radii and probe-ball geometry are fixed physical constants;
    the clashscore threshold (0.4 Å overlap) and probe diameter (0.5 Å) are invariant;
    covalent bond geometry ideals and Ramachandran reference distributions are fixed
    once calibrated from the reference set.
failed_attempts:
- approach: Global refinement targets (R free, resolution, r.m.s.d. from geometric
    ideals)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Refinement targets and global measures such as R free, resolution,
    and r.m.s.d. from geometric ideals are inherently global and have little to do
    with local model accuracy, so they cannot identify or target specific local errors
    like steric clashes or backbone misfitting.
  span: s:031
- approach: All-atom contact analysis on deposited coordinates without added hydrogens
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Most deposited crystal structures lack hydrogen atoms, making all-atom
    contact analysis simply not feasible with the deposited coordinates alone, so
    the average clashscore remained constant up to 2002.
  span: s:036
- approach: Hydrogen-bond-based flip detection (WHAT IF system)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A hydrogen-bond-based system for detecting Asn/Gln/His flips existed
    in WHAT IF, but the percentage of incorrect flips remained level or rose slightly
    prior to 2003, even while refinement methods and Ramachandran/rotamer quality
    all improved, because hydrogen bonding alone was insufficient to resolve the ambiguity.
  span: s:036
operator_interface:
  requires:
  - A coordinate representation of a multi-body system with known pairwise interaction
    surfaces
  - A latent substructure (e.g., light atoms) that can be algorithmically reconstructed
    from the observed substructure
  - Reference distributions of geometric quality metrics from a sufficiently large,
    quality-filtered corpus
  produces:
  - A per-element and aggregate quality metric independent of the original optimization
    or refinement targets
  - A single composite score mapping multi-dimensional quality statistics to a resolution-equivalent
    scalar
  - Flagged local outliers ranked by percentile within the relevant resolution or
    quality stratum
  conflicts_with:
  - Systems where the latent substructure cannot be reliably reconstructed from the
    observed substructure (reconstruction ambiguity)
  - Reference distributions that are stale or drawn from a non-representative corpus
  - Regimes where the composite score's monotonic mapping to quality breaks down at
    extreme parameter values
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reconstruct missing latent substructure, then reduce a multi-criteria
    local quality assessment problem to a unified interface of probe-based surface-overlap
    detection, reference-distribution percentile ranking, and a composite scalar score
    that maps heterogeneous quality metrics onto a single resolution-equivalent axis.

    '
  before_state: 'A multi-body system described by observed coordinates only, with
    a latent substructure absent from the representation; global aggregate quality
    measures (e.g., fit-to-data residuals, global RMSD) exist but are insensitive
    to local errors; no feasible method exists to detect or even measure serious local
    steric or geometric conflicts.

    '
  obstacle: 'Global quality measures are inherently insensitive to local errors, and
    the latent substructure needed for all-pairs local contact analysis is missing
    from the representation, making local diagnosis impossible and preventing any
    refinement-independent quality metric from being defined or targeted.

    '
  transformation: '(1) Algorithmically reconstruct the latent substructure from the
    observed substructure using local interaction optimization. (2) Apply a fixed-diameter
    probe ball rolling on pairwise interaction surfaces to detect overlaps exceeding
    a threshold, producing a normalized local conflict count. (3) Evaluate each element''s
    geometric parameters against multi-dimensional reference distributions from a
    quality-filtered corpus, flagging percentile outliers. (4) Combine heterogeneous
    quality metrics into a single composite scalar via log-weighted aggregation, mapping
    to a resolution-equivalent quality axis.

    '
  invariant_exploited: 'The probe-ball overlap threshold is invariant to global scale
    and refinement targets—it measures only pairwise surface geometry—so it provides
    a resolution-independent, refinement-independent local quality signal that cannot
    be gamed by optimizing global fit metrics.

    '
  cost_paid: 'Computational cost of reconstructing the latent substructure and performing
    all-pairs probe-ball contact analysis (O(N²) pairwise checks with spatial pruning);
    dependence on reference distributions that require periodic updating as the corpus
    expands; the composite score''s monotonic mapping to quality distorts at extreme
    parameter values, requiring resolution-specific fallback percentiles.

    '
  preconditions:
  - The latent substructure must be deterministically or stochastically reconstructable
    from the observed substructure with acceptable accuracy
  - A sufficiently large, quality-filtered reference corpus must exist to define percentile
    contours for each geometric quality metric
  - The system must decompose into discrete elements whose pairwise interaction surfaces
    are well-defined
  failure_modes:
  - If the latent substructure reconstruction is ambiguous (multiple equally valid
    configurations), the reconstructed contacts and hence the quality metric become
    unreliable
  - If the reference corpus is too small or biased, percentile rankings are miscalibrated
    and outlier flags are noisy
  - The composite scalar score loses monotonicity with true quality at extreme parameter
    values, requiring resolution-specific or regime-specific fallback metrics
  - The operator diagnoses but does not automatically correct most flagged errors,
    requiring a separate correction pipeline for actionable improvement
sources:
- id: PMC-2803126
  title: 'MolProbity: all-atom structure validation for macromolecular crystallography'
  url: https://doi.org/10.1107/s0907444909042073
solves:
- P-molprobity-all-atom-structure-validation-for-macromolecu
uses:
- probe-ball-surface-overlap-detection
- composite-resolution-equivalent-scoring
- reference-distribution-percentile-ranking
breaks_obstacle:
- global-measures-blind-to-local-errors
- missing-latent-dimensions-block-diagnosis
- refinement-target-independent-local-quality-metric-absent
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 55.03
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-08
    box: BoxC
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** MolProbity diagnoses most local errors in macromolecular crystal structures by adding and optimizing hydrogen atoms, then performing all-atom contact analysis with PROBE to detect serious steric clashes that refinement targets alone cannot catch [s:002][s:010].
- **The Trick:** Rolling a 0.5 Å diameter ball around van der Waals surfaces to measure pairwise overlap between nonbonded atoms, flagging any non-donor–acceptor overlap exceeding 0.4 Å as a serious clash, gives a sensitive, refinement-independent quality metric (the clashscore) that was previously impossible to target or even measure [s:010][s:036].
- **Counterfactual:** Without all-atom contact analysis, the average clashscore remained constant up to 2002 because there was no feasible way of targeting or measuring all-atom clashes, and the percentage of incorrect Asn/Gln/His flips also remained level or rose slightly despite improvements in refinement methods, automation, Ramachandran and rotamer quality [s:036].

## 1. What Was the Problem?
X-ray crystallography produces a wealth of biologically important three-dimensional structures, yet despite advances in automation from crystallization through refinement, local errors that affect biological interpretation remain widespread [s:002]. Most deposited crystal structures lack hydrogen atoms, making all-atom contact analysis impossible with the deposited coordinates alone [s:007]. Side-chain ends of Asn, Gln, and His are easily fitted 180° backwards because electron density alone cannot usually distinguish the correct orientation [s:008]. Local geometry outliers, bad rotamers, and Ramachandran violations cluster in regions of local misfitting, but no single tool provided a comprehensive, all-atom, resolution-independent diagnostic that could flag these problems reliably and guide their correction [s:002][s:015][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Refinement targets and global measures such as R free, resolution, and r.m.s.d. from geometric ideals are inherently global and have little to do with local model accuracy [s:031]. Without hydrogen atoms in most deposited structures, all-atom contact analysis was simply not feasible, so the average clashscore remained constant up to 2002 [s:036]. A hydrogen-bond-based system for detecting Asn/Gln/His flips existed in WHAT IF, but the percentage of incorrect flips remained level or rose slightly prior to 2003, even while refinement methods and Ramachandran/rotamer quality all improved [s:036]. The real bottleneck was the absence of a sensitive, all-atom, local diagnostic that was independent of refinement targets and could detect serious steric clashes, backbone misfitting, and systematic side-chain errors at the residue or atom level [s:034][s:036].

## 3. What Solution Worked
MolProbity is a structure-validation web service that provides broad-spectrum evaluation of model quality at both global and local levels for proteins and nucleic acids [s:002]. It uses REDUCE to add and optimize hydrogen positions, including rotational optimization of OH, SH, and NH3 groups and His protonation within local hydrogen-bond networks [s:007]. The program PROBE then performs all-atom contact analysis by rolling a 0.5 Å diameter ball around van der Waals surfaces, flagging non-donor–acceptor overlaps exceeding 0.4 Å as serious clashes [s:010]. The clashscore—serious clashes per 1000 atoms—is reported with percentile ranking within the relevant resolution range [s:011]. MolProbity also evaluates Ramachandran backbone angles, side-chain rotamers, covalent bond geometry, Cβ deviation, and RNA-specific ribose puckers and backbone conformers [s:012][s:015][s:016][s:018][s:019]. A composite MolProbity score combines clashscore, Ramachandran, and rotamer statistics into a single number reflecting the crystallographic resolution at which those values would be expected [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The user uploads a coordinate file; MolProbity detects whether H atoms are present and, if not, runs REDUCE to add and optimize hydrogen positions, including automated correction of Asn/Gln/His 180° flips by considering all-atom steric overlaps and hydrogen bonding within each local network [s:004][s:007][s:008].
2. PROBE performs all-atom contact analysis by rolling a 0.5 Å diameter ball around van der Waals surfaces; non-donor–acceptor overlaps exceeding 0.4 Å are flagged as serious clashes and counted into the clashscore (serious clashes per 1000 atoms) [s:010][s:011].
3. Ramachandran plots are generated with reference distributions from 100,000 residues in 500 quality-filtered files; the general plot has only 1 in 2000 residues outside the allowed contour, equivalent to a 3.5σ outlier [s:012].
4. Side-chain rotamers are evaluated against multi-dimensional distributions; values below the 1% level are designated as poor rotamers, and systematic errors such as backward-fitted branched side chains (Thr/Val/Ile/Leu/Arg) are identified [s:014].
5. Cβ deviation is computed as the overall distortion of the Cβ position from ideality; residues with Cβ deviation ≥0.25 Å are flagged as very often correlated with local misfitting [s:016].
6. For RNA, ribose puckers are checked against the perpendicular distance from the C1′–N1/9 glycosidic bond to the following phosphate (>2.9 Å for C3′-endo, <2.9 Å for C2′-endo), and SUITENAME identifies named backbone conformers or outliers [s:018][s:019].
7. The composite MolProbity score—a log-weighted combination of clashscore, percentage Ramachandran not favored, and percentage bad rotamers—gives a single resolution-equivalent quality number [s:020].
8. Users download results and correct diagnosed problems in Coot or KiNG; at resolutions of about 2.5 Å or better, correcting the great majority of outliers yields an order-of-magnitude improvement in MolProbity scores [s:006].

## 5. Concrete Walkthrough / Core Equation
Consider the clashscore formula: it is defined as the number of serious clashes per 1000 atoms [s:011]. A serious clash is any non-donor–acceptor atom pair whose van der Waals overlap exceeds 0.4 Å, as measured by PROBE's 0.5 Å diameter probe ball rolling on vdW surfaces [s:010]. Below is a toy instantiation verifying the clashscore computation for a small structure fragment. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy structure: 4 atoms, 2 of which have serious clashes (overlap > 0.4 Å)
# Clashscore = serious_clashes_per_1000_atoms
# Suppose we have a fragment of 80 atoms with 3 serious clashes detected by PROBE.

n_atoms = 80
serious_clashes = 3  # non-donor-acceptor overlaps > 0.4 Å [s:010]

# Clashscore formula: number of serious clashes per 1000 atoms [s:011]
clashscore = (serious_clashes / n_atoms) * 1000

# Verify the formula
assert clashscore == 37.5, f"Expected 37.5, got {clashscore}"

# Verify with a second example: 200 atoms, 1 clash
n_atoms2 = 200
serious_clashes2 = 1
clashscore2 = (serious_clashes2 / n_atoms2) * 1000
assert clashscore2 == 5.0, f"Expected 5.0, got {clashscore2}"

# Verify threshold logic: overlap of 0.4 Å is the cutoff for "serious" [s:010]
overlaps = np.array([0.3, 0.41, 0.5, 0.39, 0.45])
serious_mask = overlaps > 0.4
assert serious_mask.sum() == 3, f"Expected 3 serious clashes, got {serious_mask.sum()}"
```

## 6. Verification & Where It Breaks
MolProbity's impact was verified by plotting clashscore and Asn/Gln/His flip percentages as a function of time with separate linear fits before and after the end of 2002; both show a clear trend of improvement since 2003, with median values improving very steadily [s:037]. The combined cycle of MolProbity diagnosis, rebuilding, and refinement was tested on about 30 protein structures as part of the SouthEast Collaboratory for Structural Genomics, finding that early application led to a smoother structure-solution process and demonstrably better final structures [s:022]. The AUTOFIX program for automated correction of backward-fitted Thr, Val, Leu, and Arg side chains accepted corrections for over 40% of diagnosed bad Thr, Val, and Leu side chains and 15% of bad Arg side chains across 945 PDB files [s:024]. However, MolProbity does not directly correct most errors it finds (except Asn/Gln/His flips) and relies on users having access to standalone rebuilding and refinement software [s:021]. The reference distributions for Ramachandran and rotamer contours are based on 100,000 residues in 500 files and will need periodic updating as the reference data expands [s:012][s:014]. The MolProbity score has some distortion in the fit at very high or very low resolutions, where resolution-specific percentile scores are preferable [s:020].
