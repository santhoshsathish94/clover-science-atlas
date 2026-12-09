---
schema_version: '2.1'
id: PMC-11446842
kind: solved_problem
title: Neuronal wiring diagram of an adult brain
year: 2024
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 408fa1ccf250d7913f6fa0361d6332611f4a0138fb5d5a46c5a2a96fa0920abe
one_sentence_insight: A complete wiring diagram of an adult fly brain with 139,255 neurons and 54.5 million
  synapses was reconstructed by combining automated segmentation with massive distributed human proofreading.
the_trick: Rather than relying solely on automated segmentation, the team layered a two-phase distributed
  proofreading effort—first by specialized research groups, then by centralized teams and citizen scientists—consuming
  roughly 33 person-years of manual correction work. Community-contributed annotations for cell types,
  neurotransmitter predictions, and synapse classifications were then integrated onto a versioned, open-access
  platform (CAVE), turning raw segmentation into a richly annotated, queryable connectome.
counterfactual: Without the community proofreading pipeline, automated segmentation alone would have left
  far more orphan segments—especially postsynaptic twigs—unresolved, yielding only 44.7% postsynapse attachment
  rates. The resulting connectome would not have reached the 99.2% F1 accuracy by volume needed to qualify
  as a true whole-brain wiring diagram.
enabling_conditions:
- Serial-section transmission electron microscopy providing sufficient resolution to resolve individual
  synapses across an entire adult fly brain volume
- Pre-existing whole-brain EM image dataset released by Zheng et al. serving as the raw volumetric input
- Distributed community infrastructure (FlyWire Consortium, citizen scientists) capable of coordinating
  ~33 person-years of proofreading labor
- Connectome Annotation Versioning Engine (CAVE) enabling unified, versioned integration of proofread
  segments with synapse predictions
- Open-access platform allowing programmatic access, interactive browsing, and community annotation of
  cell types and neurotransmitter predictions
problem_structure:
  objects: A volumetric serial-section electron microscopy image stack of an entire adult Drosophila brain
    (~0.0175 mm³ neuropil), containing voxels that must be assigned to neurons and synapses identified
    as presynaptic-postsynaptic pairs at a density of ~7.4 synapses per µm³ (~130 million total).
  unknown: The complete assignment of every voxel to a neuron identity (segmentation), the full set of
    chemical synapses with their pre- and postsynaptic partners, and the annotation of each neuron with
    cell type, neurotransmitter, and hemisphere classification.
  constraints: Synapse density is extremely high (7.4/µm³), postsynaptic twigs are thin and easily orphaned
    by automated methods, and only chemical synapses are detectable at current EM resolution—electrical
    synapses remain invisible. Dale's law (one neurotransmitter per neuron) is assumed but provisional.
    Individual variability means a single-brain template is representative but not universal.
  objective: Maximize the F1 accuracy (by volume) of neuron segmentation and synapse attachment relative
    to ground-truth proofreading, while achieving whole-brain coverage and rich community annotation.
  regime: Whole-brain scale (~10⁵ neurons, ~10⁸ synapses) in a single organism, far beyond the ~20,000-neuron
    hemibrain subset, requiring distributed labor at a scale no single lab can provide.
  invariants: Attachment rates are consistent between left and right hemispheres and with the prior hemibrain
    dataset. Strong connections (≥5 synapses) form a stable core network of ~2.7 million connections between
    ~134,000 neurons. Total synapses per neuron correlate strongly with degree (R ≈ 0.93–0.94) rather
    than connection strength (R ≈ 0.25–0.30).
failed_attempts:
- approach: Automated segmentation alone without human proofreading
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Automated segmentation cannot resolve all neurons accurately; postsynaptic twigs in particular
    remain unattached without human proofreading, yielding only 44.7% postsynapse attachment rates, which
    is insufficient for a complete connectome.
  span: s:014
- approach: Hemibrain reconstruction (partial-brain subset)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The hemibrain covered only about 20,000 uncropped neurons and 14 million synapses—a substantial
    but incomplete fraction of the full brain—missing critical regions like the suboesophageal zone and
    entire optic lobes, so it could not serve as a whole-brain wiring diagram.
  span: s:006
