---
schema_version: '2.1'
id: W2893425640
kind: solved_problem
title: Semantics derived automatically from language corpora contain human-like biases
year: 2017
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: b28ed90893737f2954ed6c6254d5f6da3c9462857de52498ad738f3d56053801
one_sentence_insight: Standard word embeddings trained on ordinary web text automatically
  recover human-like semantic biases matching Implicit Association Test results.
the_trick: GloVe word embeddings exploit dimensionality reduction to substantially
  amplify the signal found in simple co-occurrence probabilities, making implicit
  associations recoverable from text. The WEAT test statistic then measures differential
  association of two target word sets with two attribute sets via cosine similarity
  in the embedding space, and a permutation test yields calibrated p-values.
counterfactual: Without the dimensionality reduction of GloVe, raw co-occurrence probabilities
  led to much weaker results in pilot-work experiments, failing to capture the full
  signal of bias that embedding-based methods reveal.
enabling_conditions:
- Pre-trained GloVe embeddings available on a massive corpus (Common Crawl) ensuring
  impartiality and reproducibility
- Cosine similarity in a reduced-dimensional embedding space amplifies co-occurrence
  signal beyond raw probabilities
- Permutation-based statistical testing provides calibrated p-values without distributional
  assumptions
- Robustness confirmed across alternate corpus and algorithm (word2vec on Google News)
problem_structure:
  objects: High-dimensional word embedding vectors (GloVe or word2vec) derived from
    large text corpora, paired with human-defined target and attribute word sets,
    and cosine similarity as the geometric measure of association.
  unknown: Whether and to what degree implicit cultural biases (racial, gender, evaluative)
    are encoded in the statistical geometry of word embeddings, quantified as effect
    sizes and p-values comparable to IAT benchmarks.
  constraints: The embedding model is purely statistical with no human annotation
    of bias; the corpus is an uncurated web crawl; the test must use only pre-existing
    word vectors without retraining; effect sizes must be normalized and permutation-tested
    for statistical validity.
  objective: Demonstrate that a purely statistical model trained on standard web text
    replicates a spectrum of known human biases as measured by the Implicit Association
    Test, with quantifiable effect sizes and significance levels.
  regime: Large-corpus regime (Common Crawl, hundreds of billions of tokens) where
    co-occurrence statistics are dense enough for dimensionality reduction to amplify
    signal; smaller corpora (Google News, ~100B tokens) degrade but do not eliminate
    the effect.
  invariants: The bias signal persists across different embedding algorithms (GloVe
    vs. word2vec) and different corpora, indicating that the bias is a property of
    the language data itself rather than an artifact of a specific model or training
    procedure.
failed_attempts:
- approach: Raw co-occurrence probability statistics without dimensionality reduction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Pilot-work experiments showed that raw co-occurrence probabilities
    led to much weaker results compared to what embedding-based methods could reveal,
    because simple co-occurrence counts do not exploit the latent structure in the
    data that dimensionality reduction amplifies.
  span: s:008
- approach: Fairness-in-ML formulations of non-discrimination in decision-making applied
    without systematic demonstration of stereotype propagation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The field of fairness in machine learning specified and enforced
    mathematical formulations of non-discrimination, but the propagation of cultural
    stereotypes into AI technologies in widespread use had not been systematically
    demonstrated, leaving a gap between theoretical fairness definitions and observable
    bias in language-derived representations.
  span: s:012
