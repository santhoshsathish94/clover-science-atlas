---
schema_version: '2.1'
id: PMC-8791835
kind: solved_problem
title: Deep physical neural networks trained with backpropagation
year: 2022
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 5bb7a1e06b4faf542b9100781e63eb086252b5d81cf677fe7205fecafa1d811a
one_sentence_insight: Physical neural networks train real hardware to perform computation
  by running the forward pass on actual physics and only the backward gradient pass
  on a digital model.
the_trick: 'Physics-Aware Training (PAT) splits the training loop: the forward pass
  executes on real physical hardware so the true loss landscape is grounded in reality,
  while a differentiable digital surrogate model approximates only the backward gradient
  pass. This hybrid lets backpropagation optimize arbitrary physical systems without
  requiring strict mathematical isomorphism between the hardware and digital operations.'
counterfactual: Without the physical forward pass, purely digital in silico training
  cannot capture real-world noise and imperfections, capping accuracy at roughly 40%
  for tasks like vowel classification. Without the digital backward model, gradient-free
  methods are forced, which cannot realize hierarchical DNN-like computations on physical
  systems.
enabling_conditions:
- A controllable physical system whose input-output transformation can be measured
  in real time
- A differentiable digital model accurate enough to approximate the backward gradient
  pass (e.g., 1-2% per-element error for the optical system)
- Inter-layer normalization to keep signal magnitudes in a workable range between
  physical stages
- The physical system must contribute genuine computational transformations, not merely
  identity operations
problem_structure:
  objects: Arbitrary controllable physical systems (mechanical oscillators, electronic
    circuits, optical nonlinear media) whose continuous input-output transformations
    are treated as trainable layers, chained together with digital normalization and
    readout stages.
  unknown: The set of controllable physical parameters (e.g., actuator voltages, material
    properties, optical phase settings) that configure each physical layer to execute
    a desired computational transformation.
  constraints: '[''The physical system cannot be freely reprogrammed; only a finite
    set of physical knobs can be adjusted.'', ''Real-world noise and imperfections
    are always present and cannot be fully modeled in simulation.'', ''Each physical
    layer must interface with adjacent layers through a normalization step to maintain
    signal compatibility.'']'
  objective: Minimize the task loss (e.g., classification error) by finding physical
    parameter settings that make the real hardware's forward transformation match
    the intended computation as closely as possible.
  regime: Finite-parameter, noisy, real-world physical systems operating at inference
    scale where energy efficiency matters more than raw throughput; the regime where
    digital simulation fidelity breaks down but gradient-based optimization is still
    needed.
  invariants: The physical forward pass always reflects the true, noise-contaminated
    behavior of the hardware; the digital backward model is used only for gradient
    estimation and never replaces the physical forward pass during training.
failed_attempts:
- approach: Gradient-free learning algorithms applied to physical transformations
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Gradient-free methods scale poorly with the number of physical parameters
    and cannot efficiently navigate the high-dimensional parameter space, limiting
    performance compared to gradient-based approaches like backpropagation.
  span: s:006
- approach: Physical reservoir computing (PRC)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: PRC harnesses generic physical processes but is fundamentally unable
    to realize DNN-like hierarchical computations, restricting it to simpler mapping
    tasks.
  span: s:006
- approach: Purely digital in silico training of physical systems via simulation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Simulated models cannot accurately capture real-world noise and imperfections,
    so parameters optimized in simulation fail to transfer to hardware; even with
    an accurate noise model for SHG, maximum vowel-classification accuracy reached
    only about 40%.
  span: s:013
