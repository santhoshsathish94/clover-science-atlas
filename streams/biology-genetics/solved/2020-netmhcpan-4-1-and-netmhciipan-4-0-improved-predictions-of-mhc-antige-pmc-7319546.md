---
schema_version: '2.1'
id: PMC-7319546
kind: solved_problem
title: 'NetMHCpan-4.1 and NetMHCIIpan-4.0: improved predictions of MHC antigen presentation by concurrent
  motif deconvolution and integration of MS MHC eluted ligand data'
year: 2020
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 2396c7b8e350c5a7767c7a546af98e7d2d172221cd6b25701db81e5464fa9a73
one_sentence_insight: NetMHCpan-4.1 and NetMHCIIpan-4.0 improve MHC antigen-presentation prediction by
  integrating binding-affinity and mass-spectrometry eluted-ligand data through NNAlign_MA motif deconvolution.
the_trick: The key mechanism is deploying NNAlign_MA at the core of the predictor so that eluted-ligand
  sequences with ambiguous cognate MHC assignments are clustered into single MHC specificities via pseudo-labeling,
  which expands the usable training set. This allows mixed binding-affinity and eluted-ligand datasets
  to be consumed jointly, capturing biological features of antigen presentation beyond mere binding.
counterfactual: Without NNAlign_MA integration, a model trained only on binding-affinity data would capture
  only the single event of peptide-MHC binding and neglect other biological features of antigen presentation,
  limiting prediction performance. Additionally, multi-allele mass-spectrometry data could not be cleanly
  assigned to individual MHC restrictions, leaving a large source of training signal unusable.
enabling_conditions:
- Availability of large-scale public mass-spectrometry MHC eluted-ligand datasets alongside binding-affinity
  measurements
- NNAlign_MA pseudo-labeling framework capable of deconvolving ambiguous multi-allele eluted-ligand sequences
  into single MHC specificities
- Pan-specific architecture supporting prediction for MHC molecules of known sequence across thousands
  of alleles
- Normalized scoring via %Rank to enable cross-MHC comparison of prediction confidence
problem_structure:
  objects: Peptide sequences (variable length, amino-acid strings), MHC molecule sequences (class I and
    class II alleles), binding-affinity measurements, and mass-spectrometry eluted-ligand observations
    with potentially ambiguous MHC provenance.
  unknown: A predictive map from (peptide, MHC allele) pairs to binding-affinity scores and eluted-ligand
    likelihoods, generalizable across known and unseen MHC sequences.
  constraints: MHC-I predominantly presents intracellular-derived peptides while MHC-II presents extracellular-derived
    peptides; binding is the most selective step in antigen presentation; eluted-ligand data carry annotation
    ambiguity due to diverse cellular MHC expression profiles and antibody purification variability.
  objective: Maximize predictive accuracy for peptide-MHC binding and eluted-ligand presentation across
    as many MHC alleles as possible, measured by FRANK scores on epitope benchmarks and PPV on eluted-ligand
    benchmarks.
  regime: Large-scale multi-allele regime with over 13 million data points for class I and over 4 million
    for class II, spanning thousands of MHC molecules across human and mouse species.
  invariants: The peptide-MHC binding step remains the most selective bottleneck in antigen presentation;
    MHC class I and class II differ fundamentally in peptide origin (intracellular vs extracellular);
    %Rank normalization preserves relative ordering of prediction scores across different MHC molecules.
failed_attempts:
- approach: Binding-affinity-only predictors (pre-4.1 NetMHCpan and NetMHCIIpan)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Predictors trained solely on binding-affinity data model only the single event of peptide-MHC
    binding and neglect other biological features involved in the antigen-presentation pathway, such as
    processing and transport steps captured by mass-spectrometry eluted-ligand data.
  span: s:005
- approach: Direct use of raw multi-allele mass-spectrometry eluted-ligand data without deconvolution
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Cellular MHC expression profiles are diverse due to multiple MHC allelic variants, and
    antibodies used to purify peptide-MHC complexes add ambiguity, so eluted-ligand sequences could not
    be cleanly assigned to a single MHC restriction, making the data unusable for standard supervised
    training.
  span: s:005
