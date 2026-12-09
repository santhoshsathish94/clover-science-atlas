---
schema_version: '2.1'
id: PMC-8053943
kind: solved_problem
title: Biological structure and function emerge from scaling unsupervised learning
  to 250 million protein sequences
year: 2021
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: ffa35d138ff31740ed9be4dce1b517648c23cb5de71c7cc5f32f03345d4a151d
one_sentence_insight: A large Transformer trained with masked language modeling on
  250 million protein sequences learns secondary structure, tertiary contacts, remote
  homology, and mutational effects without any supervised biological labels.
the_trick: Apply a 34-layer Transformer (~670M parameters) to character-level amino
  acid sequences using a masked language modeling objective, training on high-diversity
  clustered data (UR50/S) that reweights loss toward evolutionary diversity. The self-attention
  mechanism explicitly constructs pairwise interactions between all sequence positions,
  directly modeling residue-residue interactions critical for protein structure.
counterfactual: Without the scale of 250M sequences and high-capacity Transformer
  architecture, the model underfits severely — even the largest models trained on
  100% of UR50/S show underfitting, and smaller Transformers (6–12 layers) achieve
  substantially worse ECE than the 34-layer model.
enabling_conditions:
- Access to 250 million protein sequences from UniParc spanning 86 billion amino acids
- UR50/S clustering strategy that reweights training loss toward evolutionary diversity
  rather than over-representing large families
- Transformer self-attention architecture that explicitly models pairwise residue
  interactions
- Masked language modeling objective that forces learning of inter-residue dependencies
  from corrupted context
- Sufficient model capacity (34 layers, ~670M parameters) to represent breadth of
  biological variation
problem_structure:
  objects: Character-level amino acid sequences (strings over a 25-symbol alphabet)
    drawn from UniParc, clustered into UniRef50 groups; each sequence is a token sequence
    of variable length up to ~1000 residues.
  unknown: A mapping from each amino acid position to a rich learned representation
    (embedding vector) that simultaneously encodes secondary structure, tertiary contacts,
    remote homology, orthology, and mutational effects — all without supervised labels.
  constraints: No supervised biological annotations (no structural labels, no MSA
    alignments, no functional labels) are available during training. Protein sequences
    result from a process greatly dissimilar to natural language, so naive transfer
    of language-model assumptions may not hold. Training data contains phylogenetic
    bias, experimental biases, and random genetic drift alongside genuine biological
    constraints.
  objective: Minimize masked language modeling negative log-likelihood (equivalently,
    minimize Exponentiated Cross Entropy ECE = 2^L_MLM) on held-out UniRef50 clusters,
    thereby maximizing the biological information encoded in learned representations.
  regime: Large-scale unsupervised regime with 250M sequences (86B amino acids) and
    ~670M model parameters; the model operates in an underfitting regime even at full
    data scale, indicating the information-theoretic ceiling has not been reached.
  invariants: The 20 standard amino acid token vocabulary; the evolutionary constraint
    that functionally equivalent residues across homologous proteins tend to share
    physicochemical properties; the correspondence between sequence-level masking
    and the biological principle that residue identity is context-dependent.
failed_attempts:
- approach: Direct coupling analysis and Markov random field methods
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods require constructing multiple sequence alignments for
    individual protein families, which restricts analysis to within-family mutational
    patterns and cannot capture cross-family evolutionary diversity at scale.
  span: s:009
- approach: Traditional sequence alignment and HMM-based search methods (e.g., HHblits)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods detect homology through explicit alignment but do not
    produce rich learned representations encoding multiple biological properties simultaneously,
    limiting their scope to single-task homology detection.
  span: s:038
- approach: Smaller models — LSTM bidirectional language models (~113M params) and
    shallow Transformers (6–12 layers)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: 'Lower-capacity architectures cannot represent the breadth of biological
    variation: LSTM achieves ECE of 13.5 and a 12-layer Transformer reaches ECE of
    10.45, both far from the 8.46 achieved by the 34-layer model, indicating insufficient
    capacity to exploit the full evolutionary diversity in 250 million sequences.'
  span: s:022
