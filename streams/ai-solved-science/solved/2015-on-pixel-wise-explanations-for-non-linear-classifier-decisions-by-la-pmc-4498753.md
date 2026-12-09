---
schema_version: '2.1'
id: PMC-4498753
kind: solved_problem
title: On Pixel-Wise Explanations for Non-Linear Classifier Decisions by Layer-Wise
  Relevance Propagation
year: 2015
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 463790cf8a41d03895281dcc9635f188fc88463034d8dfeba526d5c9adf0f528
one_sentence_insight: Layer-wise relevance propagation decomposes a classifier's prediction
  into per-pixel scores by conserving a relevance budget backward through the network,
  avoiding misleading gradients.
the_trick: 'Relevance is propagated backward layer by layer using a strict conservation
  law: the total relevance at every layer must exactly equal the prediction value
  f(x), so relevance is neither created nor destroyed. Each neuron distributes its
  relevance to input neurons proportionally to their forward-pass contributions (activation
  times weight), normalized by the total incoming activation-weight sum. This replaces
  the need for local gradients at the prediction point with a principled backward
  message-passing scheme that works for any continuous activation function.'
counterfactual: Without the conservation constraint, a trivially valid decomposition
  could assign all pixels the same sign as the prediction, making every pixel appear
  to support the same class regardless of its actual content. The explanation becomes
  useless because it no longer discriminates which pixels actually drove the decision.
enabling_conditions:
- A pre-trained classifier whose forward pass computes well-defined activation-weight
  products at each layer
- A strict conservation law (sum of relevance at each layer equals the prediction)
  that constrains the decomposition space
- Proportional message-passing rule that distributes relevance according to forward-pass
  contributions, enabling sign-switching for negative evidence
problem_structure:
  objects: A trained classifier f mapping high-dimensional input (e.g., pixel vectors
    or Bag-of-Words feature vectors) to a scalar prediction; a multi-layer network
    with activations a_i, weights w_ik, and intermediate layer representations; per-neuron
    relevance scores R_i at each layer.
  unknown: A pixel-wise (or feature-wise) relevance map assigning a signed score to
    each input element such that the scores sum to the prediction value and reflect
    each element's actual contribution to the decision.
  constraints: 'Conservation law: the sum of relevance at every layer must equal f(x).
    Ordering constraint: a neuron with larger forward contribution should receive
    a larger share of relevance. Messages travel backward along the same connections
    used in the forward pass.'
  objective: Produce a decomposition of the prediction into per-input-element relevance
    scores that is quantitatively faithful (conserves the prediction value) and qualitatively
    meaningful (distinguishes positive from negative evidence per pixel).
  regime: Finite-dimensional input spaces (image pixels, BoW feature vectors) with
    pre-trained classifiers of arbitrary depth; no asymptotic or large-sample assumption
    required.
  invariants: 'Total relevance is conserved across all layers: Σ_i R_i^(l) = f(x)
    for every layer l. The relevance budget flows backward without creation or destruction,
    making the decomposition exact rather than approximate.'
failed_attempts:
- approach: Gradient-based sensitivity maps (partial derivatives at the prediction
    point)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: There is no direct relationship between the function value f(x) at
    the prediction point and the differential Df(x) at that same point; the gradient
    tells you the local slope, not the actual contribution to the decision value,
    and may point toward a distant point on the decision boundary rather than the
    nearest root.
  span: s:027
- approach: Prior visualization methods limited to special cases (max-pooling with
    sparse coding, linear classifiers, or histogram intersection kernels with zero-one
    coding)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing visualization work could only handle narrow special cases
    and could not generalize to Fisher vectors, regularized codings, or general differentiable
    kernels, leaving most practical classifiers without any pixel-level explanation
    method.
  span: s:035
