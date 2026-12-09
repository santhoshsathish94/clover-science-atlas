---
schema_version: '2.1'
id: PMC-5904216
kind: solved_problem
title: Recurrent Neural Networks for Multivariate Time Series with Missing Values
year: 2018
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 5059e4f98b7eb3082ec214846ff219c0e9c2d7821a98300585d1d411cd06e1f3
one_sentence_insight: Missing values in multivariate time series carry predictive
  signal, and a modified GRU with exponential decay on inputs and hidden states can
  exploit both which variables are missing and how long they have been.
the_trick: Replace each raw input with a decayed version that exponentially interpolates
  toward the empirical mean over the elapsed time since last observation, and similarly
  decay the previous hidden state through a learned full matrix so stale temporal
  features are forgotten. Feed the binary masking vector directly into the GRU gates
  so the network explicitly knows which variables are observed versus missing at every
  step, all trained end-to-end without any separate imputation.
counterfactual: Without the decay mechanisms, simply concatenating masking and time-interval
  vectors (GRU-Simple) still benefits from missingness awareness but cannot capture
  the temporal structure of how stale a missing value is, yielding measurably lower
  AUC on real clinical datasets. External two-step imputation methods collapse entirely
  on datasets with missing rates above 80%.
enabling_conditions:
- Missingness patterns are informative (correlated with target labels) rather than
  purely random
- Empirical means per variable are stable enough to serve as decay anchors
- End-to-end joint training of decay rates, gate weights, and prediction layer is
  feasible via back-propagation
- Time-interval vectors (how long since last observation) are available or computable
  per variable per step
problem_structure:
  objects: Multivariate time series of D variables observed at irregular time steps,
    each entry accompanied by a binary observation mask and a time-interval vector
    recording staleness.
  unknown: A discrete label (e.g., mortality risk, diagnosis category) predicted from
    the full time series with missing entries.
  constraints: Variables may be missing at arbitrary time steps with potentially very
    high missing rates (>80%); no assumption of uniform sampling; the network must
    distinguish observed from imputed values internally.
  objective: Maximize classification AUC (or multi-task predictive accuracy) on the
    downstream label using the time series representation.
  regime: Clinical and physiological time series with irregular sampling, high missingness
    rates, and moderate dimensionality (tens to ~100 variables).
  invariants: The decayed input is a convex combination of the last observed value
    and the empirical mean, so it always lies between them; when delta equals zero
    the input passes through unchanged.
failed_attempts:
- approach: Mean imputation (GRU-Mean)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Replacing missing values with the variable's training-set mean erases
    the distinction between truly observed and imputed entries, so the network cannot
    learn from the missingness pattern itself.
  span: s:012
- approach: Forward imputation (GRU-Forward)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Carrying the last observed value forward also erases the distinction
    between real and filled data, and provides no mechanism to account for how long
    a value has been stale.
  span: s:012
- approach: Concatenation of masking and time-interval vectors (GRU-Simple)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Appending binary masks and time-interval vectors to the input signals
    that a value is missing but fails to exploit the temporal decay structure—how
    long a variable has been missing matters for its relevance, and concatenation
    alone cannot capture this.
  span: s:013
- approach: External two-step imputation (SoftImpute, KNN, MICE, MissForest, matrix
    factorization, PCA)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These methods were not designed for very high missing-rate regimes
    (>80%) and performed poorly on such datasets, making the two-step pipeline worse
    than direct RNN approaches that avoid imputation entirely.
  span: s:041
