---
schema_version: '2.1'
id: ARXIV-2506.08945
kind: solved_problem
title: Who is using AI to code? Global diffusion and impact of generative AI
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 1c21472160ca74dd928529d5b13c901c637060aec669602fc0d767a5ec2a0c53
raw_observation:
  what_was_getting_in_the_way: Surveys under-report real AI usage at work because people avoid judgment,
    and RCTs only measure "access" (intention-to-treat), not actual intensity of genAI use during real
    tasks [s:006]. No prior method could track how much code a specific developer wrote with AI, at scale,
    over time, across countries [s:007].
  what_changed: The authors trained a GraphCodeBERT-based neural classifier on synthetic human-vs-AI Python
    function pairs to label AI-generated code inside 31 million real GitHub commits, achieving an out-of-sample
    ROC AUC of 0.96 [s:013]. This turned an invisible behavior into a measurable, per-commit variable
    [s:012].
  what_moved: Measured AI adoption reached ~29% of US Python functions by end of 2024, with a 3.6% increase
    in quarterly commit rates attributable to genAI use, while experienced developers captured a 6.2%
    commit-rate increase and junior developers showed no significant gain [s:002][s:017].
one_sentence_insight: You cannot measure AI's impact on coding by asking people or giving them access—you
  must detect AI-generated code directly in the artifacts they produce.
the_trick: Generate synthetic AI code by having one LLM describe a human function in English, then a different
  LLM re-implement it from that description alone, creating a clean labeled dataset that avoids spurious
  token-level correlations from single-model generation [s:010]. This dual-LLM pipeline is fed into a
  GraphCodeBERT classifier fine-tuned end-to-end, which captures both token patterns and variable dataflow
  graph structure, achieving 0.96 ROC AUC out-of-sample [s:012][s:013]. The classifier is then run on
  5 million functions from 31 million commits to produce per-developer, per-quarter AI adoption intensity
  measurements [s:013].
counterfactual: Without this classifier, adoption rates would remain survey-based (under-reported, single-country)
  and causal estimates would remain intention-to-treat rather than dose-response [s:006]. Single-model
  synthetic generation would create artificially correlated human-AI pairs that inflate in-distribution
  performance but fail on real-world commits [s:010].
enabling_conditions:
- GraphCodeBERT captures both token-level patterns and variable dataflow graph structure, enabling detection
  beyond surface-level syntax matching
- Dual-LLM synthetic data pipeline (one model describes, a different model re-implements) breaks spurious
  token-level correlations that plague single-model generation
- Human ground-truth functions sampled across 2018, 2022, and 2024 capture evolving coding styles across
  pre-genAI and genAI eras
- 80% line-of-code modification filter ensures the classifier operates on substantial rewrites rather
  than minor edits
- Panel regression with user and quarter-of-year fixed effects isolates within-developer productivity
  changes from confounding time trends and developer heterogeneity
problem_structure:
  objects: Python functions extracted from GitHub commits (tokenized code with dataflow graphs), per-developer
    quarterly commit counts, and measured AI adoption rates as continuous proportions in [0,1].
  unknown: The dose-response coefficient β linking AI adoption intensity to developer commit output, plus
    the per-commit binary label of whether each function was AI-generated.
  constraints: Self-reported usage data is systematically biased downward due to social desirability bias
    [s:006]. RCT access-based treatment assignment conflates treated with actual users, preventing dose-response
    identification [s:006]. Synthetic training data from a single LLM creates spurious correlations that
    inflate in-distribution accuracy but fail out-of-sample [s:010].
  objective: Identify a causal dose-response relationship between measured AI code adoption and developer
    productivity, controlling for developer identity and time trends via fixed-effects panel regression.
  regime: Large-scale observational panel (31M commits, 170K developers, 6 countries, 2019–2024) with
    a neural classifier operating at 0.96 ROC AUC out-of-sample; measurement error in adoption rates biases
    effects downward, making estimates lower bounds [s:018][s:024].
  invariants: Developer fixed effects α_i absorb all time-invariant individual heterogeneity (skill, language
    preference, project type). Quarter-of-year fixed effects γ_t absorb common seasonal and macro trends.
    The within-developer slope is the only source of identification.
failed_attempts:
- approach: Self-report surveys measuring AI tool usage
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Respondents systematically under-report AI usage at work to avoid judgment, producing
    biased adoption estimates that cannot be corrected post hoc [s:006].
  span: s:006
- approach: Randomized controlled trials measuring causal effects of genAI tool access
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: RCTs treated anyone with access to genAI as "treated" regardless of whether they actually
    used it, yielding intention-to-treat estimates rather than dose-response curves linking usage intensity
    to output [s:006].
  span: s:006