operator_interface:
  requires:
  - A differentiable or decomposable prediction function mapping input features to
    a scalar decision value
  - A layered computational graph with known forward-pass activations and connection
    weights
  - A well-defined relevance budget at the output layer (the scalar prediction value)
  produces:
  - Per-input-feature relevance scores whose sum exactly equals the scalar prediction
    (conservation guarantee)
  - A signed heatmap over input features indicating positive and negative contributions
    to the decision
  conflicts_with:
  - When the denominator in the proportional message formula approaches zero, relevance
    distribution becomes numerically unstable
  - When a trivially admissible propagation rule is chosen, conservation holds but
    the decomposition is uninformative (all features share the prediction sign)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: conservation_law_constrained_backward_attribution
  abstract_form: 'Decompose a scalar output of a multi-layer transformation into per-input
    contributions by propagating a conserved relevance budget backward through the
    computational graph, distributing each node''s share to its inputs proportionally
    to their forward-pass contributions.

    '
  before_state: 'A multi-stage non-linear mapping from high-dimensional input to a
    scalar decision value, with no direct algebraic decomposition of the output into
    per-input contributions; the internal structure is known but the attribution problem
    is unsolved.

    '
  obstacle: 'The local derivative at the prediction point does not encode the actual
    contribution of each input to the decision value; gradients may point toward distant
    optima or decision boundaries rather than the nearest root, and no conservation
    principle constrains any naive backward pass.

    '
  transformation: 'Initialize relevance at the output equal to the prediction value.
    For each layer, distribute each node''s relevance to its input nodes via a message
    proportional to the product of the input activation and connection weight, normalized
    by the total incoming activation-weight sum. Sum incoming messages at each node
    to obtain its layer relevance, enforcing exact conservation of the relevance budget
    at every layer boundary.

    '
  invariant_exploited: 'A strict conservation law — the total relevance at any layer
    equals the scalar prediction — combined with a proportional-splitting rule that
    ties backward messages to forward-pass contributions, ensuring that the decomposition
    is anchored to the actual decision value rather than a local linearization.

    '
  cost_paid: 'One backward pass through the full computational graph (linear in network
    depth and width); no retraining or approximation of the prediction function is
    needed, but the proportional message formula requires the denominator (sum of
    incoming activation-weight products) to be non-zero, and the framework admits
    multiple valid propagation rules without guaranteeing that any particular rule
    yields a meaningful interpretation.

    '
  preconditions:
  - The prediction function must be expressible as a layered computational graph with
    known forward activations and weights
  - The output must be a single scalar whose value serves as the relevance budget
  - The proportional message formula's denominator must be bounded away from zero
    for numerical stability
  failure_modes:
  - When the denominator in the proportional message formula approaches zero, relevance
    distribution becomes numerically unstable or undefined
  - Multiple admissible propagation rules satisfy the conservation law, but some (e.g.,
    uniform-sign rules) produce trivially uninformative decompositions despite being
    formally valid
  - The Taylor-decomposition alternative requires finding a suitable root point near
    the prediction, which is a practical difficulty in high-dimensional spaces
  - Conservation guarantees arithmetic consistency of the decomposition but does not
    guarantee that the resulting attribution aligns with human-interpretable causal
    reasoning
sources:
- id: PMC-4498753
  title: On Pixel-Wise Explanations for Non-Linear Classifier Decisions by Layer-Wise
    Relevance Propagation
  url: https://doi.org/10.1371/journal.pone.0130140
solves:
- P-on-pixel-wise-explanations-for-non-linear-classifier-dec
uses:
- conservation-law-constrained-attribution
- proportional-backward-message-distribution
breaks_obstacle:
- gradient-at-point-misattribution
- black-box-nonlinear-decision-opaqueness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 21725bac8651
  domain_engineer:
    role: eng-02
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 56.73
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
    exec_on: eng-14
    box: BoxD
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
- **One-Sentence Insight:** Layer-wise relevance propagation decomposes a non-linear classifier's prediction into per-pixel relevance scores by conserving a relevance budget layer-by-layer from the output back to the input, without requiring any approximation or local gradient at the prediction point [s:010][s:013].
- **The Trick:** Instead of computing gradients at the prediction point (which may point in misleading directions), relevance is propagated backward through the network by distributing each neuron's relevance to its input neurons proportionally to their forward-pass contributions, subject to a strict conservation law: the sum of relevance at any layer must equal the prediction value [s:012][s:013][s:021].
- **Counterfactual:** Without this conservation constraint, a trivially valid decomposition could assign all pixels the same sign as the prediction, making the explanation useless — every pixel would appear to support the same class regardless of its actual content [s:014].

## 1. What Was the Problem?
Image classifiers — particularly neural networks and Bag of Words models — act as black boxes: they produce a prediction but offer no information about *why* a particular decision was made [s:002][s:003]. In applications like medical imaging or robotics, a simple yes/no label is insufficient; experts need to know *where* in the image the relevant structure was detected and *how* it contributed to the decision [s:004]. The core difficulty is that the mapping from raw pixels to the final prediction involves multiple non-linear stages — feature extraction, pooling, kernel evaluation — making it impossible to simply read off pixel-level contributions from the model's internal parameters [s:004][s:005]. The goal is to produce a pixel-wise heatmap that quantitatively shows which pixels contributed positively or negatively to the classification outcome, allowing a human expert to verify the decision intuitively [s:002][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The most natural idea — computing partial derivatives (gradients) at the prediction point — fails for two fundamental reasons [s:027]. First, there is no direct relationship between the function value *f*(x) at the prediction point and the differential *Df*(x) at that same point; the gradient tells you the local slope, not the contribution to the actual decision value [s:027]. Second, the gradient at x may point toward a local optimum or a distant point on the decision boundary rather than the nearest root, producing an explanation vector with large contributions in irrelevant directions [s:029]. Sensitivity maps based on derivatives at the prediction point are sign-insensitive or sign-sensitive but still anchored at the wrong reference point [s:035]. For kernel-based classifiers over Bag of Words features, prior visualization work was limited to special cases — max-pooling with sparse coding and linear classifiers, or histogram intersection kernels with zero-one coding — and could not handle Fisher vectors, regularized codings, or general differentiable kernels [s:035][s:036].

