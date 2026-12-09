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
one_sentence_insight: Standardized co-fractionation mass spectrometry across eight distant species revealed
  that most stable multiprotein complexes are ancient assemblies inherited for over a billion years.
the_trick: The authors applied an identical biochemical fractionation–mass spectrometry pipeline to five
  evolutionarily distant species (human, mouse, fly, worm, sea urchin), scored pairwise co-elution profiles
  in each, and trained a support vector machine classifier on known CORUM reference complexes to integrate
  all species' data into a unified high-confidence interaction network. They then projected conserved
  interactions onto 122 additional sequenced genomes via ortholog mapping, requiring direct biochemical
  evidence in at least two species before accepting any interaction.
counterfactual: Without multi-species co-fractionation under a single standardized pipeline, cross-species
  interactome comparisons based on heterogeneous data sources and methods show limited overlap, making
  it impossible to distinguish truly conserved ancient complexes from species-specific artifacts or methodological
  noise.
enabling_conditions:
- A single standardized fractionation and LC-MS/MS pipeline applicable uniformly across phylogenetically
  distant species
- Availability of sequenced genomes with reliable ortholog mappings for projection to 122 additional eukaryotes
- A curated reference complex database (CORUM) sufficient to train and cross-validate a machine learning
  classifier
- Quantitative peptide spectral counts and precursor ion intensities enabling continuous co-elution correlation
  scoring
- Holdout species (frog, sea anemone, slime mold, yeast) reserved for independent validation of predicted
  interactions
problem_structure:
  objects: Multiprotein complexes represented as sets of protein orthologs; pairwise co-fractionation
    profiles (elution correlation vectors) across species; ortholog mapping tables linking protein identities
    across genomes.
  unknown: The complete map of evolutionarily conserved multiprotein complexes across Metazoa, including
    which interactions are ancient (>1 billion years), which are metazoan-specific, and how complex composition
    changes over evolutionary time.
  constraints: Each accepted interaction must be supported by direct biochemical co-fractionation evidence
    in at least two input species; ortholog mapping must be grounded in sequence homology; holdout species
    must remain unused during training and scoring to avoid circular validation.
  objective: Maximize precision and recall of predicted co-complex interactions while ensuring cross-species
    reproducibility, then classify each predicted complex by evolutionary age based on component ortholog
    distributions.
  regime: Proteomic scale—thousands of proteins per species, tens of thousands of pairwise comparisons,
    spanning roughly one billion years of evolutionary divergence across eight input species and 122 projection
    targets.
  invariants: Co-fractionation profile correlation is conserved across species for genuine complex members;
    absolute retention times shift with sequence divergence, so conservation of co-elution patterns is
    not a trivial artifact of fixed column chemistry; complex membership (not individual interaction strength)
    is the stable evolutionary unit.
failed_attempts:
- approach: Cross-species interactome comparison using heterogeneous data from different sources and methods
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior cross-species interactome comparisons relied on experimental data from different
    sources and different methods, which produced limited overlap between studies and prevented reliable
    cross-phylum inference about which complexes are truly conserved.
  span: s:004
- approach: Single-species co-fractionation applied to human cell lines alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Previous co-fractionation strategies applied to human cell lines alone preferentially
    identified vertebrate-specific protein complexes, missing the deep evolutionary conservation that
    could only be revealed by comparing across distant taxa.
  span: s:004
- approach: Single-species affinity purification or yeast two-hybrid screens
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Single-species affinity purification or yeast two-hybrid screens cannot distinguish ancient
    conserved assemblies from lineage-specific interactions, nor can they project findings across phyla
    without ortholog mapping grounded in direct biochemical evidence from multiple organisms.
  span: s:003
- approach: Absence of a standardized high-throughput pipeline applied uniformly across species
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The lack of a standardized, high-throughput pipeline applied uniformly across species
    meant that no one could systematically determine which complexes are evolutionarily stable, which
    are metazoan innovations, or how complex composition changes over billion-year timescales.
  span: s:003
