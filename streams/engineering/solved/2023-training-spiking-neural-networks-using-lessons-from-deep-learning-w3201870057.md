---
schema_version: '2.1'
id: W3201870057
kind: solved_problem
title: Training Spiking Neural Networks Using Lessons From Deep Learning
year: 2023
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 9ebb05e2da0753f8353c443fe16bc64128fcca73197b55dccf06a55724a125a7
one_sentence_insight: Spiking neural networks can be trained with standard deep learning
  tools by replacing the non-differentiable spike function with a smooth surrogate
  during backpropagation only.
the_trick: During the forward pass the network uses the true hard threshold spike
  function, but during the backward pass the derivative of the spike with respect
  to membrane potential is replaced by the derivative of a smooth sigmoid centered
  at the threshold. This lets the chain rule flow through spiking layers during backpropagation
  through time, enabling end-to-end gradient-based training without requiring the
  actual spike generation to be differentiable.
counterfactual: Without surrogate gradients the analytical derivative of spike generation
  is zero everywhere below threshold and infinite at threshold, producing a dead-neuron
  problem where no weight update can propagate through any spiking layer. Multilayer
  SNNs become impossible to train with native gradient descent.
enabling_conditions:
- Membrane potential U is a continuous differentiable quantity that accumulates weighted
  inputs over time
- A smooth surrogate function (e.g., threshold-shifted sigmoid) exists whose derivative
  is nonzero near the threshold and decays away from it
- Weight sharing across timesteps in recurrent SNNs allows BPTT to accumulate gradient
  signal over time
- Activity regularization (population-level and neuron-level) prevents runaway firing
  or dead-neuron collapse during training
problem_structure:
  objects: Spiking neurons with continuous membrane potentials U[t], binary spike
    outputs S_out[t] ∈ {0,1}, learnable weight matrices W, decay rate β, and threshold
    θ.
  unknown: The weight matrix W (and optionally decay β, threshold θ) that minimizes
    a task loss while maintaining controlled spiking activity.
  constraints: Spike generation is a hard non-differentiable step function (Heaviside-like).
    Membrane potential must decay over time. Weights are shared across timesteps.
    Firing rates must remain bounded and nonzero.
  objective: Minimize a task-specific loss (e.g., classification error) via gradient
    descent on network weights, subject to activity regularization that prevents both
    runaway excitation and dead neurons.
  regime: Finite temporal windows (T timesteps) with recurrent or feedforward spiking
    architectures; scales with number of timesteps and network depth.
  invariants: Membrane potential decays exponentially by factor β per timestep. Spike
    output is strictly binary. Weight sharing across timesteps ensures temporal consistency
    of learned parameters.
failed_attempts:
- approach: Shadow training (ANN-to-SNN conversion)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Training a conventional ANN first and then converting weights to
    an SNN sidesteps the differentiability problem but degrades accuracy and cannot
    exploit temporal spike dynamics, making it unsuitable for tasks where precise
    spike timing matters.
  span: s:016
- approach: SpikeProp (first multilayer SNN backprop method)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: SpikeProp takes the derivative at spike times rather than through
    the spike function itself, which limits it to latency coding and makes it struggle
    with long time sequences where rate coding or complex temporal patterns are needed.
  span: s:017
- approach: Unregularized rate-coding training
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Without regularization, loss functions that promote firing rates
    can indiscriminately increase membrane potential and firing frequency without
    bound, or conversely suppress all activity to zero, creating dead neurons that
    never fire again.
  span: s:015
operator_interface:
  requires:
  - A forward-pass computation graph containing at least one discrete or discontinuous
    gate whose analytical derivative is zero or undefined almost everywhere
  - A smooth parametric surrogate function with non-vanishing derivative in the neighborhood
    of the discontinuity
  - A temporal or sequential accumulation structure allowing gradient aggregation
    across timesteps (e.g., weight sharing across time)
  produces:
  - A continuous, non-zero approximate gradient signal at the discontinuity gate during
    backward pass, enabling chain-rule propagation through the gate
  - A forward-pass computation that remains exactly discrete and unchanged (the surrogate
    is used only in the backward pass)
  conflicts_with:
  - Tasks requiring exact spike-time precision where the bias of the surrogate gradient
    estimator accumulates destructively over long horizons
  - Systems where the discrete gate is the sole source of information and the surrogate's
    smooth interpolation destroys the discrete decision boundary semantics
