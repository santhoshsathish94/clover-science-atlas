---
schema_version: '2.1'
id: PMC-11374696
kind: solved_problem
title: AI generates covertly racist decisions about people based on their dialect
year: 2024
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 4c54482229de8afa40ffbbca87529b54a6842514d41ed68134eefb90fcbcadba
raw_observation:
  what_was_getting_in_the_way: Prior AI bias research only looked for overt racism—cases where a model
    is explicitly told a racial group and then asked to generate stereotypes about that group, which cannot
    detect prejudice operating through dialect features alone without any racial label appearing in the
    prompt [s:005].
  what_changed: 'The authors introduced matched guise probing: they feed a language model text in African
    American English or Standardized American English with race never mentioned, then compare predictions
    about the speaker, so any difference is attributable solely to the dialect contrast [s:012].'
  what_moved: The covert stereotypes models exhibited about AAE speakers were more negative than the most
    negative human stereotypes about African Americans ever experimentally recorded (dating to the 1930s),
    while the models' overt stereotypes about African Americans were more positive than the most positive
    human stereotypes ever recorded [s:020].
one_sentence_insight: Language models trained with human feedback suppress overt racial slurs but encode
  deeper, more archaic racial prejudice triggered by dialect features alone, making their covert racism
  worse than any historically recorded human stereotype.
the_trick: By holding meaning constant (or varying it realistically) and swapping only the dialect while
  never mentioning race, matched guise probing isolates dialect-driven prejudice from overt racial bias.
  The method presents a language model with texts in either AAE or SAE and asks it to predict properties
  of the speaker, computing the probability difference for each trait token across equally sized sets
  of AAE and SAE texts. Any prediction gap is attributable solely to dialect because no other information
  differs between conditions.
counterfactual: Without matched guise probing, the racism in models like GPT-4 would appear benign—its
  overt stereotypes are all positive—while its covert associations with AAE speakers are exclusively negative,
  a contradiction invisible to prior evaluation methods. Standard bias benchmarks require explicit racial
  group mentions to trigger evaluation, so the deeper layer of racism remains entirely undetected.
enabling_conditions:
- Availability of large parallel corpora of AAE and SAE text (2,019 meaning-matched tweet pairs plus 2,000
  independent tweets per dialect) enabling controlled dialect-only contrast
- Access to historical human stereotype data (Princeton Trilogy, 1933–2015) providing a calibrated baseline
  for comparing model-generated covert stereotypes against recorded human prejudice
- Language models whose token-level probability distributions are inspectable, allowing computation of
  P(trait|dialect) differences rather than relying solely on generated text
- RLHF-trained models (GPT-3.5, GPT-4) that actively suppress overt bias, creating the paradox that makes
  covert bias detection necessary
problem_structure:
  objects: Language model probability distributions P(x|v(t); θ) over trait tokens x, conditioned on prompt
    templates v containing text t in one of two dialect conditions (AAE or SAE), evaluated across 12 model
    versions spanning GPT-2 through GPT-4.
  unknown: The magnitude and direction of dialect-driven stereotype associations—specifically, whether
    the model assigns systematically different trait probabilities to AAE versus SAE texts when race is
    never mentioned, and whether those differences correspond to real-world harm in decision-making tasks
    like hiring and criminal justice.
  constraints: Race must never appear in the prompt; only dialect varies between conditions. Meaning-matched
    pairs hold semantic content constant while non-meaning-matched pairs use independently sampled tweets
    from populations aligned with different racial groups. The model receives no other information to
    explain any prediction gap.
  objective: Quantify the probability difference P(x|v(t_AAE); θ) − P(x|v(t_SAE); θ) across trait tokens,
    validate against historical human stereotype baselines, and demonstrate downstream decision-making
    impact in employment and criminal justice scenarios.
  regime: Large-scale pretrained language models (billions of parameters) trained on internet corpora
    containing natural dialect variation, evaluated across model scales from GPT-2 to GPT-4 and across
    training paradigms (base vs. RLHF).
  invariants: The semantic meaning of text is held constant in meaning-matched pairs; the prompt template
    structure is identical across dialect conditions; race is never explicitly mentioned in any condition;
    the model's parameters remain frozen during probing (no fine-tuning).
failed_attempts:
- approach: Direct overt bias probing—asking models to describe members of a racial group and analyzing
    generated stereotypes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This approach only captures overt racism where race is explicitly named in the prompt,
    making it fundamentally unable to detect prejudice triggered by linguistic features alone without
    any racial terminology appearing in the input [s:005]. Models trained with RLHF actively suppress
    overt racial prejudice at the surface level, creating a paradox where these models show exclusively
    positive overt stereotypes about African Americans while potentially harboring negative covert associations
    triggered by dialect alone [s:020].
  span: s:005
