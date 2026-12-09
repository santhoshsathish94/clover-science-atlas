---
schema_version: '2.1'
id: PMC-9287161
kind: solved_problem
title: SignalP 6.0 predicts all five types of signal peptides using protein language
  models
year: 2022
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 16859f818570f0635e26d1c88325446ae41fb87f7aabdd9f690a333e52d7e8f5
one_sentence_insight: A pretrained protein language model already encodes all five
  signal peptide types in its representations, enabling a single fine-tuned model
  to detect every type including those with as few as 36 labeled examples.
the_trick: A 30-layer BERT model pretrained on millions of unannotated UniRef100 sequences
  is fine-tuned end-to-end with a linear-chain CRF decoder that jointly predicts region
  labels and SP type at every position. A multitag CRF loss with cosine-similarity
  regularization on amino-acid distributions between adjacent regions enforces biologically
  plausible boundaries without hand-crafted features.
counterfactual: Without the language model's evolutionary context learned from unannotated
  sequences, SignalP 5.0's performance on Sec/SPIII (113 examples) and Tat/SPII (36
  examples) remained too low for practical use, leaving a major blind spot in metagenomic
  and cross-domain proteomics.
enabling_conditions:
- Pretrained BERT protein language model on UniRef100 captures SP-type structure in
  its hidden representations before any task-specific fine-tuning
- Strict 30% sequence identity partitioning (Gíslason method) prevents homology leakage
  between training and test folds
- Weak-supervision multitag CRF labels allow overlapping region annotations, accommodating
  the absence of strict consensus boundary definitions
- Cosine-similarity regularization on adjacent-region amino-acid distributions prevents
  degenerate boundary solutions
- Organism-group embedding tokens (Archaea, Eukarya, Gram-positive, Gram-negative)
  prepended to input allow domain-aware encoding without requiring known organism
  at inference
problem_structure:
  objects: Protein primary sequences (amino acid chains of variable length T), each
    potentially carrying an N-terminal signal peptide of one of five types (Sec/SPI,
    Sec/SPII, Sec/SPIII, Tat/SPI, Tat/SPII) or none.
  unknown: A per-position labeling map assigning each residue to a region (n-region,
    h-region, c-region, non-SP) and a global class probability vector over SP types
    and non-SP, plus the cleavage site position.
  constraints: Regions must appear in correct sequential order (n → h → c) enforced
    by CRF transition matrix; region boundaries lack a strict consensus definition
    so multiple labels may be true at a position; training data is severely imbalanced
    (3,352 vs. 36 examples across types); no organism-of-origin label may be required
    at inference.
  objective: Maximize Matthews correlation coefficient (MCC) for multiclass SP-type
    detection and cleavage-site prediction across all five types simultaneously, evaluated
    under strict homology-free partitioning.
  regime: Extreme low-data regime for two of five classes (36–113 annotated examples),
    with evaluation spanning sequence identities from 30% to 100% relative to training
    data.
  invariants: SP types share a conserved tripartite substructure (n-region, h-region,
    c-region) despite sequence-level diversity; the ordering of regions is fixed;
    cleavage occurs at the boundary between the c-region and the mature protein.
failed_attempts:
- approach: SignalP 5.0 with hand-crafted features and organism-dependent classifiers
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: SignalP 5.0 relied on features engineered from sequence composition
    and evolutionary profiles, which required sufficient annotated examples per SP
    type to learn discriminative patterns; for Sec/SPIII (113 examples) and Tat/SPII
    (36 examples) there were simply not enough labeled sequences to train reliable
    classifiers.
  span: s:006
- approach: Organism-of-origin requirement for domain-specific prediction
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing predictors required knowledge of the organism's domain of
    origin (Eukarya, Archaea, Gram-positive, or Gram-negative bacteria) to perform
    optimally, making them inapplicable to metagenomic sequences of unknown provenance
    where 1.7% of UniProt entries lack any organism annotation.
  span: s:012
- approach: CD-HIT-based homology partitioning in SignalP 5.0 evaluation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: SignalP 5.0's homology partitioning via CD-HIT clustered rather than
    strictly enforced identity thresholds, allowing data leakage between training
    and test sets that inflated reported performance and masked true generalization
    gaps.
  span: s:019
