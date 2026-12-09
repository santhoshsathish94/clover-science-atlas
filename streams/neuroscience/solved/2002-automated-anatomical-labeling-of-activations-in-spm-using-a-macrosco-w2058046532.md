---
schema_version: '2.1'
id: W2058046532
kind: solved_problem
title: Automated Anatomical Labeling of Activations in SPM Using a Macroscopic Anatomical
  Parcellation of the MNI MRI Single-Subject Brain
year: 2002
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 9cf264591f10ec1c885ca350c4a35beaa55efccf623ffaf7cee178c96d73ca12
one_sentence_insight: AAL parcellates the MNI brain into 90 regions using constant
  sulci as boundaries, enabling automated anatomical labeling of fMRI activations
  in stereotaxic space.
the_trick: Instead of relying on cytoarchitectonic Brodmann areas whose boundaries
  vary enormously across individuals, the authors selected only primary and secondary
  sulci that are constant from fetal life onward and traced them on a single high-resolution
  T1 template in three viewing planes. These macroscopic sulcal landmarks then served
  as hard, reproducible outer boundaries for manual ROI drawing every 2 mm, with the
  inner cortical boundary set at the 60% gray-matter isocontour, producing a parcellation
  grounded in anatomy visible to the naked eye rather than in cellular architecture.
counterfactual: Without sulcal-landmark-based parcellation, automated labeling would
  depend on coarse 4 mm Talairach sampling covering only one hemisphere, or on cytoarchitectonic
  maps whose reliability outside primary cortices is undermined by large intersubject
  variability. Researchers would be left with ambiguous inter-area coordinates and
  no reliable way to assign anatomical names to activation peaks in MNI space.
enabling_conditions:
- A high-resolution single-subject T1 MRI template (MNI brain) with clearly visible
  sulcal folds
- 3D surface rendering software (Voxeline) allowing sulcal tracking on cortical surfaces
  in all three viewing planes
- A standardized stereotaxic coordinate system (MNI space) shared across all fMRI
  studies
- Availability of a statistical atlas (Ono) to cross-check sulcal patterns of the
  single subject against population averages
- Integration point within SPM to implement automated labeling procedures directly
  on activation maps
problem_structure:
  objects: A discrete 3D volumetric parcellation of the brain in MNI stereotaxic space,
    consisting of 90 anatomical volumes of interest (45 per hemisphere) defined as
    labeled voxel sets, plus a set of activation peak coordinates or statistical clusters
    produced by fMRI analysis in the same space.
  unknown: A deterministic mapping from any stereotaxic coordinate (x, y, z) or activation
    cluster to a unique named anatomical region label, covering both hemispheres and
    all major cortical and subcortical structures.
  constraints: Boundaries must follow macroscopic sulcal anatomy visible on a single
    T1 template; only sulci with constant fetal-life appearance are admissible as
    landmarks; internal ROI boundary is fixed at the 60% gray-matter isocontour; the
    parcellation must be fully automated and freely distributable; sulcal variability
    after affine normalization is 8–10 mm internally and 17–19 mm externally.
  objective: Maximize the reliability and reproducibility of anatomical label assignment
    to fMRI activations while minimizing inter-observer variability in ROI delineation
    and inter-subject misclassification due to sulcal variability.
  regime: Standard human brain at 1–2 mm isotropic resolution in MNI stereotaxic space,
    with typical fMRI activation clusters spanning a few voxels to several centimeters,
    and inter-subject anatomical variability on the order of 10–20 mm after affine
    normalization.
  invariants: The set of 90 AVOI labels is exhaustive and non-overlapping across the
    entire MNI volume; every voxel belongs to exactly one AVOI; the fractions of a
    labeling sphere overlapping all AVOIs must sum to 1.0; sulcal landmark positions
    are fixed by the single-subject template and do not change across users.
failed_attempts:
- approach: Talairach atlas with Brodmann area classification for automated labeling
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The relationship between Brodmann areas as defined in the Talairach
    atlas and both functional and structural anatomy is loose and unreliable, with
    such large intersubject variability in cytoarchitectonic areas that BA-based labeling
    cannot be considered reliable outside the primary cortices.
  span: s:005
