---
schema_version: '2.1'
id: ARXIV-2009.07756
kind: solved_problem
title: Exploring Bayesian Surprise to Prevent Overfitting and to Predict Model Performance
  in Non-Intrusive Load Monitoring
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2361313e3be8fb45319620212e6622d839f86aba924935d79ac8c195460cf6fe
one_sentence_insight: Bayesian surprise between a model's predictive distributions
  before and after new data reveals when training data becomes redundant and when
  genuinely novel appliance behaviour appears.
the_trick: 'Two complementary KL-divergence measures are computed over a Dirichlet
  Process Mixture Model fitted to steady-state appliance events: postdictive surprise
  captures how much the predictive distribution over observable states shifts after
  a sliding window, while transitional surprise captures how the Markov transition
  matrix rows change. Both are normalized by running maxima and gated by a patience
  parameter to identify a data truncation point beyond which additional samples no
  longer improve the downstream model.'
counterfactual: Without surprise-based truncation, practitioners would train on ever-larger
  datasets under the assumption that more data always helps, wasting compute and risking
  overfitting with no principled, model-agnostic stopping criterion. Novel appliance
  behaviour in the stream would go undetected, silently degrading model performance.
enabling_conditions:
- A Dirichlet Process Mixture Model can represent an unbounded number of Gaussian
  components via stick-breaking, so new appliance states instantiate new components
  without pre-specifying K.
- A fast steady-state block-filter reliably extracts discrete activation events from
  the raw aggregate power signal, producing levels amenable to Gaussian modelling.
- Variational inference (coordinate ascent over stick lengths, component parameters,
  and assignment indicators) makes DPMM posterior computation tractable with a truncation
  at K=30.
- The downstream NILM algorithm is treated as a black box, so the surprise signal
  must be model-agnostic and data-centric rather than parameter-centric.
problem_structure:
  objects: A stream of steady-state appliance activation events extracted from a single
    aggregated power signal; a Dirichlet Process Mixture Model (stick-breaking prior,
    Gaussian components) fitted to these events; a K×K Markov transition matrix over
    appliance-state sequences; sliding windows of w consecutive events.
  unknown: The truncation point N* in the data stream beyond which additional events
    no longer improve downstream NILM model performance, and the detection of windows
    where genuinely novel appliance behaviour occurs.
  constraints: Only the aggregate power signal is observable—individual appliance
    sub-meters are unavailable. The surprise measure must be model-agnostic (independent
    of any specific downstream NILM architecture). The DPMM requires a hard truncation
    at K=30 components for variational inference tractability. Steady-state events
    must be well-modeled by Gaussians after block-filtering.
  objective: Identify a data truncation point where marginal information gain from
    additional training events drops below a threshold, using normalized KL-divergence
    surprise measures with a patience-gated exceedance rule.
  regime: Online / streaming regime with a single aggregate signal from a residential
    household; finite but potentially large event sequences; the DPMM operates in
    a nonparametric Bayesian regime truncated at K=30 for computational feasibility.
  invariants: The KL divergence is always non-negative and equals zero only when distributions
    are identical. The running maximum normalization ensures surprise values are bounded
    in [0,1]. The patience parameter ρ guarantees that once a truncation point is
    declared, no subsequent window within ρ steps can retroactively change it.
failed_attempts:
- approach: Early stopping on validation loss
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Early stopping monitors a model's loss metric over a validation partition,
    but the entire available training set is still consumed, and the criterion is
    tied to specific model parameters rather than providing a data-centric, model-agnostic
    signal for when data becomes redundant.
  span: s:005
- approach: Dropout and sparsity constraints as overfitting countermeasures
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These countermeasures operate at the level of model parameters or
    validation partitions, not at the level of the data itself, so they cannot tell
    a practitioner when the incoming data stream has become redundant or when novel
    appliance behaviour appears.
  span: s:014
- approach: Itti & Baldi Bayesian surprise over a set of possible models
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Their formulation measures surprise over a set of competing models,
    but NILM requires a formulation restricted to a single fixed model where surprise
    reflects the data's intrinsic novelty relative to what has already been observed,
    making the multi-model surprise inapplicable.
  span: s:013
