---
schema_version: '2.1'
id: PMC-5531611
kind: solved_problem
title: Architecture of the human interactome defines protein communities and disease networks
year: 2017
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 40d0edb44c0d985ee736070ccb06abecd88201dd1a70382b5a8c96b36de8fe41
raw_observation:
  what_was_getting_in_the_way: Prior large-scale efforts — yeast two-hybrid binary interaction mapping
    and mass-spectrometry correlation profiling — had delineated interaction partners and co-complexes
    for only a fraction of the human proteome, leaving most of the ~20,000 protein-coding genes without
    a map of how they assemble into functional modules [s:003].
  what_changed: The authors built a high-throughput AP-MS pipeline targeting up to 500 human ORFs per
    month from the ORFeome v8.1, expressed as C-terminally HA-FLAG-tagged lentiviral constructs in HEK293T
    cells, and scored every bait-prey pair with CompPASS-Plus, a naïve Bayes classifier that uses abundance,
    detection frequency, reproducibility of peptide spectral matches, and other features across thousands
    of parallel experiments [s:004].
  what_moved: The aggregate BioPlex 2.0 network contains 56,553 candidate interactions, of which >29,000
    are previously unknown co-associations, covering >25% of protein-coding genes as baits, with mean
    interactions per protein rising to 5.2 and 45% of represented CORUM complexes showing 100% co-complex
    coverage (versus only 33% in BioPlex 1.0) [s:004][s:005].
one_sentence_insight: Scale plus a rigorous statistical false-positive filter converts a sparse, noisy
  interaction list into a dense network where protein communities, subcellular localizations, domain-pair
  associations, and disease-gene clusters become directly readable from graph topology alone.
the_trick: Run every bait through the same standardized pipeline and let CompPASS-Plus learn, from the
  full dataset of thousands of experiments, what a real interaction looks like versus background — then
  apply unsupervised Markov clustering to the resulting graph to discover communities without any prior
  annotation [s:004][s:027]. The naïve Bayes classifier pools evidence across all parallel experiments
  so that each individual experiment's noise is diluted by the collective signal, turning raw spectral
  counts into calibrated interaction scores.
counterfactual: Without the naïve Bayes scoring step, the raw spectral-count data from 5,891 experiments
  would be dominated by false positives, and the community structure — 1,320 clusters with 286 topologies
  — would be indistinguishable from noise, making guilt-by-association annotation of uncharacterized proteins
  impossible [s:004][s:009][s:008].
enabling_conditions:
- High-throughput standardized AP-MS pipeline processing up to 500 ORFs per month with consistent C-terminal
  HA-FLAG tagging via ORFeome v8.1 lentiviral constructs in HEK293T cells [s:004]
- CompPASS-Plus naïve Bayes classifier that learns real-vs-background interaction profiles from thousands
  of parallel experiments, using abundance Z-scores, normalized within-dataset scores, PSM counts, entropy
  scoring, and detection frequency [s:020]
- Aggregate network density sufficient for unsupervised community detection — 56,553 interactions covering
  >25% of protein-coding genes, enabling Markov clustering into 1,320 communities [s:004][s:027]
- Integration of BioPlex 1.0 reanalyzed experiments (2,594) with new experiments (3,297) to maximize coverage
  and cross-validate community structure [s:004]
- External validation resources — CORUM complex database, DisGeNET disease annotations, and Human Protein
  Atlas antibody data — available for benchmarking predictions [s:005][s:011][s:006]
problem_structure:
  objects: A bipartite graph of bait proteins (ORFs expressed as tagged constructs) and prey proteins
    (co-purified candidates detected by mass spectrometry), where each bait-prey edge carries a spectral-count
    vector across replicate experiments.
  unknown: The true set of physical protein-protein co-associations (which bait-prey pairs are real interactions
    versus background contaminants), and the higher-order community structure (which groups of proteins
    co-assemble into functional modules) latent in the noisy interaction data.
  constraints: Each experiment observes only a stochastic subset of true interactions due to finite sampling
    depth, detergent sensitivity, and expression-level variation; false positives from nonspecific binding
    and LC carry-over contaminate raw spectral counts; the network is observed in a single cell line (HEK293T)
    and cannot capture tissue-specific or condition-specific interactions [s:014][s:012].
  objective: Maximize the density and accuracy of the interaction network (minimize false positives while
    retaining true positives) so that unsupervised community detection reveals biologically meaningful
    protein complexes, and guilt-by-association predictions of localization and function become statistically
    reliable.
  regime: Thousands of parallel AP-MS experiments on a single cell line, each covering ~20 precursors
    per MS run, aggregated into a network of ~56,000 interactions across ~5,000 baits — a regime where
    per-experiment signal-to-noise is low but aggregate statistical power is high.
  invariants: Known CORUM complex memberships are invariant ground-truth anchors; subcellular localization
    of well-characterized proteins is fixed; the physical proteome architecture (which proteins truly
    co-assemble) does not change between experiments, only the observability of those interactions does.
