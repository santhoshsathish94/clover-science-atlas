---
schema_version: '2.1'
id: W2084046180
kind: solved_problem
title: Lexicon-Based Methods for Sentiment Analysis
year: 2011
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 282d6683f6c4794ff612552f50beda8f94efb2121a9d57581dae03535050a87e
one_sentence_insight: A hand-crafted dictionary of words annotated with numeric semantic orientation,
  combined with compositional linguistic rules for negation, intensification, and irrealis, classifies
  sentiment across domains without any domain-specific training data.
the_trick: SO-CAL replaces supervised training with a fixed lexicon of roughly 5,000 words across four
  part-of-speech categories, each assigned an integer SO value, and applies compositional modifiers—negation
  via polarity shift (subtracting a fixed value of 4), intensification via percentage-based multiplicative
  scaling, and irrealis via clause-scope blocking—to compute a single aggregated sentiment score per text.
  This layered linguistic architecture captures contextual valence shifts that raw dictionary lookup misses,
  while remaining entirely domain-independent.
counterfactual: Without the negation and intensification modules, accuracy drops from 77.32% to 66.04%
  on the combined corpus, demonstrating that raw dictionary lookup alone is insufficient. Simple polarity-flip
  negation would map "not excellent" to the same score as "atrocious," producing grossly miscalibrated
  sentiment estimates.
enabling_conditions:
- Separate dictionaries for adjectives, nouns, verbs, and adverbs with integer SO values capturing polarity
  and strength
- Lemmatization of nouns and verbs so grammatical form does not affect SO lookup
- Percentage-based multiplicative intensification rather than additive or flat scaling
- Polarity-shift negation model (fixed subtraction) rather than polarity-flip model
- Irrealis scope blocking to ignore non-factual sentiment within modal clauses
- Repeated-word damping (1/n weighting) and negative-expression boost (50% weight increase)
problem_structure:
  objects: A text composed of tokens, each token mappable to a part-of-speech category and an integer
    semantic-orientation (SO) value drawn from one of four lexicons (adjectives, nouns, verbs, adverbs),
    plus modifier tokens (intensifiers, negators, irrealis markers) that compose with base-word SO values.
  unknown: A single scalar sentiment score per text, obtained by summing all modified SO values after
    applying compositional linguistic rules, then thresholding to positive or negative.
  constraints: No domain-specific training data may be used; the method must operate at a deep linguistic
    level without full linguistic analysis such as word-sense disambiguation or argument-structure parsing;
    modifier composition must respect scope boundaries (especially for irrealis); repeated words must
    not be overcounted.
  objective: Maximize cross-domain classification accuracy of sentiment polarity (positive vs. negative)
    using only a fixed lexicon and compositional rules, without overfitting to any single domain.
  regime: Cross-domain text classification with limited dictionary coverage (~5,000 entries); texts may
    contain 21–54% SO-empty sentences; performance is evaluated across heterogeneous review corpora and
    non-review domains.
  invariants: The SO value assigned to each lexicon entry is fixed and domain-independent; the compositional
    rules (negation shift, intensification percentage, irrealis blocking, repeated-word damping, negative-expression
    boost) are deterministic and apply uniformly regardless of domain; the aggregated score is a simple
    sum of all modified SO values.
failed_attempts:
- approach: Supervised machine-learning classifiers (e.g., SVMs) trained on domain-specific labeled data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Supervised classifiers extract domain-specific features such as "writer," "director,"
    "plot," or "script" that are negative signals for movie reviews but carry no sentiment in other domains,
    and closed-class function words and proper names appear as spurious features, making classifiers brittle
    when transferred to new domains.
  span: s:003
- approach: Earlier lexicon-based systems relying solely on adjective dictionaries
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Earlier lexicon-based systems ignored that nouns, verbs, and adverbs also carry strong
    polarity information—for instance, "strolled purposefully" conveys positive orientation while "strutted
    cockily" conveys negative orientation despite comparable literal meanings—limiting their ability to
    capture the full semantic orientation of a text.
  span: s:006
- approach: Simple switch negation (flipping polarity sign of the negated word)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Switch negation fails for strong adjectives because negating "excellent" (+5) yields
    −5, which is equivalent to "atrocious," yet "not excellent" is intuitively far less negative than
    that, creating a discontinuity in the mapping from linguistic expression to sentiment score.
  span: s:011
- approach: Flat additive intensification (adding or subtracting a fixed amount)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Flat intensification cannot account for the wide range of intensifier strengths or the
    interaction between intensifier strength and the base word's intensity, making it unable to model
    the proportional relationship between modifiers and base sentiment values.
  span: s:009
