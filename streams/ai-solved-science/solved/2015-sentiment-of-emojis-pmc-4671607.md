---
schema_version: '2.1'
id: PMC-4671607
kind: solved_problem
title: Sentiment of Emojis
year: 2015
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 5b10688aac6d91ba5d3ca20a532ea85752af5e2de0cf20cd7b14733ce065993c
one_sentence_insight: Emoji sentiment for 751 emojis can be reliably computed by aggregating
  human-labeled tweet sentiments into per-emoji probability distributions.
the_trick: By engaging 83 native-speaker annotators to label over 1.6 million tweets
  across 13 European languages, each emoji accumulates a discrete probability distribution
  (p₋, p₀, p₊) from the tweets in which it appears. The sentiment score is then computed
  as p₊ − p₋, converting crowd-sourced tweet-level labels into a stable per-emoji
  scalar without any model training.
counterfactual: Without large-scale human annotation of tweets containing emojis,
  no emoji sentiment resource could exist, since emojis had never been exploited for
  sentiment analysis before this work. The hundreds of unknown emojis would remain
  without any systematic emotional characterization.
enabling_conditions:
- Large-scale multilingual tweet corpus (1.6M+ tweets in 13 European languages) providing
  sufficient emoji occurrences for statistical aggregation
- Crowd of 83 native-speaker annotators capable of labeling tweets as negative, neutral,
  or positive
- Emoji frequency threshold (≥5 occurrences) ensuring reliable probability estimates
  per emoji
- Cross-language universality of emoji sentiment allowing a single joint ranking to
  generalize
problem_structure:
  objects: A set of 751+ emojis, each appearing in a multilingual corpus of tweets;
    each tweet carries a discrete sentiment label c ∈ {−1, 0, +1} assigned by human
    annotators.
  unknown: A sentiment score s ∈ [−1, +1] for each emoji, derived from the empirical
    distribution of tweet-level sentiment labels in which that emoji occurs.
  constraints: Each emoji's sentiment is a function of observed tweet co-occurrences
    only; no ground-truth emotional labels exist a priori. Frequency threshold (N
    ≥ 5) is required for statistical reliability. Cross-language correlations are
    biased toward languages with more tweets.
  objective: Produce a validated emoji sentiment lexicon (ranking of 751 emojis by
    sentiment score) that is universal across European languages and representative
    of real-world emoji usage.
  regime: 'Large-sample regime: millions of tweets, hundreds of emojis, 13 languages;
    statistical aggregation over observed co-occurrence frequencies rather than asymptotic
    or analytical derivation.'
  invariants: The probability distribution (p₋, p₀, p₊) for each emoji sums to 1.
    The sentiment score p₊ − p₋ is bounded in [−1, +1]. The ranking is stable across
    languages (all significant except Albanian).
failed_attempts:
- approach: English-centric sentiment resources like SentiWordNet applied to emoji
    analysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Most sentiment-analysis research and resources like SentiWordNet
    were built exclusively for English text, leaving no coverage for emojis or for
    the multilingual contexts in which emojis are predominantly used.
  span: s:009
- approach: Small-set emoticon features added to sentiment classifiers
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Only a small set of well-known emoticons with clear emotional content
    had been used as additional features, leaving the hundreds of newer emojis with
    unknown emotional content entirely unaddressed.
  span: s:010
- approach: Mapping graphical emoticons from Unicode 8.0 to nine emotional categories
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This approach covered only a limited set of graphical emoticons mapped
    to nine categories, far short of the hundreds of emojis requiring sentiment characterization,
    and no large-scale multilingual annotation had been attempted.
  span: s:011