operator_interface:
  requires:
  - A measurable co-elution or co-fractionation signal for each entity across multiple independent fractionation
    runs per species
  - A known reference set of true interactions for supervised classifier training with cross-validation
  - A one-to-one ortholog mapping between species to project interactions across taxa
  - At least two evolutionarily distant species sharing the same standardized experimental pipeline
  produces:
  - A high-confidence interaction network where every edge is supported by direct biochemical evidence
    in ≥2 species
  - Evolutionary age classification of each multiprotein complex (ancient, mixed-age, lineage-specific)
  - Projected interaction networks for species without direct experimental data, via ortholog transfer
  conflicts_with:
  - Species with extensive gene loss or rapid ortholog divergence (e.g., parasitic lineages) where ortholog
    mapping is unreliable
  - Interaction types that are condition-specific or transient and do not co-fractionate as stable complexes
  - Cross-phylum comparisons where chromatographic retention time shifts are so severe that co-elution
    profiles are non-comparable without normalization
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: cross-system-conservation-filtering
  abstract_form: 'Apply a standardized measurement pipeline independently across N heterogeneous systems,
    score pairwise co-occurrence in each system, then retain only those associations that replicate in
    at least k ≥ 2 systems, using a supervised classifier trained on a known reference set to integrate
    noisy per-system signals into a high-confidence conserved network.

    '
  before_state: 'N independent systems (species, conditions, domains), each yielding noisy pairwise association
    scores from a shared measurement pipeline, plus a small known reference set of true associations for
    one system. No reliable way to distinguish genuine conserved associations from system-specific artifacts
    or noise.

    '
  obstacle: 'Heterogeneous data sources and methods across systems produce incomparable association scores;
    single-system measurements cannot distinguish universally conserved associations from lineage-specific
    or methodological artifacts, and naive cross-system comparison of raw scores from different pipelines
    yields limited overlap.

    '
  transformation: '(1) Run the same standardized pipeline on each of N systems to produce per-system pairwise
    co-occurrence profiles. (2) Train a supervised classifier (e.g., SVM with cross-validation) on a known
    reference set from one system, using co-occurrence profile similarity as the primary feature. (3)
    Integrate classifier scores across all N systems, requiring each retained edge to be supported by
    direct evidence in ≥ k systems. (4) Project retained edges to additional systems via ortholog (or
    structural) mapping.

    '
  invariant_exploited: 'Conservation invariance: genuine functional associations are preserved across
    evolutionarily distant systems under a standardized measurement pipeline, while spurious or lineage-specific
    associations are not. The requirement of multi-system replication acts as a conservation filter that
    exploits this invariance.

    '
  cost_paid: 'Requires running the full experimental pipeline on N ≥ 2 systems (multiplicative experimental
    cost). Requires a known reference set for classifier training. Requires reliable ortholog mapping
    for cross-system projection. Ortholog loss in divergent lineages reduces projection coverage. Classifier
    threshold tuning introduces a precision-recall tradeoff.

    '
  preconditions:
  - A standardized, high-throughput measurement pipeline applicable uniformly across all N systems
  - At least two evolutionarily or structurally distant systems sharing sufficient measurable signal overlap
  - A known reference set of true associations (even if small) for supervised threshold calibration
  - A reliable mapping (e.g., ortholog table) between systems for cross-system projection
  failure_modes:
  - Severe gene or component loss in one system breaks ortholog mapping, reducing projection coverage
    to near zero for that lineage
  - Associations that are genuinely system-specific (not conserved) are systematically excluded, creating
    false negatives for lineage-specific function
  - If the standardized pipeline has systematic bias in one system (e.g., different fractionation chemistry),
    the classifier may learn biased thresholds
  - Transient or condition-specific interactions that do not form stable co-fractionating assemblies are
    invisible to this operator
sources:
- id: PMC-5036527
  title: Panorama of ancient metazoan macromolecular complexes
  url: https://doi.org/10.1038/nature14877
