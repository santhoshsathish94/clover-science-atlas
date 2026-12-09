---
schema_version: '2.1'
id: PMC-5036527
kind: solved_problem
title: Panorama of ancient metazoan macromolecular complexes
year: 2015
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 35f430dec1ca2a8db5d053b26bbcd795f2174aaac693bb20c713711467b1e1a0
one_sentence_insight: Standardized co-fractionation mass spectrometry across eight metazoan species revealed
  that most stable protein complexes predate multicellularity by over a billion years.
the_trick: The team applied an identical biochemical fractionation and LC-MS/MS pipeline to eight phylogenetically
  diverse species, generating a uniform quantitative dataset of 13,386 orthologs across 6,387 fractions.
  They then trained a support vector machine classifier on co-fractionation correlation scores from five
  input species, requiring high pairwise co-elution in at least two species to define a conserved interaction,
  which filtered out species-specific noise while preserving ancient conserved assemblies.
counterfactual: Without standardized fractionation across multiple phyla, cross-species interactome comparisons
  relied on heterogeneous data sources with limited overlap, making it impossible to distinguish ancient
  housekeeping complexes from transient or tissue-specific interactions. The resulting map would have
  been biased toward vertebrate-specific assemblies, missing the deep evolutionary conservation signal
  entirely.
enabling_conditions:
- Standardized biochemical fractionation protocol applied uniformly across all species
- Quantitative mass spectrometry (peptide spectral counts and precursor ion intensities) providing comparable
  measurements
- Ortholog mapping to a common human reference enabling cross-species correlation
- Machine learning classifier (SVM) integrating co-fractionation scores with external evidence (HumanNet,
  CORUM)
- Multi-species conservation threshold (k≥2 of 5) filtering spurious single-species interactions
- Holdout species (frog, sea anemone, slime mold, yeast) available for independent validation
problem_structure:
  objects: Multiprotein complexes represented as nodes in a weighted interaction graph, where each node
    is a protein ortholog and each edge encodes a co-fractionation correlation score measured across N
    species via LC-MS/MS in M fractions.
  unknown: The set of high-confidence, evolutionarily conserved protein-protein co-complex interactions
    shared across metazoa, and the partitioning of these interactions into discrete multiprotein groupings
    (complexes) of varying phylogenetic age.
  constraints: Interactions must be supported by direct biochemical co-fractionation evidence in at least
    two of five input species; ortholog mapping must be unambiguous; co-fractionation profiles must be
    comparable across species despite different sample types (eggs, cell lines, larvae).
  objective: Maximize precision and recall of conserved interaction predictions while partitioning the
    network into functionally coherent, non-redundant multiprotein groupings that reflect true physical
    complexes.
  regime: Large-scale proteomic regime with ~13,000 orthologs, ~6,400 fractions, and ~69 experiments spanning
    ~1 billion years of evolutionary divergence across eight metazoan species.
  invariants: Ancient housekeeping complexes (metabolism, ribosome, proteasome) are conserved across all
    species; metazoan-specific complexes (cell adhesion, differentiation) appear only in closer phylogenetic
    clusters; co-fractionation profile similarity correlates inversely with evolutionary distance.
failed_attempts:
- approach: Cross-species interactome comparison using heterogeneous data from different sources and methods
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Previous attempts relied on experimental data from different sources and methods, which
    resulted in limited overlap between studies and an incomplete picture of the protein interaction landscape,
    making it impossible to determine whether a specific protein association was a fundamental eukaryotic
    feature or a metazoan innovation.
  span: s:004
- approach: Co-fractionation applied to human cell lines alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Applying co-fractionation strategies to human cell lines alone preferentially identified
    vertebrate-specific protein complexes, missing the broader evolutionary context needed to distinguish
    ancient conserved assemblies from lineage-specific innovations.
  span: s:004
- approach: Comparing regulatory networks across species to infer physical interaction conservation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Regulatory networks evolve faster than physical interaction networks, and function retention
    does not always mirror physical conservation, so regulatory network comparisons could not reliably
    identify which protein complexes are evolutionarily stable across animals.
  span: s:003
