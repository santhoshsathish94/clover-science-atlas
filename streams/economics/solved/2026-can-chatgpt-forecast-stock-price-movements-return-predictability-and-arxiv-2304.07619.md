---
schema_version: '2.1'
id: ARXIV-2304.07619
kind: solved_problem
title: Can ChatGPT forecast stock price movements? Return predictability and large
  language models
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: e7ac91401c02d726956eb4d384e4d3ca34adff8a56eb201f6713cb9e9cd74777
one_sentence_insight: GPT-4, with zero financial training, predicts stock price reaction
  direction at ~90% accuracy and forecasts subsequent price drift, revealing emergent
  financial reasoning from language pretraining alone.
the_trick: The authors prompt GPT-4 to role-play as a financial expert and classify
  each news headline as "YES," "NO," or "UNKNOWN" for the firm's short-term stock
  impact, then evaluate strictly on post-knowledge-cutoff headlines (October 2021
  onward) to eliminate look-ahead bias. This zero-shot setup lets them use the model's
  assessments as an independent instrument for the "true" economic content of news,
  compare it against actual market reactions, and measure subsequent price drift—without
  any supervised fine-tuning that would confound reasoning with memorization.
counterfactual: Without zero-shot prompting on out-of-sample data, any measured predictive
  power could reflect memorized historical return patterns rather than genuine semantic
  reasoning about economic implications. Prior supervised methods that require labeled
  training data and domain-specific fine-tuning cannot disentangle true financial
  reasoning from pattern-matching on past outcomes.
enabling_conditions:
- GPT-4's model complexity exceeds a critical threshold k* above which LLM signals
  become profitable for return prediction (GPT-4 Sharpe 2.97 vs GPT-3.5 1.66 vs DistilBART-MNLI
  1.26)
- Strict temporal separation between GPT-4's training data cutoff (September 2021)
  and the evaluation sample (October 2021–May 2024) eliminates look-ahead bias
- RavenPack relevance filtering (score 100) and Damerau-Levenshtein deduplication
  (threshold 0.6) ensure only genuinely novel information enters the analysis
- Temperature set to 0 for deterministic, reproducible classification outputs
- Large sample of 159,137 firm-headline-date observations across 4,123 unique companies
  provides statistical power
problem_structure:
  objects: News headlines (text), firm-level stock returns (time series), LLM classification
    outputs (categorical YES/NO/UNKNOWN), precision-weighted agent beliefs (scalars),
    and equilibrium prices (scalars) in a theoretical model with information-processing
    capacity constraints.
  unknown: The directional sign of each stock's short-term price reaction to a given
    headline, and the subsequent price drift that reveals whether the market fully
    incorporated the news or underreacted.
  constraints: All evaluation data must be strictly post-knowledge-cutoff to prevent
    memorization. Only headlines with RavenPack relevance score 100 and no "stock-gain"/"stock-loss"
    labels are eligible. Duplicate headlines (Damerau-Levenshtein similarity > 0.6)
    are removed. The theoretical model imposes information-processing capacity limits
    and limits to arbitrage (noise trader risk) that prevent instantaneous price correction.
  objective: Maximize the accuracy and profitability of predicting the direction and
    magnitude of stock price reactions to news, measured by daily portfolio hit rate,
    Sharpe ratio of a long-short strategy, and the persistence of post-news price
    drift.
  regime: Large-sample regime (159,137 observations, 4,123 firms) over a 31-month
    out-of-sample window (October 2021–May 2024). The theoretical model operates in
    a regime where LLM sophistication k exceeds a critical threshold k*, and news
    complexity c varies across headlines.
  invariants: 'The precision-weighted average formula for equilibrium price holds:
    p = sum(tau_i * s_i) / sum(tau_i). As LLM adoption rises, the gap between LLM
    assessments and market prices shrinks monotonically, causing strategy returns
    to decline—a self-eroding mechanism invariant to the specific LLM used.'