- approach: Single-LLM synthetic data generation for training AI-code detectors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Using a single LLM to generate synthetic training data created unnecessarily strong correlations
    between human and AI code that inflated classifier performance on in-distribution data but failed
    on real-world commits [s:010].
  span: s:010
- approach: Cross-country survey comparisons of AI adoption
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous cross-country comparisons used different survey weightings and time periods,
    making direct comparison impossible and leaving no ground-truth observable for actual AI-generated
    code at scale [s:006].
  span: s:006
operator_interface:
  requires:
  - A latent behavioral variable that is unobservable through self-report or access-based proxies
  - A ground-truth corpus of authentic instances spanning the full temporal range of the target population
  - A generative model capable of producing synthetic instances that are distributionally distinct from
    the authentic corpus
  - A representation architecture that captures both surface-level tokens and structural/relational features
    of the target artifacts
  produces:
  - A per-instance probabilistic label distinguishing authentic from synthetically generated instances
    at scale
  - A continuous dose-response variable (adoption intensity) enabling within-unit panel estimation rather
    than binary treatment assignment
  - Cross-population comparability of the measured variable without survey-weighting harmonization
  conflicts_with:
  - When the generative model used for training is the same model deployed in the target population, spurious
    token-level correlations inflate in-distribution accuracy but degrade out-of-sample detection
  - When the target artifacts undergo rapid stylistic evolution faster than the training corpus covers,
    classifier accuracy degrades on newer instances
  - When the behavioral variable manifests only in partial or incremental modifications rather than full
    rewrites, detection accuracy drops significantly
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Build a calibrated neural detector by generating synthetic positive-class instances
    via a dual-generator pipeline (one model describes, a different model produces), train a structure-aware
    classifier on authentic-vs-synthetic pairs, then deploy it as a measurement instrument to convert
    an invisible behavioral variable into a per-unit continuous observable at scale.

    '
  before_state: 'A behavioral variable (e.g., tool adoption intensity) exists in a population but is observable
    only through biased self-reports or coarse binary access indicators; no ground-truth labels exist
    at scale; the variable cannot be tracked per-unit over time or across populations.

    '
  obstacle: 'Self-report instruments suffer systematic social-desirability bias; access-based proxies
    (e.g., RCT treatment assignment) measure intention-to-treat rather than actual dose; no method existed
    to detect the target behavior directly in production artifacts at scale, leaving the variable structurally
    unmeasurable.

    '
  transformation: '(1) Collect authentic instances spanning the full temporal range of the population.
    (2) For each authentic instance, use one generative model to produce a natural-language specification
    and a *different* generative model to produce a synthetic counterpart, breaking spurious surface-level
    correlations. (3) Train a structure-aware neural classifier (token + dataflow-graph embedding) on
    authentic-vs-synthetic pairs with joint fine-tuning. (4) Validate out-of-sample including on unseen
    generator outputs. (5) Deploy the calibrated classifier on the full population to produce per-unit,
    per-period adoption-intensity labels. (6) Feed these labels into a fixed-effects panel regression
    to recover dose-response coefficients.

    '
  invariant_exploited: 'The structural and token-level statistical signatures of machine-generated artifacts
    are invariant across different generator architectures—exploiting this cross-generator invariance
    allows a classifier trained on one set of generators to generalize to unseen generators, provided
    the training pipeline itself avoids single-generator overfitting via the dual-generator decorrelation
    step.

    '
  cost_paid: 'Requires a curated ground-truth corpus of authentic instances (thousands, spanning multiple
    eras); compute for fine-tuning a graph-aware transformer on millions of instances; classifier accuracy
    degrades on partial/incremental modifications versus full rewrites; measurement error in adoption
    rates biases dose-response estimates downward (attenuation bias), making productivity estimates lower
    bounds; scope limited to the artifact type and platform studied.

    '
  preconditions:
  - Authentic instances of the target artifact type must exist in sufficient quantity and temporal breadth
    to serve as the negative class
  - At least two distinct generative models must be available to implement the dual-generator decorrelation
    pipeline
  - The target artifacts must have both surface-level (token) and structural (graph/relational) features
    that a pre-trained embedding architecture can capture
  - The behavioral variable must manifest in the artifacts themselves (not only in metadata or interaction
    logs)
  failure_modes:
  - If the same model generates training data and is also deployed in the population, the classifier learns
    model-specific artifacts rather than generalizable signatures, collapsing out-of-sample accuracy
  - If the target artifacts evolve stylistically faster than the training corpus covers, the classifier
    systematically under-detects newer instances
  - If the behavior manifests only in small incremental edits (e.g., inline completions) rather than full
    rewrites, the structural signal is too weak for reliable detection
  - If the platform studied is not representative of the broader population (e.g., one platform dominates
    in some regions), cross-population comparisons are distorted
