---
schema_version: '2.1'
id: W7171361808
kind: solved_problem
title: Can LLMs Replace Economic Choice Prediction Labs? The Case of Language-based Persuasion Games
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 1d86c945eb715987aa9db32a60a9df970c51d0cd413af445d82310a6a78b3143
one_sentence_insight: Persona-diversified LLM agents generating thousands of synthetic players in a persuasion
  game produce training data that outperforms scarce human data for predicting human economic decisions.
the_trick: Assign each synthetic LLM player a distinct behavioral persona (optimistic, pessimistic, price-focused,
  etc.) via prompt prefixes, then run the full multi-round persuasion game to generate unlimited interaction
  data. This persona diversification reduces sample complexity, so simple predictors (LSTM, Transformer,
  XGBoost) trained on ~1000+ synthetic players surpass models trained on 110 human players. The DUAL method—fine-tuning
  an LLM on human data, generating synthetic players, then augmenting with original human data—yields
  the best accuracy at 80.1%.
counterfactual: Without LLM-generated synthetic data, prediction models are bottlenecked by the small
  number of human participants (32–110) that experiments can feasibly collect, capping accuracy well below
  what thousands of synthetic players achieve. A naive sentiment-analysis baseline that merely interprets
  review text without simulating full strategic behavior also underperforms for most expert strategies.
enabling_conditions:
- Access to sufficiently capable LLMs (e.g., Qwen-2-72B, Llama-3-70B) that can simulate strategic multi-round
  decision-making in natural language
- A well-defined game structure with clear expert strategies (Greedy, Honest, Adaptive) and observable
  buyer adoption decisions
- Persona diversification mechanism via prompt prefixes to reduce sample complexity of synthetic data
- Sufficient interaction history per player (shorter windows degrade prediction utility)
problem_structure:
  objects: Multi-round language-based persuasion game between a seller (expert employing Greedy, Honest,
    or Adaptive strategy) and a buyer (decision-maker). Each round produces hotel review text and a binary
    adoption decision. Synthetic players are LLM agents conditioned on behavioral persona prefixes.
  unknown: The mapping from interaction histories (sequences of review texts and decisions) to the buyer's
    next adoption decision—i.e., a predictive model of human choice behavior in strategic persuasion settings.
  constraints: Human data is capped at tens to low hundreds of participants due to cost, privacy, and
    attention constraints. Synthetic data quality depends on LLM capability and persona diversity. Sentiment
    similarity to human data correlates negatively with predictive power; behavioral history similarity
    correlates positively.
  objective: Maximize prediction accuracy of human adoption decisions, measured as classification accuracy
    on held-out human test data, while maintaining calibration for downstream use.
  regime: Finite-sample regime where human datasets are small (32–110 players) and synthetic datasets
    scale to thousands; the crossover where LLM data surpasses human data occurs around ~1000 synthetic
    players.
  invariants: The game structure (expert strategies, review selection, adoption decision) remains fixed
    across human and synthetic data. The strategic action patterns—not text sentiment—are the invariant
    signal that drives human decision-making.
failed_attempts:
- approach: Human-only experimental data collection for training choice prediction models
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Human experimental economics studies are constrained by cost and difficulty of collecting
    choice data, typically yielding only tens to low hundreds of participants, which imposes a hard accuracy
    ceiling that no model trained on such small samples can surpass.
  span: s:003
- approach: Naive sentiment-analysis baseline using LLM text interpretation without full strategic simulation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A sentiment-analysis baseline that only interprets review text rather than simulating
    full strategic behavior underperformed the LLM-based simulation approach for most expert strategies,
    showing that mere text interpretation is insufficient to capture the strategic complexity of human
    decision-making.
  span: s:011
- approach: LLM as direct predictor (using the LLM itself to predict adoption decisions)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Using the LLM directly as a predictor achieved only 77.5–77.7% accuracy, below both the
    human-trained simple ML predictor (79.5%) and the DUAL method (80.1%), indicating that direct LLM
    prediction lacks the specialized pattern recognition that dedicated architectures trained on large
    synthetic datasets provide.
  span: s:004