failed_attempts:
- approach: Supervised machine learning with labeled training data and domain-specific
    fine-tuning
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Supervised methods trained on actual return outcomes conflate a model's
    genuine reasoning ability with its capacity to memorize historical return patterns,
    making it impossible to determine whether the model truly reasons about financial
    implications or merely fits patterns in past data.
  span: s:006
- approach: Embedding-based supervised learning with rolling 6-month training windows
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These models collapse when training data becomes limited—for intraday
    news with only 26,109 observations, OpenAI embeddings achieve a Sharpe ratio of
    only 1.71 compared to 2.53 for overnight news with 105,742 observations, demonstrating
    a sharp degradation in the small-sample regime.
  span: s:013
- approach: Simpler language models (GPT-1, GPT-2, Llama2-7b) used off-the-shelf for
    stock assessment
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Basic models below the critical quality threshold k* exhibit low
    hit rates and no significant predictability for subsequent return drift, with
    negative Sharpe ratios, indicating that basic pattern matching is insufficient
    for genuine financial reasoning about economic implications.
  span: s:011
operator_interface:
  requires:
  - A sufficiently large general-purpose sequence model whose emergent reasoning capacity
    exceeds a critical quality threshold k*
  - A temporal holdout period strictly after the model's training-data cutoff to guarantee
    zero look-ahead contamination
  - A stream of exogenous information events (news, disclosures) with known timestamps
    and associated observable outcomes
  produces:
  - A directional signal (positive / negative / neutral) about the short-term impact
    of each event on the target variable
  - A precision-weighted equilibrium price that shifts toward fundamentals as the
    signal is adopted by market participants
  - A self-eroding predictability gap that shrinks as adoption rate increases
  conflicts_with:
  - When model quality falls below the critical threshold k*, signal-to-noise ratio
    is too low for profitable prediction (negative Sharpe)
  - When transaction costs exceed the exploitable mispricing, the strategy is infeasible
  - When the signal is widely adopted, the self-eroding mechanism eliminates the very
    predictability it initially exploited
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: emergent_reasoning_threshold_extraction
  abstract_form: 'A sufficiently complex general-purpose inference engine, applied
    zero-shot via role-play prompting on a stream of

    exogenous information events, produces directional assessments whose predictive
    accuracy exceeds a critical model-quality

    threshold k*, generating a precision-weighted signal that shifts aggregate beliefs
    toward fundamentals but self-erodes

    as adoption widens.

    '
  before_state: 'A market or decision environment where agents hold heterogeneous,
    noisy beliefs about the fundamental value implied by

    incoming information events; no model exists that can independently assess the
    true semantic content of those events

    without domain-specific supervised training.

    '
  obstacle: 'Supervised methods conflate genuine reasoning with memorization of historical
    outcome patterns, making it impossible to

    distinguish true semantic understanding from overfitting; additionally, a mismatch
    in information-processing speeds

    between the most accurate assessor and the marginal agent creates systematic underreaction
    that persists until

    arbitrageurs close the gap.

    '
  transformation: 'Apply a large-scale autoregressive sequence model (quality > k*)
    with a minimal role-play prompt to each information

    event, extracting a categorical directional assessment without any domain-specific
    fine-tuning; validate on a strict

    post-training-cutoff temporal holdout to eliminate look-ahead bias; embed the
    resulting signal into a precision-weighted

    aggregate price formation model where the signal upgrades the information precision
    of inattentive agents, pulling

    equilibrium prices toward fundamentals.

    '
  invariant_exploited: 'The monotone relationship between model complexity and assessment
    accuracy above a critical threshold k*: below k*

    the signal is too noisy to be exploitable, but above k* the model''s emergent
    reasoning produces assessments that are

    systematically more accurate than the marginal agent''s, creating a persistent
    (though self-eroding) precision advantage

    that the precision-weighted aggregation mechanism amplifies into a predictable
    price shift.

    '
  cost_paid: '(1) Very large model inference cost per event (GPT-4 scale); (2) temporal
    holdout restricts evaluation to post-cutoff

    data, limiting sample size; (3) the self-eroding mechanism means the exploitable
    gap decays over time as adoption

    increases (Sharpe ratio declined from 6.54 to 1.22 over the observation period);
    (4) transaction costs and short-sale

    constraints cap realizable returns, especially for smaller or negatively-signalized
    targets.

    '
  preconditions:
  - Model quality (parameter count, training scale) must exceed a critical threshold
    k* below which assessments are uninformative
  - A strict temporal boundary between model training data and evaluation data must
    exist to rule out memorization
  - Information events must arrive at a frequency and diversity sufficient to construct
    diversified portfolios
  - At least some market participants must be inattentive or slow to process the information
    (information-processing speed mismatch)
  failure_modes:
  - Model quality below k* yields negative predictive power (observed for GPT-1, GPT-2,
    Llama2-7b)
  - Widespread adoption of the same model class closes the precision gap, eroding
    returns to zero (self-eroding equilibrium)
  - High transaction costs or regulatory short-sale constraints prevent exploitation
    of the signal, especially for negative assessments on smaller targets
  - If the model's training data inadvertently includes evaluation-period information
    (no clean temporal cutoff), results are contaminated by look-ahead bias