sources:
- id: ARXIV-2506.08945
  title: Who is using AI to code? Global diffusion and impact of generative AI
  url: https://doi.org/10.1126/science.adz9311
solves:
- P-who-is-using-ai-to-code-global-diffusion-and-impact-of-g
uses:
- dual-generator-synthetic-training-pair
- graph-structured-code-embedding
breaks_obstacle:
- self-report-measurement-bias
- intention-to-treat-vs-dose-response-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 52a19ad1e9c6
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 60.02
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-01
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

- **What Was Getting In The Way:** Surveys under-report real AI usage at work because people avoid judgment, and RCTs only measure "access" (intention-to-treat), not actual intensity of genAI use during real tasks [s:006]. No prior method could track *how much* code a specific developer wrote with AI, at scale, over time, across countries [s:007].
- **What Changed:** The authors trained a GraphCodeBERT-based neural classifier on synthetic human-vs-AI Python function pairs to label AI-generated code inside 31 million real GitHub commits, achieving an out-of-sample ROC AUC of 0.96 [s:013]. This turned an invisible behavior into a measurable, per-commit variable [s:012].
- **What Moved:** Measured AI adoption reached ~29% of US Python functions by end of 2024, with a 3.6% increase in quarterly commit rates attributable to genAI use [s:002]. Experienced developers captured a 6.2% commit-rate increase, while junior developers showed no significant gain [s:017].
- **One-Sentence Insight:** You cannot measure AI's impact on coding by asking people or giving them access—you must detect AI-generated code directly in the artifacts they produce [s:006].
- **The Trick:** Generate synthetic AI code by having one LLM describe a human function in English, then a *different* LLM re-implement it, creating a clean labeled dataset that avoids spurious correlations from single-model generation [s:010].
- **Counterfactual:** Without this classifier, adoption rates would remain survey-based (under-reported, single-country) and causal estimates would remain intention-to-treat rather than dose-response [s:006].

## 1. What Was the Problem?

Nobody could accurately measure how much code developers were actually writing with generative AI, at what intensity, across countries, or how that affected their real output [s:007]. Surveys showed heterogeneous adoption but suffered from under-reporting bias—respondents avoid admitting AI use at work to prevent judgment [s:006]. Randomized controlled trials measured causal effects of *access* to genAI tools, not actual usage intensity, leaving a gap between "treated" and "actually used" [s:006]. Existing cross-country comparisons used different survey weightings and time periods, making direct comparison impossible [s:006]. The stakes were high: if genAI substantially raises productivity, uneven adoption barriers would widen inequality within and across countries [s:005]. Historically, macro-level productivity effects of general-purpose technologies took years to materialize, adding uncertainty about genAI's real impact today [s:005]. The authors needed a way to observe actual AI-generated code at scale, track individual developers over time, and measure dose-response relationships between AI usage intensity and productivity [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was measurement: no existing method could detect AI-generated code inside real production commits at scale [s:006]. Surveys relied on self-reporting, which systematically underestimates usage due to social desirability bias—people don't want to admit they're using AI at work [s:006]. RCTs and natural experiments treated anyone with *access* to genAI as "treated," regardless of whether they actually used it, yielding intention-to-treat estimates rather than dose-response curves [s:006]. Previous attempts to build AI-code detectors used a single LLM to generate synthetic training data, creating unnecessarily strong correlations between human and AI code that inflated classifier performance on in-distribution data but failed on real-world commits [s:010]. The authors needed a ground-truth dataset of human-written Python functions spanning multiple years (to capture evolving coding styles) paired with AI-generated counterparts that didn't artificially mirror the human originals [s:010]. They also needed a classifier architecture that could scale to millions of functions while capturing both token-level patterns and structural dataflow relationships in code [s:012].

## 3. What Solution Worked