- approach: Pre-FlyWire efforts at neuron-level wiring diagrams without scalable reconstruction technology
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Efforts to construct wiring diagrams at the level of individual neurons and synapses
    had been controversial and stalled largely owing to a lack of technologies capable of reconstructing
    such diagrams at whole-brain scale.
  span: s:003
operator_interface:
  requires:
  - A volumetric dataset at resolution sufficient to resolve individual functional junctions (synapses)
    between elements
  - An automated initial segmentation producing candidate element assignments for every volume element
  - A distributed human workforce capable of correcting segmentation errors at scale
  - A versioned data platform enabling concurrent annotation and provenance tracking
  produces:
  - A complete, versioned graph of all elements and their pairwise junctions with quantified accuracy
    (F1 by volume)
  - Community-contributed categorical annotations (element types, signal classifications) layered on the
    graph
  - A validated connectivity matrix with known false-positive and false-negative rates
  conflicts_with:
  - Systems where element identity is ambiguous at the imaging resolution (sub-resolution junctions undetectable)
  - Domains where no automated segmentation heuristic exists to provide initial candidate assignments
  - Settings where distributed proofreading labor cannot be organized or versioned annotation infrastructure
    is unavailable
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A massive-scale reconstruction problem is decomposed into (1) automated coarse segmentation
    of a high-resolution volumetric dataset into candidate element assignments, (2) distributed human
    proofreading that corrects local errors in parallel across many workers, and (3) a versioned annotation
    layer that aggregates community-contributed categorical labels onto the corrected graph—yielding a
    globally consistent, accuracy-quantified relational structure from locally verified corrections.

    '
  before_state: 'A high-resolution volumetric dataset containing ~10⁵ elements and ~10⁸ pairwise junctions,
    with only automated (imperfect) segmentation producing orphan fragments and unattached junctions;
    no globally consistent element identity or connectivity map exists.

    '
  obstacle: 'Automated segmentation alone cannot resolve all element boundaries and junction attachments
    at whole-volume scale, leaving a large fraction of junctions unattached (e.g., 44.7% postsynaptic
    attachment) and producing orphan segments; no single lab can supply the manual labor needed to correct
    errors across an entire volume.

    '
  transformation: 'Apply a three-stage pipeline: (a) automated segmentation assigns every volume element
    to a candidate entity; (b) distributed community proofreading—organized as specialized groups followed
    by centralized teams and citizen scientists—corrects segmentation errors locally, consuming ~33 person-years
    of parallel human effort; (c) a versioned annotation platform integrates corrected segments with detected
    junctions and community-contributed categorical labels into a single queryable graph.

    '
  invariant_exploited: 'Local correctness composes into global correctness: each proofread segment is
    locally verifiable (boundary continuity, junction plausibility), and the union of locally verified
    corrections yields a globally consistent graph whose accuracy can be independently validated by re-proofreading
    a random subset (achieving 99.2% F1 by volume).

    '
  cost_paid: '~33 person-years of distributed manual proofreading labor; computational cost of automated
    segmentation and synapse detection over ~130 million junctions; infrastructure cost of a versioned
    annotation platform; residual false-negative junctions remain the dominant error type.

    '
  preconditions:
  - Volumetric imaging at resolution sufficient to resolve individual functional junctions between elements
  - Existence of a viable automated segmentation algorithm producing non-trivial initial assignments
  - Availability of a distributed workforce that can be coordinated through a versioned annotation platform
  - Element identity is locally determinable from imaging contrast (boundaries are visible)
  failure_modes:
  - If automated segmentation produces degenerate initial assignments (e.g., all voxels in one segment),
    proofreading cannot recover element boundaries efficiently
  - If junction density is too high relative to imaging resolution, false-negative junctions dominate
    and connectivity graphs are systematically incomplete
  - If elements lack locally visible boundaries (e.g., continuous cytoplasmic sharing), local proofreading
    cannot disambiguate global identity
  - Single-instance limitation: the resulting graph represents one specimen and may not generalize to
      population-level variability
sources:
- id: PMC-11446842
  title: Neuronal wiring diagram of an adult brain
  url: https://doi.org/10.1038/s41586-024-07558-y