operator_interface:
  requires:
  - A controllable physical system with tunable parameters that can be set and read
    out
  - A differentiable digital surrogate model capable of approximating the backward
    pass of the physical system
  - A well-defined loss function comparing physical output to target output
  - Sufficient parameter dimensionality in the physical system to express the target
    computation
  produces:
  - A trained physical system whose forward-pass transformations execute a target
    computation at inference time
  - Gradient estimates for parameter updates grounded in the true physical optimization
    landscape
  conflicts_with:
  - Physical systems whose dynamics are too noisy or non-stationary for the digital
    surrogate to maintain accurate gradient estimates
  - Tasks requiring training-time efficiency (PAT still requires a digital model for
    the backward pass, so no training-time speedup is gained)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce the problem of training an arbitrary controllable physical
    system to execute a computation into a standard gradient-based optimization problem
    by executing the forward pass on the physical system and the backward pass on
    a differentiable digital surrogate, thereby unifying heterogeneous physical dynamics
    under a single backpropagation-compatible training interface.

    '
  before_state: 'A controllable physical system with tunable parameters whose input-output
    transformation is not designed to perform any particular computation, and a target
    computational task with labeled input-output pairs.

    '
  obstacle: 'Gradient-based learning (backpropagation) requires a differentiable computational
    graph, but arbitrary physical systems lack an explicit differentiable mathematical
    model; prior approaches either restricted hardware to strict digital-mathematical
    isomorphism or fell back on gradient-free methods that cannot scale to deep hierarchical
    computations.

    '
  transformation: 'Execute the forward pass on the real physical system to obtain
    the true output and loss, then use a differentiable digital model (trained on
    physical input-output pairs) solely to compute gradients with respect to the physical
    system''s controllable parameters; update parameters via the inferred gradient
    and repeat, so that the optimization landscape is grounded in physical reality
    while gradient computation remains tractable.

    '
  invariant_exploited: 'The chain rule of calculus (backpropagation) can be applied
    to a digital surrogate of the physical system''s Jacobian, while the forward pass
    through the real system ensures the loss surface reflects true physical behavior
    including noise and imperfections that a purely simulated model would miss.

    '
  cost_paid: 'A digital surrogate model must be trained and maintained for the backward
    pass (no training-time acceleration); the surrogate introduces approximation error
    (1-2% per output element in the optical demonstration); the physical system must
    have sufficient parameter dimensionality and controllability to express the target
    computation.

    '
  preconditions:
  - The physical system must have a set of controllable parameters that can be externally
    tuned and read out
  - A differentiable digital model of the physical system's input-output map can be
    learned to sufficient accuracy for gradient estimation
  - The target computation can be decomposed into a layered sequence of physical transformations
    with inter-layer normalization or scaling
  - The physical system's noise and imperfections are either benign or captured by
    the forward-pass grounding
  failure_modes:
  - The digital surrogate model is too inaccurate to provide useful gradient estimates,
    causing the physical system to converge to a poor solution
  - The physical system lacks sufficient parameter dimensionality or dynamic range
    to express the target computation (capacity bottleneck)
  - The physical system is too noisy or non-stationary for the surrogate to track,
    degrading gradient quality over training
  - The inter-layer normalization or scaling required to interface successive physical
    layers is not physically realizable in the given system
sources:
- id: PMC-8791835
  title: Deep physical neural networks trained with backpropagation
  url: https://doi.org/10.1038/s41586-021-04223-6
solves:
- P-deep-physical-neural-networks-trained-with-backpropagati
uses:
- backpropagation-gradient-estimation
- hybrid-forward-backward-training
breaks_obstacle:
- gradient-free-training-of-physical-systems
- digital-hardware-isomorphism-constraint
depends_on: []
combines_with:
- W2095705004
provenance:
  memory_snapshot_sha: eae981812348
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 52.03
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Physical neural networks (PNNs) break the software–hardware division by training a physical system’s actual transformations to perform computations, rather than forcing hardware to mimic digital math [s:004].
- **The Trick:** Physics-Aware Training (PAT) executes the forward pass on real hardware while using a digital model only for the backward gradient pass, grounding optimization in physical reality [s:011].
- **Counterfactual:** Purely digital `in silico` training fails to reach high accuracy (e.g., ~40% for vowel classification) because it cannot account for real-world noise and imperfections [s:013].

## 1. What Was the Problem?
The widespread adoption of Deep Neural Networks (DNNs) has been enabled by synergistic hardware, yet computational requirements now outpace Moore’s law [s:002]. DNNs are increasingly limited by hardware energy efficiency, with inference accounting for up to 90% of energy costs in commercial deployments [s:003]. Traditional accelerators rely on direct mathematical isomorphism between hardware physics and mathematical operations, which restricts their flexibility [s:003]. Implementing trained mathematical transformations by designing hardware for strict, operation-by-operation mathematical isomorphism is not the only way to perform efficient machine learning [s:004]. We need a method to utilize virtually any controllable physical system for computation without requiring strict mathematical equivalence [s:004]. [d:toy_check]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Gradient-based learning algorithms like backpropagation are considered essential for the efficient training and good generalization of large-scale DNNs [s:006]. However, researchers frequently relied on gradient-free learning algorithms to train physical transformations experimentally, which limits performance [s:006]. Physical reservoir computing (PRC) harnesses generic physical processes but is unable to realize DNN-like hierarchical computations [s:006]. Attempts to train physical systems `in silico` (via simulation) fail because they cannot accurately model real-world noise and imperfections [s:013]. For example, `in silico` training with an accurate noise model for SHG still reached a maximum vowel-classification accuracy of about 40% [s:013]. [d:toy_check]