- approach: Coarse 4 mm Talairach sampling grid for coordinate-to-region mapping
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Talairach atlas sampling grid was coarse at 4 mm, labeled only
    a single hemisphere, and many coordinates fell ambiguously between different brain
    areas, making reliable automated labeling impossible.
  span: s:005
- approach: Cytoarchitectonic parcellation relying on automated cytoarchitectonic
    definition methods
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: A rigorous cytoarchitectonic classification requires automated cytoarchitectonic
    definition methods, which were not yet available at the time, leaving this approach
    infeasible as a practical labeling solution.
  span: s:005
operator_interface:
  requires:
  - A stereotaxic (MNI) coordinate set or activation map in a standardized template
    space
  - A pre-built parcellation volume with non-overlapping labeled regions covering
    the full template
  - A known or estimable spatial variability radius for the normalization pipeline
    used
  produces:
  - A named anatomical label for each activation peak or cluster, with an ambiguity
    flag when proximity overlap is near-equal across adjacent regions
  conflicts_with:
  - When the input coordinate space is not aligned to the template on which the parcellation
    was defined (mis-registration invalidates all labels)
  - When the target structures exhibit sulcal or boundary variability exceeding the
    chosen proximity radius
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A manually delineated, landmark-bounded discrete partition of a
    standardized template space is constructed, and three automated lookup procedures
    (point, neighborhood-proximity, and cluster) map arbitrary coordinates in that
    space to named partition labels, reducing the open-ended problem of anatomical
    interpretation to a deterministic table-lookup against a fixed parcellation.

    '
  before_state: 'A set of activation coordinates (or a full statistical map) in a
    standardized stereotaxic space, with no reliable mapping to anatomically meaningful
    region names; existing label systems are coarse, single-hemisphere, and based
    on cytoarchitectonic boundaries that vary substantially across subjects.

    '
  obstacle: 'The existing label system relies on cytoarchitectonic boundaries whose
    intersubject variability is too large to be reliable outside primary cortices,
    and the available atlas grid is too coarse (4 mm), covers only one hemisphere,
    and produces ambiguous assignments when a coordinate falls between two labeled
    areas.

    '
  transformation: '(1) Manually delineate stable macroscopic anatomical landmarks
    (sulci) on a single high-resolution template in multiple viewing incidences. (2)
    Use those landmarks as hard boundaries to draw a complete, non-overlapping partition
    of 90 regions (45 per hemisphere) at 2 mm resolution on the template. (3) Implement
    three automated labeling procedures—simple nearest-region lookup, extended neighborhood-proximity
    lookup (sphere of radius r chosen to cover known normalization variability), and
    cluster-level labeling—that map any coordinate or cluster to a partition label,
    with an ambiguity flag when proximity fractions are near-equal.

    '
  invariant_exploited: 'Primary and secondary sulci are macroscopic anatomical features
    that are constant across fetal development and visible on a single high-resolution
    MRI, making them stable, reproducible boundaries that do not suffer the cytoarchitectonic
    variability of Brodmann-area definitions; additionally, the fractions of a proximity
    sphere overlapping adjacent regions must sum to 1.0, providing a conservation
    check for label assignment.

    '
  cost_paid: 'Manual delineation effort (months of expert anatomical tracing on a
    single template); acceptance of one subject''s sulcal configuration as canonical
    (some sulcal patterns in the template are atypical relative to population statistics);
    residual mislabeling risk bounded by 8–19 mm sulcal variability even after affine
    normalization; the 10 mm proximity radius is conservative but may over-assign
    to neighboring regions.

    '
  preconditions:
  - A high-resolution (≤2 mm) T1 template in a standardized stereotaxic space is available
  - Major sulcal landmarks are visually identifiable on the template in all three
    standard incidences
  - The normalization pipeline's spatial variability is known or estimable to set
    the proximity radius
  failure_modes:
  - When the template's sulcal configuration is atypical for the population (e.g.,
    an unusual planum temporale configuration), labels for affected regions are unreliable
  - When activation peaks fall near boundaries between regions with high sulcal variability,
    simple point labeling misassigns; even extended labeling can be ambiguous when
    proximity fractions are near-equal
  - When the input data are in a non-standard or subject-specific space not aligned
    to the template, all label assignments are invalid
  - Subcortical and fine-grained cortical structures below the 2 mm drawing resolution
    cannot be distinguished