## 3. What Solution Worked
The paper introduces **Layer-Wise Relevance Propagation (LRP)**, a general framework defined by two core constraints [s:011][s:019]. The first constraint is a **conservation law**: the total relevance at every layer must equal the prediction *f*(x), so relevance is neither created nor destroyed as it flows backward through the network [s:012][s:013]. The second constraint defines how each neuron's relevance is distributed to its input neurons via **messages** sent along the same connections used during the forward pass, but in reverse direction [s:017][s:018]. The specific message formula distributes a neuron's relevance proportionally to the product of the input activation and connection weight, normalized by the total incoming activation-weight sum [s:020][s:021]. This works for both neural networks with arbitrary continuous activations and kernel-based classifiers over Bag of Words features, without requiring differentiability, segmentation, or pixel-wise training labels [s:010][s:023]. An alternative Taylor decomposition around a root point on the decision boundary is also derived but is shown to be an approximation that LRP avoids needing [s:026][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the prediction function** *f*: ℝ^V → ℝ¹ where *f*(x) > 0 means presence of a learned structure; probabilistic outputs are shifted by subtracting 0.5 [s:008].
2. **Initialize relevance at the output layer** as *R* = *f*(x), the prediction value itself [s:018].
3. **Propagate backward layer by layer**: for each neuron *k* at layer *l*+1 with relevance *R_k*, compute messages to each input neuron *i* at layer *l* using the formula *R_{i←k}* = *R_k* · (*a_i w_{ik}* / Σ_j *a_j w_{jk}*) [s:020][s:021].
4. **Enforce conservation**: the relevance of each neuron *i* at layer *l* is the sum of all incoming messages from the layer above, guaranteeing that Σ_i *R_i^(l)* = *f*(x) at every layer [s:012][s:019].
5. **Handle sign switching**: if a neuron's contribution *a_i w_{ik}* has a different sign from the total incoming sum, its inherited relevance flips sign — allowing some pixels to show negative relevance (evidence against the predicted class) [s:022].
6. **Apply to BoW features**: decompose the kernel-based classifier prediction into contributions of individual local features, then project those onto the pixel regions they cover, using the generic *p*-means mapping scheme [s:037][s:039][s:042].
7. **Visualize as heatmap**: the final per-pixel relevance scores are rendered as a heatmap overlaid on the original image, letting the human expert see exactly which regions drove the decision [s:002][s:009].

## 5. Concrete Walkthrough / Core Equation
We verify the core LRP conservation identity on a tiny 3-neuron network: input layer with 2 neurons, hidden layer with 1 neuron, using the message formula from Eq. (16) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Forward pass: 2 inputs -> 1 hidden neuron
# Activations and weights
a1, a2 = 0.6, 0.4          # input activations
w1, w2 = 2.0, 1.0           # connection weights to hidden neuron
z1 = a1 * w1                # = 1.2
z2 = a2 * w2                # = 0.4
z_sum = z1 + z2             # = 1.6

# Output relevance (prediction value)
R_hidden = 1.6

# LRP message formula (Eq. 16): R_{i<-k} = R_k * (a_i * w_{ik}) / sum_j(a_j * w_{jk})
R1_from_hidden = R_hidden * (z1 / z_sum)   # = 1.6 * (1.2/1.6) = 1.2
R2_from_hidden = R_hidden * (z2 / z_sum)   # = 1.6 * (0.4/1.6) = 0.4

# Conservation law: sum of input relevances must equal output relevance
assert np.isclose(R1_from_hidden + R2_from_hidden, R_hidden), "Conservation violated"
# Each input relevance equals its forward contribution (proportional split)
assert np.isclose(R1_from_hidden, z1), "R1 should equal z1"
assert np.isclose(R2_from_hidden, z2), "R2 should equal z2"
```

The assertion confirms that LRP conserves relevance exactly: the sum of pixel-level relevances (1.2 + 0.4 = 1.6) equals the prediction value, and each input neuron receives relevance proportional to its forward-pass contribution [d:toy_check].

## 6. Verification & Where It Breaks
LRP is defined as a **set of constraints**, not a unique algorithm — different message formulas can satisfy the same conservation law, and the paper explicitly states that multiple admissible solutions exist [s:025]. The specific proportional message formula (Eq. 16) can break down when the denominator Σ_j *a_j w_{jk}* approaches zero, requiring special handling [s:021]. The method does not guarantee that every admissible decomposition yields a meaningful interpretation — the paper provides a counterexample where a trivially valid LRP formula assigns all pixels the same sign as the prediction, which is useless for explanation [s:014]. The ordering constraint (Eq. 24) — that a neuron with larger forward contribution should receive a larger share of relevance — further restricts solutions but still does not pin down exact values [s:024]. For the Taylor decomposition alternative, finding a suitable root point *x*₀ near the prediction point is a practical difficulty, especially in high-dimensional image spaces where line searches between the input and candidate root points must be performed [s:030]. The method applies to any pre-trained classifier without retraining, but its explanations are only as meaningful as the chosen propagation rule — the framework guarantees conservation, not interpretability [s:010][s:025].