- approach: Online GMM-based surprise methods optimizing their own clustering performance
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods optimized their own internal clustering performance
    rather than using surprise to evaluate whether external downstream models still
    benefit from additional data, so they could not serve as a model-agnostic data-quality
    signal.
  span: s:015
operator_interface:
  requires:
  - A sequential stream of discrete or discretizable observations extractable as steady-state
    events
  - A nonparametric mixture model (or equivalent) whose predictive distribution updates
    with each new observation
  - A sliding-window parameter w and patience parameter rho to define surprise accumulation
    horizons
  produces:
  - A data truncation index marking the boundary beyond which additional observations
    are redundant
  - A normalized surprise signal per window usable as a novelty detector for incoming
    data streams
  conflicts_with:
  - Systems where observations are non-stationary by design and novelty is the target
    signal rather than redundancy
  - Settings where the underlying mixture model cannot approximate the observation
    distribution (e.g., highly non-Gaussian steady states)
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Measure the KL divergence between a nonparametric Bayesian model''s
    predictive distribution before and after observing a sliding window of new data,
    normalize by running maxima, and apply a patience-based threshold to identify
    a truncation point beyond which additional data is redundant.

    '
  before_state: 'A sequential data stream of unknown length with no principled criterion
    for determining when the stream has provided sufficient information, leading to
    either underfitting (too little data) or overfitting/redundancy (too much data).

    '
  obstacle: 'Existing stopping criteria (early stopping, dropout, sparsity) operate
    at the model-parameter or validation-partition level, not at the data level; they
    cannot detect when the data itself becomes redundant or when genuinely novel observations
    arrive, and they are model-specific rather than model-agnostic.

    '
  transformation: 'Fit a nonparametric mixture model (Dirichlet Process Mixture) to
    discretized observations; compute postdictive surprise as KL(p_new || p_old) between
    predictive distributions before and after each window, and transitional surprise
    as KL divergence between rows of a Markov transition matrix; normalize both by
    running maxima and apply a patience parameter rho to return the last exceedance
    as a truncation index.

    '
  invariant_exploited: 'The nonparametric Bayesian predictive distribution concentrates
    as more observations are drawn from the same distribution—KL divergence between
    successive predictive distributions converges to zero under stationarity, providing
    a natural concentration signal for redundancy detection.

    '
  cost_paid: 'Variational inference truncation at K=30 components bounds expressiveness;
    the patience parameter rho is a heuristic; normalization by running maxima retroactively
    rescales early surprise values; the Gaussian steady-state assumption may not hold
    for all observation types; transitional surprise captures only Markovian (first-order)
    dynamics.

    '
  preconditions:
  - Observations must be extractable as discrete steady-state events from a sequential
    stream
  - A nonparametric mixture model must be applicable to the observation space (unbounded
    component count via stick-breaking)
  - The observation distribution must be approximately stationary within each regime
    for predictive concentration to hold
  failure_modes:
  - Highly variable or non-Gaussian observation distributions violate the mixture
    model assumption, producing spurious surprise signals
  - Non-stationary systems where novelty is the target signal rather than redundancy
    cause the truncation to fire prematurely
  - The patience parameter rho is dataset-dependent; a fixed value may be too aggressive
    (truncating useful data) or too lenient (retaining redundant data)
  - Running-max normalization means a single outlier surprise event retroactively
    rescales all prior normalized values, destabilizing the threshold
sources:
- id: ARXIV-2009.07756
  title: Exploring Bayesian Surprise to Prevent Overfitting and to Predict Model Performance
    in Non-Intrusive Load Monitoring
  url: https://arxiv.org/abs/2009.07756