operator_interface:
  requires:
  - Tokenized text with lemmatization applied so morphological variants map to canonical lexicon entries
  - A curated dictionary assigning each token an integer semantic-orientation value (or absence thereof)
  - Identification of modifier tokens (intensifiers, negators, irrealis markers) in the token stream
  produces:
  - A single scalar sentiment score per text, computed as the sum of modified orientation values
  - Domain-independent polarity classification (positive / negative) from the sign of the aggregate score
  conflicts_with:
  - Texts with zero lexicon-matched tokens (SO-empty texts, 21–54% of sentences in tested corpora) yield
    no signal
  - Contexts requiring word-sense disambiguation or argument-structure parsing where a single token's
    orientation is context-dependent beyond modifier scope
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: compositional_lexicon_aggregation
  abstract_form: 'A fixed dictionary of scalar orientation values is composed with typed algebraic modifiers—multiplicative
    scaling, additive polarity shift, and scope-based suppression—to produce a single aggregate score
    per input, achieving domain-independent classification without learned parameters.

    '
  before_state: 'A token sequence with no numeric orientation assigned; each token is either matched to
    a dictionary entry with an integer semantic-orientation value or unmatched (ignored).

    '
  obstacle: 'Supervised classifiers extract domain-specific features that fail to transfer; naive sign-flip
    negation and flat additive intensification distort the orientation scale, producing systematically
    wrong scores at composition boundaries.

    '
  transformation: 'For each matched token, apply (1) multiplicative percentage scaling by any preceding
    intensifier, (2) additive polarity-shift subtraction by any preceding negator (subtracting a fixed
    constant rather than flipping sign), (3) scope-based zeroing by any preceding irrealis marker, (4)
    1/n damping for the nth repetition of a token, and (5) a 50% weight boost for negative expressions;
    then sum all modified values into a single scalar.

    '
  invariant_exploited: 'Additive decomposability of orientation: the total sentiment of a text is the
    sum of independently modified token contributions, allowing each modifier to act as a local algebraic
    operator (scale, shift, suppress) without global context.

    '
  cost_paid: 'Coverage is bounded by dictionary size (~5,000 entries vs. 38,000–77,000 for larger lexicons);
    texts with no matched tokens produce zero signal; the fixed additive-shift constant for negation is
    a heuristic approximation of pragmatic polarity weakening, not a principled derivation.

    '
  preconditions:
  - Each token in the input must be lemmatizable to a canonical form present in the orientation dictionary
  - Modifier tokens (negators, intensifiers, irrealis markers) must be identifiable in the token stream
    with known modifier types and parameters
  - The text must contain at least one dictionary-matched token to produce a nonzero score
  failure_modes:
  - SO-empty texts (no dictionary-matched tokens) yield no classification signal, constituting 21–54%
    of sentences in tested corpora
  - Context-dependent word senses outside modifier scope are mis-scored because the lexicon assigns a
    single orientation per lemma
  - The fixed polarity-shift constant for negation is calibrated heuristically and may not generalize
    to languages or domains with different pragmatic negation semantics
sources:
- id: W2084046180
  title: Lexicon-Based Methods for Sentiment Analysis
  url: https://doi.org/10.1162/coli_a_00049
solves:
- P-lexicon-based-methods-for-sentiment-analysis
uses:
- lexicon_lookup_with_numeric_orientation
- compositional_modifier_scaling
- scope_based_signal_suppression
- repetition_damping
breaks_obstacle:
- domain_specific_feature_overfitting
- naive_sign_flip_distortion
- flat_modifier_inadequacy
depends_on: []
combines_with:
- ARXIV-1910.09260
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 57.35
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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
- **One-Sentence Insight:** A hand-crafted dictionary of words annotated with semantic orientation (polarity and strength), combined with linguistic rules for negation, intensification, and irrealis, can classify sentiment across domains without any domain-specific training data [s:001].
- **The Trick:** Instead of training a supervised classifier on domain-specific labeled data, SO-CAL uses a fixed lexicon with numeric SO values and applies compositional linguistic modifiers—negation via polarity shift, intensification via percentage-based scaling, and irrealis via scope blocking—to compute a single sentiment score per text [s:004][s:009][s:010].
- **Counterfactual:** Without the negation and intensification modules, accuracy drops from 77.32% to 66.04% on the combined corpus, showing that raw dictionary lookup alone is insufficient [s:017].