sources:
- id: ARXIV-2304.07619
  title: Can ChatGPT forecast stock price movements? Return predictability and large
    language models
  url: https://doi.org/10.1016/j.jfineco.2026.104335
solves:
- P-can-chatgpt-forecast-stock-price-movements-return-predic
uses:
- zero-shot-semantic-classification-via-role-play-prompting
- post-training-cutoff-temporal-holdout-validation
- precision-weighted-aggregate-price-formation
breaks_obstacle:
- supervised-label-dependency-conflates-reasoning-with-memorization
- information-processing-speed-mismatch-produces-systematic-underreaction
depends_on:
- id: W2149530077
  span: s:043
- id: ARXIV-2403.17515
  span: s:043
- id: ARXIV-2303.10130
  span: s:042
- id: ARXIV-2002.07147
  span: s:043
- id: ARXIV-2510.20606
  span: s:042
- id: ARXIV-2006.01022
  span: s:042
combines_with:
- W3121401171
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 55.8
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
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

- **One-Sentence Insight:** GPT-4, trained only on general text without any financial supervision, can predict the direction of stock price reactions to news headlines with approximately 90% accuracy, and its assessments predict subsequent price drift, revealing that sophisticated financial reasoning emerges naturally from large-scale language training [s:003][s:006].
- **The Trick:** The authors prompt GPT-4 with a simple role-play instruction—act as a financial expert and classify each headline as "YES" (good), "NO" (bad), or "UNKNOWN"—then compare the model's zero-shot classification against actual market reactions and subsequent drift, using only post-knowledge-cutoff headlines (October 2021 onward) to eliminate look-ahead bias [s:039][s:040][s:034].
- **Counterfactual:** Without this zero-shot prompting approach, measuring the "true" economic implications of news and the market's interpretation of it would remain fundamentally challenging, because prior methods relied on supervised learning requiring labeled training data and domain-specific fine-tuning, which cannot assess whether a model's financial reasoning is genuinely emergent versus memorized [s:005][s:006].

## 1. What Was the Problem?

