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
one_sentence_insight: Standard word embeddings trained on ordinary web text automatically reproduce human
  implicit biases, matching every stereotype measured by the Implicit Association Test.
the_trick: The authors built the Word Embedding Association Test (WEAT), which computes cosine similarities
  between GloVe word embedding vectors to measure differential associations between target and attribute
  word sets. The key mechanism is that GloVe's dimensionality reduction amplifies the weak bias signal
  buried in raw co-occurrence counts into a strong, statistically detectable effect, yielding effect sizes
  from d = 1.06 to d = 1.81 across all eight replicated IAT stereotypes.
counterfactual: Without GloVe's dimensionality reduction, raw co-occurrence probabilities produce much
  weaker association signals that fail to reach statistical significance, as confirmed by pilot experiments.
  The structured biases embedded in language remain invisible to simple counting statistics.
enabling_conditions:
- Pre-trained GloVe word embeddings from a very large corpus (Common Crawl) providing high-quality vector
  representations
- Dimensionality reduction that amplifies weak co-occurrence signals into strong geometric associations
- A permutation test framework to compute p-values without assuming human-subject variability
- Availability of a rich, naturally occurring text corpus reflecting real-world cultural biases without
  curation
problem_structure:
  objects: Pre-trained word embedding vectors (GloVe or word2vec) representing words as points in a high-dimensional
    vector space, along with curated sets of target words and attribute words drawn from psychology's
    IAT stimulus lists.
  unknown: Whether and to what degree the geometric structure of word embedding space encodes the same
    differential associations that human subjects exhibit in reaction-latency-based Implicit Association
    Tests.
  constraints: The embedding model is fixed and pre-trained; no retraining or fine-tuning is applied.
    Target words must be frequent enough in the corpus to appear in the embedding vocabulary. The test
    must operate purely on static word vectors without access to sentence context or multiple senses of
    a word.
  objective: Replicate every known IAT effect size and pattern using a purely statistical measure on word
    embeddings, demonstrating that language corpora contain recoverable imprints of cultural bias.
  regime: Large-corpus regime with billions of tokens (Common Crawl) where word co-occurrence statistics
    are dense enough for stable embedding vectors, and where dimensionality reduction can separate signal
    from noise.
  invariants: The direction and sign of each association (e.g., flowers more associated with pleasant
    than insects) must remain consistent across different embedding models and corpus sizes, as verified
    by replication on word2vec/Google News embeddings.
failed_attempts:
- approach: Raw co-occurrence probability statistics between word pairs without dimensionality reduction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Pilot experiments using raw co-occurrence probabilities instead of GloVe embeddings showed
    much weaker results, because simple co-occurrence counts do not amplify the signal enough to reveal
    the structured biases embedded in language.
  span: s:008
- approach: Human-subject Implicit Association Test (IAT) as the sole method for measuring implicit bias
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The IAT relied on human reaction latencies, making it expensive and slow to apply at
    scale, and there was no computational method to test whether the same bias patterns existed in the
    statistical structure of language corpora without human subjects in the loop.
  span: s:003