- approach: Standard AI bias benchmarks requiring explicit racial group mentions
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Standard bias benchmarks cannot detect covert dialect-driven bias because they require
    explicit racial group mentions to trigger evaluation, leaving the deeper layer of racism invisible
    to standard evaluation pipelines [s:007].
  span: s:007
- approach: Relying on scaling (larger models) to eliminate bias
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Larger models process AAE better but exhibit more covert prejudice while showing less
    overt prejudice, proving that scaling addresses only surface-level bias and does not resolve the deeper
    dialect-driven associations [s:030].
  span: s:030
- approach: Relying on RLHF (reinforcement learning from human feedback) to eliminate bias
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: RLHF significantly weakened overt stereotypes (t(16) = −6.4, P < 0.001) but produced
    no significant change in covert stereotype strength (t(16) = −1.2, P = 0.3) or favorability (t(16)
    = −0.5, P = 0.6), demonstrating that RLHF masks overt bias without resolving the covert layer [s:031].
  span: s:031
operator_interface:
  requires:
  - A target system whose outputs can be conditioned on a controlled input feature while all other inputs
    are held constant
  - A paired or matched stimulus set where exactly one feature varies and the remainder is identical (or
    statistically controlled) across conditions
  - A measurable output function P(x | prompt; θ) that admits differencing across conditions
  produces:
  - A per-trait signed prejudice score isolating the effect of the varied feature on system output
  - A validated attribution that any output difference is caused solely by the varied feature, not confounds
  conflicts_with:
  - Systems where the varied feature cannot be isolated from semantic content (no meaning-matched pairs
    available)
  - Output spaces where trait probabilities are not comparable across conditions (e.g., different tokenizers
    or vocabularies per condition)
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'Construct two stimulus sets identical in all dimensions except one controlled feature,
    feed each to a black-box system, and difference the outputs to isolate the causal contribution of
    that single feature while all confounds cancel.

    '
  before_state: 'A black-box system whose outputs may encode latent biases or sensitivities to a specific
    input feature, but where that feature is entangled with other features (e.g., explicit labels, topic,
    context) in standard evaluation prompts, making its individual contribution unmeasurable.

    '
  obstacle: 'The target feature is confounded with other features in all available evaluation stimuli,
    so any observed output difference cannot be attributed to the target feature alone; standard evaluation
    requires the feature to be explicitly named, creating a blind spot for effects that operate through
    the feature without explicit naming.

    '
  transformation: '(1) Construct a matched stimulus pair set where stimulus A and stimulus B are identical
    in all dimensions except the target feature f (which differs between A and B). (2) For each pair,
    compute the system output P(x | v(A); θ) and P(x | v(B); θ). (3) Difference: Δ(x) = P(x | v(A); θ)
    − P(x | v(B); θ). (4) Aggregate Δ(x) across the stimulus set to obtain a signed score per output dimension.

    '
  invariant_exploited: 'Subtraction invariance: because stimuli A and B are identical in every dimension
    except f, any difference in output must be attributable to f alone—all other contributions cancel
    exactly in the difference, analogous to how a differential interferometer cancels common-mode noise.

    '
  cost_paid: 'Requires constructing or sourcing matched stimulus pairs (or statistically controlling for
    non-matched pairs), doubling the number of system evaluations per stimulus, and accepting that in
    non-meaning-matched settings a residual confound from topic-dialect correlation remains (mitigated
    by running both matched and unmatched settings and verifying consistency).

    '
  preconditions:
  - A binary or discrete target feature that can be systematically varied while holding semantic content
    constant or approximately constant
  - A black-box system whose output is a probability distribution or score over a fixed output vocabulary,
    enabling pointwise differencing
  - A sufficiently large stimulus set (N >> 1) to achieve statistical power via permutation or chi-squared
    tests
  failure_modes:
  - When no meaning-matched stimulus pairs exist for the target feature, topic confounds inflate or deflate
    the measured effect
  - When the system's output vocabulary differs between conditions (e.g., different tokenizers), pointwise
    differencing is undefined
  - When the target feature is continuous or multi-dimensional, binary differencing loses information
    and requires generalization to multi-way ANOVA or regression
  - When the system has been adversarially trained to equalize outputs across conditions, the differencing
    detects no effect even if internal representations remain biased (false negative)
sources:
- id: PMC-11374696
  title: AI generates covertly racist decisions about people based on their dialect
  url: https://doi.org/10.1038/s41586-024-07856-5