solves:
- P-neuronal-wiring-diagram-of-an-adult-brain
uses:
- serial-section-em-volume-imaging
- automated-voxel-segmentation
- distributed-community-proofreading
- versioned-annotation-platform
breaks_obstacle:
- whole-brain-scale-reconstruction-infeasibility
- automated-segmentation-orphan-fragments
- single-lab-proofreading-scaling-limit
depends_on: []
combines_with:
- PMC-3817409
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 51.51
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-08
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The FlyWire project reconstructed a complete wiring diagram of an adult *Drosophila melanogaster* brain containing 139,255 neurons and 54.5 million synapses, demonstrating that a whole-brain connectome is achievable through distributed community proofreading of serial-section electron microscopy data [s:006].
- **The Trick:** Rather than relying solely on automated segmentation, the team combined automatic neuron segmentation with a massive distributed human proofreading effort (~33 person-years) involving research groups worldwide and citizen scientists, then layered community-contributed annotations for cell types, neurotransmitter predictions, and synapse classifications onto a versioned, open-access platform (CAVE) [s:011][s:015][s:008].
- **Counterfactual:** Without the community proofreading pipeline, the automated segmentation alone would have left far more orphan segments—especially postsynaptic twigs—unresolved, and the resulting connectome would not have reached the 99.2% F1 accuracy by volume needed to qualify as a true connectome [s:013][s:014].

## 1. What Was the Problem?

Understanding how a brain processes sensory information and drives behaviour requires knowing global information flow at the scale of the entire brain, not just isolated regions [s:005]. The *Drosophila melanogaster* brain contains roughly 10⁵ neurons and 10⁸ synapses that enable seeing, smelling, hearing, walking, and flying [s:004]. Prior to FlyWire, the most complete reconstruction was the "hemibrain," containing about 20,000 uncropped neurons and 14 million synapses—a substantial but incomplete fraction of the full brain [s:006]. Efforts to construct wiring diagrams at the level of individual neurons and synapses had been controversial, largely owing to a lack of technologies capable of reconstructing such diagrams at scale [s:003]. The goal was to produce a complete, annotated, and accurate connectome of an entire adult brain that could serve as a foundational resource for circuit neuroscience.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was technological: scepticism about neuron-level wiring diagrams flourished because no technology existed that could reconstruct them at whole-brain scale [s:003]. Serial-section transmission electron microscopy provides sufficient resolution to reveal fine neuronal branches and synapses, but the volume of an entire adult fly brain (0.0175 mm³ of neuropil) contains approximately 130 million synapses at a density of 7.4 synapses per µm³—far denser than mammalian cortex [s:012][s:004]. Automated segmentation alone cannot resolve all neurons accurately; postsynaptic twigs in particular remain unattached without human proofreading, yielding only 44.7% postsynapse attachment rates [s:014]. The hemibrain, while pioneering, covered only a subset of the brain and missed critical regions like the suboesophageal zone (SEZ) and entire optic lobes [s:007]. Scaling proofreading to a whole brain required a fundamentally different organizational strategy—distributed, community-driven, and versioned.

## 3. What Solution Worked

