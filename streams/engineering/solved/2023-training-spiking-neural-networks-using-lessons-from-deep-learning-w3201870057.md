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
one_sentence_insight: Spiking neural networks become trainable with standard deep learning by replacing
  the non-differentiable spike step with a smooth surrogate gradient during backpropagation.
the_trick: During the backward pass, substitute the true spike derivative ∂S/∂U (which is zero or infinite)
  with a smooth threshold-shifted sigmoid surrogate σ′(·) = e^{θ−U}/(e^{θ−U} + 1)², which provides a continuous,
  non-zero gradient signal only near the firing threshold. This allows standard backpropagation through
  time to flow error signals through spiking layers, enabling weight updates via ordinary gradient descent
  without altering the forward-pass binary spike behavior.
counterfactual: Without the surrogate gradient, the analytical derivative of the spike function is either
  exactly zero or infinite, completely blocking gradient flow through spiking neurons—the dead neuron
  problem. Gradient descent cannot update any weights in spiking layers, making native end-to-end training
  of deep SNNs impossible.
enabling_conditions:
- Forward pass retains hard binary spike generation (S_out ∈ {0,1}) so inference remains event-based and
  energy-efficient.
- A smooth surrogate function is chosen for the backward pass only, decoupling forward dynamics from gradient
  computation.
- Activity regularization is applied to prevent dead neurons and unbounded firing rates across the network.
- Backpropagation through time (BPTT) is available to propagate error signals across temporal steps.
problem_structure:
  objects: Spiking neurons with membrane potential U, threshold θ, decay factor β, and binary spike output
    S_out ∈ {0,1}; synaptic weight matrices W; temporal sequences of input spike trains X[t].
  unknown: The synaptic weight matrix W that minimizes task loss while producing correct spike-based representations
    across time.
  constraints: Spike generation is a hard threshold function (non-differentiable, binary output). Membrane
    potential evolves as U[t] = βU[t−1] + WX[t] − S_out[t−1]θ. Learning must propagate through discrete
    temporal spike events via BPTT.
  objective: Minimize a task-specific loss function over synaptic weights using gradient descent, where
    gradients must flow through spiking (non-differentiable) layers.
  regime: Finite temporal sequences with discrete binary events; the problem is non-asymptotic and operates
    in the regime where spike events are sparse and discontinuous in time.
  invariants: The forward-pass spike function remains binary (S_out ∈ {0,1}); membrane potential decay
    factor β is fixed per neuron; the surrogate gradient is non-zero only in the neighborhood of the threshold
    θ, so learning is localized to active spiking regions.
failed_attempts:
- approach: SpikeProp — taking the derivative at spike times rather than through the spike function
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: SpikeProp sidestepped the non-differentiability by computing the derivative at spike
    times, but this only works when a spike necessarily occurs at every relevant time step, severely limiting
    applicability to deeper or more complex networks where spikes are sparse or absent.
  span: s:017
- approach: Shadow training — training an ANN first then converting weights to an SNN
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Shadow training completely circumvents the spike non-differentiability by training a
    conventional ANN and converting, but this degrades accuracy and cannot natively learn spike-based
    temporal representations, defeating the purpose of using SNNs.
  span: s:016
- approach: Rate-coded objectives without regularization
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Rate-coded training objectives can indiscriminately increase membrane potential without
    an upper bound, requiring careful regularization to avoid either excessive spiking or dead neurons,
    making optimization unstable without additional constraints.
  span: s:015
