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
one_sentence_insight: NNAlign_MA pseudo-labels ambiguous mass-spectrometry-eluted peptides to specific
  MHC alleles, enabling joint training on binding and eluted-ligand data for superior antigen-presentation
  prediction.
the_trick: 'NNAlign_MA clusters MS-eluted ligand sequences whose cognate MHC is ambiguous (because the
  cell line expresses multiple alleles) into single MHC specificities during training via pseudo-labeling,
  simultaneously discovering binding motifs and assigning peptides to alleles. This unlocks two gains
  at once: novel motif discovery from previously unusable multi-allele data, and a massive training-set
  expansion that integrates both binding-affinity and eluted-ligand data into one pan-specific model.'
counterfactual: Without pseudo-labeling, the vast MS EL datasets from multi-allele cell lines cannot be
  incorporated, restricting training to single-allele experiments and severely limiting predictive power
  for MHC molecules with sparse binding-affinity data. The model would also miss concurrent motif discovery
  from ambiguous data, capping coverage and accuracy.
enabling_conditions:
- Availability of large-scale MS-eluted ligand datasets from multi-allele cell lines (e.g., HLA-heterozygous
  or homozygous hybrid cell lines)
- Existence of a machine-learning framework (NNAlign_MA) capable of pseudo-labeling and concurrent motif
  deconvolution on ambiguous sequence-MHC assignments
- Integration of two complementary data types (binding affinity from IEDB and MS EL) into a single training
  pipeline
- Pan-specific architecture that generalizes across MHC molecules by sequence, enabling predictions for
  uncharacterized alleles
problem_structure:
  objects: Peptide sequences (8–11mers for MHC-I, 13–25mers for MHC-II), MHC molecule sequences (allelic
    variants of HLA class I and II), binding affinity measurements (quantitative IC50 values), and mass-spectrometry-eluted
    ligand identifications (qualitative presence/absence with ambiguous allele assignment).
  unknown: A predictive scoring function mapping any (peptide, MHC-sequence) pair to a binding/presentation
    score, plus a latent assignment of each ambiguous MS-eluted peptide to its true cognate MHC allele.
  constraints: MS-eluted peptides from multi-allele cell lines carry ambiguous allele labels; binding
    affinity data captures only the single binding event and ignores upstream pathway processes (proteasomal
    cleavage, TAP transport); MS data has inherent biases (overrepresentation of 'flyable' peptides, underrepresentation
    of cysteine-containing peptides); MHC allelic diversity is extremely high (thousands of known alleles).
  objective: Maximize predictive accuracy for peptide-MHC binding and antigen presentation across all
    MHC molecules of known sequence, measured by FRANK (fraction of rank-adjusted non-epitopes) on T-cell
    epitope benchmarks and PPV on MS EL data, while extending coverage to uncharacterized alleles via
    pan-specific generalization.
  regime: Large-scale supervised learning regime with millions of data points (13.2M for class I, 4.1M
    for class II) spanning hundreds of MHC molecules, where the key challenge is semi-supervised deconvolution
    of ambiguous labels rather than raw data scarcity.
  invariants: MHC binding specificity is determined by amino-acid sequence complementarity between the
    peptide and the MHC binding groove; the %Rank normalization provides a molecule-independent comparability
    metric; the pan-specific architecture ties predictions to MHC sequence features, so alleles sharing
    sequence motifs share predictive signal.
failed_attempts:
- approach: Binding-affinity-only predictors (e.g., earlier NetMHCpan versions trained solely on IEDB
    binding data)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Binding affinity data models only the single peptide-MHC binding event in isolation,
    ignoring upstream antigen-presentation pathway processes such as proteasomal cleavage and TAP transport,
    which means the predictor cannot capture the full biological context of antigen presentation.
  span: s:005
- approach: Direct use of MS-eluted ligand data from multi-allele cell lines without deconvolution
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Cellular MHC expression profiles are highly diverse due to multiple MHC allelic variants,
    and antibodies used to purify peptide-MHC complexes have varying specificity across MHC loci, creating
    a deconvolution problem where MS-eluted peptides cannot be directly assigned to specific MHC molecules,
    limiting training set size and predictive accuracy.
  span: s:005
- approach: Single-allele MS EL experiments to avoid ambiguity
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Restricting to single-allele experiments eliminates the ambiguity problem but drastically
    shrinks the available training data, constraining predictive power especially for MHC molecules that
    already have sparse binding-affinity data, and preventing the model from leveraging the vast multi-allele
    MS EL datasets that exist.
  span: s:006