operator_interface:
  requires:
  - Multivariate sequential input with per-variable binary observation masks and elapsed-time-since-last-observation
    vectors
  - A fixed empirical mean vector computable from training data for each variable
  - A downstream task (classification or regression) whose target labels may correlate
    with missingness patterns
  produces:
  - A single fixed-length hidden-state representation encoding both observed temporal
    dynamics and missingness-aware decay signals
  - End-to-end trainable parameters with no separate imputation pipeline required
  conflicts_with:
  - Tasks where missingness is purely random (MCAR) and carries no label-correlated
    signal, making the decay and mask-gating overhead unproductive
  - Settings where the empirical mean is non-stationary or shifts significantly over
    the observation window, invalidating the fixed-mean decay target
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: missingness_aware_exponential_decay_gating
  abstract_form: 'A recurrent state-update operator in which both the input signal
    and the hidden state are exponentially decayed toward a fixed prior (empirical
    mean) over the elapsed time since last observation, while a binary availability
    mask is injected directly into the gating equations, so the network jointly learns
    temporal forgetting and availability-aware representations without any separate
    imputation step.

    '
  before_state: 'A multivariate sequential signal with irregularly spaced observations,
    where each variable at each time step is either observed or missing, and the elapsed
    time since last observation varies per variable. A standard recurrent model expects
    a fully observed input at every step and has no mechanism to distinguish real
    from imputed values or to forget stale features over long gaps.

    '
  obstacle: 'Naive imputation (mean-fill, forward-fill) erases the distinction between
    observed and missing entries, destroying informative missingness patterns. Simple
    concatenation of mask and gap vectors signals missingness but cannot capture the
    continuous temporal decay of input relevance or the decay of hidden-state memory
    over variable-length gaps. External two-step imputation pipelines fail at very
    high missing rates (>80%).

    '
  transformation: '(1) Replace each variable''s input with a convex combination of
    its last observed value and the empirical mean, weighted by a learnable per-variable
    exponential decay raised to the elapsed-time-since-last-observation power. (2)
    Apply a learnable full-matrix exponential decay to the previous hidden state,
    raising it to the power of the elapsed-time vector, enabling cross-variable forgetting
    of stale features. (3) Feed the binary observation mask directly into each gate
    of the recurrent update via additional weight matrices, so the gating dynamics
    are conditioned on which variables are currently observed. All parameters are
    trained end-to-end by backpropagation.

    '
  invariant_exploited: 'The convex-combination identity: when elapsed time is zero
    the input passes through unchanged (decay factor equals one); as elapsed time
    grows the input converges to the empirical mean (decay factor approaches zero).
    This monotone interpolation preserves the information content of recent observations
    while smoothly degrading confidence in stale ones, without requiring any hard
    threshold or discrete imputation rule.

    '
  cost_paid: 'Additional parameters for two decay matrices (one diagonal for inputs,
    one full for hidden states) and three extra weight matrices for mask-to-gate injection.
    The diagonal constraint on the input decay matrix limits modeling of cross-variable
    correlations in the input decay process itself. The fixed empirical mean as decay
    target assumes stationarity of the marginal distribution over the observation
    window.

    '
  preconditions:
  - Per-variable binary observation masks and elapsed-time-since-last-observation
    vectors are available at every time step
  - A fixed empirical mean vector per variable can be estimated from training data
  - The marginal distribution of each variable is approximately stationary over the
    observation window (so the empirical mean is a valid decay target)
  - Missingness patterns are potentially informative (correlated with the target),
    otherwise the decay and mask-gating mechanisms add overhead without benefit
  failure_modes:
  - If the true underlying distribution shifts over time, the fixed empirical mean
    becomes a poor decay target and the input decay mechanism introduces systematic
    bias
  - The diagonal constraint on the input decay matrix cannot capture cross-variable
    correlations in how quickly different variables become stale relative to each
    other
  - If missingness is purely random and uninformative, the mask-gating parameters
    learn near-zero weights, wasting capacity without improving prediction
  - At extremely high missing rates combined with very long gaps, all inputs converge
    to the empirical mean, collapsing the input signal to a constant and relying entirely
    on the mask and gap features for discrimination
sources:
- id: PMC-5904216
  title: Recurrent Neural Networks for Multivariate Time Series with Missing Values
  url: https://doi.org/10.1038/s41598-018-24271-9
solves:
- P-recurrent-neural-networks-for-multivariate-time-series-w
uses:
- gated-recurrent-state-update
- exponential-decay-toward-prior
- binary-missingness-mask-gating
breaks_obstacle:
- missing-observations-erased-by-naive-imputation
- stale-hidden-state-not-decayed-over-gap
- informative-missingness-pattern-discarded
depends_on: []
combines_with:
- W2095705004
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 57.09
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Missing values in multivariate time series are not just gaps to fill—they carry predictive signal (informative missingness), and a Gated Recurrent Unit can be modified to exploit both *which* variables are missing and *how long* they have been missing via two trainable exponential decay mechanisms applied to inputs and hidden states [s:002][s:017].
- **The Trick:** Replace the raw input $x_t$ with a decayed version $\tilde{x}_t$ that exponentially decays toward the empirical mean over the elapsed time since last observation, and similarly decay the previous hidden state $h_{t-1}$, while feeding the binary masking vector $m_t$ directly into the GRU gates—so the network simultaneously learns temporal forgetting and missingness-aware representations [s:018][s:019][s:020].
- **Counterfactual:** Without the decay mechanisms, simply concatenating masking and time-interval vectors (GRU-Simple) still benefits from missingness but cannot capture the temporal structure of how stale a missing value is, yielding lower AUC on real clinical datasets [s:016][s:038][s:040].