operator_interface:
  requires:
  - A large corpus of sequential symbolic tokens (>=10^8 tokens) exhibiting long-range
    statistical dependencies
  - A tokenization scheme that exposes discrete sub-unit vocabulary (e.g., 20-character
    amino-acid alphabet)
  - Sufficient compute budget to train a deep (>=30 layer) Transformer with >=10^8
    parameters
  produces:
  - A dense vector representation per token position encoding physicochemical, structural,
    and evolutionary properties simultaneously
  - A single unified embedding space in which remote homology, secondary structure,
    and mutational effect are linearly decodable
  - A calibrated per-token uncertainty estimate (ECE) reflecting genuine generalization
    on held-out clusters
  conflicts_with:
  - Regimes where explicit pairwise alignment (HMM-based) at high sequence similarity
    outperforms embedding nearest-neighbor search
  - Tasks requiring direct end-to-end prediction of continuous 3D coordinates without
    a downstream structural head
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'Train a high-capacity sequence-to-sequence neural network with a
    masked-token-prediction objective on a massive, diversity-reweighted corpus of
    sequential symbolic data, so that the learned internal representation amortizes
    the cost of inferring latent structural, functional, and evolutionary constraints
    from raw token sequences into a single forward pass.

    '
  before_state: 'A large corpus of sequential symbolic tokens with no explicit labels
    for structural, functional, or evolutionary properties; latent dependencies between
    distant token positions exist but are inaccessible without per-family alignment
    or supervised annotation.

    '
  obstacle: 'Prior methods require constructing per-family multiple alignments (restricting
    scope to within-family analysis) or lack sufficient model capacity to represent
    the breadth of cross-family variation encoded in the full corpus; no single model
    can simultaneously capture multiple heterogeneous property types from raw sequences
    alone.

    '
  transformation: 'Scale a deep Transformer (>=30 layers, >=10^8 parameters) trained
    with a masked language modeling objective on a diversity-reweighted clustered
    corpus (>=10^8 tokens), forcing self-attention layers to learn explicit pairwise
    interactions between all token positions; the resulting frozen representation
    maps each token to a dense vector encoding multiple latent properties simultaneously.

    '
  invariant_exploited: 'Evolutionary constraint on token sequences induces long-range
    statistical dependencies that are learnable by self-attention; diversity reweighting
    ensures the model learns generalizable constraints rather than memorizing over-represented
    families, exploiting the fact that conserved dependencies across diverse sequences
    reflect genuine latent structure.

    '
  cost_paid: 'Very large compute budget (hundreds of GPU-hours for training a ~670M-parameter
    model on 250M sequences); the model underfits even at full data scale, indicating
    residual capacity cost; embedding-based homology detection is inferior to explicit
    alignment methods at high sequence similarity; representations encode phylogenetic
    and experimental biases alongside genuine constraints.

    '
  preconditions:
  - Corpus must contain >=10^8 tokens spanning high evolutionary diversity (clustered
    to prevent family over-representation)
  - Token vocabulary must be discrete and finite (enabling masked-token prediction
    as a well-defined pretext task)
  - Latent dependencies between token positions must be long-range enough that local
    n-gram statistics are insufficient
  - Compute budget must support training a deep Transformer (>=30 layers) to convergence
    without saturation
  failure_modes:
  - Underfitting at maximum data scale indicates the model has not yet saturated available
    information, leaving predictive signal on the table
  - At high sequence similarity, explicit alignment-based methods outperform embedding
    nearest-neighbor search, so the operator cannot replace alignment when similarity
    is high
  - Learned representations entangle genuine biological constraints with phylogenetic
    bias, experimental bias, and stochastic drift, limiting interpretability without
    downstream probing
  - The operator does not directly produce continuous structural predictions (e.g.,
    3D coordinates) without a task-specific downstream head
sources:
- id: PMC-8053943
  title: Biological structure and function emerge from scaling unsupervised learning
    to 250 million protein sequences
  url: https://doi.org/10.1073/pnas.2016239118
solves:
- P-biological-structure-and-function-emerge-from-scaling-un
uses:
- masked-language-modeling-self-supervised-pretext
- high-diversity-clustered-corpus-reweighting
- deep-transformer-self-attention-pairwise-interaction
breaks_obstacle:
- within-family-alignment-restriction-of-coupling-analysis
- insufficient-model-capacity-for-evolutionary-diversity
- single-property-only-output-of-alignment-methods
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: eae981812348
  domain_engineer:
    role: eng-13
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 64.19
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Training a deep Transformer with masked language modeling on 250 million protein sequences (86 billion amino acids) from UniParc produces learned representations that encode secondary structure, tertiary contacts, remote homology, and mutational effects — all without any supervised biological annotation [s:003][s:004].
- **The Trick:** Apply a 34-layer Transformer (~670M parameters) to character-level amino acid sequences using a masked language modeling objective, training on high-diversity clustered data (UR50/S), which forces the model to learn evolutionary constraints rather than memorize sequence families [s:016][s:024][s:025].
- **Counterfactual:** Without the scale of 250M sequences and high-capacity Transformer architecture, the model would underfit — even the largest models trained on 100% of UR50/S show underfitting, and smaller Transformers (6–12 layers) achieve worse ECE than the 34-layer model despite comparable or larger LSTM baselines [s:023][s:024][s:025].