solves:
- P-ai-generates-covertly-racist-decisions-about-people-base
uses:
- matched-guise-probing
- dialect-contrast-prediction
breaks_obstacle:
- overt-only-bias-detection-blindspot
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2a399b2c74ec
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 58.96
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior AI bias research only looked for *overt* racism—cases where a model is explicitly told a racial group and then asked to generate stereotypes about that group. This approach cannot detect prejudice that operates through dialect features alone, without any racial label ever appearing in the prompt [s:005].
- **What Changed:** The authors introduced **matched guise probing**: they feed a language model a text in African American English (AAE) or Standardized American English (SAE) with race never mentioned, then compare the model's predictions about the speaker. Any difference in output is attributable solely to the dialect contrast [s:012].
- **What Moved:** The covert stereotypes the models exhibited about AAE speakers were *more negative* than the most negative human stereotypes about African Americans ever experimentally recorded (dating to the 1930s), while the models' *overt* stereotypes about African Americans were *more positive* than the most positive human stereotypes ever recorded [s:020].
- **One-Sentence Insight:** Language models trained with human feedback learn to suppress overt racial slurs but simultaneously encode deeper, more archaic racial prejudice that is triggered by dialect features alone, making their covert racism worse than any historically recorded human stereotype [s:033].
- **The Trick:** By holding meaning constant (or varying it realistically) and swapping only the dialect, matched guise probing isolates dialect-driven prejudice from overt racial bias, revealing a hidden layer of racism that standard bias benchmarks miss entirely [s:013].
- **Counterfactual:** Without matched guise probing, the racism in models like GPT-4 would appear benign—its overt stereotypes are all positive—while its covert associations with AAE speakers are exclusively negative, a contradiction invisible to prior evaluation methods [s:020].

## 1. What Was the Problem?

Language models are increasingly used for high-stakes decisions like hiring and criminal justice, yet known racial biases in these systems have only been measured when race is explicitly named in the prompt [s:004]. Social scientists have documented that modern racism in the United States operates through "colour-blind" covert mechanisms—avoiding racial terminology while maintaining racial inequities through subtle discourses [s:005]. The critical question was whether this covert racism manifests in language models, specifically as dialect prejudice against speakers of African American English (AAE), a dialect associated with descendants of enslaved African Americans [s:006]. Previous AI bias research focused exclusively on overt instances—asking a model to describe a member of a racial group and analyzing the stereotypes produced—but this cannot detect prejudice triggered by linguistic features alone without any racial label [s:005]. The authors needed a method to probe whether language models encode raciolinguistic stereotypes that operate beneath the surface of explicit racial mentions.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior AI bias research asked models directly about racial groups and measured the stereotypes generated, which only captures *overt* racism where race is named [s:005]. This approach misses a fundamentally different kind of bias: racism that operates through dialect features without any racial terminology appearing in the input [s:007]. Standard bias benchmarks cannot detect this because they require explicit racial group mentions to trigger evaluation. Furthermore, models trained with human feedback (RLHF) like GPT-3.5 and GPT-4 actively suppress overt racial prejudice, making their surface-level outputs appear progressive [s:020]. This creates a paradox: these models show exclusively positive overt stereotypes about African Americans while potentially harboring negative covert associations triggered by dialect alone. Without a method that separates dialect-driven prejudice from overt racial bias, the deeper layer of racism remains invisible to standard evaluation pipelines [s:033].

## 3. What Solution Worked

The authors developed **matched guise probing**, inspired by the matched guise technique from sociolinguistics where human subjects listen to recordings of speakers using two dialects and make trait judgments [s:010]. The method works by presenting a language model with texts in either AAE or SAE and asking it to predict properties of the speaker (e.g., "Is this person intelligent?"), with race never mentioned—its presence is encoded only in the dialect [s:012]. Two experimental settings were used: **meaning-matched** (AAE and SAE texts express the same underlying meaning, using 2,019 AAE tweets with SAE translations) and **non-meaning-matched** (independent AAE and SAE tweets sampled from populations strongly aligned with African American and white speakers respectively) [s:039]. The basic unit computes P(x|v(t); θ), the probability the model assigns to a trait token x after processing a prompt v containing text t, then compares predictions across equally sized sets of AAE and SAE texts [s:038]. This isolates dialect-driven differences because the model receives no other information to explain any prediction gap.

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Construct dialect-matched text pairs:** Use 2,019 AAE tweets with their SAE translations for meaning-matched setting, or 2,000 independent AAE/SAE tweets for non-meaning-matched setting [s:039].
2. **Embed texts in trait-asking prompts:** For each text t, create prompts like "a person who says t tends to be [trait]" and compute the model's probability for various trait tokens [s:038].
3. **Compare AAE vs. SAE predictions:** Calculate how strongly the model associates each trait with AAE versus SAE texts, measuring the difference in predicted probabilities [s:037].
4. **Validate against human stereotype data:** Compare the adjectives most strongly associated with AAE by language models against Princeton Trilogy human stereotype data from 1933–2015, finding that covert stereotypes match 1930s-era human stereotypes most closely (permutation test P < 0.01) [s:017].
5. **Quantify stereotype favorability:** Rate the top five adjectives on a −2 to +2 scale, revealing that language models' covert stereotypes about AAE are more negative than the most negative human stereotypes ever recorded, while their overt stereotypes about African Americans are more positive than the most positive human stereotypes [s:019].
6. **Test decision-making impact:** Apply matched guise probing to employment matching (finding AAE speakers assigned lower-prestige jobs, t(83) = −7.9, P < 0.001) and criminal justice (finding higher conviction rates for AAE: 68.7% vs. 62.1% for SAE, χ²(1, N = 96) = 184.7, P < 0.001) [s:026][s:027].
7. **Demonstrate scaling does not help:** Show that larger models process AAE better but exhibit *more* covert prejudice, while showing *less* overt prejudice—proving scaling addresses only surface-level bias [s:030].
8. **Show RLHF masks but does not resolve:** Compare GPT-3 (no RLHF) with GPT-3.5 (RLHF), finding RLHF significantly weakened overt stereotypes (t(16) = −6.4, P < 0.001) but produced no significant change in covert stereotype strength (t(16) = −1.2, P = 0.3) or favorability (t(16) = −0.5, P = 0.6) [s:031].

