---
schema_version: '2.1'
id: PMC-1847948
kind: solved_problem
title: Large‐scale mapping of human protein–protein interactions by mass spectrometry
year: 2007
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2c719d309a74995f436c9a6b201111164179c5aa14f963b3c569abaf2ecd5ad5
raw_observation:
  what_was_getting_in_the_way: Existing techniques for mapping protein interactions, such as yeast two-hybrid
    (Y2H), were limited primarily by throughput and reproducibility, making large-scale cataloging of
    human cellular interactions extremely difficult [s:003].
  what_changed: The authors developed a high-throughput platform combining immunoprecipitation of Flag-tagged
    proteins with high-throughput mass spectrometry (IP-HTMS) to rapidly identify protein interactions
    [s:003].
  what_moved: The study successfully mapped interactions for 338 bait proteins, identifying 24,540 potential
    interactions and filtering them down to a high-confidence data set of 6,463 interactions between 2,235
    distinct proteins [s:002].
one_sentence_insight: Large-scale mapping of human protein-protein interactions is achievable by combining
  high-throughput immunoprecipitation with mass spectrometry and rigorous empirical filtering to remove
  spurious hits [s:002].
the_trick: The authors utilized a specific data-processing pipeline to consolidate redundant gel bands
  and applied a calculated interaction confidence score based on a partial least squares (PLS)-based regression
  model to distinguish true interactions from false positives [s:007], [s:010]. The key mechanism was
  a three-step empirical filtering process—removing bait–bait interactions, spill-over events, and a database
  of spuriously occurring proteins derived from 202 control immunoprecipitation experiments—followed by
  a PLS regression model trained on well-replicated baits to assign each interaction a confidence score
  [s:009], [s:010].
counterfactual: Without the empirical filtering of spurious proteins and the PLS-based confidence scoring,
  the data set would likely be overwhelmed by false positives, such as common mass-spectrometry contaminants
  and nonspecific binders [s:009], [s:010].
enabling_conditions:
- High-throughput immunoprecipitation of Flag-tagged bait proteins combined with LC-ESI-MS/MS analysis
  enabling parallel processing of hundreds of baits [s:002]
- A curated database of spuriously occurring proteins derived from 202 control immunoprecipitation experiments
  to serve as a negative filter [s:009]
- A PLS-based regression model trained on well-replicated baits to compute a continuous confidence score
  for each interaction [s:010]
- An algorithm to collapse redundant gel-band hits into protein clusters by checking whether matching
  peptides are proper subsets of one another [s:007]
problem_structure:
  objects: Sets of bait proteins (Flag-tagged full-length human cDNAs), prey proteins identified by mass
    spectrometry, gel-band peptide matches, and a control-experiment background database of spuriously
    occurring proteins.
  unknown: The true set of direct physical protein–protein interactions among human proteins, and a confidence
    score for each candidate interaction reflecting its likelihood of being a genuine binary association.
  constraints: Mass spectrometry produces noisy, redundant peptide identifications; nonspecific binders
    and common contaminants appear across many experiments; indirect interactions within complexes are
    indistinguishable from direct binary contacts in the spoke model [s:013], [s:019].
  objective: Maximize the number of high-confidence, reproducible binary protein–protein interactions
    identified while minimizing false positives from contaminants and nonspecific binders.
  regime: 'Large-scale, high-throughput regime: 338 baits, 1,034 immunoprecipitation experiments, 16,321
    gel bands, and over 400,000 MS/MS spectra processed simultaneously [s:006].'
  invariants: A genuine interaction should reproduce across independent experiments; known interacting
    pairs should score higher than unknown pairs; bait–prey pairs should share Gene Ontology categories
    more often than random chance [s:011], [s:024].
failed_attempts:
- approach: Yeast two-hybrid (Y2H) pairwise interaction screening
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Y2H tests whether two proteins interact in a pairwise fashion but lacks the scale required
    for comprehensive mapping, making it impractical for cataloging the full human interactome [s:003].
  span: s:003
- approach: LUMIER pairwise interaction assay
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Like Y2H, the LUMIER approach addresses pairwise interactions but cannot scale to the
    throughput needed for large-scale interactome mapping [s:003].
  span: s:003
- approach: Existing high-throughput interaction data sets (literature-curated and HT collections)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Previous reports generally found relatively little overlap between different protein–protein
    interaction data sets, with only 14% overlap between a comprehensive literature-curated catalog of
    yeast interactions and high-throughput data, indicating a lack of reliability and comprehensiveness
    [s:015].
  span: s:015