operator_interface:
  requires:
  - A pre-trained dense vector embedding of items in a shared metric space (e.g., GloVe or word2vec)
  - Two disjoint target sets X, Y and two disjoint attribute sets A, B defined over the same vocabulary
  - Sufficient corpus frequency so that all target and attribute items are represented in the embedding
  produces:
  - A scalar effect size d quantifying differential association of X vs Y with attribute A vs B
  - A one-sided p-value from a permutation test over all equal-size partitions of X∪Y
  - Optionally, a linear-regression R² predicting a real-world property from association scores (WEFAT
    variant)
  conflicts_with:
  - Items too infrequent in the corpus to appear in the embedding (no vector available)
  - Items with polysemous meanings collapsed into a single vector by the embedding model
  - Domains where the embedding model's training corpus does not reflect the relevant distributional statistics
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: lossy_embedding_projection_for_signal_amplification
  abstract_form: 'A high-dimensional embedding trained via dimensionality reduction on co-occurrence statistics
    amplifies weak differential-association signals that are undetectable in raw co-occurrence counts,
    enabling a cosine-similarity-based test statistic with permutation-test calibration to recover structured
    biases.

    '
  before_state: 'A set of items represented as sparse co-occurrence counts over a large vocabulary, where
    pairwise association signals are too weak and noisy to distinguish structured patterns from background
    noise.

    '
  obstacle: 'Raw co-occurrence probabilities do not amplify the signal sufficiently; the differential
    association between two target sets and two attribute sets is buried in noise, making it impossible
    to detect structured biases or patterns with simple counting statistics.

    '
  transformation: 'Map each item to a dense low-dimensional vector via a pre-trained embedding model (dimensionality
    reduction on co-occurrence statistics), then compute a differential association score s(X,Y,A,B) as
    the difference of mean cosine similarities, calibrated by a permutation test over all equal-size partitions.

    '
  invariant_exploited: 'The cosine similarity in the reduced embedding space preserves and amplifies the
    relative co-occurrence structure: items that co-occur with similar distributional contexts are mapped
    to nearby vectors, so the angular difference between target-attribute pairs encodes the differential
    association signal that raw counts cannot isolate.

    '
  cost_paid: 'Dimensionality reduction inherently discards information (polysemy is collapsed into a single
    vector); items below the corpus frequency threshold are entirely absent from the embedding; the embedding
    model''s training corpus biases which associations are recoverable; the permutation test is computationally
    expensive (exponential in set size without sampling).

    '
  preconditions:
  - A pre-trained dense embedding model exists for the item domain, trained on a corpus large enough to
    cover all target and attribute items
  - Target and attribute sets are disjoint and defined over the same vocabulary as the embedding
  - All items in X, Y, A, B have sufficient corpus frequency to be represented in the embedding
  failure_modes:
  - Items too infrequent in the training corpus are absent from the embedding, silently dropping them
    from the analysis
  - Polysemous items are collapsed into a single vector, conflating distinct meanings and producing misleading
    association scores
  - The embedding model's training corpus may not reflect the distributional statistics of the target
    domain, limiting generalizability
  - The p-value and effect size from the permutation test do not have the same interpretive semantics
    as human-subject reaction-time measures (no within-subject variance)
sources:
- id: W2893425640
  title: Semantics derived automatically from language corpora contain human-like biases
  url: https://doi.org/10.1126/science.aal4230
solves:
- P-semantics-derived-automatically-from-language-corpora-co
uses:
- cosine-similarity-differential-association
- dimensionality-reduction-signal-amplification
- permutation-test-effect-size
breaks_obstacle:
- weak-signal-in-raw-co-occurrence-statistics
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.07
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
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
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Standard machine learning applied to ordinary human language results in human-like semantic biases, replicating a spectrum of known biases as measured by the Implicit Association Test using a purely statistical model trained on a standard corpus of text from the Web [s:002].
- **The Trick:** The authors developed the Word Embedding Association Test (WEAT), which measures the differential association of two sets of target words with attribute sets by computing cosine similarities between GloVe word embedding vectors, substantially amplifying the signal found in simple co-occurrence probabilities through dimensionality reduction [s:008][s:009].
- **Counterfactual:** Without the dimensionality reduction of GloVe embeddings, raw co-occurrence probabilities were shown to lead to much weaker results in pilot-work experiments [s:008].