operator_interface:
  requires:
  - A standardized measurement protocol applied uniformly across N >= 2 independent systems spanning sufficient
    diversity
  - A shared reference coordinate system (e.g., ortholog mapping) to align heterogeneous entity sets across
    systems
  - A labeled or annotated training set of known positive interactions in at least one system to calibrate
    the classifier
  - A minimum conservation threshold k >= 2 specified a priori for cross-system validity
  produces:
  - A high-confidence interaction network where every edge is supported by direct evidence in at least
    k independent systems
  - A partitioned set of functional modules (possibly overlapping) annotated with phylogenetic age estimates
  - '{''Holdout-validated generalization'': ''predicted edges in unseen systems show correlated profiles
    proportional to evolutionary distance''}'
  conflicts_with:
  - Systems too evolutionarily distant from input systems for ortholog mapping to succeed (e.g., deep-branching
    clades with high gene loss)
  - Cases where co-measurement signal does not imply stable physical association (transient or indirect
    co-occurrence)
  - Input systems with insufficient measurement depth or non-standardized protocols that break the uniform-fractionation
    precondition
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the problem of identifying evolutionarily conserved interaction networks
    across heterogeneous biological systems to a standardized co-measurement + multi-system conservation-threshold
    problem, unifying N distinct experimental contexts into a single SVM-scored interaction graph.
  abstract_form: 'Apply a uniform measurement protocol across N independent systems, map entities to a
    shared reference frame, train a classifier on annotated positives from one system, then require a
    candidate interaction to pass a co-measurement threshold in at least k >= 2 systems to be accepted
    as conserved.

    '
  before_state: 'N independent systems each with their own heterogeneous measurement protocols, producing
    incomparable interaction datasets with no shared coordinate system, making cross-system conservation
    undetectable.

    '
  obstacle: 'Heterogeneous measurement protocols across systems produce non-overlapping interaction datasets;
    without a unified reference frame and a standardized protocol, there is no principled way to distinguish
    ancient conserved interactions from lineage-specific or methodological artifacts.

    '
  transformation: '(1) Standardize the measurement protocol uniformly across all N systems. (2) Map entities
    to a shared reference coordinate system via ortholog alignment. (3) Compute pairwise co-measurement
    correlation scores per system. (4) Train a classifier (SVM) on annotated positives in one system,
    integrating external evidence. (5) Accept an interaction only if its co-measurement score exceeds
    threshold in at least k of N systems. (6) Partition the accepted interaction graph via overlapping
    clustering into functional modules.

    '
  invariant_exploited: 'Evolutionary conservation of stable physical associations: if a molecular association
    is functionally fundamental, its co-measurement profile should be reproducible across phylogenetically
    distant systems, providing a cross-system invariant that filters out system-specific noise and artifacts.

    '
  cost_paid: 'Requires N independent standardized experiments (high experimental cost); ortholog mapping
    loses entities without clear orthologs; the k-out-of-N threshold is a heuristic cutoff that may exclude
    genuinely conserved but sparsely detected interactions; SVM training requires a labeled reference
    set whose biases propagate to all systems.

    '
  preconditions:
  - A measurement protocol that can be standardized and applied uniformly across all N systems
  - A shared reference coordinate system (ortholog mapping) exists for entity alignment across systems
  - At least one system has a sufficiently annotated set of known positive interactions for classifier
    calibration
  - The systems span enough phylogenetic or contextual diversity to meaningfully test conservation
  - The measured signal (co-measurement profile) is assumed to reflect stable physical association rather
    than transient co-occurrence
  failure_modes:
  - Systems too evolutionarily distant for reliable ortholog mapping, causing entity loss and false negatives
  - Co-measurement signal reflects transient or indirect association rather than stable complex membership,
    inflating false positives
  - The k-out-of-N threshold is too strict for deeply divergent systems where gene loss has removed many
    orthologs, or too lenient for closely related systems where shared artifacts pass trivially
  - Classifier trained on one system's annotation biases propagate to all systems, systematically favoring
    well-studied subnetworks
  - Overlapping clustering may misassign "moonlighting" entities that participate in multiple distinct
    functional modules
sources:
- id: PMC-5036527
  title: Panorama of ancient metazoan macromolecular complexes
  url: https://doi.org/10.1038/nature14877