operator_interface:
  requires:
  - A large corpus of unannotated sequential data from the same distribution as the
    target task
  - A small labeled training set (even tens of examples) for the target task
  - A sequential input with position-level label structure (not global-only classification)
  - A weak-supervision or heuristic labeling scheme to generate overlapping region
    tags
  produces:
  - Position-level joint prediction of region boundaries and class labels for all
    classes including rare ones
  - A single unified multiclass model that does not require domain-of-origin metadata
    at inference
  - Global class probability vectors derived from marginal sums over CRF state sequences
  conflicts_with:
  - Tasks where the sequential structure is absent or where labels are purely global
  - Tasks where the pretrained LM corpus has no distributional overlap with the target
    domain
  - Tasks where degenerate regularization solutions cannot be detected and discarded
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A pretrained sequence-to-representation model, whose embedding space
    already clusters latent task categories without task-specific training, is fine-tuned
    end-to-end with a structured sequential decoder (CRF) that jointly predicts position-level
    region labels and global class assignments, amortizing the cost of learning discriminative
    features from scarce labeled data by borrowing them from massive unlabeled pretraining.

    '
  before_state: 'A set of sequential inputs with a small, highly imbalanced labeled
    training set spanning multiple classes, where some classes have orders of magnitude
    fewer examples than others, and where prior classifiers require domain-of-origin
    metadata to function.

    '
  obstacle: 'Severe class imbalance in labeled data (some classes with <100 examples)
    prevents supervised classifiers from learning discriminative features for rare
    classes; additionally, dependence on domain metadata makes the classifier inapplicable
    to inputs of unknown provenance.

    '
  transformation: '(1) Pretrain a deep sequence model on a large unlabeled corpus
    so its hidden representations organically cluster all latent classes. (2) Prepend
    domain-group tokens to each input to optionally encode provenance. (3) Fine-tune
    the pretrained model end-to-end with a linear-chain CRF decoder that jointly emits
    position-level region labels and class assignments via a learnable transition
    matrix and emission mapping. (4) Apply a multitag CRF loss that sums over overlapping
    true labels per position. (5) Add a cosine-similarity penalty on amino-acid-distribution
    score vectors of adjacent regions to prevent degenerate boundary collapse. (6)
    Reduce the C×T marginal probability matrix to a G×1 class probability vector by
    summing marginals per class and dividing by sequence length. (7) Decode via Viterbi
    at inference.

    '
  invariant_exploited: 'The pretrained representation space encodes evolutionary and
    structural context of sequential data such that distinct latent classes form separable
    clusters in embedding space without any task-specific supervision—this clustering
    is the invariant that makes few-shot class discrimination possible after fine-tuning.

    '
  cost_paid: 'Massive pretraining compute (30-layer transformer on millions of unlabeled
    sequences); training instability requiring discarding ~50% of random seeds due
    to degenerate regularization solutions (n-region collapsing to minimum length);
    strict identity-threshold partitioning reduces effective training set size; the
    CRF adds C² transition parameters and C×T marginal computations per forward pass.

    '
  preconditions:
  - A large unlabeled corpus from the same distribution exists and is sufficient to
    pretrain a representation model whose embedding space clusters all target classes
  - The target task has sequential (position-level) label structure amenable to CRF
    decoding
  - A weak-supervision or heuristic labeling scheme can generate overlapping region
    tags for fine-tuning
  - Degenerate training runs (e.g., region collapse) are detectable and can be discarded
  failure_modes:
  - If the pretrained corpus has no distributional overlap with the target domain,
    the embedding space will not cluster target classes and fine-tuning cannot recover
    discriminability from scarce labels
  - If the regularization term is too aggressive, roughly half of training runs collapse
    to degenerate solutions (minimum-length regions) and must be discarded, wasting
    compute
  - If the CRF transition matrix is poorly initialized or the multitag loss is ill-conditioned,
    the model may fail to learn correct region ordering
  - The model still requires correct identification of input start positions (e.g.,
    start codons) before application; incorrect preprocessing propagates errors
  - Region boundary predictions cannot be quantitatively validated when ground-truth
    region labels are absent, limiting diagnostic confidence
sources:
- id: PMC-9287161
  title: SignalP 6.0 predicts all five types of signal peptides using protein language
    models
  url: https://doi.org/10.1038/s41587-021-01156-3