## 1. What Was the Problem?

The central problem is whether biological structure and function — secondary structure, tertiary contacts, remote homology, mutational effects — can be extracted from protein sequence data alone, without any supervised labels or prior structural knowledge [s:003][s:004]. Protein sequence databases have grown exponentially, containing 250 million sequences spanning 86 billion amino acids, yet extracting predictive biological information from this evolutionary record has remained unsolved [s:005][s:014]. The challenge is that protein sequences result from a process greatly dissimilar to natural language, making it uncertain whether models effective for language transfer across this domain difference [s:008]. Prior methods like direct coupling analysis require multiple sequence alignments of individual protein families, limiting their scope to within-family analysis rather than capturing evolutionary diversity at scale [s:009][s:010]. The goal is to fit a single model to many diverse sequences from across evolution and discover what biological properties emerge in its learned representations [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior approaches were bottlenecked by three fundamental limitations. First, direct coupling analysis and Markov random field methods require constructing multiple sequence alignments for individual protein families, which restricts analysis to within-family mutational patterns and cannot capture cross-family evolutionary diversity [s:009][s:010]. Second, traditional sequence alignment and search methods (HMM-based approaches like HHblits) detect homology through explicit alignment but do not produce rich learned representations encoding multiple biological properties simultaneously [s:038][s:039]. Third, smaller models lack capacity: LSTM bidirectional language models with ~113M parameters achieve ECE of 13.5, while even a 12-layer Transformer with 85.1M parameters reaches only ECE of 10.45 — both far from the 8.46 achieved by the 34-layer model [s:022][s:023][s:024]. The bottleneck was not conceptual but architectural and data-driven: existing models could not exploit the full evolutionary diversity encoded in 250 million sequences, and lower-capacity architectures could not represent the breadth of biological variation [s:014][s:021].

## 3. What Solution Worked

The solution is ESM-1b: a 34-layer Transformer with approximately 670M parameters trained using masked language modeling on 250 million protein sequences from UniParc, specifically the high-diversity UR50/S dataset [s:016][s:024][s:025]. The training objective masks a fraction of amino acids and trains the network to predict them from context, forcing the model to learn dependencies between masked sites and unmasked sequence regions [s:016]. The Transformer architecture's self-attention mechanism explicitly constructs pairwise interactions between all positions, directly representing residue-residue interactions [s:015]. Training on UR50/S (UniRef50 representative sequences) reweights the loss toward more diverse sequences, improving generalization over low-diversity UR100 data [s:018][s:024]. The resulting model achieves ECE of 8.46 on held-out UniRef50 clusters, meaning it chooses among approximately 8.46 amino acids per prediction [s:024]. The learned representations encode physicochemical properties, orthology relationships, remote homology at fold and superfamily levels, and MSA-aligned residue correspondences — all emerging purely from unsupervised sequence learning [s:029][s:031][s:038][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data preparation:** UniParc's 250 million sequences are clustered into UniRef50 groups; the UR50/S dataset uses representative sequences, reweighting the masked language modeling loss toward evolutionary diversity rather than over-representing large families [s:017][s:018].

2. **Architecture selection:** A 34-layer Transformer (~670M parameters) is chosen over LSTMs because self-attention explicitly constructs pairwise interactions between all sequence positions, directly modeling residue-residue interactions critical for protein structure [s:015][s:023].

3. **Masked language modeling:** Each input sequence has a fraction of amino acids replaced with mask tokens; the model minimizes negative log-likelihood of predicting true amino acids from corrupted context, forcing it to learn dependencies between masked and unmasked sites [s:016].

4. **Scaling to capacity:** Increasing from 6-layer (42.6M params, ECE 11.79) to 12-layer (85.1M params, ECE 10.45) to 34-layer (670M params, ECE 8.46) shows consistent improvement, with underfitting even at 100% data suggesting further capacity gains are possible [s:023][s:024][s:025].

5. **Representation emergence:** After training, t-SNE projection of output embeddings reveals clustering of hydrophobic, polar, and aromatic residues organized by molecular weight and charge — biochemical knowledge learned without supervision [s:028][s:029][s:030].

6. **Homology encoding:** Orthologous genes cluster densely in the trained representation space (absent in untrained space), and PCA recovers species and orthology as primary axes of linear variation [s:031][s:032][s:033].

7. **Remote homology detection:** Vector nearest-neighbor queries on learned embeddings detect remote homologs at fold level with performance similar to HHblits (state-of-the-art HMM method), while superfamily-level detection approaches HMM performance [s:037][s:038][s:039].

8. **MSA correspondence:** Cosine similarity between residue representations shows a marked shift between MSA-aligned and unaligned pairs, indicating the model implicitly learns family-level alignment without access to MSAs during training [s:040][s:041][s:042].

## 5. Concrete Walkthrough / Core Equation

The core training objective is the masked language modeling loss: $\mathcal{L}_{MLM} = \mathbb{E}_{x \sim X} \mathbb{E}_M \sum_{i \in M} -\log p(x_i | x_{\setminus M})$ [s:016]. This minimizes the negative log-likelihood of predicting each masked amino acid given the corrupted sequence context. The evaluation metric is Exponentiated Cross Entropy (ECE) = $2^{\mathcal{L}_{MLM}}$, which describes the mean uncertainty of the model among its set of options for every prediction, ranging from 1 (perfect) to 25 (random among 25 unique amino acid tokens) [s:019].

```python
# [d:toy_check]
import numpy as np

# Verify ECE formula: ECE = 2^(L_MLM)
# For a model with L_MLM = 3.08 (log base 2), ECE should be ~8.46
L_MLM = np.log2(8.46)  # inverse of ECE = 2^L
ECE_computed = 2 ** L_MLM
assert abs(ECE_computed - 8.46) < 1e-10, f"ECE formula failed: {ECE_computed}"

# Verify MLM loss for a toy example:
# Sequence of 5 amino acids, mask positions {1, 3}
# Model predicts: p(true at pos 1) = 0.5, p(true at pos 3) = 0.25
# L_MLM = -(log2(0.5) + log2(0.25)) / 2 = -(−1 + −2) / 2 = 1.5
p1, p3 = 0.5, 0.25
L_MLM_toy = -(np.log2(p1) + np.log2(p3)) / 2
assert abs(L_MLM_toy - 1.5) < 1e-10, f"Toy MLM loss failed: {L_MLM_toy}"

# Verify ECE for toy model: ECE = 2^1.5 ≈ 2.83
ECE_toy = 2 ** L_MLM_toy
assert abs(ECE_toy - 2.8284271247461903) < 1e-10, f"Toy ECE failed: {ECE_toy}"
```

[d:toy_check]

## 6. Verification & Where It Breaks

**Verification:** The model's representations are verified through multiple independent probes. Remote homology detection at the fold level achieves AUC and Hit-10 scores comparable to HHblits, a state-of-the-art HMM-based method using three iterations of sequence search [s:038][s:039]. At the superfamily level, where sequence similarity is higher, HMM performance is better but Transformer embeddings are close [s:038]. The ECE metric of 8.46 on held-out UniRef50 clusters (with all sequences from held-out clusters removed from pretraining) demonstrates genuine generalization rather than memorization [s:017][s:024]. Increasing training data from 0.1% to 100% of UR50/S shows the expected monotonic improvement, confirming the scaling relationship [s:025].

**Where it breaks:** Underfitting is observed even for the largest models trained on 100% of UR50/S, suggesting the model has not yet saturated the information available in the data [s:025]. At the superfamily level of homology detection, HMM-based methods still outperform Transformer embeddings, indicating that explicit alignment-based methods retain an advantage when sequence similarity is higher [s:038]. The model's representations are learned purely from sequence statistics and may encode phylogenetic bias, experimental biases, and random genetic drift alongside genuine biological constraints [s:026]. The paper does not demonstrate direct prediction of 3D atomic coordinates or binding affinities — the representations encode structural information identifiable by linear projections, but the paper stops short of end-to-end structure prediction [s:004][s:008].