## 1. What Was the Problem?
Multivariate time series in domains like healthcare, geoscience, and biology routinely contain missing observations due to medical events, cost-saving measures, or anomalies [s:004]. These missing values are often *informative*—the pattern and rate of missingness correlate with target labels such as patient mortality or diagnosis categories [s:002][s:004]. The task is time series classification: given a multivariate time series with missing values, predict discrete labels [s:009]. Standard RNNs like GRU assume all variables are observed at every time step, so they cannot natively handle missing data [s:011]. The core challenge is designing an RNN architecture that captures long-term temporal dependencies *and* exploits the missingness patterns themselves to improve prediction, rather than discarding or naively imputing missing entries [s:006][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three straightforward strategies existed, each with a critical flaw. **Mean imputation** (GRU-Mean) replaces missing values with the variable's training-set mean, but the network cannot distinguish imputed values from truly observed ones [s:012][s:016]. **Forward imputation** (GRU-Forward) carries the last observed value forward, which also erases the distinction between real and filled data [s:012][s:016]. **Concatenation** (GRU-Simple) appends masking and time-interval vectors to the input, which at least signals missingness but fails to exploit the temporal structure—how long a variable has been missing matters for its relevance [s:013][s:016]. External imputation methods (SoftImpute, KNN, MICE, matrix factorization, PCA, MissForest) were also tried as two-step pipelines, but they performed poorly on datasets with very high missing rates (>80%) because they were not designed for such regimes [s:041]. None of these approaches jointly modeled the decay of input relevance over time and the decay of hidden-state memory, which are both critical when observations go missing for extended periods [s:017].

## 3. What Solution Worked
The authors propose **GRU-D**, a modified GRU architecture with two trainable exponential decay mechanisms [s:007][s:017]. First, for each missing variable, the input is decayed toward the empirical mean of that variable over the time elapsed since its last observation, using a diagonal decay matrix $\Gamma_x$ [s:018]. Second, the previous hidden state $h_{t-1}$ is decayed using a full (non-diagonal) decay matrix $\Gamma_h$, allowing the network to forget stale temporal features [s:019]. Third, the binary masking vector $m_t$ is fed directly into the GRU gates via new weight matrices $V_z, V_r, V$, so the network explicitly knows which variables are observed versus missing at each step [s:019][s:020]. All components—decay rates, gate weights, and prediction layer—are jointly trained end-to-end via back-propagation, avoiding any separate imputation step [s:007][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Represent missingness in two forms:** For each variable at each time step, maintain a binary mask $m_t \in \{0,1\}^D$ and a time-interval vector $\delta_t$ recording how long since each variable was last observed [s:009].
2. **Decay the input toward the mean:** Compute $\tilde{x}_t = \Gamma_x^{\delta_t} \odot x_t + (I - \Gamma_x^{\delta_t}) \odot \mu$, where $\mu$ is the empirical mean and $\Gamma_x$ is diagonal so each variable decays independently [s:018].
3. **Decay the hidden state:** Compute $\tilde{h}_{t-1} = \Gamma_h^{\delta_t} \odot h_{t-1}$, where $\Gamma_h$ is a full matrix, allowing learned cross-variable forgetting of stale features [s:019].
4. **Feed masking into gates:** Replace $x_t$ with $\tilde{x}_t$ and $h_{t-1}$ with $\tilde{h}_{t-1}$ in the standard GRU update equations, and add masking terms $V_z m_t$, $V_r m_t$, $V m_t$ to the reset gate, update gate, and candidate hidden state respectively [s:020].
5. **Apply prediction layer:** Use a sigmoid or soft-max layer on the final hidden state $h_T$ for classification [s:021].
6. **Train end-to-end:** All parameters (gate weights, decay matrices, prediction layer) are optimized jointly with Adam and early stopping, requiring no external imputation model [s:029][s:007].

## 5. Concrete Walkthrough / Core Equation
We verify the **input decay formula** from Equation (11): $\tilde{x}_t = \Gamma_x^{\delta_t} \odot x_t + (I - \Gamma_x^{\delta_t}) \odot \mu$ [s:018]. Consider a toy scenario with 3 variables, where variable 0 is observed ($\delta_0 = 0$), variable 1 has been missing for 2 time steps, and variable 2 has been missing for 5 time steps. The decay rates are $\gamma = [0.9, 0.8, 0.7]$, the empirical means are $\mu = [0.0, 1.0, 2.0]$, and the last observed values are $x_{\text{last}} = [3.0, 1.0, 2.0]$. When $\delta = 0$, the input should pass through unchanged; when $\delta > 0$, it should decay toward $\mu$.

```python
# [d:toy_check]
import numpy as np

# Toy setup: 3 variables, diagonal decay
gamma = np.array([0.9, 0.8, 0.7])       # per-variable decay rates
delta = np.array([0, 2, 5])              # time since last observation
x_last = np.array([3.0, 1.0, 2.0])      # last observed values
mu = np.array([0.0, 1.0, 2.0])          # empirical means

# Compute Gamma_x^delta (element-wise, since diagonal)
gamma_delta = gamma ** delta  # [0.9^0, 0.8^2, 0.7^5] = [1.0, 0.64, 0.16807]

# Input decay formula: x_tilde = Gamma^delta * x_last + (1 - Gamma^delta) * mu
x_tilde = gamma_delta * x_last + (1.0 - gamma_delta) * mu

# Verify: when delta=0, x_tilde should equal x_last exactly
assert np.isclose(x_tilde[0], 3.0), f"Expected 3.0, got {x_tilde[0]}"

# Verify: when delta=2, x_tilde[1] = 0.64*1.0 + 0.36*1.0 = 1.0
assert np.isclose(x_tilde[1], 0.64 * 1.0 + 0.36 * 1.0)

# Verify: when delta=5, x_tilde[2] = 0.7^5 * 2.0 + (1 - 0.7^5) * 2.0 = 2.0
# (because x_last == mu for var 2, decay toward itself is identity)
assert np.isclose(x_tilde[2], 2.0)

# Verify a case where x_last != mu: var 0 with delta=3
gamma_delta_3 = 0.9 ** 3  # 0.729
x_tilde_0 = gamma_delta_3 * 3.0 + (1.0 - gamma_delta_3) * 0.0
assert np.isclose(x_tilde_0, 0.729 * 3.0), f"Expected {0.729*3.0}, got {x_tilde_0}"
```

The key identity is that $\tilde{x}_t$ is a convex combination of the last observed value and the empirical mean, weighted by $\gamma^{\delta}$ [s:018]. When $\delta = 0$, the full weight is on the observed value; as $\delta \to \infty$, the input converges to $\mu$.

## 6. Verification & Where It Breaks
GRU-D was evaluated on three datasets: synthetic Gesture data, PhysioNet Challenge 2012 (554 patients, 33 variables), and MIMIC-III (19,714 admissions, 99 features) [s:031][s:034][s:035]. On MIMIC-III mortality prediction, GRU-D achieved the best AUC among all RNN baselines, outperforming GRU-Simple (0.8380 ± 0.008) and GRU-Mean (0.8252 ± 0.011) [s:040]. On multi-task prediction, GRU-D scored 0.7123 ± 0.003 on 20 ICD-9 tasks and 0.8370 ± 0.012 on PhysioNet's 4 tasks, again leading all baselines [s:042]. On synthetic data, GRU-D and GRU-Simple both improved as the correlation between missingness rate and labels increased, confirming that the model genuinely exploits informative missingness [s:038]. However, the approach assumes that missing values decay toward a fixed empirical mean, which may not hold if the true underlying distribution shifts over time. The decay mechanism is also per-variable diagonal for inputs, which limits modeling of cross-variable correlations in the decay process itself. Two-step imputation methods (MICE, SoftImpute, KNN) performed worse than direct RNN approaches on high-missing-rate datasets (>80%), suggesting GRU-D's advantage is partly due to avoiding the imputation bottleneck entirely [s:041].