- approach: Training on mixed binding-affinity and eluted-ligand data without NNAlign_MA pseudo-labeling
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a mechanism to annotate eluted-ligand sequences to single MHC restrictions during
    training, the predictor could not exploit the larger mixed datasets, bottlenecking both data volume
    and model quality.
  span: s:006
operator_interface:
  requires:
  - A heterogeneous training corpus mixing a clean-source dataset with a noisy-source dataset whose labels
    are partially ambiguous
  - A latent specificity or class variable that can be pseudo-labeled via clustering to disambiguate noisy-source
    labels
  - A normalization scheme (e.g., rank-percentile) to make prediction scores comparable across heterogeneous
    target entities
  produces:
  - A unified predictor trained on the expanded corpus, outputting calibrated scores normalized across
    target entities
  - Discovered motif or specificity profiles for each target entity derived from the pseudo-labeled clusters
  conflicts_with:
  - When the noisy-source data is so sparse per entity that pseudo-labeling cannot resolve distinct clusters
    (e.g., entities with very few observed instances)
  - When the clean-source and noisy-source data capture fundamentally different generative processes whose
    motifs are non-overlapping, causing pseudo-labeling to merge incompatible clusters
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: pseudo_label_multi_source_fusion
  abstract_form: 'Expand a training corpus by pseudo-labeling ambiguous instances from a noisy secondary
    source via clustering, then train a unified predictor on the merged corpus with rank-normalized outputs
    for cross-entity comparability.

    '
  before_state: 'A predictor trained on a single clean data source that captures only one facet of a multi-stage
    process; a secondary data source exists but its instances carry ambiguous or multi-valued labels that
    prevent direct inclusion in training.

    '
  obstacle: 'The secondary data source cannot be naively merged because each instance may belong to multiple
    latent classes simultaneously; direct training on ambiguous labels would inject noise and degrade
    the predictor.

    '
  transformation: '(1) Cluster ambiguous-label instances from the secondary source into single latent
    classes via pseudo-labeling (NNAlign_MA-style iterative assignment). (2) Merge pseudo-labeled secondary-source
    instances with the clean primary-source instances into one training set. (3) Train a single model
    on the merged set. (4) Normalize prediction scores into rank-percentiles against a background distribution
    per target entity, enabling cross-entity thresholding.

    '
  invariant_exploited: 'The latent specificity (or motif) underlying each cluster is assumed to be a consistent,
    learnable signal shared across instances within a cluster, even though the raw annotation is ambiguous;
    the rank-percentile normalization exploits the assumption that the background score distribution is
    entity-specific and stable enough to yield comparable quantiles.

    '
  cost_paid: 'Iterative pseudo-labeling adds a clustering loop during training; rank normalization requires
    sampling a background distribution of random instances per entity; entities with sparse data in either
    source remain poorly covered; the secondary source carries systematic biases (e.g., detection biases
    in mass spectrometry) that propagate into the merged training set.

    '
  preconditions:
  - A primary clean-labeled dataset covering a subset of target entities
  - A secondary dataset with ambiguous multi-label annotations that can be disambiguated by clustering
    into latent classes
  - Sufficient instance density per entity in the secondary source to support cluster separation
  - A background distribution (e.g., random natural sequences) to compute rank-percentile normalization
    per entity
  failure_modes:
  - Entities with very few instances in both sources cannot form reliable clusters, leading to poor or
    absent predictions
  - Systematic biases in the secondary source (e.g., detection or sampling biases) are inherited by the
    merged model and may degrade performance on unbiased test sets
  - Pseudo-labeling may collapse distinct latent classes into a single cluster when their motifs are too
    similar, reducing specificity
  - Rank-percentile normalization assumes a stable background distribution; if the background is non-representative,
    thresholds become miscalibrated
sources:
- id: PMC-7319546
  title: 'NetMHCpan-4.1 and NetMHCIIpan-4.0: improved predictions of MHC antigen presentation by concurrent
    motif deconvolution and integration of MS MHC eluted ligand data'
  url: https://doi.org/10.1093/nar/gkaa379