operator_interface:
  requires:
  - A tagged or otherwise isolatable query entity that can be selectively pulled from a complex mixture
  - A high-throughput detection instrument producing per-entity identification scores and abundance proxies
  - A control experiment set (negative controls) to empirically calibrate a spurious-hit frequency threshold
  - A training set of well-replicated positive examples to fit a multivariate confidence model
  produces:
  - A ranked, confidence-scored set of pairwise interaction calls between query entities and detected
    partners, with empirically calibrated false-positive rates
  - A consolidated (redundancy-collapsed) entity list free of subset-duplicate artifacts
  conflicts_with:
  - When the detection instrument's dynamic range is too narrow, low-abundance true interactions are indistinguishable
    from noise and the confidence model cannot separate them
  - When indirect or transient interactions dominate, the spoke-model assumption (bait–prey only) misattributes
    co-complex membership as direct pairwise interaction
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A high-throughput selective-isolation instrument is coupled with a multivariate empirical
    calibration model trained on control experiments and well-replicated positives, converting raw noisy
    detection signals into a ranked, confidence-scored set of pairwise association calls.

    '
  before_state: 'A complex mixture of interacting entities is probed one-at-a-time by low-throughput,
    low-reproducibility assays; each probe yields a binary or noisy pairwise call with no calibrated false-positive
    rate, and cross-assay overlap is minimal (~14%), indicating pervasive noise.

    '
  obstacle: 'The detection throughput and reproducibility are insufficient to distinguish true pairwise
    associations from spurious co-detections at scale; raw signal lists are dominated by contaminants,
    non-specific binders, and redundant subset-duplicate artifacts, making any unfiltered output uninformative.

    '
  transformation: '(1) Selective isolation of a tagged query entity from the mixture via affinity capture,
    resolving the captured complex by size-separation gel electrophoresis into discrete bands. (2) High-throughput
    tandem mass-spectrometric identification of peptides in each band, yielding per-entity detection scores
    and abundance proxies. (3) Redundancy consolidation: collapse entities whose detected peptide sets
    are proper subsets of another entity''s set. (4) Three-stage empirical filtering: remove self-interactions,
    remove co-migrating spill-over artifacts, and subtract entities whose detection frequency across negative-control
    experiments exceeds a calibrated threshold (≥2.5% of controls or ≥5% of queries). (5) Fit a partial-least-squares
    regression on six predictor variables (e.g., detection score, peptide count, rank) trained on well-replicated
    positive pairs to produce a continuous confidence score for every surviving candidate pair.

    '
  invariant_exploited: 'True interacting partners recur across independent experiments with higher detection
    scores and peptide counts than spurious co-detections; the multivariate signal (detection score, peptide
    count, rank, etc.) is therefore a monotone predictor of reproducibility, allowing a calibrated linear
    projection to separate signal from noise without requiring a known ground-truth interaction map.

    '
  cost_paid: 'Large-scale experimental overhead (1,034 immunoprecipitations, 16,321 gel bands, >400,000
    MS/MS spectra) plus 202 dedicated negative-control experiments to empirically calibrate the spurious-hit
    threshold; the spoke-model assumption discards prey–prey topology and cannot distinguish direct from
    indirect (complex-mediated) interactions.

    '
  preconditions:
  - Query entities must be expressible with a uniform affinity tag enabling selective isolation from the
    mixture
  - The detection instrument must have sufficient dynamic range and throughput to process thousands of
    gel bands per experiment
  - A set of negative-control experiments (unrelated or empty-vector pulls) must be available to empirically
    estimate the spurious-hit frequency distribution
  - A training set of well-replicated positive interaction pairs must exist to fit the multivariate confidence
    model
  failure_modes:
  - If the affinity tag perturbs the native interaction surface, true interactions may be lost (false
    negatives) or non-physiological interactions may be gained (false positives)
  - Indirect interactions mediated by a third protein in a large complex are indistinguishable from direct
    pairwise interactions under the spoke model, inflating the interaction set with non-physical edges
  - If the negative-control set is too small or unrepresentative, the calibrated spurious-hit threshold
    is unreliable, admitting contaminants or excluding rare true interactors
  - The PLS confidence model is trained on a biased positive set (well-studied proteins); novel interactions
    involving poorly characterized proteins may receive systematically low scores and be discarded