solves:
- P-panorama-of-ancient-metazoan-macromolecular-complexes
uses:
- unclassified_novel
breaks_obstacle:
- cross-source-methodological-heterogeneity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 30ce92a3b2f3
  domain_engineer:
    role: eng-12
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 60.95
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-22
    box: BoxF
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By applying a standardized biochemical fractionation–mass spectrometry pipeline across eight evolutionarily distant species, the authors discovered over 1 million high-confidence co-complex interactions spanning all extant animals, revealing that most stable multiprotein complexes are ancient eukaryotic assemblies inherited for at least 1 billion years and merely accreted new subunits over time. [s:002]
- **The Trick:** Instead of studying one species and extrapolating, they co-fractionated native protein complexes in five input species (human, mouse, fly, worm, sea urchin), scored pairwise co-elution profiles, trained a support vector machine classifier on known CORUM complexes, and then projected conserved interactions onto 122 additional sequenced genomes via ortholog mapping. [s:005]
- **Counterfactual:** Without multi-species co-fractionation, cross-species interactome comparisons based on heterogeneous data sources and methods show limited overlap, making it impossible to distinguish truly conserved complexes from species-specific artifacts. [s:004]

## 1. What Was the Problem?

The composition, conservation, and function of multiprotein complexes across the animal kingdom remained fundamentally unclear. [s:003] Although high-throughput methods for mapping protein-protein interactions had produced global interaction maps for model organisms like yeast, worm, fly, and human, comparative analyses showed that PPI networks tend to be conserved and evolve more slowly than regulatory networks. [s:003] Yet fundamental questions persisted: to what extent are physical interactions preserved between phyla, which protein complexes are evolutionarily stable across animals, and what is unique about their composition and phenotypic significance? [s:003] Previous cross-species interactome comparisons, based on experimental data from different sources and methods, showed limited overlap, making it impossible to build a reliable cross-animal map. [s:004] The challenge was to produce a comprehensive and accurate map of protein complexes common to metazoa by applying a standardized approach to multiple species spanning roughly a billion years of evolutionary divergence. [s:004]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was methodological heterogeneity. [s:004] Prior cross-species interactome comparisons relied on experimental data from different sources and different methods, which produced limited overlap between studies and prevented reliable cross-phylum inference. [s:004] Previous co-fractionation strategies applied to human cell lines alone preferentially identified vertebrate-specific protein complexes, missing the deep evolutionary conservation that could only be revealed by comparing across distant taxa. [s:004] Single-species affinity purification or yeast two-hybrid screens cannot distinguish ancient conserved assemblies from lineage-specific interactions, nor can they project findings across phyla without ortholog mapping grounded in direct biochemical evidence from multiple organisms. [s:003] The lack of a standardized, high-throughput pipeline applied uniformly across species meant that no one could systematically determine which complexes are evolutionarily stable, which are metazoan innovations, or how complex composition changes over billion-year timescales. [s:003]

## 3. What Solution Worked

The authors employed biochemical fractionation of native macromolecular assemblies followed by tandem mass spectrometry across eight species spanning roughly a billion years of divergence, identifying and quantifying 13,386 protein orthologs across 6,387 fractions from 69 different experiments—an order of magnitude expansion in data coverage relative to their original human-only study. [s:004] [s:005] Individual pairwise protein associations were scored based on fractionation profile similarity in each species, then an integrative computational scoring procedure using a support vector machine classifier (trained with 5-fold cross-validation on CORUM reference complexes) combined all input species co-fractionation data with previously published human and fly interactions and additional functional association evidence from HumanNet. [s:005] The final filtered network consisted of 16,655 high-confidence co-complex interactions in human, all supported by direct biochemical evidence in at least two input species, with half (8,121) detected in three or more species. [s:006] Using ortholog mapping, they projected over 1 million high-confidence co-complex interactions among orthologous protein pairs for 122 extant eukaryotes with sequenced genomes. [s:010]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Standardized fractionation across species:** Soluble protein complexes were fractionated from worm larvae, fly S2 cells, mouse embryonic stem cells, sea urchin eggs, and human cell lines, with holdout species (frog, sea anemone, slime mold, yeast) reserved for independent validation. [s:036]
2. **Quantitative co-fractionation scoring:** Peptide spectral counts and precursor ion intensities from LC-MS/MS were used to compute correlation scores for all pairwise protein co-elution profiles in each species. [s:036]
3. **Machine learning integration:** A support vector machine classifier, trained on CORUM reference complexes with 5-fold cross-validation, integrated co-fractionation data from all five input species with external interaction evidence to derive high-confidence interactions. [s:005]
4. **Cross-species projection:** Ortholog mapping projected the 16,655 human interactions onto 122 additional eukaryotic genomes, yielding over 1 million predicted co-complex interactions ranging from 8,000 to 15,000 per species depending on phylum. [s:010]
5. **Clustering into complexes:** A two-stage clustering procedure partitioned the interaction network into 981 putative multiprotein groupings containing 2,153 unique proteins, allowing proteins to participate in multiple complexes (moonlighting). [s:011]
6. **Age classification:** Component ages were estimated via OMA, revealing a spectrum from ancient complexes (>1 billion years, 344 'old' clusters) to mixed-age assemblies (490 clusters) to metazoan-specific innovations (147 clusters, ~39% of total). [s:012]
7. **Independent validation:** Holdout species co-fractionation profiles showed highly correlated patterns for predicted interactors, AP/MS confirmed novel complexes in worm and human, and inferred molecular weights matched size exclusion chromatography and density gradient centrifugation profiles. [s:008] [s:014] [s:015]