operator_interface:
  requires:
  - A pool of sequence-labeled observations where each observation's source label is ambiguous across
    multiple latent classes
  - A secondary fully-labeled dataset from a related but distinct measurement modality
  - A parametric model capable of learning class-conditional sequence motifs jointly with class assignment
  produces:
  - A pan-specific predictive model covering both well-characterized and sparsely-characterized latent
    classes
  - Deconvolved class-specific motif models from previously unusable ambiguous-label data
  - Percentile-rank normalized binding scores enabling cross-class comparability
  conflicts_with:
  - When latent classes share near-identical motif structure, pseudo-labeling cannot resolve distinct
    clusters and collapses them
  - When the secondary data modality carries systematic biases (e.g., detection-protein biases) that are
    uncorrelated with the primary modality, fusion may propagate rather than cancel bias
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: pseudo_label_ambiguity_deconvolution
  abstract_form: 'A joint learning framework that simultaneously assigns ambiguous-label observations
    to latent classes via soft clustering (pseudo-labeling) and learns class-conditional predictive motifs,
    then fuses these deconvolved predictions with a fully-labeled secondary data modality to produce a
    unified cross-class predictor.

    '
  before_state: 'A set of sequence observations where each observation is associated with a set of candidate
    latent classes but not a definitive class assignment, plus a separate fully-labeled dataset from a
    different measurement modality covering a subset of classes.

    '
  obstacle: 'The ambiguous-label observations cannot be directly used for supervised training because
    the true class assignment is unknown; naive exclusion of these observations restricts training to
    fully-labeled data only, leaving sparsely-characterized classes with insufficient signal.

    '
  transformation: '(1) Initialize class-conditional motif models from the fully-labeled secondary data.
    (2) Iteratively pseudo-label each ambiguous observation by assigning it to the latent class whose
    current motif model best explains it, effectively performing a soft clustering of the ambiguous pool.
    (3) Retrain class-conditional models on both the fully-labeled data and the pseudo-labeled data jointly.
    (4) Normalize prediction scores across classes via percentile-rank calibration against a reference
    distribution of random sequences per class.

    '
  invariant_exploited: 'Each latent class has a characteristic sequence motif (positional amino-acid preference
    profile) that is sufficiently distinct from other classes to allow iterative soft assignment; the
    motif structure is the invariant that persists across both data modalities (binding affinity and eluted-ligand
    detection).

    '
  cost_paid: 'Iterative EM-style pseudo-labeling introduces risk of confirmation bias (incorrect early
    assignments reinforce themselves); percentile-rank normalization requires a reference distribution
    of random sequences per class; training scales with the combined size of both data modalities (13M+
    data points for class I).

    '
  preconditions:
  - Latent classes must have distinguishable motif signatures (sufficient inter-class motif divergence)
  - A fully-labeled seed dataset must exist for at least a subset of classes to initialize motif models
  - Ambiguous-label observations must originate from the same sequence space as the fully-labeled data
  failure_modes:
  - Classes with near-identical motifs collapse into a single pseudo-labeled cluster, losing class-specific
    resolution
  - Systematic biases in the ambiguous-label data (e.g., detection-protein preference, amino-acid-specific
    ionization bias) propagate into the learned motifs without correction
  - For classes with very few fully-labeled examples, the initial motif model is too weak to drive correct
    pseudo-labeling, creating a cold-start failure
  - Percentile-rank normalization assumes the reference random-peptide distribution is representative;
    skewed reference sets distort SB/WB classification thresholds
sources:
- id: PMC-7319546
  title: 'NetMHCpan-4.1 and NetMHCIIpan-4.0: improved predictions of MHC antigen presentation by concurrent
    motif deconvolution and integration of MS MHC eluted ligand data'
  url: https://doi.org/10.1093/nar/gkaa379
solves:
- P-netmhcpan-4-1-and-netmhciipan-4-0-improved-predictions-o
uses:
- pseudo_label_ambiguity_deconvolution
- multi_source_data_fusion
breaks_obstacle:
- multi_allele_label_ambiguity
- single_data_type_coverage_limitation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 30ce92a3b2f3
  domain_engineer:
    role: eng-13
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 66.24
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** NetMHCpan-4.1 and NetMHCIIpan-4.0 achieve superior MHC antigen presentation prediction by integrating mass spectrometry-eluted ligand (MS EL) data with binding affinity data through the NNAlign_MA framework, which performs concurrent motif deconvolution to assign ambiguous MS-eluted peptides to specific MHC alleles via pseudo-labeling [s:006][s:007][s:008].
- **The Trick:** The NNAlign_MA machine learning framework clusters MS-eluted ligand sequences with ambiguous cognate MHCs into single MHC specificities during training, enabling both novel motif discovery and substantial training set expansion from multi-allele cell line data [s:006][s:008].
- **Counterfactual:** Without NNAlign_MA's pseudo-labeling capability, the vast MS EL datasets from cell lines expressing multiple MHC alleles could not be incorporated, limiting training data to single-allele experiments and constraining predictive power for MHC molecules with sparse binding affinity data [s:006][s:020].