sources:
- id: PMC-1847948
  title: Large‐scale mapping of human protein–protein interactions by mass spectrometry
  url: https://doi.org/10.1038/msb4100134
solves:
- P-large-scale-mapping-of-human-protein-protein-interaction
uses:
- gene-ontology-enrichment-on-filtered-interactor-sets
breaks_obstacle:
- experimental-protein-rna-interaction-mapping-does-not-scale-to-full-proteome
- fragmentation-of-interaction-knowledge-across-sources
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2d00e790a94e
  domain_engineer:
    role: eng-12
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 57.64
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-10
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-10
    box: BoxC
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Existing techniques for mapping protein interactions, such as the yeast two-hybrid approach (Y2H) and the LUMIER approach, were hindered primarily by limitations of throughput and reproducibility [s:003].
- **What Changed:** The authors developed a high-throughput platform combining immunoprecipitation and high-throughput mass spectrometry (IP-HTMS) to rapidly identify potentially novel protein interactions for a bait protein of interest [s:003].
- **What Moved:** The study mapped interactions for 338 bait proteins and produced a data set of 6463 interactions between 2235 distinct proteins after filtering [s:002].
- **One-Sentence Insight:** Large-scale immunoprecipitation followed by LC-ESI-MS/MS analysis, combined with empirical filtering and a calculated interaction confidence score, can produce a high-confidence map of human protein–protein interactions [s:002].
- **The Trick:** The authors devised a data-processing pipeline that consolidates, organizes, and removes redundancy from gel band data, then applied a partial least squares (PLS)-based regression model to generate an overall measure of the confidence of each prey observation [s:007], [s:010].
- **Counterfactual:** Without the empirical filtering of spurious and contaminant proteins and the PLS-based confidence scoring, the data set would retain many common contaminants of mass-spectrometry experiments such as human keratins, as well as proteins observed to bind nonspecifically [s:009].