failed_attempts:
- approach: Yeast two-hybrid binary interaction mapping
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The yeast two-hybrid approach captures only binary pairwise interactions and misses co-complex
    membership entirely, making it fundamentally unable to represent the multi-protein assemblies that
    constitute most of the proteome's functional architecture [s:003].
  span: s:003
- approach: Mass-spectrometry-based correlation profiling at metazoan scale
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Earlier correlation-profiling methods lacked the throughput to systematically target
    a large fraction of the proteome, leaving the interaction space too sparse to reveal community structure,
    disease-gene clustering, or reliable guilt-by-association annotations [s:003][s:004].
  span: s:003
- approach: BioPlex 1.0 (first-generation AP-MS network)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: BioPlex 1.0 covered far fewer baits and produced sparser networks where only 33% of represented
    CORUM complexes achieved >90% co-complex coverage, and many communities were more sparsely defined
    than they should be, limiting downstream community detection and annotation [s:005][s:009].
  span: s:005
operator_interface:
  requires:
  - A large set of parallel experiments each probing one element of a searchable universe against a shared
    background
  - A standardized pipeline applied uniformly across all experiments to ensure comparability of raw signals
  - A known or estimable background interaction probability for statistical calibration
  - A curated reference set of known ground-truth associations for classifier benchmarking
  produces:
  - A dense weighted interaction graph where edge confidence is calibrated by a learned probabilistic
    score
  - Discovered communities (clusters) whose topology is validated against known reference complexes
  - Predicted annotations for uncharacterized elements via graph-proximity transfer
  conflicts_with:
  - When the searchable universe is too small relative to background noise, the learned classifier cannot
    distinguish signal from contamination
  - When the assay conditions (e.g., detergent, cell type) systematically exclude certain element classes,
    those classes are invisible regardless of scoring rigor
  - When the clustering inflation parameter is poorly calibrated, community granularity is either over-fragmented
    or over-merged
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A standardized high-throughput parallel probing pipeline combined with a data-driven
    probabilistic classifier that learns the signal-vs-background boundary from the full corpus of experiments,
    converting a sparse noisy candidate list into a dense calibrated interaction graph whose topology
    reveals community structure without prior annotation.

    '
  before_state: 'A searchable universe of ~20,000 elements with only a small fraction mapped into functional
    modules; raw interaction candidates from parallel experiments are dominated by false positives with
    no principled way to distinguish true associations from background contamination.

    '
  obstacle: 'Scale-plus-noise wall: high-throughput assays generate thousands of candidate pairs per experiment,
    but the signal-to-background ratio is too low for any single experiment to yield a reliable interaction
    map, and prior lower-throughput methods covered too few elements to reach the density needed for community
    detection.

    '
  transformation: '(1) Express every element uniformly through a standardized tagged construct in a single
    cell system, processing hundreds per month in randomized order to eliminate batch artifacts. (2) Score
    every candidate pair with a naïve Bayes classifier trained on the full dataset of thousands of parallel
    experiments, using abundance Z-scores, detection frequency, reproducibility, and entropy features
    to learn the empirical signal-vs-background boundary. (3) Apply unsupervised Markov clustering (inflation
    = 2.0) to the resulting dense graph to discover communities without any prior annotation.

    '
  invariant_exploited: 'The statistical invariance of background contamination across thousands of parallel
    experiments: true interactions recur with characteristic abundance and reproducibility profiles, while
    non-specific binders follow a learnable background distribution, enabling a calibrated probabilistic
    filter that improves with corpus size.

    '
  cost_paid: 'Massive experimental throughput (5,891 experiments), single-cell-line limitation (HEK293T)
    that misses tissue-specific or condition-specific interactions, detergent sensitivity that excludes
    certain element classes (e.g., membrane proteins, digitonin-dependent complexes), and a clustering
    inflation parameter whose value determines community granularity but is tuned only against a known
    reference set.

    '
  preconditions:
  - A sufficiently large searchable universe (thousands of elements) to enable parallel standardized probing
  - A uniform expression and purification pipeline applicable to all elements
  - A single permissive assay environment (cell type, buffer) that captures the majority of element classes
  - A curated reference set of known ground-truth associations for classifier and clustering benchmarking
  - Sufficient experimental replication (duplicates) to enable reproducibility-based scoring
  failure_modes:
  - Element classes systematically excluded by the assay environment (e.g., membrane proteins under NP40
    lysis) remain invisible regardless of scoring rigor
  - The learned classifier is calibrated to one cell line and one condition; interactions unique to other
    contexts are missed
  - Clustering inflation parameter sensitivity means small but biologically meaningful communities (<3
    members) are discarded
  - Without sufficient corpus size, the naïve Bayes classifier cannot learn a reliable signal-vs-background
    boundary, and the network remains noise-dominated