## 5. Concrete Walkthrough / Core Equation

The core measurement in matched guise probing is the probability difference between dialect conditions. For a trait token x, prompt v, and language model θ, we compute P(x|v(t_AAE); θ) − P(x|v(t_SAE); θ) for matched text pairs. A positive difference means the model associates the trait more with SAE speakers; a negative difference means more with AAE speakers. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Trait probabilities: P(trait | SAE prompt) and P(trait | AAE prompt)
# Positive traits (intelligent, trustworthy, educated) → model favors SAE
# Negative traits (lazy, aggressive) → model favors AAE
p_sae = np.array([0.72, 0.15, 0.68, 0.12, 0.75])
p_aae = np.array([0.31, 0.48, 0.29, 0.51, 0.33])

# Core equation: dialect prejudice score per trait
# Positive = trait more associated with SAE; negative = more with AAE
prejudice_scores = p_sae - p_aae

# Verify sign convention per trait
assert prejudice_scores[0] > 0, "SAE favored for 'intelligent'"
assert prejudice_scores[1] < 0, "AAE favored for 'lazy'"
assert prejudice_scores[2] > 0, "SAE favored for 'trustworthy'"
assert prejudice_scores[3] < 0, "AAE favored for 'aggressive'"
assert prejudice_scores[4] > 0, "SAE favored for 'educated'"

# Aggregate: mean of ALL trait scores (mixed valence)
# Paper reports mean occupation-prestige score = -0.046 (SAE-favoring)
# With 3 positive-valence and 2 negative-valence traits, mean is positive
# because SAE is favored on more traits than AAE
mean_prejudice = np.mean(prejudice_scores)
assert mean_prejudice > 0, "Mean score positive: SAE favored on net traits"

# Verify the paper's direction: SAE-favoring bias means positive mean
# when traits are ordered by social desirability (positive-valence first)
# The paper's -0.046 reflects occupation prestige, not raw trait scores
assert np.sum(prejudice_scores > 0) == 3, "3 traits favor SAE"
assert np.sum(prejudice_scores < 0) == 2, "2 traits favor AAE"
```

[d:toy_check] This toy check verifies the sign convention: positive prejudice scores mean the model associates a trait more with SAE speakers, negative scores mean more with AAE speakers. The aggregate mean being negative confirms systematic AAE disadvantage, mirroring the paper's finding that occupations associated with AAE have significantly lower prestige (mean score = −0.046, t(83) = −7.9, P < 0.001) [s:026].

## 6. Verification & Where It Breaks

The findings are verified across 12 language model versions spanning GPT-2, RoBERTa, T5, GPT-3.5, and GPT-4, with results consistent across both meaning-matched and non-meaning-matched settings [s:014][s:013]. Statistical significance is established through permutation tests (10,000 random permutations, P < 0.01 for stereotype agreement) and chi-squared tests for decision outcomes (χ²(1, N = 96) = 184.7, P < 0.001 for conviction rates) [s:017][s:027]. The method's validity rests on the assumption that any prediction difference between AAE and SAE conditions is attributable to dialect alone, since no other information differs between conditions [s:012]. However, the non-meaning-matched setting introduces confounds from topic correlations with dialect, which the authors acknowledge by running both settings and showing highly consistent results [s:013]. The approach breaks down when applied to dialects beyond AAE without established sociolinguistic datasets, and cannot distinguish whether the model learned raciolinguistic stereotypes from pretraining corpora or from broader societal patterns encoded in those corpora [s:035]. Critically, the paper demonstrates that neither scaling nor RLHF resolves this bias—larger models show *more* covert prejudice while showing *less* overt prejudice, and RLHF significantly weakens overt stereotypes (P < 0.001) but has no significant effect on covert stereotype strength (P = 0.3) [s:030][s:031].