solves:
- P-exploring-bayesian-surprise-to-prevent-overfitting-and-t
uses:
- kl-divergence-predictive-shift
- dirichlet-process-mixture-posterior
- patience-threshold-truncation
breaks_obstacle:
- data-redundancy-blind-training
- model-agnostic-stopping-criterion-absent
depends_on: []
combines_with:
- W2095705004
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.96
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Bayesian surprise—measuring the divergence between a model's predictive distribution before and after observing new data—can serve as a principled, model-agnostic signal to determine when training data becomes redundant and to detect novel appliance behaviour in Non-Intrusive Load Monitoring (NILM) [s:003].
- **The Trick:** The authors compute two complementary surprise measures—*postdictive surprise* (KL divergence between predictive distributions over observable quantities before and after a window of data) and *transitional surprise* (KL divergence between rows of a Markov transition matrix over appliance-state sequences)—and normalize them against running maxima with a patience parameter to identify a cutoff point beyond which additional data no longer improves the model [s:034][s:036][s:037].
- **Counterfactual:** Without this surprise-based truncation, practitioners would continue training on ever-larger datasets under the preconception that more data always yields better models, wasting computational resources and risking overfitting without any principled stopping criterion [s:003][s:014].

## 1. What Was the Problem?
Non-Intrusive Load Monitoring (NILM) aims to disaggregate individual appliance consumption from a single aggregated power signal [s:004]. Deep learning methods for NILM require considerably larger amounts of training data and can involve millions of tunable parameters, making training expensive [s:005]. A key unanswered question is: when has enough training data been seen, and when does a model encounter genuinely new, unseen data? [s:003]. In online deployment settings, appliance-level performance metrics are unavailable, making it difficult to know how much data is necessary to re-train generalized models [s:006]. Furthermore, appliances in a home can change abruptly—addition, removal, or replacement—quickly rendering inflexible models obsolete, so a measure of novelty in incoming data is needed [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard countermeasures for overfitting—early stopping on validation loss, dropout, sparsity constraints—operate at the level of model parameters or validation partitions, not at the level of the data itself [s:014]. Early stopping monitors a model's loss metric over a validation partition, but the entire available training set is still consumed [s:005]. These methods are model-specific and do not provide a data-centric, model-agnostic criterion for when data becomes redundant [s:014]. Prior Bayesian surprise work (e.g., Itti & Baldi) measured surprise over a set of possible models, but NILM requires a formulation restricted to a fixed model where surprise reflects the data's intrinsic novelty relative to what has been observed [s:013]. Existing online GMM-based surprise methods optimized their own clustering performance rather than using surprise to evaluate whether external models still benefit from additional data [s:015].

## 3. What Solution Worked
The authors introduce two surprise measures grounded in a Dirichlet Process Mixture Model (DPMM) fitted to steady-state appliance activation events extracted via a block-filter [s:017][s:025]. **Postdictive surprise** $S_o$ is the KL divergence between the DPMM's predictive distribution before and after a sliding window of $w$ new events [s:034]. **Transitional surprise** $S_t$ captures changes in the Markov transition matrix rows over the same window, approximating how appliance-state dynamics shift [s:033][s:036]. Both measures are normalized by their running maxima, and a patience parameter $\rho$ (set to 100 windows) determines the cutoff: if no window exceeds the surprise threshold within $\rho$ windows of the last exceedance, that last exceedance is returned as the truncation point [s:037]. This provides a model-agnostic, data-centric signal applicable to any downstream NILM algorithm.

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Preprocess** the raw aggregate power signal with a fast steady-state block-filter that imputes mean values between change-points, producing consistent steady-state power levels amenable to Gaussian modelling [s:017].
2. **Model** the steady-state events with a Dirichlet Process Mixture Model, which allows an unbounded number of Gaussian components via stick-breaking, so new appliance states can instantiate new components without pre-specifying $K$ [s:025][s:027].
3. **Infer** the DPMM posterior via variational inference (scikit-learn implementation) with a truncation at $K=30$ components, optimizing the ELBO through coordinate ascent over stick lengths, component parameters, and assignment indicators [s:030][s:031].
4. **Compute postdictive surprise** $S_o$ as the KL divergence between the predictive distribution $p(x_{N+1}|x_{1:N})$ and the updated predictive $p(x_{N+w+1}|x_{1:(N+w)})$ after observing a window of $w$ events [s:034].
5. **Compute transitional surprise** $S_t$ as the sum of KL divergences between corresponding rows of the $K \times K$ Markov transition matrix before and after each event in the window [s:036].
6. **Normalize** both measures by their running maxima and apply a patience parameter $\rho=100$ to identify the last window where surprise exceeded the threshold, yielding a data truncation point [s:037].
7. **Validate** by training benchmark NILM algorithms (Combinatorial Optimization, Denoising Autoencoders, RNN/LSTM, Seq2Seq, Seq2Point) on truncated vs. full datasets and comparing performance [s:038][s:039][s:040][s:041][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a toy scenario with $K=3$ appliance states (e.g., OFF, LOW, HIGH) and a sliding window of $w=2$ events. We compute postdictive surprise as the KL divergence between two discrete predictive distributions over these states. [d:toy_check]

Before the window, the predictive distribution might be $p_{\text{old}} = [0.5, 0.3, 0.2]$. After observing two new events that shift the distribution, $p_{\text{new}} = [0.2, 0.5, 0.3]$. The postdictive surprise is $S_o = \text{KL}(p_{\text{new}} \| p_{\text{old}})$. [d:toy_check]

For transitional surprise, suppose the transition matrix before the window has row $k=1$ as $T_1^{\text{old}} = [0.6, 0.3, 0.1]$ and after the window it becomes $T_1^{\text{new}} = [0.3, 0.5, 0.2]$. The transitional surprise for that row is $\text{KL}(T_1^{\text{new}} \| T_1^{\text{old}})$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def kl_divergence(p, q):
    """Compute KL(p || q) for discrete distributions, avoiding log(0)."""
    p, q = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
    mask = p > 0
    return np.sum(p[mask] * np.log(p[mask] / q[mask]))

# Postdictive surprise: KL(p_new || p_old)
p_old = np.array([0.5, 0.3, 0.2])
p_new = np.array([0.2, 0.5, 0.3])
S_o = kl_divergence(p_new, p_old)

# Transitional surprise for row k=1 of transition matrix
T1_old = np.array([0.6, 0.3, 0.1])
T1_new = np.array([0.3, 0.5, 0.2])
S_t_row1 = kl_divergence(T1_new, T1_old)

# Verify postdictive surprise is positive (distributions differ)
assert S_o > 0, "Postdictive surprise must be positive for different distributions"

# Verify transitional surprise is positive
assert S_t_row1 > 0, "Transitional surprise must be positive for different rows"

# Verify KL divergence is zero for identical distributions
assert abs(kl_divergence(p_old, p_old)) < 1e-12, "KL divergence must be zero for identical distributions"

# Verify specific numeric value of postdictive surprise
# KL([0.2,0.5,0.3] || [0.5,0.3,0.2]) = 0.2*ln(0.2/0.5) + 0.5*ln(0.5/0.3) + 0.3*ln(0.3/0.2)
expected_S_o = 0.2*np.log(0.2/0.5) + 0.5*np.log(0.5/0.3) + 0.3*np.log(0.3/0.2)
assert abs(S_o - expected_S_o) < 1e-10, f"Expected {expected_S_o}, got {S_o}"

print(f"Postdictive surprise S_o = {S_o:.6f}")
print(f"Transitional surprise (row 1) S_t = {S_t_row1:.6f}")
```

## 6. Verification & Where It Breaks
The authors validated the approach using NILMTK benchmark algorithms including Combinatorial Optimization, Denoising Autoencoders, RNNs with LSTM cells, Seq2Seq, and Seq2Point [s:038][s:039][s:040][s:041][s:042]. Results highlighted three findings: diminishing returns of increased amounts of similar data, a potential model-agnostic regularization effect from training data truncation, and the usefulness of transitional surprise to crudely approximate system dynamics [s:008]. However, the transitional surprise measure is explicitly acknowledged as a crude approximation because it restricts the notion to the Markovian sense, ignoring longer-range temporal dependencies that methods like HMMs or RNNs might capture [s:033]. The variational inference for the DPMM requires a truncation at $K=30$ components, which bounds the model's expressiveness [s:031]. The patience parameter $\rho=100$ is a heuristic choice, and the normalization by running maxima means early surprise values are retroactively rescaled as new maxima are encountered [s:037]. The approach assumes steady-state events are well-modeled by Gaussians after block-filtering, which may break down for appliances with highly variable transient characteristics [s:017].