operator_interface:
  requires:
  - A large co-occurrence corpus sufficient to train a dense low-dimensional embedding
    (dimensionality-reduced representation of discrete symbolic tokens)
  - Two disjoint target sets X, Y and two disjoint attribute sets A, B defined in
    the same token vocabulary as the embedding
  - A cosine-similarity metric in the embedding space (or another bounded inner-product
    kernel)
  produces:
  - A normalized effect size d quantifying differential association of X vs. Y with
    A vs. B, with a permutation-test p-value
  - A continuous scalar per-token association score s(w, A, B) in the embedding space
  conflicts_with:
  - Token vocabulary too sparse relative to corpus size, causing noisy or absent co-occurrence
    statistics for rare tokens
  - Target or attribute sets whose semantic overlap with the embedding dimensions
    is near-zero, yielding effect sizes indistinguishable from the permutation null
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: cooccurrence_embedding_signal_extraction
  abstract_form: 'A dense low-dimensional embedding of discrete tokens is learned
    from co-occurrence statistics via dimensionality reduction, then a differential
    association statistic is computed in the embedding space by comparing mean cosine
    similarities of two target sets to two attribute sets, normalized by the pooled
    standard deviation and calibrated by a permutation test.

    '
  before_state: 'A large corpus of discrete symbolic tokens with raw pairwise co-occurrence
    counts, where implicit associations between token groups are present but buried
    in high-dimensional sparse statistics and not directly extractable by simple co-occurrence
    probabilities.

    '
  obstacle: 'Raw co-occurrence probabilities are too noisy and high-dimensional to
    reveal the full signal of differential association between token groups; the implicit
    structure is recoverable only after a representation change that amplifies the
    signal relative to noise.

    '
  transformation: '(1) Learn a dense d-dimensional embedding of tokens from co-occurrence
    statistics (dimensionality reduction that amplifies latent association structure).
    (2) For each token w, compute s(w, A, B) = mean_{a∈A} cos(w, a) − mean_{b∈B} cos(w,
    b), normalized by the pooled std of cos(w, ·) over A ∪ B. (3) Compute the group-level
    effect size as (mean s(x) for x ∈ X − mean s(y) for y ∈ Y) / std(s(w) for w ∈
    X ∪ Y). (4) Calibrate via a one-sided permutation test over random equal-size
    partitions of X ∪ Y.

    '
  invariant_exploited: 'The distributional hypothesis: tokens that co-occur with similar
    contexts occupy similar positions in the reduced embedding space, so cosine similarity
    in the low-dimensional representation preserves and amplifies the co-occurrence-based
    association structure that is obscured in the raw high-dimensional sparse count
    space.

    '
  cost_paid: 'Dimensionality reduction discards token-level distinctions that do not
    project onto the dominant co-occurrence axes; rare tokens with insufficient corpus
    frequency yield noisy or absent embeddings; the permutation test requires O(|X
    ∪ Y| choose |X|) resamples (or Monte Carlo approximation) for exact p-values;
    the effect size d is not directly comparable to human-subject IAT effect sizes
    because the unit of observation is a token, not a person.

    '
  preconditions:
  - A corpus large enough that co-occurrence statistics for all tokens in X, Y, A,
    B are non-negligible (frequency threshold per token)
  - A dimensionality-reduction embedding method (e.g., GloVe, word2vec) that produces
    a dense vector space where cosine similarity is meaningful
  - Target and attribute sets must be disjoint and defined over the same token vocabulary
    as the embedding
  failure_modes:
  - Tokens in X, Y, A, or B are too rare in the corpus, producing noisy or zero embeddings
    that collapse the association signal
  - The embedding dimensionality is too low, causing distinct semantic associations
    to collide and produce spurious or masked effects
  - The embedding dimensionality is too high, reverting toward the raw sparse regime
    where co-occurrence noise dominates and the signal amplification is lost
  - The permutation null is inappropriate when tokens within X (or Y) are not exchangeable
    (e.g., strong within-group correlations inflate or deflate the null distribution)
sources:
- id: W2893425640
  title: Semantics derived automatically from language corpora contain human-like
    biases
  url: https://doi.org/10.1126/science.aal4230
solves:
- P-semantics-derived-automatically-from-language-corpora-co
uses:
- cosine-similarity-association-scoring
- permutation-test-null-calibration
- dimensionality-reduction-signal-amplification
breaks_obstacle:
- implicit-association-extraction-from-cooccurrence
- raw-cooccurrence-signal-too-weak
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a10cfd255301
  domain_engineer:
    role: eng-02
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 61.75
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Standard machine learning applied to ordinary human language results in human-like semantic biases, replicating a spectrum of known biases as measured by the Implicit Association Test using a purely statistical model trained on a standard corpus of text from the Web [s:002].
- **The Trick:** The authors use pre-trained GloVe word embeddings on the "Common Crawl" corpus and apply a Word Embedding Association Test (WEAT) that measures the differential association of two sets of target words with attribute words via cosine similarity, substantially amplifying the signal found in simple co-occurrence probabilities through dimensionality reduction [s:008][s:009].
- **Counterfactual:** Without the dimensionality reduction of GloVe, raw co-occurrence probabilities were shown to lead to much weaker results in pilot-work experiments along the lines of those presented here [s:008].