## 1. What Was the Problem?
MHC molecules are expressed on the cell surface where they present peptides to T cells, giving them a key role in the development of T-cell immune responses [s:002]. MHC-I predominantly presents peptides derived from intracellular proteins, whereas MHC-II predominantly presents peptides from extracellular proteins, and in both cases the binding between MHC and antigenic peptides is the most selective step in the antigen presentation pathway [s:002][s:004]. Predicting peptide binding to MHC is therefore a powerful utility for predicting the possible specificity of a T-cell immune response [s:002]. Commonly, MHC binding prediction tools are trained on binding affinity or mass spectrometry-eluted ligand data, but recent studies have demonstrated that integrating both data types can boost predictive performance [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Binding affinity (BA)-trained predictors face a substantial limitation: BA data only models the single event of peptide-MHC binding and neglects any other biological feature involved in the process [s:005]. MS-eluted ligand (EL) data incorporates information not only related to the peptide-MHC binding event, but also information about prior steps in the biological antigen presentation pathway processes [s:005]. However, except for genetically engineered cells, cellular MHC expression profiles are very diverse due to the multiple MHC allelic variants, and antibodies employed to purify peptide-MHC complexes in MS EL pipelines are also a limiting factor [s:005]. This creates a deconvolution problem: MS-eluted peptides from multi-allele sources cannot be directly assigned to specific MHC molecules, limiting training set size [s:005][s:006]. Additionally, MS data itself contains an inherent bias resulting in overrepresentation of 'flyable' peptides and neglecting cysteine-containing peptides, which imposes limitations on the set of detectable ligands and hence on the learned binding motifs [s:021].

## 3. What Solution Worked
The solution deployed NNAlign_MA, a machine learning framework that during training can cluster EL sequences with ambiguous cognate MHCs into single MHC specificities using a strategy called pseudo-labeling [s:006][s:007]. This enables not only novel motif discovery, but also a considerable expansion of the training set size, and therefore an overall improvement of the method's predictive power [s:006]. The combined dataset used for training of NetMHCpan-4.1 consists of 13 245 212 data points covering 250 distinct MHC class I molecules, and the combined dataset used for training of NetMHCIIpan-4.0 consists of 4 086 230 data points covering a total of 116 distinct MHC class II molecules [s:008]. Both methods are pan-specific, allowing predictions for any MHC molecule of known sequence by uploading a full-length MHC protein sequence in FASTA format [s:010][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data Integration:** Combined extensive MHC binding affinity data from the IEDB with MS-eluted ligand data, specifically including multi-allele MS EL data that NNAlign_MA can deconvolve [s:008][s:018].
2. **Pseudo-Labeling via NNAlign_MA:** During training, NNAlign_MA clusters MS-eluted sequences with ambiguous MHC assignments into single MHC specificities, resolving the deconvolution problem that limited prior methods [s:006][s:008].
3. **Concurrent Motif Deconvolution:** The framework simultaneously learns binding motifs while assigning peptides to MHC alleles, enabling discovery of novel motifs from previously unusable data [s:006][s:007].
4. **Mixed Data Type Training:** The NNAlign framework is a single-allele framework permitting the integration of mixed data types (BA and EL) in the model training, which allows information to be leveraged across the different data types, resulting in a boosted predictive power [s:008].
5. **Benchmark Validation:** NetMHCpan-4.1 achieved median FRANK of 0.00220 for CD8+ epitopes and median PPV of 0.8291 for MS EL data; NetMHCIIpan-4.0 achieved median FRANK of 0.0351 for CD4+ epitopes, both significantly outperforming competing methods [s:016].
6. **Pan-Specific Coverage:** NetMHCpan-4.1 covers more than 11 000 MHC molecules spanning human, mouse, cattle, primates, swine, equine, and dog, and NetMHCIIpan-4.0 covers close to 1000 human and mouse MHC alleles [s:010].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example demonstrating the %Rank normalization used to classify strong binders (SB) vs weak binders [d:toy_check]. Span [s:011] defines %Rank as follows: "%Rank of a query sequence is computed by comparing its prediction score to a distribution of prediction scores for the MHC in question, estimated from a set of random natural peptides. Given this, a %Rank value of 1% means that a queried sequence obtained a prediction score that corresponds to the top 1% scores obtained from random natural peptides." In other words, lower %Rank = better binder (the query sits in the top percentile of scores). For class I, %Rank < 0.5% indicates SB and %Rank < 2% indicates WB; for class II, %Rank < 2% indicates SB and %Rank < 10% indicates WB [s:011]. The toy code below verifies this percentile-rank formula and the SB/WB classification thresholds using fixed deterministic arrays [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] Verify %Rank percentile-rank formula from [s:011]:
#   "a %Rank value of 1% means that a queried sequence obtained a prediction
#    score that corresponds to the top 1% scores obtained from random natural peptides."
#   Lower %Rank = better binder (query sits in the top percentile).
#
# Identity: %Rank(q) = 100 * |{r in R : r > q}| / |R|
#   i.e. the fraction of random-peptide scores that are HIGHER than the query.
#   A query outranking 99% of references has %Rank = 1% (top 1%).

# Fixed deterministic reference distribution of random natural peptide scores
R = np.array([0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90, 1.00])

# Three query peptides with known scores (higher = stronger predicted binding)
q_top    = 0.95   # only 1/10 references are higher → %Rank = 10%
q_mid    = 0.55   # 5/10 references are higher     → %Rank = 50%
q_weak   = 0.05   # 10/10 references are higher    → %Rank = 100%

def pct_rank(q, ref):
    """%Rank per [s:011]: fraction of reference scores strictly ABOVE query."""
    return 100.0 * np.sum(ref > q) / len(ref)

ranks = [pct_rank(q, R) for q in (q_top, q_mid, q_weak)]

# Exact algebraic identity checks (no randomness, fully deterministic)
assert ranks == [10.0, 50.0, 100.0], f"Unexpected %Rank values: {ranks}"

# Monotonicity: higher prediction score ⇒ lower %Rank (better binder)
assert ranks[0] < ranks[1] < ranks[2], "Score-to-rank monotonicity failed"

# SB/WB classification per [s:011] class-I thresholds: SB if %Rank < 0.5%, WB if < 2%
# q_top at %Rank=10% is NOT a strong binder (10% > 0.5%)
assert pct_rank(q_top, R) >= 0.5, "q_top at 10% rank should NOT be SB"

# A query that outranks 99.5%+ of random peptides IS a strong binder
q_very_top = 1.05  # higher than all references → %Rank = 0%
assert pct_rank(q_very_top, R) == 0.0, "Top query should have %Rank = 0%"
assert pct_rank(q_very_top, R) < 0.5, "Top query should qualify as Strong Binder"
```

## 6. Verification & Where It Breaks
The methods were validated on independent T-cell epitope benchmarks and MS EL data, with NetMHCpan-4.1 achieving median FRANK of 0.00220 for CD8+ epitopes (compared to 0.00230 for NetMHCpan-4.0, 0.00264 for MixMHCpred, 0.00383 for MHCFlurry, and 0.00386 for MHCFlurry_EL) and median PPV of 0.8291 for MS EL data (compared to 0.7940 for NetMHCpan-4.0, 0.7911 for MixMHCpred, 0.7256 for MHCFlurry, and 0.7144 for MHCFlurry_EL) [s:016]. NetMHCIIpan-4.0 achieved median FRANK of 0.0351 for CD4+ epitopes (compared to 0.04825 for NetMHCIIpan-3.2, 0.0513 for MixMHC2pred, 0.1219 for MHCnuggets, and 0.1767 for DeepSeqPanII) [s:016]. Performance gains were most pronounced for MS EL prediction, particularly for HLA-B and HLA-C molecules in class I, consistent with the very large increased coverage of these loci by the EL dataset used for training [s:017]. However, results pointed to a lower performance for MHC molecules characterized by limited ligand datasets such as HLA-C and HLA-DQ, which can be partly explained by their relative low protein expression or differences in HLA-loci specificities of the antibodies used for immunoprecipitation [s:020]. Despite improved MS EL prediction, the class I epitope benchmark showed comparable performance between NetMHCpan-4.1 and NetMHCpan-4.0, with possible reasons including biases in the epitope data toward past prediction methods and biases in the MS EL data not shared with T-cell epitopes [s:017][s:019]. Additionally, MS data's inherent biases such as overrepresentation of 'flyable' peptides and neglect of cysteine-containing peptides constrain learned binding motifs, indicating that complementary technological platforms for high throughput detection of MHC peptide interactions might be warranted [s:021].