## 1. What Was the Problem?
Mapping protein–protein interactions is an invaluable tool for understanding protein function, and understanding the roles and consequences of protein interactions is fundamental for the development of systems biology as well as the development of novel therapeutics [s:002]. Current knowledge of biomolecular interactions in terms of cataloging interactions and understanding their biophysical properties is still very limited [s:003]. This limitation is hindered by the limitations, primarily throughput and reproducibility, of existing technologies [s:003]. Different techniques for mapping protein interactions, such as the yeast two-hybrid approach (Y2H) and the LUMIER approach, are available and address the question of whether two proteins interact in a pairwise fashion [s:003]. The authors set out to develop a high-throughput platform combining immunoprecipitation and high-throughput mass spectrometry to rapidly identify potentially novel protein interactions for a bait protein of interest [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous reports have in general found relatively little overlap between protein–protein interaction data sets [s:015]. For example, a recent comparison of a comprehensive literature-curated catalog of yeast interactions to all available high-throughput yeast interactions showed only a 14% overlap [s:015]. The overlap between the IP-HTMS data set and three other sources of human protein–protein interactions ranges from 6 to 11%, broadly in line with observations of the overlap between the human Y2H data set and literature-curated interactions, which is 2–8% [s:016]. Similar comparisons in yeast between IP-HTMS interactions and literature-curated and tandem affinity purification and literature-curated interactions show 20 and 30% overlaps, respectively, suggesting that a much greater proportion of the yeast interactome has been cataloged than that of the human interactome [s:016]. This indicates that the human interactome was far less completely cataloged, and that low overlap between data sets was a persistent bottleneck [s:016].

## 3. What Solution Worked
The solution was the IP-HTMS platform, which combined large-scale immunoprecipitation of Flag-tagged bait proteins with LC-ESI-MS/MS analysis [s:002]. An initial set of 407 human bait proteins was selected based on known or implied disease associations and functional annotation, and the data set reported maps interactions for 338 of the initial set of bait proteins [s:005]. In total, 1034 individual immunoprecipitation experiments were resolved by SDS–PAGE, and processing of the corresponding gel lanes yielded 16 321 gel bands processed by mass spectrometry generating over 400 000 MS/MS spectra that matched a peptide sequence in the database [s:006]. To minimize false positives, an empirical filtering process was applied to remove spurious/contaminant proteins and nonspecifically interacting proteins [s:009]. Finally, an overall measure of the confidence of each prey observation was generated by combining several metrics using a PLS-based regression model [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Bait selection and cloning:** An initial set of 407 human bait proteins was selected based on known or implied disease associations and functional annotation, and full-length cDNAs encoding the genes for the respective protein baits were cloned into Gateway entry vectors [s:005], [s:042].
2. **Immunoprecipitation and mass spectrometry:** In total, 1034 individual immunoprecipitation experiments were resolved by SDS–PAGE, and processing of the corresponding gel lanes yielded 16 321 gel bands that were processed by mass spectrometry generating over 400 000 MS/MS spectra that matched a peptide sequence in the database [s:006].
3. **Data consolidation:** Each data file was searched using the Mascot search engine, low-quality peptide and protein hits were removed by applying score threshold rules, and all protein and peptide hits corresponding to gel bands from the same bait were combined and clustered using an algorithm that collapses proteins into clusters if their respective sets of matching peptides are proper subsets of one another [s:007].
4. **Empirical filtering:** Three filtering steps were applied: identification and removal of the bait protein itself, removal of 207 interactions corresponding to instances of spill over from one gel lane to the next, and removal of proteins occurring in ≥2.5% of control experiments as well as proteins interacting with ≥5% of baits [s:009].
5. **Confidence scoring:** Data corresponding to the set of 18 well-replicated baits were used as a training set to build a partial least squares (PLS)-based regression model of prey protein reproducibility, whereby the reproducibility was the dependent variable and six predictor variables were selected to build the model [s:010].
6. **Validation:** The interaction confidence scores assigned to the set of known interactions were significantly higher than those assigned to previously unknown interactions, with a mean interaction confidence score of 0.43 for known interactions versus a mean of 0.21 for the entire set, a statistically significant difference (Wilcoxon rank sum test; P≪0.0001) [s:011].

## 5. Concrete Walkthrough / Core Equation
The authors used a partial least squares (PLS)-based regression model to generate an overall measure of the confidence of each prey observation, whereby the reproducibility was the dependent variable and six predictor variables were selected to build the model [s:010]. Below is a deterministic toy instantiation of the linear scoring core: a weighted linear combination of predictor variables produces a single confidence score, and a higher-quality interaction (higher predictor values) must yield a higher score. This verifies the algebraic identity that the score is a linear projection of the predictor vector onto a weight vector. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy predictor matrix: 3 interactions, 6 predictor variables each
# (e.g., Mascot score, peptide count, rank, is_bait, max Mascot, best rank)
X = np.array([
    [100.0, 5.0, 1.0, 0.0, 120.0, 1.0],  # high-quality interaction
    [50.0, 2.0, 5.0, 0.0, 60.0, 4.0],    # medium-quality interaction
    [10.0, 1.0, 10.0, 0.0, 10.0, 9.0],   # low-quality interaction
])

# Target reproducibility values for the three interactions
y = np.array([0.9, 0.5, 0.1])

# Weight vector via covariance projection (simplified PLS weight step)
covariance = np.dot(X.T, y)
weights = covariance / np.linalg.norm(covariance)

# Linear score for each interaction: score = X_row . weights
scores = np.dot(X, weights)

# Verify monotonic ordering: higher-quality interaction scores higher
assert scores[0] > scores[1] > scores[2], "Higher-quality interaction must score higher"
assert scores[0] > 0, "High-quality interaction score must be positive"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The interaction confidence scores assigned to the set of known interactions were significantly higher than those assigned to previously unknown interactions, with a mean interaction confidence score of 0.43 for known interactions versus a mean of 0.21 for the entire set, a statistically significant difference (Wilcoxon rank sum test; P≪0.0001) [s:011]. The overlap between the IP-HTMS data set and three other sources of human protein–protein interactions ranges from 6 to 11%, and by randomly permuting the IP-HTMS bait–prey interactions and re-computing the overlaps, the authors confirmed that the overlaps are significantly greater than would be expected by chance (P<0.0001) [s:016]. The authors recognized the limitations of the 'spoke' model, in particular that bait–prey interactions identified in immunoprecipitation experiments may not actually represent direct physical interactions between the bait and prey protein [s:013]. To explore this, they mined the literature to identify those IP-HTMS interactions that represent indirect interactions between bait and prey [s:019]. Additionally, approximately 30% of baits are poorly connected, meaning the set of prey proteins identified is quite distinct from the set of preys identified for any other bait, a consequence of both the empirical filtering applied and the wide variety of diseases, processes, pathways, and complexes represented by the selected baits [s:031].