solves:
- P-panorama-of-ancient-metazoan-macromolecular-complexes
uses:
- standardized-fractionation-and-quantitative-detection
- cross-species-ortholog-mapping
- svm-based-integrative-scoring
- multi-species-conservation-thresholding
- two-stage-overlapping-clustering
breaks_obstacle:
- heterogeneous-data-source-incomparability
- single-species-biased-interactome-mapping
- inability-to-distinguish-ancient-from-lineage-specific-interactions
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: '151989329825'
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 61.55
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By combining extensive biochemical fractionation with quantitative mass spectrometry across diverse metazoan models, researchers generated a draft conservation map of over 1 million putative high-confidence co-complex interactions, revealing a spectrum of conservation ranging from ancient eukaryal assemblies serving cellular housekeeping roles for at least 1 billion years to rarer metazoan innovations linked to multicellularity [s:002].
- **The Trick:** The team employed an integrative computational scoring procedure using a support vector machine classifier trained on co-fractionation data from five input species (human, mouse, sea urchin, fly, and worm) combined with external evidence, requiring high pairwise protein co-fractionation in at least two of the five input species to define conserved interactions [s:005].
- **Counterfactual:** Without this multi-species standardized fractionation approach, previous cross-species interactome comparisons based on experimental data from different sources and methods showed limited overlap, failing to produce a comprehensive and accurate map of protein complexes common to metazoa [s:004].