operator_interface:
  requires:
  - A large corpus of items co-occurring with each target symbol, each item carrying
    a discrete categorical label from a finite set
  - Sufficient per-symbol occurrence count (≥ threshold) to yield a statistically
    stable empirical distribution
  - Multiple independent annotators per item to establish label reliability
  produces:
  - A bounded scalar score in [-1, +1] per symbol, derived as the signed difference
    of two tail probabilities of the empirical distribution
  - A ranked lexicon of symbols ordered by computed score, validated against an external
    frequency-based reference
  conflicts_with:
  - Symbols with occurrence counts below the minimum threshold, where the empirical
    distribution is too noisy for reliable estimation
  - Contexts where the co-occurrence distribution is confounded by non-random sampling
    or selection bias in the corpus
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: empirical_distribution_scoring
  abstract_form: 'Aggregate crowd-labeled categorical observations co-occurring with
    each of many target symbols into per-symbol empirical probability distributions,
    then reduce each distribution to a single bounded scalar score via a signed tail-probability
    contrast.

    '
  before_state: 'A large set of symbols with unknown scalar properties, each appearing
    in a corpus of items that carry crowd-assigned discrete labels; no per-symbol
    property estimates exist.

    '
  obstacle: 'The number of symbols is too large for exhaustive individual expert assessment,
    and no prior mapping from symbols to scalar properties exists; the only signal
    is the distribution of item-level labels in which each symbol co-occurs.

    '
  transformation: 'For each symbol, count co-occurring labeled items to form an empirical
    discrete distribution (p_-, p_0, p_+); compute the scalar score as p_+ − p_−,
    mapping each symbol to a value in [−1, +1]. Filter by minimum occurrence count
    to retain only statistically reliable entries.

    '
  invariant_exploited: 'The assumption that the conditional distribution of item-level
    labels given a symbol is stable across contexts and languages — i.e., the symbol''s
    co-occurrence distribution is an approximately language-invariant signal of its
    latent property.

    '
  cost_paid: 'Large-scale human annotation effort (83 annotators, >1.6 M items); minimum
    occurrence threshold excludes low-frequency symbols; scores are correlational
    and cannot establish causality between symbol frequency and property value; cross-language
    validation is biased toward languages with higher corpus representation.

    '
  preconditions:
  - Each symbol must co-occur with enough labeled items (≥ minimum threshold) to form
    a stable empirical distribution
  - Item-level labels must be assigned by multiple independent annotators with acceptable
    inter-annotator agreement
  - The co-occurrence distribution must not be dominated by a single context or language
    that does not generalize
  failure_modes:
  - Low-frequency symbols fall below the occurrence threshold and receive no reliable
    score
  - If the corpus sampling is non-random (e.g., topic-biased), the empirical distribution
    reflects corpus bias rather than the symbol's true property
  - Cross-language generalization fails when a language's corpus is too small or its
    usage conventions diverge from the pooled distribution
sources:
- id: PMC-4671607
  title: Sentiment of Emojis
  url: https://doi.org/10.1371/journal.pone.0144296
solves:
- P-sentiment-of-emojis
uses:
- crowd-sourced-label-aggregation
- empirical-distribution-estimation
breaks_obstacle:
- unlabeled-symbol-sentiment-coverage-gap
- multilingual-annotation-scale-bottleneck
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5c316bdf0755
  domain_engineer:
    role: eng-02
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 59.4
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The sentiment of hundreds of emojis can be reliably computed from the sentiment of the tweets in which they occur, yielding the first emoji sentiment lexicon covering 751 emojis [s:001][s:005].
- **The Trick:** By engaging 83 human annotators to label over 1.6 million tweets in 13 European languages, the authors formed a discrete probability distribution $(p_-, p_0, p_+)$ for each emoji and computed its sentiment score as the mean of that distribution [s:001][s:014].
- **Counterfactual:** Without large-scale human annotation of tweets containing emojis, there would be no resource with emoji sentiment information, since emojis had not been exploited for sentiment analysis before this work [s:004][s:003].