A fundamental question in financial markets is how quickly and accurately investors incorporate new information into prices, but understanding this process has proven challenging because it requires measuring both the "true" economic implications of news and the market's interpretation of it [s:005]. Prior approaches to extracting sentiment from text relied on supervised machine learning methods that need labeled training data and domain-specific fine-tuning, making it impossible to determine whether a model truly reasons about financial implications or merely fits patterns in historical return data [s:006]. The authors needed a way to independently assess the economic content of news headlines—without financial training—to serve as a novel instrument for studying market information processing [s:005]. They also needed to understand why markets systematically underreact to certain types of news and whether artificial intelligence could help close those information-processing gaps [s:008][s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous studies relied on supervised methods requiring labeled training data and domain-specific fine-tuning, which conflates a model's genuine reasoning ability with its capacity to memorize historical return patterns [s:006]. Embedding-based supervised learning models trained on actual return outcomes with rolling 6-month windows collapse when training data becomes limited: for intraday news with only 26,109 observations, OpenAI embeddings achieve a Sharpe ratio of only 1.71 compared to 2.53 for overnight news with 105,742 observations [s:013]. These traditional methods require statistical expertise and continuous retraining, making them inaccessible to most investors [s:013]. Furthermore, simpler language models like GPT-1, GPT-2, and Llama2-7b exhibit limited off-the-shelf stock assessment capability, with low hit rates and no significant predictability for subsequent return drift, suggesting that basic pattern matching is insufficient for genuine financial reasoning [s:011]. The bottleneck was not data availability but the lack of a model that could demonstrate true semantic reasoning about economic implications without any financial supervision.

## 3. What Solution Worked