sources:
- id: W2058046532
  title: Automated Anatomical Labeling of Activations in SPM Using a Macroscopic Anatomical
    Parcellation of the MNI MRI Single-Subject Brain
  url: https://doi.org/10.1006/nimg.2001.0978
solves:
- P-automated-anatomical-labeling-of-activations-in-spm-usin
uses:
- sulcal-landmark-bounded-manual-parcellation
- sphere-proximity-extended-labeling
- multi-incidence-anatomical-boundary-tracing
breaks_obstacle:
- cytoarchitectonic-intersubject-variability
- coarse-single-hemisphere-labeling-grid
- ambiguous-inter-region-coordinate-assignment
depends_on: []
combines_with:
- PMC-4990127
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-18
    box: BoxE
    port: '19018'
    tok_s: 63.35
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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
- **One-Sentence Insight:** The AAL atlas solves the problem of anatomically labeling fMRI activations by manually parcellating 90 anatomical volumes of interest (45 per hemisphere) on the MNI single-subject T1 template, using sulcal landmarks as boundaries, and then providing three automated labeling procedures (simple local maxima, extended local maxima, and cluster labeling) that map any stereotaxic coordinate to a named brain region [s:002][s:011].
- **The Trick:** Instead of relying on Brodmann areas (which have large intersubject cytoarchitectonic variability), the authors delineate constant sulci visible on a single high-resolution MRI and use those sulci as hard boundaries for ROI drawing every 2 mm, producing a parcellation grounded in macroscopic anatomy rather than cytoarchitecture [s:005][s:006].
- **Counterfactual:** Without sulcal-landmark-based parcellation, automated labeling would either depend on coarse 4 mm Talairach sampling with single-hemisphere coverage and ambiguous inter-area coordinates, or on cytoarchitectonic maps whose reliability outside primary cortices is questionable due to large intersubject variability [s:005].