The authors built a two-step synthetic data pipeline: first, one LLM describes a human-written Python function in English (specifying inputs and outputs); second, a *different* LLM generates a new function from that description [s:010]. This dual-LLM approach avoids the correlation problem of single-model generation [s:010]. They combined ~4,000 human-written functions from 2018 GitHub commits, HumanEval (2022), and HumanEval-X (2024) to capture style evolution across years [s:040]. The synthetic AI dataset used GPT-3.5-turbo (50%), GPT-4o-mini (30%), and GPT-4 (20%) to generate diverse AI code [s:040]. For the classifier, they used GraphCodeBERT—a pre-trained model that embeds code using tokens, comments, and variable dataflow graphs—plus a linear classification head, fine-tuned end-to-end [s:012][s:041]. The model achieved 0.96 ROC AUC and 0.95 average true positive rate out-of-sample [s:013]. They applied it to 5 million functions extracted from 31 million commits across 170,000 developers in six countries, enabling per-developer, per-quarter measurement of AI adoption intensity [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Collect human ground truth:** Sample Python functions from GitHub created in 2018 (pre-genAI), plus HumanEval and HumanEval-X datasets from 2022 and 2024, yielding ~4,000 human-written functions spanning multiple coding eras [s:040].
2. **Generate synthetic AI code via dual-LLM pipeline:** For each human function, one LLM writes an English description specifying inputs/outputs; a *different* LLM generates a new function from that description alone, breaking spurious token-level correlations [s:010].
3. **Embed with GraphCodeBERT:** Each function is tokenized (max sequence length 512, with padding/truncation) and passed through GraphCodeBERT, which captures tokens, comments, and variable dataflow graph structure into a high-dimensional vector [s:012][s:042].
4. **Train classifier head:** A linear layer on top of GraphCodeBERT predicts human vs. AI labels; all parameters (including embedding weights) are fine-tuned jointly using cross-entropy loss [s:041][s:042].
5. **Validate out-of-sample:** The classifier achieves 0.96 ROC AUC and 0.95 average true positive rate on held-out data, and correctly identifies code from newer LLMs introduced after training data collection [s:013].
6. **Apply at scale:** Run the classifier on 5 million functions from 31 million commits (2019–2024) for ~100k US developers plus 2,000 sampled developers per country-year in China, France, Germany, India, and Russia [s:013][s:038].
7. **Estimate dose-response:** Regress quarterly commit counts on measured AI adoption rates with user and quarter-of-year fixed effects, isolating within-developer productivity changes as adoption increases [s:017].

## 5. Concrete Walkthrough / Core Equation

The core measurement equation is a within-developer panel regression: for developer $i$ in quarter $t$, commit count $Y_{it}$ is regressed on measured AI adoption rate $A_{it}$ with user fixed effects $\alpha_i$ and quarter fixed effects $\gamma_t$ [s:017]. The key coefficient $\beta$ captures how much a one-unit increase in AI adoption rate changes commit output, holding developer identity and time trends constant [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed-effects panel: y_it = alpha_i + beta * adopt_it + eps_it
# Within-developer OLS slope must recover true beta exactly.
beta_true = 2.5
adoption = np.array([[0.0, 0.2, 0.4, 0.6, 0.8],
                     [0.1, 0.3, 0.5, 0.7, 0.9],
                     [0.0, 0.1, 0.3, 0.5, 0.7]])
alpha = np.array([[1.0], [2.0], [0.5]])
commits = alpha + beta_true * adoption  # no noise -> exact recovery

for i in range(3):
    slope = np.polyfit(adoption[i, :], commits[i, :], 1)[0]
    assert np.isclose(slope, beta_true, atol=1e-10), \
        f"Dev{i} slope mismatch: {slope} != {beta_true}"

print("All within-developer slopes recover beta =", beta_true)
```

The assertion confirms that in a fixed-effects panel with linear adoption, the within-developer OLS slope recovers the true $\beta$ coefficient exactly [d:toy_check].

## 6. Verification & Where It Breaks

The classifier was validated on out-of-sample data (0.96 ROC AUC) and correctly identifies code from newer LLMs introduced after training, though with somewhat lower accuracy [s:013]. Retraining on code from these newer models further improves performance [s:013]. The authors filter to functions where modifications occurred in over 80% of lines of code, ensuring they capture substantial rewrites rather than minor edits [s:039]. However, the classifier's accuracy on real-world LLM interactions (e.g., Copilot inline completions) is lower than on fully generated functions [s:013]. The productivity estimates are likely *lower bounds* because measurement error in AI adoption rates biases effects downward—correcting for this error substantially increases estimated effects [s:018][s:024]. The study focuses only on Python open-source contributions on GitHub, so adoption patterns in other languages or proprietary settings may differ [s:025]. For China specifically, GitHub competes with Gitee, potentially distorting estimates [s:026]. The analysis measures commit *quantity* and library *exploration*, not code quality, test coverage, or issue resolution—questions left for future research [s:026]. Finally, the productivity gains concentrate almost exclusively among experienced developers, meaning the skill gap widens rather than closes [s:017][s:021].
