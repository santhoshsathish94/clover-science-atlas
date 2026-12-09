---
schema_version: '2.1'
id: PMC-4498753
kind: solved_problem
title: On Pixel-Wise Explanations for Non-Linear Classifier Decisions by Layer-Wise Relevance Propagation
year: 2015
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 463790cf8a41d03895281dcc9635f188fc88463034d8dfeba526d5c9adf0f528
one_sentence_insight: Layer-wise relevance propagation decomposes a classifier's prediction into per-pixel
  relevance scores by enforcing a conservation law that preserves total relevance backward through each
  network layer.
the_trick: Instead of computing local gradients at the prediction point, relevance is redistributed backward
  through each layer using message-passing rules that satisfy a strict conservation constraint, so the
  sum of pixel relevances equals the prediction itself. Each neuron's relevance is defined as the sum
  of its incoming messages, and the sum of its outgoing messages equals its own relevance, guaranteeing
  that iterating from output to input yields an exact decomposition.
counterfactual: Without the conservation constraint, a trivially valid decomposition could assign all
  pixels the same sign as the prediction, yielding a meaningless explanation where every pixel appears
  to support the same class. The decomposition would lose its interpretive power because it would no longer
  distinguish which pixels genuinely drive the decision.
enabling_conditions:
- The classifier must be expressible as a layered computation from input pixels to a real-valued output.
- A conservation constraint must be enforceable at every layer boundary so total relevance is preserved.
- Message-passing rules must be defined that distribute relevance proportionally to forward contributions.
problem_structure:
  objects: A scalar-valued classifier function f(x) mapping input pixels x to a real prediction, modeled
    as a layered computation (neural network or kernel-based BoW classifier) with intermediate activations
    a_i and weights w_ik at each layer.
  unknown: Per-pixel relevance scores R⁽¹⁾(x_d) that decompose the prediction f(x) into additive contributions,
    each indicating whether a given pixel supports or opposes the classification decision.
  constraints: 'Relevance conservation: the total relevance at layer l must equal the total relevance
    at layer l+1, ensuring f(x) = Σ_d R⁽¹⁾(x_d). The decomposition must be relative to a decision boundary
    state x₀ where f(x₀) = 0, not merely a local sensitivity at x.'
  objective: Produce a pixel-wise heatmap whose values sum exactly to the prediction, enabling a human
    expert to identify which image regions drive the classifier's decision.
  regime: 'Single-instance explanation regime: one fixed input x and one fixed classifier, no training
    labels or segmentation masks required; applies to both neural networks and kernel-based classifiers
    over bag-of-words features.'
  invariants: 'Total relevance conservation across layers: Σ_i R_i⁽ˡ⁾ = Σ_k R_k⁽ˡ⁺¹⁾ at every layer boundary,
    culminating in f(x) = Σ_d R⁽¹⁾(x_d) at the input pixel layer.'
failed_attempts:
- approach: Partial derivative (sensitivity) maps computed at the prediction point x
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Gradients at the prediction point have no direct relationship to the function value f(x)
    and may point toward a local optimum far from the decision boundary, making them misleading for explaining
    the actual prediction.
  span: s:027
- approach: Taylor expansion around an arbitrary base point x₀ with unspecified remainder
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The choice of base point x₀ and the remainder bias were left unspecified, so the resulting
    decomposition was not well-defined and could vary arbitrarily depending on the choice.
  span: s:034
- approach: Deconvolutional approaches for reconstructing the input image from convolutional networks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods were architecture-specific to convolutional networks and aimed at reconstructing
    the input image rather than decomposing the classifier decision, so they could not explain why a particular
    prediction was made.
  span: s:033
- approach: Visualization methods limited to special cases like max-pooling with linear classifiers or
    histogram intersection kernels with zero-one coding
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior visualization methods for BoW classifiers were restricted to narrow special cases
    and could not generalize to arbitrary kernels or pooling functions, leaving most practical classifiers
    unexplained.
  span: s:035