solves:
- P-signalp-6-0-predicts-all-five-types-of-signal-peptides-u
uses:
- pretrained-sequence-representation-as-task-agnostic-embedding
- linear-chain-crf-joint-structured-prediction
- multitag-overlapping-label-loss
- cosine-similarity-regularization-on-adjacent-regions
- strict-identity-threshold-data-partitioning
breaks_obstacle:
- data-scarcity-for-rare-classes
- organism-domain-dependency-of-classifiers
- homology-leakage-in-evaluation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5045ff24a9d4
  domain_engineer:
    role: eng-13
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 64.63
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** SignalP 6.0 replaces hand-crafted features with a pretrained protein language model (BERT on UniRef100) whose learned representations already cluster all five signal peptide types, enabling a single model to detect every known SP type including those with as few as 36 annotated examples [s:003][s:007].
- **The Trick:** A 30-layer BERT protein LM pretrained on millions of unannotated sequences is fine-tuned end-to-end with a linear-chain CRF decoder that jointly predicts region labels and SP type at every position, using a multitag CRF loss with cosine-similarity regularization to enforce biologically plausible region boundaries [s:025][s:026][s:028][s:029].
- **Counterfactual:** Without the LM's evolutionary context, SignalP 5.0's performance on the two underrepresented types (Sec/SPIII with 113 examples and Tat/SPII with 36 examples) remained too low to be practically useful, leaving a major blind spot in metagenomic and cross-domain proteomics [s:005][s:009].

## 1. What Was the Problem?
Signal peptides (SPs) are short N-terminal amino acid sequences that control protein secretion and translocation in all living organisms, yet five distinct types exist—Sec/SPI, Sec/SPII, Sec/SPIII, Tat/SPI, and Tat/SPII—each with different substructures and cleavage enzymes [s:001][s:002]. Existing predictors like SignalP 5.0 could only detect three of these five types because the remaining two (Sec/SPIII and Tat/SPII) suffered from a severe lack of annotated training data: only 113 Sec/SPIII and 36 Tat/SPII sequences were available [s:005][s:006]. This data scarcity did not reflect biological rarity—these types exist throughout most organisms—but rather a bias toward well-studied species in curated databases [s:006]. Additionally, prior tools required knowledge of the organism's domain of origin (Eukarya, Archaea, Gram-positive, or Gram-negative bacteria) to perform optimally, making them inapplicable to metagenomic sequences of unknown provenance [s:006][s:012]. The dataset compiled for SignalP 6.0 contained 3,352 Sec/SPI, 2,261 Sec/SPII, 113 Sec/SPIII, 595 Tat/SPI, 36 Tat/SPII, 16,421 intracellular, and 2,615 transmembrane sequences [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was data scarcity compounded by organism-dependence. SignalP 5.0 relied on features engineered from sequence composition and evolutionary profiles, which required sufficient annotated examples per SP type to learn discriminative patterns [s:006]. For Sec/SPIII (113 examples) and Tat/SPII (36 examples), there simply were not enough labeled sequences to train reliable classifiers [s:005][s:009]. The problem was worsened by the fact that existing predictors needed the organism of origin to account for known structural differences in SPs across Eukarya, Archaea, and Gram-positive versus Gram-negative bacteria [s:006]. This requirement made them useless for metagenomic data where organism identity is unknown—a growing use case given that 1.7% of UniProt release 2021_02 entries (3.5 million sequences) have no organism specified [s:012]. Furthermore, SignalP 5.0's homology partitioning via CD-HIT clustered rather than strictly enforced identity thresholds, allowing data leakage between training and test sets that inflated reported performance [s:019][s:036].