solves:
- P-netmhcpan-4-1-and-netmhciipan-4-0-improved-predictions-o
uses:
- pseudo_label_cluster_assignment
- multi_source_data_fusion
- rank_normalization
breaks_obstacle:
- ambiguous_label_assignment_in_multi_source_training
- single_source_data_limitation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-13
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 69.11
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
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
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** NetMHCpan-4.1 and NetMHCIIpan-4.0 boost MHC antigen-presentation prediction by integrating binding affinity and mass-spectrometry eluted-ligand data through the NNAlign_MA framework, which deconvolves MHC motifs from multi-allele mass-spectrometry data [s:002][s:007][s:008].
- **The Trick:** The key trick is to use NNAlign_MA inside the predictor so that eluted-ligand sequences with ambiguous cognate MHCs can be clustered into single MHC specificities by pseudo-labeling, expanding the usable training set and improving predictive power [s:006][s:008].
- **Counterfactual:** Without this integration, a model trained only on binding affinity data would capture only peptide-MHC binding and neglect other biological features of antigen presentation, limiting prediction performance [s:005].

## 1. What Was the Problem?
MHC molecules are expressed on cell surfaces and present peptides to T cells, giving them a central role in T-cell immune responses [s:002]. MHC-I predominantly presents peptides derived from intracellular proteins, while MHC-II predominantly presents peptides from extracellular proteins [s:002][s:004]. The binding step between MHC molecules and antigenic peptides is described as the most selective step in the antigen-presentation pathway, so predicting peptide binding is a powerful way to infer possible T-cell response specificity [s:002]. The practical problem is therefore to predict which peptides are likely to bind MHC-I or MHC-II molecules across many alleles and species [s:003][s:010]. The updated servers had to handle both binding-affinity data and mass-spectrometry eluted-ligand data while supporting pan-specific prediction for MHC molecules of known sequence [s:008][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Binding-affinity-trained predictors face a substantial limitation because they model only the single event of peptide-MHC binding and neglect other biological features involved in antigen presentation [s:005]. Mass-spectrometry eluted-ligand data include information about prior steps in the antigen-presentation pathway, but they also introduce data-annotation problems [s:005]. Cellular MHC expression profiles are diverse because of multiple MHC allelic variants, and antibodies used to purify peptide-MHC complexes in mass-spectrometry pipelines add another source of ambiguity [s:005]. The bottleneck was therefore not only model quality but also the ability to use larger mixed datasets when eluted-ligand sequences could not be cleanly assigned to one MHC restriction [s:006]. NNAlign_MA was introduced to resolve this limitation by annotating eluted-ligand sequences to single MHC restrictions during training [s:006].

## 3. What Solution Worked
The solution was to update NetMHCpan and NetMHCIIpan by deploying NNAlign_MA at the core of the new models, thereby expanding training capability and predictive performance [s:007]. NetMHCpan-4.1 was trained on a combined dataset of `13 245 212` data points covering `250` distinct MHC class I molecules, while NetMHCIIpan-4.0 was trained on `4 086 230` data points covering `116` distinct MHC class II molecules [s:008]. The machine-learning framework changed from NNAlign to NNAlign_MA so that mixed binding-affinity and eluted-ligand data could be handled effectively [s:008]. The servers accept FASTA or PEPTIDE input and let users select MHC families and molecules, with NetMHCpan-4.1 covering more than `11 000` MHC molecules and NetMHCIIpan-4.0 covering close to `1000` human and mouse MHC class II alleles [s:009][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The biological target is peptide-MHC binding, because MHC molecules display peptides to T cells and binding is a necessary step for cellular immunity [s:003].
2. MHC-I and MHC-II differ in peptide origin, with MHC-I associated with intracellular proteins and MHC-II associated with extracellular proteins [s:002][s:004].
3. Training data were expanded by accumulating MHC binding-affinity and mass-spectrometry eluted-ligand data from the public domain, including multi-allele eluted-ligand data [s:008].
4. NNAlign_MA clusters eluted-ligand sequences with ambiguous cognate MHCs into single MHC specificities using pseudo-labeling, enabling motif discovery and larger training sets [s:006].
5. The resulting predictors output binding-affinity scores and eluted-ligand likelihoods, with `%Rank` used to normalize prediction scores across different MHC molecules [s:011][s:012].
6. Independent validation used T-cell epitope datasets and, for class I, mass-spectrometry MHC class I eluted-ligand data after filtering to avoid overlap with training data [s:014].
7. Performance was measured with FRANK for epitope data, where `0` corresponds to a perfect prediction and `0.5` corresponds to a random-like ordering [s:014].
8. The updated methods were compared against existing state-of-the-art algorithms, with NetMHCpan-4.1 and NetMHCIIpan-4.0 showing significantly superior performance in all benchmarks except the class I epitope benchmark against NetMHCpan-4.0 [s:015][s:017].

## 5. Concrete Walkthrough / Core Equation
A tiny deterministic example can verify the paper’s `%Rank` idea: a query peptide is ranked by comparing its prediction score against a distribution of scores from random natural peptides for the same MHC [s:011]. The paper defines `%Rank` so that a value of `1%` means the queried sequence obtained a prediction score corresponding to the top `1%` scores from random natural peptides [s:011]. For a toy MHC with fixed scores, the strongest peptide should receive `%Rank = 100 * 1 / 5 = 20%`, and the weakest should receive `100 * 5 / 5 = 100%` [d:toy_check]. This matches the paper’s normalization logic without using randomness or external data [d:toy_check]. The toy also checks the default strong-binder threshold for class I, where `%Rank < 0.5%` is considered a strong binder [s:011].

```python
# [d:toy_check]
import numpy as np

def pct_rank_lower_is_better(scores, query):
    scores = np.asarray(scores, dtype=float)
    query = float(query)
    better_or_equal = np.sum(scores <= query)
    return 100.0 * better_or_equal / len(scores)

scores = np.array([1.0, 2.0, 3.0, 4.0, 5.0])

# Strongest score (rank 1 of 5) -> 20%
assert pct_rank_lower_is_better(scores, 1.0) == 20.0

# Weakest score (rank 5 of 5) -> 100%
assert pct_rank_lower_is_better(scores, 5.0) == 100.0

# A %Rank of 20% is NOT below the 0.5% strong-binder threshold
assert pct_rank_lower_is_better(scores, 1.0) >= 0.5

# A %Rank of 100% is NOT below the 2% weak-binder threshold
assert pct_rank_lower_is_better(scores, 5.0) >= 2.0

# Verify the formula: pct_rank = 100 * count(scores <= q) / N
q = 3.0
count_leq = np.sum(scores <= q)
assert count_leq == 3
assert pct_rank_lower_is_better(scores, q) == 100.0 * count_leq / len(scores)
```

## 6. Verification & Where It Breaks
Independent benchmarks used T-cell epitope data for both class I and class II, plus mass-spectrometry MHC class I eluted-ligand data for class I, with filtering to ensure no overlap with training data [s:014]. For the CD8+ epitope benchmark, median FRANK values were `0.00220` for NetMHCpan-4.1, `0.00230` for NetMHCpan-4.0, `0.00264` for MixMHCpred, `0.00383` for MHCFlurry, and `0.00386` for MHCFlurry_EL [s:016]. For the CD4+ epitope benchmark, median FRANK values were `0.0351` for NetMHCIIpan-4.0, `0.04825` for NetMHCIIpan-3.2, `0.0513` for MixMH2Cpred, `0.1219` for MHCnuggets, and `0.1767` for DeepSeqPanII [s:016]. For the MS MHC class I eluted ligand benchmark, median PPV values were `0.8291` for NetMHCpan-4.1, `0.7940` for NetMHCpan-4.0, `0.7911` for MixMHCpred, `0.7256` for MHCFlurry, and `0.7144` for MHCFlurry_EL [s:016]. The method still has limits: class I epitope performance was comparable between NetMHCpan-4.1 and NetMHCpan-4.0, MHC molecules with limited ligand datasets such as HLA-C and HLA-DQ showed lower performance, and mass-spectrometry data contain biases such as overrepresentation of “flyable” peptides and neglect of cysteine-containing peptides [s:017][s:020][s:021].