## 1. What Was the Problem?
Sentiment analysis requires assigning a positive or negative label to a text that captures its opinion towards its main subject matter [s:001]. The challenge is that supervised machine-learning classifiers tend to overfit to their training domain: features like "writer," "director," "plot," or "script" are negative signals for movie reviews but may carry no sentiment in other domains [s:003]. Closed-class function words (e.g., "as," "yet," "since," "though") and proper names also appear as spurious features, making classifiers brittle when transferred to new domains [s:003]. The goal was a method that operates at a deep linguistic level—capturing semantic orientation of individual words and contextual valence shifters—yet remains domain-independent and does not require full linguistic analysis such as word-sense disambiguation or argument-structure parsing [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Supervised methods like SVMs achieve high in-domain accuracy (e.g., 85.1% on the Polarity Dataset) but extract domain-specific features that fail on unseen data [s:003]. Earlier lexicon-based systems relied solely on adjective dictionaries, ignoring that nouns, verbs, and adverbs also carry strong polarity information—for instance, "strolled purposefully" conveys positive orientation while "strutted cockily" conveys negative orientation despite comparable literal meanings [s:006]. Simple switch negation (flipping polarity of the negated word) fails for strong adjectives: negating "excellent" (+5) yields −5, which is equivalent to "atrocious," yet "not excellent" is intuitively far less negative than that [s:011]. Additionally, flat intensification (adding or subtracting a fixed amount) cannot account for the wide range of intensifier strengths or the interaction between intensifier strength and the base word's intensity [s:009].

## 3. What Solution Worked
SO-CAL uses four separate dictionaries—adjectives, nouns, verbs, and adverbs—each word annotated with an integer SO value (e.g., "masterpiece" = +5, "monstrosity" = −5) [s:007]. Intensifiers are modeled as percentage modifiers (e.g., "very" = +25%, "slightly" = −50%) applied multiplicatively to the base word's SO value [s:009]. Negation uses a polarity-shift model rather than a polarity flip: a fixed value (4) is subtracted from the negated word's score, so "not good" = 3 − 4 = −1, which better reflects pragmatic reality [s:012]. Irrealis markers (e.g., modal verbs like "would" or "could") block the semantic orientation of words within their clause scope [s:013]. Repeated words have diminishing weight (the nth appearance counts as 1/n of full SO value), and negative expressions receive a 50% weight boost reflecting their pragmatic markedness [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Lexicon construction:** Separate dictionaries for adjectives, nouns, verbs, and adverbs are built with integer SO values; adverb values are derived automatically from adjective values [s:006][s:007][s:008].
2. **Lemmatization:** All nouns and verbs are lemmatized so that grammatical form (singular/plural, past/present) does not affect the SO lookup [s:007].
3. **Intensification:** Each intensifier applies a percentage modifier to the base word's SO value; multi-word expressions, all-caps, exclamation marks, and the connective "but" also trigger intensification [s:009][s:010].
4. **Negation via polarity shift:** A negator subtracts a fixed value (4) from the modified SO score rather than flipping its sign, avoiding the problem where "not excellent" would incorrectly equal "atrocious" [s:011][s:012].
5. **Irrealis blocking:** Words within the scope of an irrealis marker (e.g., "would," "could") are ignored entirely, since the sentiment expressed is not factual [s:013].
6. **Repeated-word damping:** The nth occurrence of a word contributes only 1/n of its full SO value, preventing overcounting [s:014].
7. **Negative-expression boost:** Negative expressions receive a 50% weight increase after other modifiers apply, reflecting their pragmatic markedness [s:014].
8. **Aggregation:** All modified SO values in a text are summed; a positive total indicates positive sentiment, negative indicates negative [s:016].

## 5. Concrete Walkthrough / Core Equation
Consider the phrase "not very good" where "good" has SO = 3, "very" is an intensifier at +25%, and negation uses polarity shift with a fixed subtraction of 4 [s:012]. The paper states: "Not very good = 3 × (100% + 25%) − 4 = −0.25" [s:012]. This correctly yields a slightly negative value, reflecting that "not very good" is only marginally negative—unlike switch negation which would flip the sign of the intensified value, producing a far more negative result that misrepresents the pragmatic meaning [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# SO values and intensifier percentages from the paper
good_so = 3          # SO value of "good" [s:012]
very_pct = 0.25      # "very" = +25% intensifier [s:009]
neg_shift = 4        # polarity-shift subtraction value [s:012]

# Polarity-shift model: "not very good"
# Paper states: "Not very good = 3 × (100% + 25%) − 4 = −0.25" [s:012]
modified = good_so * (1.0 + very_pct) - neg_shift
assert np.isclose(modified, -0.25), f"Expected -0.25, got {modified}"

# Verify the paper's stated result: "Not good = 3 − 4 = −1" [s:012]
not_good = good_so - neg_shift
assert not_good == -1, f"Expected -1, got {not_good}"

# Contrast: switch-negation model flips sign before subtraction
# "Not good" with switch negation: −3 − 4 = −7 (far too harsh)
switch_not_good = -good_so - neg_shift
assert switch_not_good == -7, f"Expected -7, got {switch_not_good}"

# Verify polarity shift is less extreme than switch negation
assert modified > switch_not_good, "Polarity shift should be less negative than switch negation"
```

## 6. Verification & Where It Breaks
SO-CAL achieves 77.32% overall accuracy across four review corpora (Epinions 1, Epinions 2, Movie, Camera) with all features enabled, compared to 66.04% with raw word lookup alone [s:017]. Performance is consistent across domains—ranging from 72% (Books) to 90% (Computers) on Epinions—demonstrating no overfitting to a single domain [s:018]. On non-review domains (MPQA, MySpace, news, blogs, headlines), accuracy reaches 75–88% when excluding SO-empty texts (texts with no dictionary-matched words) [s:020]. The method breaks down on SO-empty texts, which constitute 21–54% of sentences in various datasets, primarily because of relative text size and missing vocabulary rather than fundamental method failure [s:020]. Dictionary coverage is limited to roughly 5,000 entries, far smaller than SentiWordNet's 38,182 or the Maryland dictionary's 76,775 words, though the authors show their smaller curated dictionary performs comparably or better [s:008].