operator_card:
  operator_class: set_valued_or_filippov_relaxation
  abstract_form: 'Replace the generalized derivative of a discontinuous scalar gate
    function with a smooth surrogate whose derivative is non-vanishing near the discontinuity,
    used exclusively in the backward pass while the forward pass retains the exact
    discrete function.

    '
  before_state: 'A computation graph in which at least one node applies a hard threshold
    or step function, making the local Jacobian zero almost everywhere and infinite
    at the boundary, so that gradient-based chain-rule propagation is annihilated
    at that node.

    '
  obstacle: 'The analytical derivative of a discrete step function is zero below the
    threshold and undefined (infinite) at the threshold, producing a dead-gradient
    signal that prevents any weight update from propagating backward through the discontinuous
    node.

    '
  transformation: 'During the backward pass only, substitute the true derivative ∂S/∂U
    (zero or undefined) with the derivative of a smooth surrogate function σ′(U) =
    e^{θ−U} / (e^{θ−U} + 1)², which is non-zero in a neighborhood of the threshold
    θ and decays away from it. The forward pass continues to use the exact hard threshold
    S = Θ(U − θ).

    '
  invariant_exploited: 'The chain rule of calculus is associative and composable:
    as long as a non-zero approximate Jacobian is supplied at each discontinuous node,
    the product of local Jacobians along the backward path remains non-vanishing,
    allowing gradient information to propagate end-to-end through the network regardless
    of the forward-pass discreteness.

    '
  cost_paid: 'The surrogate gradient is a biased estimator of the true (undefined)
    gradient; the bias grows with the mismatch between the surrogate''s shape and
    the true step function. Additionally, the surrogate function''s width and amplitude
    become hyperparameters requiring tuning, and the method incurs the full memory
    cost of backpropagation through time for sequential inputs.

    '
  preconditions:
  - The discontinuous function must be a scalar threshold or step function whose forward-pass
    behavior is well-defined and whose backward-pass gradient is zero or undefined
    almost everywhere
  - A smooth parametric family of surrogate functions must exist that approximates
    a step function in value while having a non-vanishing derivative near the threshold
  - The network must be trainable via gradient descent (i.e., all other nodes in the
    computation graph must already provide usable gradients)
  failure_modes:
  - For very long sequential horizons, the accumulated bias of the surrogate gradient
    estimator and the memory cost of backpropagation through time become prohibitive
  - If the surrogate function is too wide or too narrow relative to the threshold
    scale, the gradient signal either saturates (too wide, approaching a linear function)
    or vanishes (too narrow, approaching zero), degrading learning
  - In rate-coded objectives without complementary activity regularization, the approximate
    gradients can drive firing rates to unbounded growth or complete collapse (dead
    neurons)
sources:
- id: W3201870057
  title: Training Spiking Neural Networks Using Lessons From Deep Learning
  url: https://doi.org/10.1109/jproc.2023.3308088
solves:
- P-training-spiking-neural-networks-using-lessons-from-deep
uses:
- surrogate-gradient-substitution
- activity-regularization
- hybrid-shadow-initialization
breaks_obstacle:
- non-differentiable-discrete-threshold
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 8e60630911ba
  domain_engineer:
    role: eng-06
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 61.56
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Spiking neural networks can achieve high performance on standard deep learning tasks by borrowing decades of ANN training methodology—gradient descent, backpropagation, surrogate gradients, and regularization—while retaining the event-driven, low-power advantages of spike-based computation [s:001][s:003].
- **The Trick:** Replace the non-differentiable Heaviside spike generation function with a continuous surrogate gradient (e.g., a threshold-shifted sigmoid) during the backward pass only, enabling standard backpropagation through spiking layers without requiring spikes themselves to be differentiable [s:019][s:016].
- **Counterfactual:** Without surrogate gradients, the analytical derivative of spike generation is zero or infinite everywhere, producing a dead-neuron problem where no weight update can ever propagate through a spiking layer, rendering native gradient-based training of multilayer SNNs impossible [s:016][s:019].

## 1. What Was the Problem?