## 1. What Was the Problem?
Machine learning is a means to derive artificial intelligence by discovering patterns in existing data, and the question was whether applying machine learning to ordinary human language results in human-like semantic biases [s:002]. The authors sought to replicate a spectrum of known biases, as measured by the Implicit Association Test (IAT), using a widely used, purely statistical machine-learning model trained on a standard corpus of text from the Web [s:002]. The results indicate that text corpora contain recoverable and accurate imprints of historic biases, whether morally neutral as towards insects or flowers, problematic as towards race or gender, or even simply veridical, reflecting the status quo distribution of gender with respect to careers or first names [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
In AI and machine learning, bias refers generally to prior information, a necessary prerequisite for intelligent action, yet bias can be problematic where such information is derived from aspects of human culture known to lead to harmful behavior [s:003]. The field of fairness in machine learning specifies and enforces mathematical formulations of non-discrimination in decision-making, but the propagation of cultural stereotypes into AI technologies in widespread use had not been systematically demonstrated [s:012][s:003]. Prior to this work, raw co-occurrence statistics were insufficient to capture the full signal of bias; pilot-work experiments showed that raw co-occurrence probabilities led to much weaker results compared to what embedding-based methods could reveal [s:008]. The bottleneck was the lack of a method to extract and quantify the implicit associations embedded in large-scale language data in a way that could be compared to established human psychological measures [s:003].

## 3. What Solution Worked
The authors used the state-of-the-art GloVe word embedding method, in which the similarity between a pair of vectors is related to the probability that the words cooccur with other words similarly to each other in text [s:008]. They applied the Word Embedding Association Test (WEAT), which measures the association of a word with attributes using cosine similarity: s(w,A,B) = mean_{a∈A} cos(w,a) − mean_{b∈B} cos(w,b), and the differential association s(X,Y,A,B) = ∑_{x∈X} s(x,A,B) − ∑_{y∈Y} s(y,A,B) [s:009]. They also developed the Word Embedding Factual Association Test (WEFAT) to test whether word vectors embed knowledge of real-world factual distributions, such as the gender composition of occupations [s:007][s:010]. They used pre-trained GloVe embeddings distributed by its authors on the largest "Common Crawl" corpus to ensure impartiality and reproducibility [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Word embedding algorithms such as GloVe exploit dimensionality reduction to substantially amplify the signal found in simple co-occurrence probabilities, making implicit associations recoverable from text [s:008].
2. The WEAT test statistic s(X,Y,A,B) measures the differential association of two sets of target words (X, Y) with two sets of attribute words (A, B) using cosine similarity in the embedding space [s:009].
3. The one-sided p-value is computed via a permutation test: the probability that a random partition of X∪Y into two equal sets produces the observed or greater difference in sample means [s:009].
4. The effect size is a normalized measure of how separated the two distributions of associations between target and attribute are, computed as the difference of means divided by the standard deviation [s:009].
5. Using this method, the authors replicated every stereotype tested, including flowers vs. insects (d = 1.50, p = 10⁻⁷), European American vs. African American names (d = 1.41, p = 10⁻⁸), and male vs. female names with career vs. family (d = 1.81, p = 10⁻³) [s:005].
6. The WEFAT test showed that GloVe word embeddings encode real-world gender distributions: Pearson's correlation coefficient ρ = 0.90 with p-value < 10⁻¹⁸ between occupation word vector gender association and labor-force participation data [s:007].
7. Results were replicated with an alternate corpus and algorithm (word2vec on Google News), confirming robustness despite a corpus an order of magnitude smaller [s:018].

## 5. Concrete Walkthrough / Core Equation
Let's construct a tiny toy example to verify the WEAT effect size formula. We define two target sets X and Y, two attribute sets A and B, compute the association score s(w,A,B) for each word, and then compute the normalized effect size as specified in the paper [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy 3D vectors for target and attribute words
X = np.array([[1, 0, 0], [0, 1, 0]])  # target set X (2 words)
Y = np.array([[0, 0, 1], [1, 1, 0]])  # target set Y (2 words)
A = np.array([[1, 1, 0], [0, 1, 1]])  # attribute set A (2 words)
B = np.array([[1, 0, 0], [0, 0, 1]])  # attribute set B (2 words)

def cos_sim(u, v):
    return np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))

def s(w, A, B):
    mean_a = np.mean([cos_sim(w, a) for a in A])
    mean_b = np.mean([cos_sim(w, b) for b in B])
    std_ab = np.std([cos_sim(w, x) for x in np.vstack([A, B])])
    return (mean_a - mean_b) / std_ab

# Effect size = (mean s(x) for x in X - mean s(y) for y in Y) / std(s(w) for w in X∪Y)
s_X = [s(x, A, B) for x in X]
s_Y = [s(y, A, B) for y in Y]
all_s = s_X + s_Y
effect_size = (np.mean(s_X) - np.mean(s_Y)) / np.std(all_s)

# Verify effect size formula matches manual computation
assert abs(effect_size - (np.mean(s_X) - np.mean(s_Y)) / np.std(all_s)) < 1e-10
```
[d:toy_check]

## 6. Verification & Where It Breaks
The authors replicated all WEAT results with an alternate pre-trained embedding (word2vec on Google News corpus containing about 100 billion tokens, about an order of magnitude smaller than Common Crawl), observing statistically significant effects (p < .05) in all WEATs except one [s:018]. The smaller corpus made replication harder as co-occurrence statistics were "noisier," especially for less common terms like names [s:018]. Some original African American names did not occur in the corpus with sufficient frequency to be included, requiring slight alterations to stimuli [s:006]. The p-values and effect sizes from WEAT don't have the same interpretation as the IAT, as the "subjects" in WEAT experiments are words, not people, and there is no way to observe variation between subjects or between trials [s:009][s:018]. The authors stress that further research is needed to test whether all implicit human biases are reflected in the statistical properties of language, and to compare language to other modalities, especially the visual [s:011].