sources:
- id: PMC-5531611
  title: Architecture of the human interactome defines protein communities and disease networks
  url: https://doi.org/10.1038/nature22366
solves:
- P-architecture-of-the-human-interactome-defines-protein-co
uses:
- high-throughput-parallel-affinity-purification
- naive-bayes-spectral-count-scoring
- markov-clustering-community-detection
- guilt-by-association-annotation
breaks_obstacle:
- sparse-noisy-interaction-network
- false-positive-contamination-in-high-throughput-assays
- incomplete-proteome-coverage
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ab13d21289e
  domain_engineer:
    role: eng-13
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 60.35
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior large-scale efforts — yeast two-hybrid binary interaction mapping and mass-spectrometry-based correlation profiling — had delineated interaction partners and co-complexes for only a fraction of the human proteome, leaving most of the ~20,000 protein-coding genes without a map of how they assemble into functional modules [s:003].
- **What Changed:** The authors built a high-throughput AP-MS pipeline targeting up to 500 human ORFs per month from the ORFeome v8.1, expressed as C-terminally HA-FLAG-tagged lentiviral constructs in HEK293T cells, and scored every bait-prey pair with CompPASS-Plus, a naïve Bayes classifier that uses abundance, detection frequency, reproducibility of peptide spectral matches, and other features across thousands of parallel experiments [s:004].
- **What Moved:** The aggregate BioPlex 2.0 network contains 56,553 candidate interactions, of which >29,000 are previously unknown co-associations, covering >25% of protein-coding genes as baits, with mean interactions per protein rising to 5.2 and 45% of represented CORUM complexes showing 100% co-complex coverage (versus only 33% in BioPlex 1.0) [s:004][s:005].
- **One-Sentence Insight:** Scale plus a rigorous statistical false-positive filter converts a sparse, noisy interaction list into a dense network where protein communities, subcellular localizations, domain-pair associations, and disease-gene clusters become directly readable from graph topology alone [s:009][s:011].
- **The Trick:** Run every bait through the same standardized pipeline and let CompPASS-Plus learn, from the full dataset of thousands of experiments, what a real interaction looks like versus background — then apply unsupervised Markov clustering to the resulting graph to discover communities without any prior annotation [s:004][s:027].
- **Counterfactual:** Without the naïve Bayes scoring step, the raw spectral-count data from thousands of experiments would be dominated by false positives, and the community structure — 1,320 clusters with 286 topologies — would be indistinguishable from noise, making guilt-by-association annotation of uncharacterized proteins impossible [s:004][s:009][s:008].

## 1. What Was the Problem?