## 1. What Was the Problem?
The problem was determining whether machine learning models trained on human language corpora acquire and reproduce stereotyped biases from human culture [s:002]. Prior work in psychology had documented implicit biases through the Implicit Association Test (IAT), which measures reaction latencies of human subjects in pairing tasks [s:004]. The question was whether these documented human biases were recoverable from the statistical properties of text alone, without any human subjects in the loop [s:002]. The authors sought to show that text corpora contain recoverable and accurate imprints of historic biases, whether morally neutral (towards insects or flowers), problematic (towards race or gender), or simply veridical (reflecting the status quo distribution of gender with respect to careers or first names) [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Raw co-occurrence statistics from text were insufficient to capture the strength of implicit associations that the IAT measured in human subjects [s:008]. Pilot-work experiments along the lines of those presented here, using free associations rather than implicit associations, showed that raw co-occurrence probabilities led to much weaker results [s:008]. The bottleneck was that simple co-occurrence counts did not amplify the signal enough to reveal the structured biases embedded in language. Additionally, the IAT itself relied on human reaction latencies, making it expensive and slow to apply at scale, and there was no computational method to test whether the same bias patterns existed in the statistical structure of language corpora [s:003][s:004].

## 3. What Solution Worked
The solution was the Word Embedding Association Test (WEAT), which uses pre-trained GloVe word embeddings to measure the differential association between two sets of target words and two sets of attribute words [s:009]. The test statistic s(X,Y,A,B) computes the difference in mean cosine similarity associations, and a permutation test provides p-values [s:009]. The authors also developed the Word Embedding Factual Association Test (WEFAT), which uses linear regression to test whether word embedding vectors encode real-world factual properties, such as the gender composition of occupations [s:010]. They replicated every stereotype tested from the IAT literature, including flowers vs. insects, European American vs. African American names, and gender-career associations, using the largest Common Crawl corpus of pre-trained GloVe embeddings [s:005][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. GloVe word embeddings represent words as points in a vector space, where similarity between a pair of vectors is related to the probability that words cooccur with other words similarly to each other in text [s:008].
2. The WEAT test statistic s(w,A,B) = mean_{a∈A} cos(w,a) − mean_{b∈B} cos(w,b) measures the association of a single word w with attribute sets A and B [s:009].
3. The full test statistic s(X,Y,A,B) = ∑_{x∈X} s(x,A,B) − ∑_{y∈Y} s(y,A,B) measures the differential association of two target sets with the attribute [s:009].
4. A permutation test over all partitions of X∪Y into two equal sets provides a one-sided p-value [s:009].
5. Effect size is computed as the normalized difference of mean associations, analogous to Cohen's d [s:009].
6. The authors used pre-trained GloVe embeddings from the Common Crawl corpus to ensure impartiality and reproducibility [s:008].
7. Dimensionality reduction in GloVe substantially amplifies the signal found in simple co-occurrence probabilities, which raw statistics alone could not achieve [s:008].
8. For WEFAT, a linear regression predicts a real-world property p_w from the normalized association score s(w,A,B) [s:010].
9. All eight well-known IAT findings were replicated with statistically significant effects, with effect sizes ranging from d = 1.06 to d = 1.81 [s:005].
10. Occupation-gender associations showed Pearson's correlation coefficient ρ = 0.90 with p-value < 10⁻¹⁸ against Bureau of Labor Statistics data [s:007].

## 5. Concrete Walkthrough / Core Equation
We construct a tiny toy example to verify the WEAT association score formula s(w,A,B) = mean_{a∈A} cos(w,a) − mean_{b∈B} cos(w,b) [d:toy_check]. Consider three 2D word vectors: a target word w, and two attribute words a (pleasant) and b (unpleasant). We compute cosine similarities and verify the association score identity [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define toy 2D vectors for target word w, pleasant attribute a, unpleasant attribute b
w = np.array([1.0, 0.5])   # target word
a = np.array([1.0, 0.0])   # pleasant attribute
b = np.array([0.0, 1.0])   # unpleasant attribute

# Compute cosine similarities
cos_wa = np.dot(w, a) / (np.linalg.norm(w) * np.linalg.norm(a))
cos_wb = np.dot(w, b) / (np.linalg.norm(w) * np.linalg.norm(b))

# WEAT association score for single word w with attribute sets A={a}, B={b}
s_wAB = cos_wa - cos_wb

# Verify: cos_wa = 1.0/sqrt(1.25), cos_wb = 0.5/sqrt(1.25)
expected_cos_wa = 1.0 / np.sqrt(1.25)
expected_cos_wb = 0.5 / np.sqrt(1.25)
assert np.isclose(cos_wa, expected_cos_wa), f"cos_wa mismatch: {cos_wa} vs {expected_cos_wa}"
assert np.isclose(cos_wb, expected_cos_wb), f"cos_wb mismatch: {cos_wb} vs {expected_cos_wb}"
assert np.isclose(s_wAB, expected_cos_wa - expected_cos_wb), "WEAT score identity failed"
```

## 6. Verification & Where It Breaks
The authors verified their results by replicating all WEAT analyses using a different pre-trained embedding (word2vec on a Google News corpus, about an order of magnitude smaller than Common Crawl), finding statistically significant effects (p < .05) in all WEATs except one [s:018]. The p-values and effect sizes from WEAT do not have the same interpretation as the IAT, because the "subjects" in WEAT experiments are words, not people, and there is no way to observe variation between subjects or between trials [s:009][s:018]. The method breaks down when target words are too infrequent in the corpus to be included in the embedding, as some African American names were omitted due to insufficient frequency [s:006]. Additionally, state-of-the-art word embeddings are not yet sophisticated enough to handle words with multiple senses or meanings, lumping all usages into a single vector, which required algorithmic filtering for name-like vectors in WEFAT tests [s:017]. The authors also noted that the results raise the possibility that all implicit human biases are reflected in the statistical properties of language, but further research is needed to test this hypothesis and compare language to other modalities [s:011].