operator_interface:
  requires:
  - A strategic interaction game with well-defined action space and observable decision outcomes
  - A base LLM capable of following game instructions and adopting behavioral persona prefixes
  - A downstream predictor architecture (sequence model or tree model) that accepts interaction-history
    features
  produces:
  - Synthetic interaction dataset of arbitrary size N >> N_human, with behavioral diversity controlled
    by persona set
  - Downstream predictor whose accuracy scales with N and surpasses the human-data accuracy ceiling
  conflicts_with:
  - Settings requiring calibrated probability outputs (LLM-trained predictors are systematically miscalibrated
    vs human-trained)
  - Domains where strategic action patterns are dominated by simple sentiment or surface-text features
    rather than multi-round behavioral history
  - Interaction settings with very short history windows (1-turn) where behavioral signal is too thin
    for persona diversification to help
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: persona_diversified_synthetic_data_augmentation
  abstract_form: 'Replace a scarce empirical sample of strategic agents with an arbitrarily large synthetic
    sample generated by conditioning a generative model on a diverse set of behavioral personas, then
    train a downstream predictor on the synthetic sample to exceed the accuracy ceiling imposed by the
    original sample size.

    '
  before_state: 'A prediction task where the target signal (agent decision-making) is observed through
    a small empirical sample of size N_human, constrained by cost, time, or ethical barriers to data collection.
    A generative model exists that can simulate the agent but has not been shown to produce training data
    competitive with real data.

    '
  obstacle: 'The empirical sample size N_human is a hard ceiling on downstream predictor accuracy: no
    model architecture can exceed the information content of the available data, and collecting more human
    samples is prohibitively expensive or infeasible.

    '
  transformation: '(1) Condition a generative model on K distinct behavioral persona prompts to produce
    N synthetic agent trajectories, where N >> N_human. (2) Train a downstream predictor on the synthetic
    trajectories. (3) Optionally combine synthetic and real data (DUAL) to recover calibration lost in
    pure synthetic training. Persona diversification reduces the effective sample complexity per persona,
    allowing accurate prediction at lower N.

    '
  invariant_exploited: 'The strategic decision-making structure of the interaction (action sequences,
    adoption patterns) is more transferable across simulated and real agents than surface-level features
    (e.g., text sentiment), so persona-conditioned simulation captures the behavioral manifold that drives
    predictions even when the generative model''s surface statistics differ from the real population.

    '
  cost_paid: '(1) Compute cost of generating N synthetic trajectories via LLM inference (N can be 10×–100×
    N_human). (2) Systematic miscalibration: predictors trained on synthetic data are worse-calibrated
    than those trained on real data, requiring post-hoc recalibration or DUAL augmentation. (3) Dependence
    on persona set quality: if the persona taxonomy does not span the true behavioral distribution, synthetic
    data will under-cover the decision space.

    '
  preconditions:
  - A well-defined strategic interaction with discrete or structured action space and observable outcomes
  - A generative model (LLM) capable of following structured game instructions and adopting behavioral
    persona prefixes
  - Sufficient interaction history per agent (multi-turn) so that behavioral patterns are distinguishable
    from surface features
  - A downstream predictor architecture flexible enough to exploit sequential or tabular synthetic features
  failure_modes:
  - When the true decision process is dominated by simple surface-text sentiment rather than strategic
    behavior, a sentiment baseline outperforms the synthetic-data approach
  - When persona diversity is insufficient to span the real population's behavioral distribution, synthetic
    data plateaus below the human-data ceiling
  - When downstream applications require calibrated probability estimates, synthetic-data-trained predictors
    fail calibration checks despite high accuracy
  - When interaction history is truncated to a single turn, behavioral signal is too thin for persona
    diversification to provide predictive advantage
sources:
- id: W7171361808
  title: Can LLMs Replace Economic Choice Prediction Labs? The Case of Language-based Persuasion Games
  url: https://doi.org/10.1613/jair.1.21102
solves:
- P-can-llms-replace-economic-choice-prediction-labs-the-cas
uses:
- llm-persona-conditioned-simulation
breaks_obstacle:
- human-sample-size-ceiling
depends_on: []
combines_with:
- ARXIV-2301.09633
provenance:
  memory_snapshot_sha: bd9d592789d1
  domain_engineer:
    role: eng-03
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 60.7
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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

- **One-Sentence Insight:** Models trained on LLM-generated synthetic player data can effectively predict human behavior in language-based persuasion games and even outperform models trained on actual human data, provided enough synthetic players are generated [s:001].
- **The Trick:** Use persona-diversified LLM agents to simulate strategic decision-makers in a persuasion game, generating unlimited synthetic interaction data that surpasses the predictive power of scarce human data when sample size is large enough [s:008].
- **Counterfactual:** Without LLM-generated data, prediction models are bottlenecked by the small number of human players (e.g., 32, 64, or 110) that can feasibly be collected, capping accuracy well below what thousands of synthetic players achieve [s:011].

## 1. What Was the Problem?