## 1. What Was the Problem?
The prevalence and composition of multiprotein complexes across the animal kingdom were unclear, making it difficult to understand conserved biological processes [s:002]. While high-throughput methods had generated global molecular interaction maps for model organisms like *E. coli*, yeast, worm, fly, and humans, fundamental questions remained regarding the extent to which physical interactions are preserved between phyla and which protein complexes are evolutionarily stable across animals [s:003]. Previous attempts to map these networks relied on experimental data from different sources and methods, which resulted in limited overlap and an incomplete picture of the protein interaction landscape [s:004]. The challenge was to produce a comprehensive and accurate map of protein complexes common to metazoa by applying a standardized approach to multiple species spanning roughly a billion years of evolutionary divergence [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous cross-species interactome comparisons were bottlenecked by the use of heterogeneous data sources and methods, leading to limited overlap between studies [s:004]. While protein-protein interaction networks for single organisms were established, comparing them across phyla was difficult because regulatory networks evolve faster than physical interaction networks, and function retention does not always mirror physical conservation [s:003]. The application of co-fractionation strategies to human cell lines alone preferentially identified vertebrate-specific protein complexes, missing the broader evolutionary context [s:004]. Without a standardized biochemical fractionation method applied across diverse species, it was impossible to determine if a specific protein association was a fundamental eukaryotic feature or a metazoan innovation [s:004]. The lack of a unified dataset covering diverse evolutionary branches prevented the identification of ancient complexes that serve cellular housekeeping roles versus new complexes linked to multicellularity [s:002].

## 3. What Solution Worked
The solution involved employing biochemical fractionation of native macromolecular assemblies followed by tandem mass spectrometry across eight diverse species, including *C. elegans*, *Drosophila melanogaster*, *Mus musculus*, *Strongylocentrotus purpuratus*, and *Homo sapiens* [s:004]. The researchers identified and quantified 13,386 protein orthologs across 6,387 fractions obtained from 69 different experiments, representing an order of magnitude expansion in data coverage [s:005]. They used an integrative computational scoring procedure with a support vector machine learning classifier to derive conserved interactions, defined as high pair-wise protein co-fractionation in at least two of the five input species [s:005]. This process resulted in a final filtered interaction network consisting of 16,655 high-confidence co-complex interactions in human, all supported by direct biochemical evidence in at least two input species [s:006]. To systematically define functional modules, they partitioned the interaction network using a two-stage clustering procedure that allowed proteins to participate in multiple complexes, identifying 981 putative multiprotein groupings [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Standardized Fractionation:** The team fractionated soluble protein complexes from various species (worm larvae, fly S2 cells, mouse ES cells, sea urchin eggs, human cell lines) and analyzed them via LC-MS/MS to measure peptide spectral counts and precursor ion intensities [s:036].
2. **Ortholog Mapping & Scoring:** Protein orthologs were mapped to human references, and correlation scores of co-eluting protein pairs were calculated for each species to measure fractionation profile similarity [s:036].
3. **Machine Learning Integration:** A support vector machine classifier was trained using 5-fold cross-validation on correlation scores from conserved reference annotated protein complexes (CORUM), combining input species data with external evidence like HumanNet [s:005].
4. **Conserved Interaction Definition:** High-confidence interactions were derived by requiring high pair-wise protein co-fractionation in at least two of the five input species, ensuring cross-species validity [s:005].
5. **Clustering for Complexes:** The interaction network was partitioned using a two-stage clustering procedure, allowing for "moonlighting" proteins, which yielded 981 distinct multiprotein groupings ranging from ancient to metazoan-specific ages [s:011].
6. **Validation via Holdouts:** The reliability was verified by examining co-fractionation profiles in four holdout species (frog, sea anemone, slime mold, yeast), where predicted interactors showed highly correlated profiles comparable to input species [s:008].
7. **Physical Verification:** Selected novel complexes were validated using affinity purification-mass spectrometry (AP/MS) in worm and human, confirming associations like the Commander complex and BUB3-ZNF207 interaction [s:014].
8. **Functional Analysis:** The study linked ancient complexes to core cellular processes like metabolism and metazoan-specific complexes to cell adhesion and differentiation, confirming functional significance through knockdown experiments in *C. elegans* and frog models [s:013].

## 5. Concrete Walkthrough / Core Equation
The core logic of the "conserved interaction" definition relies on the intersection of evidence from multiple species. If we model the requirement that an interaction must be supported in at least $k$ species out of $N$ total input species, we can verify the specific constraint used in the paper ($k=2$ out of $N=5$) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def verify_conservation_logic(evidence_matrix, k_required=2):
    """
    Verifies if a protein pair meets the conservation threshold.
    evidence_matrix: 2D array where rows are species, cols are evidence (1=present, 0=absent).
    k_required: Minimum number of species supporting the interaction.
    """
    support_count = np.sum(evidence_matrix)
    is_conserved = support_count >= k_required
    return is_conserved, support_count

# Case A: Interaction found in Human, Mouse, and Fly (3 species) -> PASS (3 >= 2)
evidence_case_a = np.array([[1], [1], [0], [1], [0]])

# Case B: Interaction found only in Human and Worm (2 species) -> PASS (2 >= 2)
evidence_case_b = np.array([[1], [0], [0], [0], [1]])

# Case C: Interaction found only in Human (1 species) -> FAIL (1 < 2)
evidence_case_c = np.array([[1], [0], [0], [0], [0]])

pass_a, count_a = verify_conservation_logic(evidence_case_a, k_required=2)
pass_b, count_b = verify_conservation_logic(evidence_case_b, k_required=2)
pass_c, count_c = verify_conservation_logic(evidence_case_c, k_required=2)

assert pass_a == True, "Case A (3 species) should be conserved"
assert pass_b == True, "Case B (2 species) should be conserved"
assert pass_c == False, "Case C (1 species) should NOT be conserved"
assert count_a == 3
assert count_b == 2
assert count_c == 1
```
[d:toy_check]

## 6. Verification & Where It Breaks
The network's quality was verified by reconstructing reference complexes withheld during training with higher precision and recall relative to the human-only map [s:007]. The interacting proteins showed 6-fold enrichment for shared subcellular localization and 21-fold enrichment for shared disease associations in OMIM [s:007]. Independent verification in holdout species (frog, sea anemone, slime mold, yeast) showed that predicted interactors had highly correlated co-fractionation profiles, with frog and sea anemone showing better agreement than slime mold and yeast, proportional to evolutionary distance [s:008]. However, the study notes that the relative paucity of co-complex conservation in Fungi, Plants, and especially Protists likely reflects inherent clade diversity and gene loss, particularly in parasite genomes [s:010]. Additionally, while the method identifies stable complexes, the "moonlighting" nature of proteins requires complex clustering algorithms to resolve correctly, and the majority of conserved co-complex interactions are novel, with less than 1/3 curated in CORUM, STRING and GeneMania databases [s:010].