## 1. What Was the Problem?
Emojis are Unicode graphic symbols increasingly used in mobile communications and social media, with over ten billion used on Twitter in two years [s:001]. Unlike the small number of well-known emoticons with clear emotional content, there are hundreds of emojis whose emotional contents were unknown [s:001]. No large-scale analysis of the emotional content of emojis had been conducted [s:003]. Sentiment analysis is a major field studying opinions and emotions from text, and emoticons provide crucial information for analyzing short informal texts like tweets, but emojis had not been exploited so far [s:004]. The problem was to determine the sentiment of hundreds of emojis and produce a usable lexicon [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Most sentiment-analysis research focused on English text, and most resources like SentiWordNet were in English [s:009]. Emoticons had proved crucial for automated sentiment classification, but only a small set of emoticons had been used as additional features [s:010]. Some work mapped graphical emoticons from Unicode 8.0 to nine emotional categories, but this covered only a limited set [s:011]. The core bottleneck was scale: emojis are a new generation of emoticons with hundreds of symbols, and no resource with emoji sentiment information existed [s:004]. Building such a lexicon required annotating a massive multilingual tweet corpus — over 1.6 million tweets in 13 European languages — which no prior work had undertaken [s:001][s:005].

## 3. What Solution Worked
The authors constructed the Emoji Sentiment Ranking by labeling over 1.6 million tweets in 13 European languages with 83 native-speaker annotators [s:001][s:005]. Each tweet received a sentiment label from $\{-1, 0, +1\}$ (negative, neutral, positive) [s:014]. For each emoji, they formed a discrete probability distribution $(p_-, p_0, p_+)$ from all tweets in which it occurred, and computed the sentiment score as $p_+ - p_-$ [s:014][s:019]. They selected the 751 most frequent emojis (those with at least 5 occurrences), validated against Emojitracker with Pearson correlation of 0.944 and Spearman rank correlation of 0.898 [s:017][s:018]. The resulting lexicon was shown to be universal across European languages, with high correlations for all languages except Albanian [s:039][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Collect tweets:** Gather over 1.6 million tweets in 13 European languages, of which about 4% contained emojis [s:001][s:005].
2. **Human annotation:** 83 native speakers labeled each tweet as negative, neutral, or positive ($c \in \{-1, 0, +1\}$) [s:014].
3. **Build distributions:** For each emoji, count occurrences $N$ in tweets with each label $c$, forming $(p_-, p_0, p_+)$ [s:014].
4. **Compute sentiment score:** Sentiment score = $p_+ - p_-$, ranging from $-1$ to $+1$ [s:019].
5. **Filter by frequency:** Select emojis with at least 5 occurrences, yielding 751 emojis [s:017].
6. **Validate representativeness:** Compare against Emojitracker using Pearson and Spearman correlations, both significant at the 1% level [s:017][s:018].
7. **Verify cross-language stability:** Compute correlations between the overall ranking and each of the 13 languages; all significant except Albanian [s:039][s:040].
8. **Confirm emotional loading:** Tweets with emojis had mean sentiment $+0.365$ vs. $+0.106$ without emojis (Welch's $t = 87$, $p \approx 0$) [s:023][s:024].
9. **Confirm frequency-sentiment link:** More-frequent emojis (top 23) had mean sentiment $+0.463$ vs. $+0.311$ for less-frequent ones ($t = 100$, $p \approx 0$) [s:034][s:035].

## 5. Concrete Walkthrough / Core Equation
Consider a toy emoji with occurrences in tweets labeled negative, neutral, and positive. The sentiment score is computed as $p_+ - p_-$, where each $p_c = N_c / N$ and $N = N_- + N_0 + N_+$ [s:014]. Below is a deterministic check using fixed arrays [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Fixed occurrence counts for a toy emoji
N_neg, N_neu, N_pos = 10, 30, 60
N_total = N_neg + N_neu + N_pos  # = 100

# Compute probability distribution (p-, p0, p+)
p_minus = N_neg / N_total   # 0.10
p_zero  = N_neu / N_total   # 0.30
p_plus  = N_pos / N_total   # 0.60

# Probabilities must sum to 1
assert np.isclose(p_minus + p_zero + p_plus, 1.0), "Probabilities must sum to 1"

# Sentiment score = p+ - p-
sentiment_score = p_plus - p_minus  # 0.60 - 0.10 = 0.50
assert np.isclose(sentiment_score, 0.50), "Sentiment score must be p+ - p-"

# Verify score is in range (-1, +1)
assert -1.0 < sentiment_score < 1.0, "Score must be in (-1, +1)"

# Verify a fully negative emoji gives score -1
assert np.isclose(0/100 - 100/100, -1.0), "All-negative emoji score = -1"

# Verify a fully positive emoji gives score +1
assert np.isclose(100/100 - 0/100, 1.0), "All-positive emoji score = +1"
```

## 6. Verification & Where It Breaks
The lexicon was validated against Emojitracker, a real-time Twitter emoji monitor, with Pearson correlation of 0.944 and Spearman rank correlation of 0.898 at the $N \geq 5$ threshold, both significant at the 1% level [s:017][s:018]. Inter-annotator agreement was higher for tweets with emojis (Alpha = 0.597, Accuracy = 0.641) than without (Alpha = 0.495, Accuracy = 0.583), confirming emojis enhance emotional perception [s:029][s:030]. The lexicon is universal across European languages, with significant correlations for all 13 languages except Albanian [s:040][s:041]. However, the approach breaks down for emojis with fewer than 5 occurrences, whose sentiment scores are not reliable [s:017]. The cross-language correlations are biased toward languages with more tweets in the joint ranking [s:041]. The study also cannot draw causal conclusions about whether frequent emojis are more positive because they appear in positive tweets or are used more because they are positive [s:035].