The physiology of a cell depends on thousands of proteins acting in concert, coordinated through networks of protein-protein interactions that assemble functionally related proteins into complexes, organelles, and signaling pathways [s:002]. Understanding the architecture of the human proteome is critical for elucidating how genome variation contributes to disease, yet prior to BioPlex 2.0, interaction partners and co-complexes had been delineated for only a fraction of the human proteome [s:003]. The ~20,000 protein-coding genes, their alternatively spliced forms, and allelic variants all need to be placed within a comprehensive model of proteome architecture that reveals how individual proteins assemble into functional modules dedicated to specific biological activities [s:003]. A first step toward this goal is a reference interaction map that places individual proteins within molecular assemblies, but previous metazoan-scale efforts — binary interaction mapping via yeast two-hybrid and mass-spectrometry-based correlation profiling — had not achieved sufficient coverage or density [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was scale combined with noise. High-throughput AP-MS generates thousands of candidate interactions per experiment, but distinguishing bona fide interacting proteins from background contaminants requires rigorous statistical filtering [s:018]. Previous BioPlex 1.0, while pioneering, covered far fewer baits and produced sparser networks: only 33% of represented CORUM complexes achieved >90% co-complex coverage, and many communities were more sparsely defined than they should be [s:005][s:009]. The yeast two-hybrid approach captures only binary interactions and misses co-complex membership entirely, while earlier correlation-profiling methods lacked the throughput to systematically target a large fraction of the proteome [s:003]. Without a pipeline capable of processing hundreds of ORFs per month with consistent quality control, the interaction space remained too sparse to reveal community structure, disease-gene clustering, or reliable guilt-by-association annotations for poorly characterized proteins [s:004][s:008].

## 3. What Solution Worked

The authors established a robust AP-MS pipeline targeting up to 500 human ORFs per month, leveraging the human ORFeome v8.1 to create C-terminally HA-FLAG-tagged lentiviral constructs for stable expression and affinity purification in HEK293T cells [s:004]. Each bait was expressed, lysed in 50 mM Tris-HCl pH 7.5 with 300 mM NaCl and 0.5% NP40, immunoprecipitated with α-HA agarose resin, eluted with HA peptide, and analyzed by LC-MS/MS on Q-Exactive instruments with data-dependent acquisition targeting the top twenty precursors [s:016][s:017]. The critical innovation was CompPASS-Plus, a naïve Bayes classifier that scores bait-prey pairs using spectral count abundance, frequency of detection, reproducibility across duplicates, and other features learned from the full dataset of thousands of parallel experiments [s:004][s:020]. The aggregate BioPlex 2.0 network combines 3,297 new AP-MS experiments with 2,594 reanalyzed experiments from BioPlex 1.0, yielding 56,553 candidate interactions covering >25% of protein-coding genes [s:004]. On this dense network, the authors applied Markov clustering to discover 1,320 protein communities, mapped disease-gene associations from DisGeNET onto these communities, and used guilt-by-association logic to predict localizations and functions for hundreds of uncharacterized proteins [s:009][s:011][s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Construct and express tagged baits.** C-terminally HA-FLAG-tagged clones from ORFeome v8.1 were introduced into HEK293T cells via lentiviral transfection, expanded under puromycin selection, with plates processed in random order to avoid batch artifacts [s:014].
2. **Affinity purify and digest.** Cell lysates in NP40 buffer were incubated with α-HA agarose resin for four hours at 4°C, washed four times with lysis buffer and twice with PBS, then eluted with HA peptide at 37°C and precipitated with TCA [s:016].
3. **LC-MS/MS acquisition.** Reduced and tryptic peptides (~1 μg) were loaded onto C18 microcapillary columns and analyzed on Q-Exactive mass spectrometers with ~70-minute gradients, acquiring MS/MS spectra in data-dependent mode targeting the top twenty precursors [s:017].
4. **Peptide identification via Sequest.** MS/MS spectra were matched against a Uniprot human database (SwissProt + Trembl) supplemented with GFP, FLAG-HA tag, and common contaminants, with target-decoy filtering and linear discriminant analysis on Xcorr, D-Cn, peptide length, charge state, ion fractions, and precursor mass error [s:019].
5. **HCIP scoring via CompPASS-Plus.** Protein abundances were quantified by spectral counts averaged across technical duplicates, then scored by a naïve Bayes classifier using abundance Z-scores, normalized within-dataset scores (NWD), PSM counts, entropy scoring, and detection frequency within each batch to minimize false positives, LC carry-over, and technical artifacts [s:020].
6. **Community detection via MCL.** The Markov Clustering algorithm with inflation parameter 2.0 partitioned the 56,553-interaction network into 1,320 connected communities of 3–76 proteins with 286 topologies, validated against known CORUM complexes [s:027].
7. **Disease-gene mapping.** Genes from 13,000 DisGeNET disease annotations were mapped onto the 1,320 communities, and hypergeometric enrichment tests at 1% FDR identified 4,292 associations linking 442 communities to 2,053 disease annotations, revealing that neoplasms occupy unusually central positions in the disease-community network [s:011][s:034].
8. **Guilt-by-association annotation.** First- and second-degree interaction partners with known Uniprot localizations were used to predict subcellular localization for hundreds of uncharacterized proteins via Fisher's Exact Test at 1% adjusted FDR, with 41 of 65 antibody-tested predictions confirmed by the Human Protein Atlas [s:006][s:024].

## 5. Concrete Walkthrough / Core Equation

The binomial test used to evaluate whether a BioPlex 2.0 community is also visible in BioPlex 1.0 is a clean, verifiable statistical identity [s:028]. The probability of interaction in BioPlex 1.0 was estimated as 8.08×10⁻⁴ (the fraction of all possible interactions actually detected). For a given cluster, the number of trials equals the maximum number of possible interactions among the cluster's proteins that are present in BioPlex 1.0, and the number of successes equals the interactions actually observed. The binomial survival function gives the p-value for enrichment above background. Below is a deterministic check using fixed arrays:

```python
# [d:toy_check]
import numpy as np
from math import comb

# Binomial enrichment test from BioPlex 2.0 [s:028]
# Background interaction probability in BioPlex 1.0
p = 8.08e-4

# Toy cluster: 4 proteins present in BioPlex 1.0 → C(4,2) = 6 possible pairs
n_trials = comb(4, 2)  # = 6
assert n_trials == 6, f"Expected 6 trials, got {n_trials}"

# Observed interactions among those 4 proteins in BioPlex 1.0
k_observed = 3

# Compute binomial survival function P(X >= k) manually (no scipy)
# P(X >= k) = sum_{i=k}^{n} C(n,i) * p^i * (1-p)^(n-i)
p_value = sum(
    comb(n_trials, i) * (p ** i) * ((1 - p) ** (n_trials - i))
    for i in range(k_observed, n_trials + 1)
)

# With p = 8.08e-4, observing 3 out of 6 is astronomically significant
assert p_value < 1e-6, f"Expected p < 1e-6, got p = {p_value}"

# Verify PMF sums to 1.0 over all possible outcomes
total_pmf = sum(
    comb(n_trials, i) * (p ** i) * ((1 - p) ** (n_trials - i))
    for i in range(n_trials + 1)
)
assert abs(total_pmf - 1.0) < 1e-12, f"PMF sum != 1: {total_pmf}"

# A cluster with 0 observed interactions must NOT be significant
p_value_null = sum(
    comb(n_trials, i) * (p ** i) * ((1 - p) ** (n_trials - i))
    for i in range(0, n_trials + 1)
)
assert abs(p_value_null - 1.0) < 1e-12, f"Null p-value should be ~1.0, got {p_value_null}"

# Verify that a cluster with 1 observed interaction is still significant
# (even a single hit is unlikely under p = 8.08e-4 across 6 trials)
p_value_one = sum(
    comb(n_trials, i) * (p ** i) * ((1 - p) ** (n_trials - i))
    for i in range(1, n_trials + 1)
)
assert p_value_one < 0.01, f"Expected p < 0.01 for k=1, got p = {p_value_one}"
```

This confirms the exact binomial enrichment test described in the paper: a cluster whose members show more BioPlex 1.0 interactions than expected by chance (p = 8.08×10⁻⁴ per possible pair) is deemed genuinely present in the earlier network [s:028]. The authors found that 45% of BioPlex 2.0 clusters showed no such enrichment, underscoring the depth increase [s:009].

## 6. Verification & Where It Breaks

The BioPlex 2.0 network was validated through multiple independent channels. First, CORUM complex coverage improved dramatically: 50% of represented CORUM complexes with two or more bait proteins showed >90% co-complex membership, and 45% showed 100% coverage, substantially surpassing BioPlex 1.0's 33% at >90% coverage [s:005]. Second, specific novel interactions were confirmed by reciprocal immunoprecipitation-western analysis — for example, C13orf18 (RUBCN-related) was validated as associated with the BECN1-PIK3R4-PIK3C3 complex [s:008]. Third, subcellular localization predictions for 65 uncharacterized proteins were tested against antibodies in the Human Protein Atlas, with 41 confirmed [s:006]. Fourth, CRISPR-Cas9 knockout of KIAA0196 followed by immunoprecipitation confirmed its association with WASH complex components [s:041].

However, the network remains incomplete. The dynamic nature of the proteome, potential for alternative interactions in distinct cell lineages, and detergent sensitivity of certain protein complexes limit coverage — for example, the 8-subunit CoQ complex was recovered using digitonin but not NP40, the detergent used in BioPlex 2.0 [s:012]. Membrane proteins are particularly underrepresented due to extraction challenges [s:012]. The CompPASS-Plus classifier, while benchmarked against CORUM, still operates on a single cell line (HEK293T), so tissue-specific or condition-specific interactions may be missed [s:014]. Finally, the MCL clustering parameter (inflation = 2.0) was chosen by comparing against known complexes, but different inflation values would produce different community granularities, and clusters with fewer than three proteins were discarded, potentially losing small but biologically meaningful complexes [s:027].