## 3. What Solution Worked
SignalP 6.0 replaces hand-crafted features with a pretrained BERT protein language model (30 layers, trained on UniRef100) whose representations capture evolutionary context without requiring organism labels [s:007][s:025]. The LM is fine-tuned end-to-end with a linear-chain CRF that jointly predicts region labels (n-region, h-region, c-region) and SP type at each sequence position [s:025][s:026]. Region labels are generated via weak supervision using rule-based multitag labels that overlap, allowing the model flexibility in boundary placement while a cosine-similarity regularization term on amino acid distributions between adjacent regions prevents degenerate solutions [s:022][s:023][s:029][s:030]. The dataset was partitioned using the Gíslason et al. method at 30% sequence identity with strict enforcement, ensuring no homology leakage between folds [s:018]. Training used threefold nested cross-validation (outer threefold, inner twofold), Adamax optimization, and a slanted triangular learning rate over 15 epochs [s:033]. The result is a single multiclass model that detects all five SP types, predicts cleavage sites, identifies subregions, and works on sequences of unknown organism origin [s:014][s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Pretrained LM captures SP structure before fine-tuning:** t-SNE visualization of BERT representations shows that different SP types form distinct clusters, separated from non-SP sequences, even before any task-specific optimization [s:004][s:007].
2. **Organism tokens prepended to sequence:** Four additional randomly initialized embedding vectors represent organism group identifiers (Archaea, Eukarya, Gram-positive, Gram-negative), prepended to each input sequence before BERT encoding [s:025].
3. **Hidden states feed a linear-chain CRF:** The CRF models conditional probability of state sequences given hidden states, with a learnable transition matrix φ (C×C parameters) enforcing correct region ordering and a learnable emission mapping ψ from hidden-state dimension to C states [s:026][s:027].
4. **Multitag CRF loss handles overlapping region labels:** Since region borders lack a strict consensus definition, multiple labels can be true at a position; the loss sums over the set of true labels M_t at each position t [s:022][s:028].
5. **Cosine-similarity regularization prevents degenerate boundaries:** The model computes cosine similarity between amino acid distribution score vectors of adjacent regions (n vs. h, h vs. c) using CRF marginal probabilities, penalizing solutions where regions have similar composition [s:029][s:030][s:031].
6. **Global class probability from marginal sums:** For each SP class G, marginal probabilities of all CRF states belonging to G are summed and divided by sequence length, converting a C×T probability matrix to a G×1 vector [s:028].
7. **Viterbi decoding yields unambiguous predictions:** At inference, the most probable state sequence is computed via Viterbi decoding, and the cleavage site is inferred from the last predicted SP state [s:027].

## 5. Concrete Walkthrough / Core Equation
Consider the global class probability computation from Section 4, step 6: for a sequence of length T with C CRF states, the marginal probability matrix P of shape C×T is reduced to a G×1 class probability vector by summing marginals per class and dividing by T [s:028]. Below is a deterministic numpy verification of this formula using a small fixed example with 3 classes (Sec/SPI, Tat/SPI, non-SP) and 5 positions [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed marginal probability matrix: shape (C=3, T=5)
# Rows: Sec/SPI, Tat/SPI, non-SP; Columns: positions 0..4
P = np.array([
    [0.8, 0.7, 0.6, 0.1, 0.05],  # Sec/SPI states
    [0.1, 0.1, 0.1, 0.05, 0.02], # Tat/SPI states
    [0.1, 0.2, 0.3, 0.85, 0.93], # non-SP states
])

T = P.shape[1]  # sequence length = 5
# Sum marginals per class, divide by T
class_probs = P.sum(axis=1) / T

# Verify: class_probs[i] == sum(P[i,:]) / T
assert np.allclose(class_probs[0], (0.8+0.7+0.6+0.1+0.05)/5)
assert np.allclose(class_probs[1], (0.1+0.1+0.1+0.05+0.02)/5)
assert np.allclose(class_probs[2], (0.1+0.2+0.3+0.85+0.93)/5)
# Verify sum of class probs equals sum of all marginals / T
assert np.allclose(class_probs.sum(), P.sum() / T)
```

## 6. Verification & Where It Breaks
SignalP 6.0 was evaluated using Matthews correlation coefficient (MCC) computed in two settings: MCC1 (negative set = transmembrane + soluble only) and MCC2 (negative set includes all other SP types) [s:034]. For all categories except Tat/SPI in Archaea, SignalP 6.0 improved over retrained SignalP 5.0, with substantial gains on Sec/SPIII and Tat/SPII where SignalP 5.0 remained too low for practical use [s:009]. At sequence identities below 60% to training data, SignalP 6.0 outperformed SignalP 5.0, demonstrating better generalization to evolutionarily distant proteins [s:011]. The model does not require organism-of-origin information without reduced performance, making it applicable to metagenomic data [s:012]. However, SignalP 6.0 still relies on start codons being correctly identified before application [s:012]. The regularization can produce degenerate solutions (n-region collapsing to minimum length 2) for roughly half of random seeds tested, requiring those training runs to be stopped and discarded after one epoch [s:032]. Region predictions cannot be quantitatively benchmarked due to the absence of ground-truth region labels, only assessed qualitatively against known region properties [s:035].