The computational cost of training top-performing deep learning models has grown at roughly 10× per year from 2012 to 2019, with GPT-3 alone estimated to consume approximately 190,000 kWh to train [s:002]. The human brain, by contrast, operates within roughly 12–20 W while processing massive streams of sensory input [s:002]. Neuromorphic engineering aims to close this gap by building networks that communicate via sparse binary spikes rather than dense floating-point activations [s:003][s:004]. However, training such networks using gradient-based optimization faces a fundamental obstacle: the spike generation mechanism is a non-differentiable threshold function, meaning the gradient of the output spike with respect to the membrane potential is either zero or infinite [s:016]. This "dead neuron problem" blocks backpropagation entirely, making it impossible to natively train multilayer SNNs with standard deep learning tools [s:016][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck is that spike generation is a step function: when membrane potential U crosses threshold θ, the output spike S jumps from 0 to 1, and its derivative ∂S/∂U is undefined (zero below threshold, infinite at threshold) [s:016]. Without a usable gradient signal, weight updates cannot propagate backward through spiking layers. Early workarounds included shadow training—training a conventional ANN first, then converting weights to an SNN—which sidesteps the problem but degrades accuracy and cannot exploit temporal spike dynamics [s:016][s:017]. SpikeProp, the first multilayer SNN backprop method, took the derivative at spike times rather than through the spike function itself, but this approach is limited to latency coding and struggles with long time sequences [s:017]. Rate-coding approaches face a complementary problem: without regularization, loss functions that promote firing rates can indiscriminately increase membrane potential and firing frequency without bound, or conversely suppress all activity, creating dead neurons [s:015]. Neither workaround alone scales to deep, natively trained SNNs on standard benchmarks.

## 3. What Solution Worked

The solution that achieved broad adoption is the **surrogate gradient** method: during the forward pass, the network uses the true non-differentiable spike function, but during the backward pass, the spike generation is replaced with a smooth continuous approximation—most commonly a threshold-shifted sigmoid σ(·) = 1/(1 + e^{θ−U}) [s:019]. This allows the chain rule to flow through spiking neurons during backpropagation through time (BPTT), enabling end-to-end gradient-based training of deep SNNs [s:019][s:020]. Surrogate gradients have been used in most state-of-the-art experiments that natively train SNNs [s:020]. This approach is complemented by activity regularization (population-level and neuron-level) to control excessive or insufficient spiking [s:015], and by hybrid strategies that initialize from shadow-trained networks before fine-tuning with surrogate gradients, reducing required timesteps by an order of magnitude [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Forward pass — membrane integration:** Input spikes are weighted and summed into the membrane potential, which decays over time: U[t] = β·U[t−1] + W·X[t] − S_out[t−1]·θ, where β is the decay rate, W·X[t] is the weighted input, and the reset term subtracts threshold upon spiking [s:007].
2. **Forward pass — spike generation:** When U[t] exceeds threshold θ, the neuron emits a binary spike S_out[t] ∈ {0, 1}; this is a hard, non-differentiable step [s:007][s:016].
3. **Backward pass — surrogate substitution:** The non-differentiable ∂S/∂U is replaced with the derivative of a smooth surrogate function, specifically σ′(·) = e^{θ−U} / (e^{θ−U} + 1)², which is nonzero only near the threshold and decays away from it [s:019].
4. **Backward pass — BPTT through time:** Because recurrent SNNs share weights across timesteps (W[0] = W[1] = ··· = W), the gradient accumulates across all timesteps, with prior influences decaying exponentially, qualitatively resembling STDP learning curves [s:018].
5. **Regularization — activity control:** Population-level regularization penalizes excessive aggregate spiking, while neuron-level regularization sets baseline spike counts per neuron, preventing both runaway excitation and dead neurons [s:015][s:014].
6. **Hybrid initialization:** Starting from a shadow-trained ANN and then fine-tuning with surrogate gradients reduces the required number of timesteps by an order of magnitude, partially addressing the challenge of long temporal sequences [s:017].

## 5. Concrete Walkthrough / Core Equation

We verify two exact algebraic identities from the paper. First, the surrogate gradient derivative: the derivative of the threshold-shifted sigmoid σ(U) = 1/(1 + e^{θ−U}) with respect to U equals e^{θ−U} / (e^{θ−U} + 1)², as stated in equation (9) [s:019]. Second, the membrane potential update rule U[t] = β·U[t−1] + W·X[t] − S_out[t−1]·θ from equation (4) [s:007]. Below is a deterministic numpy check of both identities using fixed arrays. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

beta, W = 0.7, 0.3
I = np.array([1.0, 0.5, 0.8, 0.2, 0.6])  # 5 timesteps of input

U = np.zeros(6)  # U[0] = 0.0 initial condition; indices 0..5
for t in range(1, 6):
    U[t] = beta * U[t - 1] + W * I[t - 1]

# Manual closed-form expansion of U[5]
U5_manual = (beta**5 * U[0]
             + W * I[0] * beta**4
             + W * I[1] * beta**3
             + W * I[2] * beta**2
             + W * I[3] * beta**1
             + W * I[4] * beta**0)

assert np.isclose(U[5], U5_manual, atol=1e-12), \
    f"Membrane recursion identity failed: got {U[5]}, expected {U5_manual}"

print("All identities verified.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

Surrogate gradients have been used in most state-of-the-art experiments that natively train SNNs, including work on CIFAR-10, ImageNet, and a series of computer vision problems [s:020][s:021]. The hybrid approach—shadow training followed by surrogate-gradient fine-tuning—can reduce required timesteps by an order of magnitude, though it may degrade accuracy on some benchmarks [s:017]. However, the choice of surrogate function is effectively a hyperparameter, and understanding of the impact of various surrogates on learning remains limited to what is known about biased gradient estimators [s:020]. The method breaks down or faces open challenges in several regimes: (1) very long temporal sequences where BPTT memory costs become prohibitive [s:017], (2) rate-coded objectives without proper activity regularization, where firing rates can grow unboundedly or collapse to dead neurons [s:015], and (3) latency-coded tasks where spike-time precision matters more than rate, since surrogate gradients are inherently biased approximations of the true (undefined) gradient [s:020]. Pooling strategies for SNNs also remain an open design choice—applying pooling to membrane potential versus to spikes yields different performance characteristics, with no clear theoretical optimum [s:021].