## 1. What Was the Problem?
Functional neuroimaging studies using SPM produce statistical activation maps in stereotaxic (MNI) space, but translating a set of peak coordinates into meaningful anatomical names is non-trivial [s:002]. The standard Talairach atlas, while widely used, has critical limitations for this task: its sampling grid is coarse at 4 mm, it labels only a single hemisphere, and many coordinates fall ambiguously between different brain areas [s:005]. Researchers needed a reliable, freely available, automated method to assign anatomical labels to every voxel or activation cluster in MNI space, covering both hemispheres and all major cortical and subcortical structures [s:002][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The existing automatic labeling approaches were based on the Talairach atlas and its hierarchical classification including Brodmann areas (BA) [s:005]. The core bottleneck was that the relationship between BA as defined in the Talairach atlas and both functional and structural anatomy is loose and unreliable [s:005]. There is such large intersubject variability in cytoarchitectonic areas that BA-based labeling cannot be considered reliable outside the primary cortices [s:005]. Furthermore, a rigorous cytoarchitectonic classification requires automated cytoarchitectonic definition methods, which were not yet available [s:005]. The Talairach atlas itself was coarse (4 mm sampling), single-hemisphere only, and produced many ambiguities when a coordinate fell between different brain areas [s:005].

## 3. What Solution Worked
The authors performed a manual anatomical parcellation of the MNI single-subject high-resolution T1 volume, defining 45 anatomical volumes of interest (AVOI) per hemisphere (90 total) [s:002]. They first delineated the main sulci on 3D renderings of the cortical surface using dedicated software (Voxeline), then used those sulci as landmarks to draw ROIs manually every 2 mm on axial slices [s:002][s:006]. The internal ROI boundary was defined as the 60% isocontour of the cortical gray matter strip [s:006]. They then built three automated labeling procedures into SPM: simple local maxima labeling, extended local maxima labeling (using a sphere of radius 10 mm around each peak), and cluster labeling [s:011][s:016]. The extended approach was shown to be safer because it accounts for the known 8–10 mm internal and 17–19 mm external sulcal variability after affine normalization [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Sulci delineation:** The course of each major sulcus was tracked on 3D hemisphere surface renderings and on slice displays in all three major incidences (axial, sagittal, coronal), circumventing ambiguities present when working on a single incidence [s:006].
2. **3D drawing with Voxeline:** Sulci were drawn on 3D renderings of cortical surfaces using custom software (Voxeline) that allowed 3D tracking and drawing of anatomical landmarks on both external surfaces and any incidence [s:006].
3. **ROI drawing every 2 mm:** Regions of interest were drawn manually every 2 mm on axial slices, using sulci landmarks as outer boundaries and tracing inner boundaries along the sulci internal course [s:006].
4. **Internal boundary definition:** The ROI internal limit was defined as the 60% isocontour obtained on the cortical gray matter strip, separating cortical from subcortical structures [s:006].
5. **Selection of constant sulci:** Only primary and secondary sulci with constant appearance during fetal life were selected as parcellation landmarks, with a documented exception for the inferior temporal sulcus due to its high variability but consistent identifiability [s:008].
6. **Automated labeling integration:** Three labeling procedures were implemented in SPM — simple local maxima, extended local maxima (10 mm radius sphere), and cluster labeling — each mapping activation coordinates to the 90 AVOI labels [s:011][s:016].
7. **Variability-aware design:** The 10 mm sphere radius for extended labeling was chosen to correspond to a 20 mm range, the maximal value for variability of external structures, making the approach conservative [s:016].

## 5. Concrete Walkthrough / Core Equation
The extended local maxima labeling procedure checks whether a sphere of radius *r* = 10 mm centered on an activation peak overlaps each AVOI by a certain percentage [s:016]. We construct a toy 2D example: a peak coordinate at the origin, two adjacent regions (Region A and Region B) modeled as half-planes, and we compute the fraction of the sphere falling in each region. The key identity is that the fractions must sum to 1.0 (the entire sphere is accounted for), and if both fractions are approximately equal, the activation could belong to either region [s:016].

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] Toy: 2D grid, peak at origin, two regions split by x=0
# Sphere radius = 10 mm, grid spacing = 1 mm
r = 10
grid = np.arange(-r, r + 0.5, 1.0)
X, Y = np.meshgrid(grid, grid)
inside_sphere = (X**2 + Y**2) <= r**2

# Region A: x < 0, Region B: x >= 0
region_A = inside_sphere & (X < 0)
region_B = inside_sphere & (X >= 0)

total_inside = inside_sphere.sum()
frac_A = region_A.sum() / total_inside
frac_B = region_B.sum() / total_inside

# Fractions must sum to 1.0
assert abs(frac_A + frac_B - 1.0) < 1e-9, "Fractions must sum to 1"
# By symmetry, each region gets ~50% (grid discretization allows ~0.05 tolerance)
assert abs(frac_A - 0.5) < 0.05, f"Symmetric split should give ~50% each, got {frac_A}"
# When both fractions are ~equal, activation is ambiguous between regions
ambiguous = (frac_A > 0.4) and (frac_B > 0.4)
assert ambiguous, "Equal overlap should flag ambiguity"
```

## 6. Verification & Where It Breaks
The authors acknowledge that several sulcal patterns in the MNI single-subject brain have low probability relative to the Ono statistical atlas (e.g., the ending of the Rolandic sulcus on the vertex, or an anastomosis of the precentral sulcus with the Rolandic sulcus in the left hemisphere), which questions the use of a single subject as the reference pattern [s:015]. The fundamental limitation of all anatomical parcellations is sulcal variability, measured at 8–10 mm internally and 17–19 mm externally after affine stereotaxic normalization [s:016]. Simple local maxima labeling can misplace an activation from one anatomical region to its neighbor due to this variability, which is why the extended local maxima approach (10 mm radius sphere) is recommended as safer [s:016]. The authors note that reference to statistical maps for anatomical labeling in stereotaxic space would be the most accurate solution, though such maps were not freely available at the time [s:015]. The planum temporale was deliberately excluded from the parcellation because its surfaces on the MNI brain (604 mm² left, 797 mm² right) represented a configuration noted very seldom [s:013].