operator_interface:
  requires:
  - A layered computational graph whose output is a single real-valued scalar f(x) decomposable layer-by-layer
    from input to output
  - Each layer's forward computation must be expressible as a differentiable or algebraically invertible
    mapping so that relevance can be redistributed backward along connections
  produces:
  - Per-input-element relevance scores R^(1)(x_d) whose sum exactly equals the scalar prediction f(x)
    (conservation guarantee)
  - A sign-resolved attribution map distinguishing supportive from opposing contributions at the input
    level
  conflicts_with:
  - Classifiers whose output is not a single scalar (e.g., multi-head or structured outputs) without first
    reducing to a scalar decision function
  - Architectures where intermediate activations are non-differentiable or discontinuous (e.g., hard discrete
    thresholds) unless a smooth surrogate is substituted
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Decompose a scalar-valued function of many inputs into per-input contributions by propagating
    a conserved quantity backward through a layered computation graph via message-passing rules that preserve
    the total at every layer boundary.

    '
  before_state: 'A scalar prediction f(x) produced by a multi-layer computation over input variables x_d,
    with no information about which inputs contributed positively or negatively to the prediction.

    '
  obstacle: 'Local gradient-based sensitivity at the prediction point has no direct relationship to the
    function value and may point toward a local optimum far from the decision boundary, yielding misleading
    attributions; no principled backward decomposition preserving the prediction value exists for general
    layered architectures.

    '
  transformation: 'Initialize relevance R^(L) = f(x) at the output layer. For each layer l, distribute
    each neuron''s relevance to its inputs via a message rule (e.g., proportional to forward contribution
    a_i w_ik / Σ_j a_j w_jk), then set each neuron''s relevance as the sum of its incoming messages. Iterate
    backward to the input layer. The resulting per-input relevances satisfy Σ_d R^(1)(x_d) = f(x) by construction.

    '
  invariant_exploited: 'Conservation law: the total relevance is invariant across every layer boundary
    (Σ_i R_i^(l) = Σ_k R_k^(l+1) for all l), which is an algebraic identity enforced by the message-passing
    rule rather than an approximation.

    '
  cost_paid: 'One backward pass per explanation (comparable to one gradient computation). The specific
    message rule is not unique—different admissible rules yield different distributions all satisfying
    conservation, so the decomposition is not canonical. For kernel-based classifiers, the backward pass
    must be adapted to the kernel''s feature-space structure.

    '
  preconditions:
  - The target function must be expressible as a composition of layers mapping from input variables to
    a single real-valued output
  - A specific backward message-passing rule must be chosen (the conservation constraint alone does not
    determine a unique decomposition)
  - The input representation must be semantically meaningful at the element level (e.g., pixels, words)
    for the per-element relevances to be interpretable
  failure_modes:
  - Conservation alone admits trivially valid but meaningless decompositions (e.g., all inputs assigned
    the same sign as the prediction), so the choice of message rule critically determines interpretability
  - For highly nonlinear or deep architectures, relevance may concentrate disproportionately at a few
    layers, obscuring input-level attribution
  - The Taylor-decomposition alternative requires locating a root point on the decision boundary, which
    can be computationally intractable for complex classifiers
sources:
- id: PMC-4498753
  title: On Pixel-Wise Explanations for Non-Linear Classifier Decisions by Layer-Wise Relevance Propagation
  url: https://doi.org/10.1371/journal.pone.0130140
solves:
- P-on-pixel-wise-explanations-for-non-linear-classifier-dec
uses:
- backward-relevance-message-passing
- conservation-constrained-attribution
breaks_obstacle:
- gradient-locality-misdirection
- black-box-prediction-opaqueness
depends_on: []
combines_with:
- ARXIV-1610.02391
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.65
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
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Layer-wise relevance propagation decomposes a classifier's prediction into per-pixel relevance scores by enforcing a conservation law—total relevance is preserved layer by layer as it is propagated backward from the output to the input pixels [s:012][s:013].
- **The Trick:** Instead of computing local gradients at the prediction point (which may point in misleading directions), relevance is redistributed backward through each layer using message-passing rules that satisfy a strict conservation constraint, ensuring the sum of pixel relevances equals the prediction itself [s:013][s:025].
- **Counterfactual:** Without the conservation constraint, a trivially valid decomposition could assign all pixels the same sign as the prediction, yielding a meaningless explanation where every pixel appears to support the same class [s:014].