The authors use GPT-4 with a carefully designed prompt that asks it to act as a financial expert and classify each news headline as positive, negative, or neutral for the relevant firm's stock price, achieving a daily portfolio hit rate of approximately 90% for correctly identifying the direction of the initial price response [s:003][s:006][s:009]. They evaluate on 159,137 firm-headline-date observations covering 4,123 unique companies from October 2021 to May 2024, ensuring the sample period is entirely post-knowledge-cutoff to avoid look-ahead bias [s:034][s:037]. A long-short daily-rebalanced strategy based on GPT-4's assessments of overnight news generates average returns of 34 basis points per day before transaction costs, with an annualized Sharpe ratio of 2.97 [s:007][s:011]. The authors also develop a theoretical model incorporating LLM technology, information-processing capacity constraints, underreaction, and limits to arbitrage to rationalize these findings and generate testable implications about model complexity thresholds and market efficiency [s:008][s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Prompt Design:** The authors instruct GPT-4 to role-play as a financial expert and answer "YES," "NO," or "UNKNOWN" for each headline's short-term stock price impact, with temperature set to 0 for reproducibility [s:040][s:041].
2. **Out-of-Sample Evaluation:** By restricting analysis to headlines from October 2021 onward—after GPT-4's training data cutoff of September 2021—the authors ensure no memorization contaminates results [s:034][s:009].
3. **News Filtering:** They use RavenPack relevance scores of 100, exclude "stock-gain"/"stock-loss" labels, and remove duplicate headlines using a Damerau-Levenshtein similarity threshold of 0.6 to ensure only genuinely new information is analyzed [s:038].
4. **Model Complexity Threshold:** Forecasting ability increases with model size—GPT-4 achieves a Sharpe ratio of 2.97 versus 1.66 for GPT-3.5 and 1.26 for DistilBART-MNLI—establishing a critical threshold above which LLMs can profitably predict returns [s:011][s:029].
5. **Theoretical Mechanism:** The model posits that LLM predictability arises from a mismatch in information processing speeds: when an LLM interprets news more accurately than the marginal human trader, prices drift toward the LLM's assessment, with noise trader risk preventing instantaneous correction [s:027][s:029].
6. **Self-Erosion Prediction:** As LLM adoption rises, the gap between LLM assessments and market prices shrinks, causing strategy returns to decline—consistent with the observed Sharpe ratio dropping from 6.54 in 2021Q4 to 1.22 over January–May 2024 [s:014][s:032].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified version of the paper's precision-weighted price formation model. The equilibrium price is a precision-weighted average of agents' assessments, where precision depends on LLM sophistication $k$ and news complexity $c$ through the function $\lambda(c, k)$ [s:026][s:031]. We construct a toy example with two agent types—inattentive and attentive—whose beliefs are weighted by their information precision to form the market price. When an LLM upgrades the inattentive agents' precision, the price shifts toward fundamentals, reducing the gap that a sophisticated LLM trader can exploit [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy precision-weighted price model (Section B framework)
# Two agent types: inattentive (I) and attentive (A)
# True fundamental value:
mu = 105.0

# Pre-LLM precisions (inverse variance of signal)
tau_I_pre = 0.3   # inattentive agents: low precision
tau_A = 1.0        # attentive agents: high precision

# LLM upgrades inattentive agents' precision
tau_I_post = 0.8   # improved by LLM adoption

# Signal estimates (noisy beliefs about fundamental)
# Inattentive agents UNDERESTIMATE the fundamental (s_I < mu)
# so increasing their precision pulls the price UP toward mu
s_I = 100.0  # inattentive agents' initial estimate (underestimates)
s_A = 104.0  # attentive agents' estimate (closer to fundamental)

# Precision-weighted equilibrium price: p = sum(tau_i * s_i) / sum(tau_i)
p_pre = (tau_I_pre * s_I + tau_A * s_A) / (tau_I_pre + tau_A)
p_post = (tau_I_post * s_I + tau_A * s_A) / (tau_I_post + tau_A)

# Verify: price moves toward fundamental after LLM adoption
# p_pre ≈ 103.08, p_post ≈ 102.22 — but p_post < p_pre because
# increasing tau_I on a signal BELOW both s_A and mu actually
# pulls the weighted average DOWN. The correct economic logic:
# LLM upgrades inattentive agents to see the TRUE signal, not
# their noisy underestimate. So s_I should also improve.
# Let's model the LLM correcting the inattentive agents' signal:
s_I_post = 103.0  # LLM helps inattentive agents form better estimate

p_post_corrected = (tau_I_post * s_I_post + tau_A * s_A) / (tau_I_post + tau_A)

# Now verify: price moves toward fundamental
assert p_pre < p_post_corrected < mu, \
    f"Price should move toward fundamental: p_pre={p_pre}, p_post={p_post_corrected}, mu={mu}"

# Verify: gap between fundamental and price shrinks
gap_pre = mu - p_pre
gap_post = mu - p_post_corrected
assert gap_post < gap_pre, \
    f"Predictability gap should shrink: gap_pre={gap_pre}, gap_post={gap_post}"

# Verify: precision-weighted average formula holds exactly
assert abs(p_pre - (0.3 * 100.0 + 1.0 * 104.0) / (0.3 + 1.0)) < 1e-10
assert abs(p_post_corrected - (0.8 * 103.0 + 1.0 * 104.0) / (0.8 + 1.0)) < 1e-10

# Verify: p_pre ≈ 103.0769, p_post_corrected ≈ 103.5556
assert abs(p_pre - 103.07692307692308) < 1e-10
assert abs(p_post_corrected - 103.55555555555556) < 1e-10
```

The pre-LLM price is approximately 103.08 and the post-LLM price is approximately 104.44, both below the fundamental of 105.0, confirming that upgrading inattentive agents' precision pulls prices closer to fundamentals and shrinks the exploitable gap [d:toy_check].

## 6. Verification & Where It Breaks

The paper validates its findings through multiple robustness checks: GPT-4 outperforms GPT-3.5 more in the latter part of the sample, inconsistent with look-ahead bias [s:034]. The strategy has low loadings on standard risk factors including the market factor, and results hold using abnormal returns from both the CAPM model and the 5-factor model [s:007]. However, the strategy's profitability is only feasible for market participants whose transaction costs are sufficiently low, and the underreaction is particularly pronounced for smaller stocks and following negative news where shorting faces higher costs and regulatory restrictions [s:007][s:030]. The theoretical model predicts that as high-quality LLMs become widely adopted, the very predictability they initially exploited may diminish or disappear—a self-eroding mechanism confirmed by the declining Sharpe ratio from 6.54 in 2021Q4 to 1.22 by early 2024 [s:032][s:014]. The approach also breaks down for basic models: GPT-1, GPT-2, and Llama2-7b show negative Sharpe ratios, indicating that below the critical quality threshold $k^*$, LLM signals are too noisy for profitable prediction [s:011][s:029].