Human choice prediction in economic contexts—such as predicting how consumers respond to seller persuasion strategies on platforms like Booking.com—is crucial for marketing, finance, and public policy [s:001]. However, acquiring human choice data is extremely constrained: it requires building dedicated tools and environments, addressing privacy and legal issues, and managing participant inattention that compromises data quality [s:003]. The process is inefficient, expensive, and time-consuming, typically yielding only small datasets of 32–110 human players [s:010]. The core question is whether LLMs can generate training data that substitutes for—or even improves upon—actual human choice data in complex strategic settings involving natural language [s:001]. The specific game studied is a language-based persuasion game where sellers employ strategies (Greedy, Honest, Adaptive) to influence buyer decisions through hotel review text [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck is data scarcity: human experimental economics studies are constrained by the cost and difficulty of collecting choice data, typically yielding only tens to low hundreds of participants [s:003]. Prior work on LLMs as substitutes for humans in economic experiments had explored simple choice settings, but whether LLMs could generate *training data* for human choice prediction in complex strategic interactions involving natural language remained unanswered [s:001]. A naive sentiment-analysis baseline—using only the LLM's ability to interpret review text rather than simulating full strategic behavior—underperformed the LLM-based simulation approach for most expert strategies, showing that mere text interpretation is insufficient [s:011]. Additionally, models trained on human data alone plateau at the accuracy ceiling imposed by the small human sample size, with grey reference lines in the results showing this hard cap [s:011].

## 3. What Solution Worked

The authors generate synthetic players using LLMs (Qwen-2-72B, Llama-3-70B, Llama-3-8B, Gemini-1.5-Flash, Chat-Bison) with persona diversification—assigning each synthetic player a behavioral persona (Optimistic, Pessimistic, Price-focused, etc.) via prompt prefixes [s:008]. These synthetic players engage in the full persuasion game, producing interaction data used to train simple prediction models (LSTM, Mamba, Transformer, XGBoost) [s:010]. For all prediction architectures, LLM-generated data outperforms human data when enough synthetic players are used (e.g., ~1000+ players) [s:011]. Furthermore, combining human and LLM data (the DUAL method) achieves 80.1% accuracy, surpassing human-only training and fine-tuning approaches [s:004]. Persona diversification reduces the sample size needed to achieve accurate predictions [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Game Setup:** Sellers (experts) employ fixed strategies (Greedy, Honest, Adaptive) to select hotel reviews; human decision-makers (DMs) interact over multiple rounds and decide whether to adopt the hotel [s:007].
2. **Synthetic Player Generation:** LLMs are prompted with game instructions and a persona prefix (e.g., "optimistic") to diversify behavior, generating thousands of synthetic DM players [s:008].
3. **Persona Diversification:** Each persona type specifies a behavioral tendency; this reduces sample complexity needed for accurate downstream prediction [s:009].
4. **Training Simple Predictors:** Models (LSTM, Mamba, Transformer, XGBoost) are trained on synthetic interaction data to predict DM adoption decisions [s:010].
5. **Outperforming Human Data:** For all architectures, LLM-trained models surpass human-trained models at sufficient scale (e.g., Qwen-2-72B with ~1000 players beats 110 human players) [s:011].
6. **DUAL Augmentation:** Fine-tuning an LLM on human data, then generating synthetic players, then augmenting with the original human data yields the best accuracy (80.1%) [s:004].
7. **History Matters:** Behavioral history similarity to human data positively correlates with predictive power, while sentiment similarity correlates negatively—showing that strategic action patterns, not just text sentiment, drive human decision-making [s:021].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified prediction accuracy comparison: a model trained on $K$ human players achieves accuracy $A_{human}$, while a model trained on $N$ LLM-generated players achieves accuracy $A_{LLM}(N)$. The key finding is that $A_{LLM}(N) > A_{human}$ for $N$ sufficiently large, and the DUAL method combining fine-tuned LLM data with human data achieves the highest accuracy [s:004]. We verify the DUAL accuracy advantage using the reported benchmark numbers: DUAL achieves 80.1%, Simple ML Predictor on human data achieves 79.5%, and Fine-Tuning + Simple Predictor achieves 79.6% [s:004]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Reported accuracies from [s:004] for LSTM predictor
accuracy_human_only = 79.5        # Simple ML Predictor on human data
accuracy_ft_sp = 79.6             # Fine-Tuning + Simple Predictor
accuracy_ft_sp_recal = 79.1       # FT+SP with recalibration variant
accuracy_dual = 80.1              # DUAL method (best)
accuracy_llm_as_predictor = 77.5  # LLM as direct predictor
accuracy_llm_as_predictor2 = 77.7 # LLM as predictor variant

# Verify DUAL strictly dominates all other methods
assert accuracy_dual > accuracy_human_only, "DUAL must beat human-only"
assert accuracy_dual > accuracy_ft_sp, "DUAL must beat FT+SP"
assert accuracy_dual > accuracy_llm_as_predictor, "DUAL must beat LLM-as-predictor"

# Verify margin: DUAL beats human-only by 0.6 percentage points
margin = accuracy_dual - accuracy_human_only
assert abs(margin - 0.6) < 1e-10, f"Margin should be 0.6pp, got {margin}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

**Verification:** The main results are verified across five different LLMs (Qwen-2-72B, Llama-3-70B, Llama-3-8B, Gemini-1.5-Flash, Chat-Bison) and four prediction architectures (LSTM, Mamba, Transformer, XGBoost), with LLM-generated data consistently outperforming human data at scale [s:011]. The approach generalizes beyond the hotel persuasion game to GLEE, a different language-based persuasion framework [s:022]. Global per-expert models (trained on all experts' data) outperform local models trained on a single expert's data [s:017].

**Where It Breaks:** Calibration is a clear weakness—predictors trained on human data are better calibrated than any predictor trained on LLM-generated data, which matters when predictions feed into downstream decision systems [s:014]. The sentiment baseline outperforms LLM-based training specifically against the Honest strategy, where the expert truthfully reveals quality, reducing the decision to simple sentiment analysis [s:017]. Shorter history windows (1-turn) degrade downstream prediction utility, showing the method depends on sufficient interaction history [s:022].