## 1. What Was the Problem?
Image classifiers—neural networks and Bag-of-Words models—act as black boxes: they produce a prediction but offer no information about *why* a particular decision was made [s:002][s:003]. This lack of interpretability is a considerable drawback in applications like medical imaging or robotics, where experts need to verify reasoning and focus analysis on specific regions [s:004]. The core challenge is to decompose a single scalar prediction f(x) into per-pixel contributions that quantitatively explain which pixels support or oppose the classification decision [s:008]. The decomposition must be relative to a state of maximal uncertainty (the decision boundary where f(x₀) = 0), not merely a local sensitivity measure at the prediction point [s:008][s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior methods relied on partial derivatives (sensitivity maps) at the prediction point x itself [s:027][s:035]. These gradients have no direct relationship to the function value f(x) and may point toward a local optimum far from the decision boundary, making them misleading for explaining the prediction [s:027][s:029]. Some approaches used Taylor expansions around a different base point x₀, but the choice of x₀ and the remainder bias were left unspecified [s:034]. Other work on neural networks (e.g., deconvolutional approaches) was architecture-specific to convolutional networks and aimed at reconstructing the input image rather than decomposing the classifier decision [s:033]. For kernel-based classifiers over BoW features, prior visualization methods were limited to special cases like max-pooling with linear classifiers or histogram intersection kernels with zero-one coding [s:035].

## 3. What Solution Worked
The paper introduces **Layer-Wise Relevance Propagation (LRP)** as a general framework defined by a set of constraints rather than a single algorithm [s:010][s:025]. The key constraint is **relevance conservation**: the total relevance at layer l must equal the total relevance at layer l+1, so that iterating backward from the output f(x) to the input pixels yields a decomposition satisfying f(x) = Σ R⁽¹⁾(x_d) [s:012][s:013]. Relevance is distributed via messages sent backward along connections, with each neuron's relevance defined as the sum of its incoming messages [s:018][s:019]. The framework applies to both neural networks and kernel-based BoW classifiers without requiring Taylor approximation, segmentation, or pixel-wise training labels [s:010][s:031]. An alternative Taylor decomposition around a root point on the decision boundary is also provided as an approximation [s:026][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the prediction as a layered computation.** The classifier is modeled as a sequence of layers from input pixels to the final real-valued output f(x) [s:011][s:012].
2. **Initialize output relevance.** Set R⁽ᴸ⁾ = f(x), the prediction itself, as the starting relevance at the top layer [s:018].
3. **Propagate backward via messages.** For each neuron k at layer l+1, distribute its relevance R_k to its input neurons i at layer l using message rules (e.g., proportional to the forward contribution a_i w_ik) [s:020][s:021].
4. **Enforce conservation.** Each neuron's relevance equals the sum of its incoming messages, and the sum of outgoing messages from any neuron equals its own relevance, ensuring total relevance is preserved across layers [s:019][s:025].
5. **Iterate to input layer.** Repeat steps 3–4 layer by layer until reaching the pixel level, yielding per-pixel relevance scores R⁽¹⁾(x_d) that sum to f(x) [s:013].
6. **Visualize as heatmap.** The pixel relevances are rendered as a heatmap, allowing a human expert to see which regions support or oppose the classification [s:002][s:009].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny 3-neuron network: input neurons 1, 2 feed into output neuron 3 with weights w₁₃ = 2, w₂₃ = −1. Activations are a₁ = 3, a₂ = 4. The prediction is f(x) = a₁w₁₃ + a₂w₂₃ = 6 − 4 = 2 [d:toy_check]. We initialize R₃ = 2. Using the Z⁺ message rule (distribute relevance proportional to positive contributions), neuron 1's contribution is a₁w₁₃ = 6 and neuron 2's is a₂w₂₃ = −4. The positive part is max(0, 6) = 6, so the denominator is 6. Neuron 1 receives R₁ = (6/6)·2 = 2, and neuron 2 receives R₂ = (−4/6)·2 = −4/3. Conservation check: R₁ + R₂ = 2 − 4/3 = 2/3… but we need to verify the exact formula from Eq (16) where R_i = Σ_k R_k · (a_i w_ik) / (Σ_j a_j w_jk). Here the denominator for neuron 3 is 6 + (−4) = 2, so R₁ = 2·(6/2) = 6 and R₂ = 2·(−4/2) = −4, giving R₁ + R₂ = 2 = f(x) ✓.

```python
# [d:toy_check]
import numpy as np

# Neuron 3 (output): weights from neurons 1, 2
w13, w23 = 2.0, -1.0
a1, a2 = 3.0, 4.0

# Forward pass
f_x = a1 * w13 + a2 * w23  # = 6 - 4 = 2

# LRP: Eq (16) — R_i = R_k * (a_i * w_ik) / sum_j(a_j * w_jk)
denom = a1 * w13 + a2 * w23  # = 2
R3 = f_x  # initialize output relevance
R1 = R3 * (a1 * w13) / denom  # = 2 * 6/2 = 6
R2 = R3 * (a2 * w23) / denom  # = 2 * (-4)/2 = -4

# Conservation: sum of input relevances equals prediction
assert np.isclose(R1 + R2, f_x), f"Conservation violated: {R1 + R2} != {f_x}"
assert np.isclose(R1, 6.0)
assert np.isclose(R2, -4.0)
```

## 6. Verification & Where It Breaks
The conservation property (Eq 2) is the primary verification: the sum of pixel relevances must exactly equal the prediction f(x) [s:013][s:025]. The paper validates this across neural networks and BoW classifiers with various kernels and pooling functions [s:005][s:037]. However, the conservation constraint alone does not guarantee a *meaningful* decomposition—the trivial counterexample in Eq (4) satisfies conservation but assigns all pixels the same sign as the prediction [s:014]. The specific message formula (Eq 16) introduces a sign-switching property that makes the decomposition more interpretable, but this is not enforced as a hard constraint [s:022]. The Taylor decomposition alternative requires finding a root point x₀ on the decision boundary, which can be computationally challenging for complex classifiers [s:030]. The framework also does not prescribe a unique solution—different admissible message rules yield different relevance distributions, all satisfying the conservation constraint [s:025].