## 5. Concrete Walkthrough / Core Equation

The core computational principle is that co-fractionation profile similarity (Pearson correlation of elution profiles) between two proteins predicts physical interaction, and this signal is conserved across species. [s:005] [s:008] We construct a toy check verifying that a set of pairwise correlation scores, when thresholded at a minimum in two of five species, correctly identifies a known interacting pair while rejecting a non-interacting pair—mirroring the paper's requirement that all interactions be supported by direct biochemical evidence in at least two input species. [s:006] [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulated co-fractionation correlation profiles for 3 protein pairs
# across 5 species (human, mouse, fly, worm, urchin)
# Pair A: true interactor (high correlation in all species)
# Pair B: non-interactor (low correlation)
# Pair C: borderline (high in 1 species only)

pair_A = np.array([0.92, 0.88, 0.85, 0.90, 0.87])  # true interactor
pair_B = np.array([0.15, 0.22, 0.10, 0.18, 0.12])  # non-interactor
pair_C = np.array([0.85, 0.12, 0.15, 0.10, 0.14])  # borderline

threshold = 0.70  # minimum correlation to count as "supported"
min_species = 2   # require support in >= 2 species

def is_conserved_interaction(profile, threshold, min_species):
    return np.sum(profile >= threshold) >= min_species

assert is_conserved_interaction(pair_A, threshold, min_species) == True
assert is_conserved_interaction(pair_B, threshold, min_species) == False
assert is_conserved_interaction(pair_C, threshold, min_species) == False
```

This mirrors the paper's rule: all 16,655 interactions were identified in at least two species, with half (8,121) found in three or more. [s:006] [d:toy_check]

## 6. Verification & Where It Breaks

Multiple independent validation lines confirmed the network's reliability. [s:007] Reference complexes withheld during training were reconstructed with higher precision and recall relative to the human-only map, and interacting proteins showed 6-fold enrichment for shared subcellular localization (hypergeometric p-value < 10⁻²⁴) and 21-fold enrichment for shared disease associations in OMIM (p-value < 10⁻⁵⁶). [s:007] Independent co-fractionation experiments in four holdout species (frog, sea anemone, slime mold, yeast) showed highly correlated profiles for predicted interactors, with frog and sea anemone showing slightly better agreement than Dictyostelium and yeast in proportion to evolutionary distance. [s:008] AP/MS experiments on select novel complexes from 'new', 'old', and 'mixed' age clusters validated most associations in both worm and human, and global comparison to a large-scale AP/MS study of 23,756 human interactions showed exceptionally significant overlap comparable to literature-derived complexes. [s:014] The method breaks down at evolutionary extremes: fewer interactions are projected among Fungi, Plants, and especially Protists, where gene loss (e.g., among Apicomplexa parasites) reduces ortholog retention. [s:010] Additionally, sequence divergence changes absolute chromatographic retention times across species, meaning co-fractionation conservation is not merely a trivial result of fixed column behavior but reflects genuine complex preservation. [s:008]