The solution combined three pillars: (1) serial-section TEM image acquisition of an entire adult female fly brain previously released by Zheng et al. [s:011], (2) automated segmentation followed by a two-phase distributed proofreading effort—first by FlyWire Consortium research groups focused on neurons of interest, then by centralized teams at Princeton and Cambridge plus citizen scientists [s:011], and (3) a community annotation ecosystem providing cell-type classifications (over 8,400 distinct types), neurotransmitter predictions, and synapse classifications [s:008][s:002]. The resulting dataset achieved an average F1 score of 99.2% by volume relative to a second round of proofreading [s:013], with approximately 122 million presynapses (93.7%) attached to proofread segments [s:014]. All data products are available for download, programmatic access, and interactive browsing through the FlyWire platform [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Image acquisition and realignment:** Serial-section TEM images of an entire adult female fly brain were acquired and realigned, providing the raw volumetric data at sufficient resolution to resolve individual synapses [s:011].
2. **Automated segmentation:** All neurons in the images were automatically segmented computationally, creating initial segment assignments for every voxel [s:011].
3. **Distributed community proofreading:** A two-phase human proofreading effort corrected segmentation errors—first by specialized research groups, then by centralized teams and citizen scientists—consuming approximately 33 person-years of manual work [s:011][s:015].
4. **Synapse detection:** Chemical synapses were automatically detected as pairs of presynaptic and postsynaptic locations, yielding approximately 130 million synapses in the whole brain [s:012].
5. **Integration via CAVE:** The Connectome Annotation Versioning Engine (CAVE) combined proofread neuron segments with synapse predictions into a unified, versioned connectome dataset [s:012].
6. **Community annotation:** Cell types, neurotransmitter predictions, nerve assignments, and hemisphere classifications were contributed by consortium members and citizen scientists, creating a richly annotated resource [s:008][s:002].
7. **Validation through re-proofreading:** A second round of proofreading on 826 central brain neurons confirmed 99.2% F1 accuracy by volume, establishing the dataset's reliability [s:013].
8. **Analysis of connectivity:** Strong connections (≥5 synapses) were identified (2,700,513 connections between 134,181 neurons), and network properties like degree distributions, path lengths, and superclass-level graph structure were computed [s:036][s:038].

## 5. Concrete Walkthrough / Core Equation

The paper reports that the total number of synapses established by a neuron correlates much more strongly with its in-degree and out-degree (R = 0.93 and R = 0.94) than with its average connection strength (R = 0.25 and R = 0.30) [s:040]. This means neurons scale their *number of targets* far more than the *strength of individual connections*. We can verify this relationship algebraically with a toy example: if a neuron has degree *d* and average connection strength *s*, then total synapses *T = d × s*. If *d* varies over two orders of magnitude while *s* varies only slightly, then *T* is dominated by *d*. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy example: verify that T = d * s, and that variance(T) is dominated by variance(d)
# when d varies widely but s is nearly constant.
np.random.seed(42)
n_neurons = 1000

# Degree varies over ~2 orders of magnitude (log-uniform)
degree = np.exp(np.random.uniform(np.log(5), np.log(500), size=n_neurons))

# Average connection strength varies only slightly (narrow normal)
strength = np.random.normal(loc=8.0, scale=2.0, size=n_neurons)

# Total synapses
total_synapses = degree * strength

# Correlation of total synapses with degree vs. strength
corr_degree = np.corrcoef(total_synapses, degree)[0, 1]
corr_strength = np.corrcoef(total_synapses, strength)[0, 1]

# The paper reports R ~ 0.93-0.94 for degree, R ~ 0.25-0.30 for strength
# Our toy should reproduce the qualitative pattern: degree dominates
assert corr_degree > 0.9, f"Degree correlation too low: {corr_degree}"
assert corr_strength < 0.5, f"Strength correlation too high: {corr_strength}"
assert corr_degree > corr_strength, "Degree should dominate strength in explaining total synapses"
print(f"R(total, degree) = {corr_degree:.3f}, R(total, strength) = {corr_strength:.3f}")
```

## 6. Verification & Where It Breaks

The connectome's accuracy was verified through two independent methods: (1) comparison with light microscopic reconstructions of highly stereotyped neurons, and (2) a second round of proofreading on 826 central brain neurons, which yielded an average F1 score of 99.2% by volume [s:013]. Attachment rates were consistent between the two hemispheres and with the hemibrain dataset [s:014]. However, false negative synapses remain the dominant error type, and false positives also exist [s:014]. The dataset does not include electrical synapses—only chemical synapses are captured—because identification of electrical synapses awaits higher-resolution EM data [s:034]. Neurotransmitter predictions are accurate in aggregate but may be wrong for any given synapse, and the assumption of Dale's law (one neurotransmitter per neuron) is provisional since co-transmission is known to occur [s:042]. Additionally, postsynapse attachment is incomplete at 44.7%, meaning analyses should apply connection-strength thresholds (the paper uses ≥5 synapses) to avoid spurious results [s:014][s:036]. Finally, individual variability—especially in mushroom body neurons and between sexes—means this single-brain connectome is a representative but not universal template [s:009].