operator_interface:
  requires:
  - A forward pass containing a discrete/thresholded activation whose true derivative is zero or undefined
    almost everywhere
  - A continuous pre-activation signal (membrane potential or equivalent) available at backward-pass time
    to evaluate the surrogate
  - A smooth, parameterized surrogate function whose derivative is non-zero in a neighborhood of the decision
    boundary
  produces:
  - A continuous approximate gradient signal through discrete activation boundaries, enabling standard
    gradient-based optimization
  - '{''Gradient locality'': ''updates are concentrated near the threshold region, suppressing spurious
    weight changes far from the decision boundary''}'
  conflicts_with:
  - Architectures requiring exact (unbiased) gradients, since the surrogate introduces systematic bias
  - Regimes where the pre-activation signal is unavailable or quantized at backward-pass time
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: backward_pass_surrogate_differentiation
  abstract_form: 'Replace a non-differentiable discrete activation function with a smooth surrogate during
    the backward pass, preserving the discrete behavior in the forward pass while providing a continuous
    approximate gradient signal for optimization.

    '
  before_state: 'A composite function whose forward pass includes a hard-thresholded discrete step (output
    ∈ {0, 1}), making the analytical derivative zero or infinite almost everywhere and blocking gradient
    flow through that layer.

    '
  obstacle: 'The discrete threshold creates a measure-zero gradient signal: ∂S/∂U = 0 or ∞, so backpropagation
    cannot propagate error through the discontinuity, rendering gradient-based optimization inapplicable
    (the "dead gradient" obstruction).

    '
  transformation: 'During the backward pass only, substitute the true derivative ∂S/∂U with a smooth surrogate
    σ′(U) (e.g., a threshold-shifted sigmoid derivative) that is non-zero in a neighborhood of the decision
    boundary and decays away from it, while the forward pass retains the original discrete activation
    unchanged.

    '
  invariant_exploited: 'The forward-pass discrete semantics are preserved exactly; only the backward-pass
    gradient representation is changed. The surrogate is chosen so that its support concentrates near
    the threshold region, maintaining locality of the gradient signal (learning occurs only where spiking
    activity occurs).

    '
  cost_paid: 'The gradient is biased—σ′(U) is an approximation of the true (distributional) derivative,
    introducing systematic estimation error whose magnitude depends on the surrogate shape. No theoretical
    guarantee of convergence to the true gradient direction exists; surrogate choice becomes an unguided
    hyperparameter.

    '
  preconditions:
  - The discrete activation must have a continuous pre-activation signal available at backward-pass time
  - A smooth surrogate function with tunable width/shape must be chosen (acts as a hyperparameter)
  - The network must be trainable via a chain-rule-based optimizer (e.g., BPTT or standard backpropagation)
  failure_modes:
  - Neurons that never cross the threshold receive zero surrogate gradient and remain permanently inactive
    (dead neuron problem persists without regularization)
  - Bias in the approximate gradient accumulates over many layers or timesteps, degrading optimization
    quality
  - No principled criterion exists for selecting the optimal surrogate shape; poor choices (too wide or
    too narrow) cause underfitting or instability
  - Long sequential dependencies still suffer vanishing gradients through the multiplicative chain of
    surrogate derivatives, even though each individual step is now differentiable
sources:
- id: W3201870057
  title: Training Spiking Neural Networks Using Lessons From Deep Learning
  url: https://doi.org/10.1109/jproc.2023.3308088
solves:
- P-training-spiking-neural-networks-using-lessons-from-deep
uses:
- surrogate-derivative-substitution
- backpropagation-through-time
- activity-regularization
breaks_obstacle:
- non-differentiable-discrete-threshold
- dead-neuron-zero-gradient
depends_on: []
combines_with:
- ARXIV-1512.03385
- W2095705004
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 58.37
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Spiking neural networks can be trained with standard deep learning tools—gradient descent, backpropagation, and modern regularization—if the non-differentiable spike generation step is replaced by a continuous surrogate gradient during the backward pass [s:019].
- **The Trick:** Substitute the true spike derivative ∂S/∂U ∈ {0, ∞} with a smooth surrogate such as a threshold-shifted sigmoid σ(·) = 1/(1 + e^{θ−U}), whose derivative σ′(·) = e^{θ−U}/(e^{θ−U} + 1)² provides a usable gradient signal only where spiking activity occurs [s:019].
- **Counterfactual:** Without surrogate gradients, the analytical solution of ∂S/∂U yields a gradient that is either zero or infinite, completely blocking learning through spiking neurons—the so-called "dead neuron problem" [s:016].

## 1. What Was the Problem?
Training spiking neural networks (SNNs) using gradient-based optimization faces a fundamental obstacle: the spike generation mechanism is non-differentiable [s:016]. A neuron's membrane potential U either crosses a threshold θ and emits a spike, or it does not—producing a binary output S_out ∈ {0, 1} [s:007]. This hard threshold means the analytical gradient ∂S/∂U is either 0 or ∞, which provides no useful signal for backpropagation to update synaptic weights [s:016]. This is the "dead neuron problem." Without a workaround, gradient descent cannot flow through spiking layers, making it impossible to natively train deep SNNs with standard deep learning techniques [s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck is spatial credit assignment through discrete spike events [s:013]. In conventional ANNs, every activation is continuous and differentiable, so backpropagation flows cleanly. In SNNs, the spike is a discontinuous event: time is continuous, but the spike itself is binary [s:017]. Early approaches like SpikeProp sidestepped this by taking the derivative at spike times rather than through the spike function, but this only works when a spike necessarily occurs and limits applicability [s:017]. Shadow training—training an ANN first and converting to an SNN—completely circumvents the problem but degrades accuracy and cannot natively learn spike-based representations [s:016], [s:017]. Additionally, rate-coded objectives can indiscriminately increase membrane potential without an upper bound, requiring careful regularization to avoid excessive spiking or dead neurons [s:015].