## 3. What Solution Worked
The solution is a universal framework using backpropagation to directly train arbitrary physical systems to execute DNNs, called Physical Neural Networks (PNNs) [s:007]. This approach is enabled by a hybrid `in situ`–`in silico` algorithm called Physics-Aware Training (PAT) [s:007]. PAT allows the execution of the backpropagation algorithm efficiently and accurately on any sequence of physical input–output transformations [s:007]. This method was demonstrated on three distinct systems: multimode mechanical oscillations of a metal plate, analogue dynamics of a nonlinear electronic oscillator, and ultrafast optical second-harmonic generation (SHG) [s:007]. The approach allows PNNs to be seamlessly combined with conventional hardware and neural network methods [s:007]. [d:toy_check]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Forward Pass:** Training input data are input to the physical system, which applies its transformation to produce an output [s:012].
2.  **Error Calculation:** The physical output is compared with the intended output to compute the error [s:012].
3.  **Backward Pass:** Using a differentiable digital model, the gradient of the loss is estimated with respect to the controllable parameters [s:012].
4.  **Update:** The parameters are updated according to the inferred gradient, and the process is repeated [s:012].
5.  **Grounding:** The optimization is grounded in the true optimization landscape by the physical forward pass, ensuring the true loss function is precisely known [s:028].
6.  **Model Usage:** A differentiable digital model (e.g., a DNN trained on input-output pairs) is used only to approximate the backward pass [s:030].
7.  **Accuracy:** This method achieved 87% accuracy for the mechanical PNN and 93% for the analogue-electronic PNN on MNIST tasks [s:015], [s:016]. [d:toy_check]

## 5. Concrete Walkthrough / Core Equation
We verify the inter-layer normalization equation used in the SHG-PNN architecture: $x^{[l+1]} = \frac{a y^{[l]}}{\max(y^{[l]})} + b$ [s:009].
This equation renormalizes the output spectrum of a layer before passing it to the next layer [s:009].
We use a fixed array to simulate the output $y$ of a layer and apply the scaling parameters $a$ and $b$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Setup: Simulate a layer output y (vector) and scaling parameters a, b
y = np.array([2.0, 4.0, 1.0])  # Example output vector
a = 0.5                        # Scaling factor
b = 0.1                        # Bias term

# Calculate max of y
max_y = np.max(y)

# Apply the formula from [s:009]: x = (a * y) / max(y) + b
x_computed = (a * y) / max_y + b

# Verify specific values
# y[1] is 4.0. max_y is 4.0.
# x[1] should be (0.5 * 4.0) / 4.0 + 0.1 = 0.5 + 0.1 = 0.6
assert np.isclose(x_computed[1], 0.6), f"Expected 0.6, got {x_computed[1]}"

# y[0] is 2.0.
# x[0] should be (0.5 * 2.0) / 4.0 + 0.1 = 0.25 + 0.1 = 0.35
assert np.isclose(x_computed[0], 0.35), f"Expected 0.35, got {x_computed[0]}"
``` [d:toy_check]

## 6. Verification & Where It Breaks
The SHG-PNN boosted the performance of the digital baseline from roughly 90% accuracy to 97% on the classification task [s:017].
The mechanical PNN was trained to 87% accuracy, which is close to a digital linear classifier [s:015].
When mechanical computations were replaced by identity operations, performance dropped to random guessing (10%), showing functionality comes from physical transformations [s:015].
PAT can only provide significant benefits during inference, as PAT uses a digital model for training [s:019].
Some systems may be well suited for accelerating a restricted class of computations owing to underlying symmetries and other constraints [s:019].
The digital model used for the backward pass must be accurate; for the optical system, the typical error for each element of the output vector is about 1–2% [s:032]. [d:toy_check]