## 3. What Solution Worked
The solution is surrogate gradient backpropagation [s:019]. During the forward pass, the neuron behaves normally: membrane potential U accumulates input, decays by factor β, and emits a binary spike S_out when U exceeds threshold θ [s:007]. During the backward pass, the non-differentiable spike function is replaced with a smooth surrogate—specifically, a threshold-shifted sigmoid [s:019]. This gives a continuous, non-zero gradient σ′(·) = e^{θ−U}/(e^{θ−U} + 1)² that enables weight updates via standard backpropagation through time (BPTT) [s:019]. Surrogate gradients have been used in most state-of-the-art experiments that natively train SNNs [s:020]. The choice of surrogate function can be treated as a hyperparameter, and the approach is compatible with other deep learning techniques like pooling, regularization, and optimization strategies [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Forward pass:** Input spikes are weighted and summed into the membrane potential U[t] = βU[t−1] + WX[t] − S_out[t−1]θ, where β is the decay rate, WX is the weighted input, and the reset term subtracts θ when a spike fires [s:007].
2. **Spike generation:** When U[t] exceeds threshold θ, the neuron emits S_out[t] = 1; otherwise S_out[t] = 0 [s:007].
3. **Backward pass substitution:** Replace ∂S/∂U with the surrogate σ′(·) = e^{θ−U}/(e^{θ−U} + 1)², a smooth function that is non-zero only near the threshold region [s:019].
4. **Gradient flows:** The surrogate gradient enables error signals to propagate backward through spiking layers via BPTT, where each weight application W[s] across time steps contributes to the total gradient [s:018].
5. **Weight update:** Standard gradient descent updates weights using the computed gradients, and learning only takes place where there is spiking activity—since σ′(·) approaches zero far from the threshold [s:019].
6. **Regularization:** Activity regularization penalizes excessive or insufficient spiking to prevent dead neurons and unbounded firing rates [s:015].

## 5. Concrete Walkthrough / Core Equation
Let us verify the surrogate gradient formula from equation (9) of the paper [d:toy_check]. The surrogate replaces the hard spike derivative with σ(·) = 1/(1 + e^{θ−U}), and its derivative is σ′(·) = e^{θ−U}/(e^{θ−U} + 1)². We pick θ = 0.5 (matching the paper's example threshold [s:006]) and evaluate at three membrane potentials: below threshold, at threshold, and above threshold. At U = θ, σ′ should equal exactly 0.25 (the maximum of the sigmoid derivative). Below and above threshold, the gradient should be small but non-zero, unlike the true derivative which would be exactly 0.

```python
# [d:toy_check]
import numpy as np

theta = 0.5  # threshold from paper [s:006]

def surrogate(U, theta):
    """Threshold-shifted sigmoid surrogate: sigma(theta - U)"""
    return 1.0 / (1.0 + np.exp(theta - U))

def surrogate_deriv(U, theta):
    """Derivative: e^(theta-U) / (e^(theta-U) + 1)^2  [eq. 9, s:019]"""
    e = np.exp(theta - U)
    return e / (e + 1.0)**2

# At U = theta: sigma'(theta) should be 0.25
assert np.isclose(surrogate_deriv(theta, theta), 0.25), "Max gradient at threshold"

# Below threshold (U=0): gradient is small but non-zero
assert surrogate_deriv(0.0, theta) > 0, "Non-zero gradient below threshold"
assert surrogate_deriv(0.0, theta) < 0.25, "Less than max below threshold"

# Above threshold (U=1.0): gradient is small but non-zero
assert surrogate_deriv(1.0, theta) > 0, "Non-zero gradient above threshold"
assert surrogate_deriv(1.0, theta) < 0.25, "Less than max above threshold"

# Verify sigma(theta - theta) = 0.5 (sigmoid at zero argument)
assert np.isclose(surrogate(theta, theta), 0.5), "Sigmoid = 0.5 at threshold"

# Verify derivative formula matches numerical differentiation of surrogate
h = 1e-7
U_test = 0.3
numerical = (surrogate(U_test + h, theta) - surrogate(U_test - h, theta)) / (2 * h)
assert np.isclose(surrogate_deriv(U_test, theta), numerical, atol=1e-5), \
    "Analytic derivative matches numerical"
```

## 6. Verification & Where It Breaks
Surrogate gradients are an approximation, not an exact gradient, so the method introduces bias into the learning process [s:020]. The paper notes that understanding of surrogate gradients "tends to be limited to what is known about biased gradient estimators" and that "there is a lot left unanswered" [s:020]. The choice of surrogate function acts as a hyperparameter with no clear theoretical guidance on which shape is optimal [s:020]. Learning only takes place where there is spiking activity, meaning neurons that never fire receive no gradient signal and remain dead unless regularization discourages this [s:019], [s:015]. For long time sequences, BPTT through many steps can still suffer from vanishing gradients, though the paper notes that hybrid approaches—starting with shadow training then fine-tuning with BPTT—can reduce required time steps by an order of magnitude at some accuracy cost [s:017]. The method also does not fully resolve biologically implausible aspects of backpropagation, such as the need for symmetric weights or global error signals [s:013].
