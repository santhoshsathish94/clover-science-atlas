---
schema_version: '2.1'
id: ARXIV-1512.03385
kind: solved_problem
title: Deep Residual Learning for Image Recognition
year: 2015
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f3823fe6c233836328f13382cb2547dda21bd85a8f47643088cea7d23d2a9df9
one_sentence_insight: Deeper networks degrade during training because solvers struggle
  to approximate identity mappings through stacked nonlinear layers, and reformulating
  layers to learn residual functions with identity shortcuts makes extreme depth trainable.
the_trick: Instead of expecting stacked nonlinear layers to directly fit a desired
  mapping H(x), explicitly let them fit a residual F(x) = H(x) − x and add the input
  x back via an identity shortcut, so the block output is F(x) + x. If the optimal
  mapping is identity, the solver simply drives the residual weights toward zero—a
  far easier optimization target than cooperatively tuning multiple nonlinear layers
  to reproduce a linear identity function.
counterfactual: Without residual connections, a 34-layer plain network has higher
  training error than an 18-layer plain net throughout training, even though the 18-layer
  solution is a subspace of the 34-layer one by construction. The optimizer cannot
  find the identity-mapping construction that would make the deeper model at least
  as good as the shallower one.
enabling_conditions:
- Normalized initialization and batch normalization layers that allow deep networks
  to start converging with SGD in the first place
- Identity shortcut connections that add zero extra parameters or computational complexity
- Residual function F parameterized with at least two stacked layers (single-layer
  F offers no advantage)
- Projection shortcuts (1×1 convolutions) available when input/output dimensions differ
problem_structure:
  objects: Stacked nonlinear layers (convolutional blocks with weights W_i) forming
    a deep feedforward neural network; input/output feature maps x and y; learned
    mappings H(x) and residual F(x).
  unknown: The optimal layer weights {W_i} that minimize training error for a network
    of a given depth, specifically whether the solver can find weights achieving at
    least the training error of a shallower sub-network.
  constraints: Each added layer must not increase training error below the shallower
    model's solution (the shallower solution is a subspace via identity-mapping construction).
    Layers are composed of nonlinear activations (ReLU) that make exact identity approximation
    through multiple layers difficult.
  objective: Minimize training error (and downstream validation/test error) by finding
    layer weights that allow accuracy to monotonically improve with depth rather than
    degrade.
  regime: Finite-depth feedforward networks (tens to hundreds of layers) trained with
    stochastic gradient descent and backpropagation on large-scale visual recognition
    datasets (CIFAR-10, ImageNet).
  invariants: The solution space of a shallower network is a subspace of any deeper
    network's solution space (added layers can be set to identity). The identity shortcut
    connection preserves this subspace property by construction, making it accessible
    to the optimizer.
failed_attempts:
- approach: Normalized initialization and intermediate normalization layers (batch
    normalization) alone
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: These techniques solved the vanishing/exploding gradient problem
    and allowed deep networks to start converging, but once convergence was possible
    the degradation problem was exposed—accuracy saturated and then degraded rapidly
    with increasing depth, indicating that convergence alone does not guarantee that
    deeper models are easier to optimize.
  span: s:005
- approach: Linear shortcut layers from input to output of a layer stack
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Linear shortcuts do not address the core optimization difficulty
    of approximating identity mappings through multiple nonlinear layers; they merely
    add a linear bypass without reformulating the learning target into a residual
    function that the solver can more easily drive toward zero.
  span: s:019
- approach: Gated highway networks with data-dependent gates
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Highway networks with data-dependent gating mechanisms have not demonstrated
    accuracy gains with extremely increased depth over 100 layers, suggesting that
    adaptive gating does not solve the fundamental optimization difficulty of making
    very deep networks trainable.
  span: s:019
- approach: Auxiliary classifiers (additional supervision on intermediate layers)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Auxiliary classifiers add extra loss terms on intermediate layers
    but do not reformulate the mapping target into a residual function, so the solver
    still struggles to approximate identity mappings through stacked nonlinear layers
    when depth increases substantially.
  span: s:019
operator_interface:
  requires:
  - A target mapping H(x) that can be decomposed as H(x) = F(x) + x, i.e., the input
    and output live in the same vector space (or a projection W_s is available to
    match dimensions)
  - Stacked nonlinear layers (≥2) whose combined output is parameterized as a residual
    F(x) rather than the full mapping H(x)
  - An element-wise additive composition point where the shortcut signal x is summed
    with the learned residual F(x)
  produces:
  - A trainable deep composite function whose optimization landscape is preconditioned
    so that near-identity solutions are reachable by driving residual weights toward
    zero
  - Monotone improvement of training error with increasing depth, eliminating the
    degradation problem
  conflicts_with:
  - Cases where the optimal mapping is far from identity and the residual F(x) is
    itself highly complex, negating the preconditioning benefit
  - Architectures where input and output dimensions differ and no projection shortcut
    is used, breaking the additive identity path
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'Reparameterize a learnable mapping H(x) as H(x) = F(x) + x by introducing
    an identity skip path, so the optimization target shifts from the full mapping
    to a residual correction that is trivially zero when the identity is optimal.

    '
  before_state: 'A composite system of stacked nonlinear layers is expected to directly
    approximate a target mapping H(x); the solution space contains a construction
    where added layers are identity mappings, yet the optimizer cannot locate it,
    causing training error to increase with depth.

    '
  obstacle: 'Multiple stacked nonlinear layers cannot easily approximate an identity
    mapping because the nonlinearity forces cooperative tuning across layers; the
    optimizer gets trapped in solutions worse than the constructed identity-plus-copy
    solution, producing a degradation problem where deeper systems underperform shallower
    ones despite containing their solutions as subspaces.

    '
  transformation: 'Redefine the learning target from H(x) to F(x) := H(x) − x and
    implement via an additive identity shortcut so the block output is y = F(x) +
    x; the solver now only needs to drive F''s weights toward zero to recover identity,
    converting a hard nonlinear approximation problem into a trivial zero-seeking
    problem.

    '
  invariant_exploited: 'The additive group structure of the output space: the identity
    mapping is the additive identity element, so representing the target as a perturbation
    from identity exploits the fact that zero is the simplest point in weight space,
    and the linear superposition F(x) + x preserves the full expressiveness of the
    original parameterization (both forms are asymptotically equivalent).

    '
  cost_paid: 'No extra parameters or FLOPs when input and output dimensions match
    (pure identity shortcut); when dimensions differ, a 1×1 projection W_s introduces
    additional parameters and computation; the residual function F must contain at
    least two nonlinear layers to provide any advantage over a single linear layer.

    '
  preconditions:
  - Input and output of the residual block must be additively composable (same dimensionality
    or a projection is applied)
  - The residual function F(x) must be parameterized by at least two stacked nonlinear
    layers; a single-layer F degenerates to a linear layer with no benefit
  - The overall system must remain trainable end-to-end with standard gradient-based
    optimization (no solver modification required)
  failure_modes:
  - If the optimal mapping is far from identity and the residual F(x) is itself highly
    complex, the preconditioning advantage vanishes and depth may still degrade optimization
  - If the residual function has only one layer, the block reduces to a linear transformation
    plus identity, offering no nonlinear expressiveness gain
  - The framework addresses optimization difficulty, not fundamental capacity limits;
    arbitrarily deep networks are not guaranteed to improve accuracy indefinitely
  - When input/output dimensions mismatch and no projection is used, the additive
    identity path is broken and the reformulation is inapplicable
sources:
- id: ARXIV-1512.03385
  title: Deep Residual Learning for Image Recognition
  url: https://arxiv.org/abs/1512.03385
solves:
- P-deep-residual-learning-for-image-recognition
uses:
- identity-shortcut-additive-residual
- residual-target-reparameterization
- batch-normalization-after-convolution
breaks_obstacle:
- optimization-degradation-with-depth
- nonlinear-layer-identity-approximation-difficulty
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 64.38
  clarity_editor:
    role: eng-08
    exec_on: eng-09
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Deeper neural networks suffer a degradation problem where training error *increases* with depth—not from overfitting but from optimization difficulty—and reformulating layers to learn residual functions $\mathcal{F}(\boldsymbol{x}) := \mathcal{H}(\boldsymbol{x}) - \boldsymbol{x}$ instead of unreferenced mappings makes extremely deep networks trainable [s:009].
- **The Trick:** Insert identity shortcut connections that add the layer input $\boldsymbol{x}$ to the output of stacked nonlinear layers, so the network only needs to learn the residual $\mathcal{F}(\boldsymbol{x}) = \mathcal{H}(\boldsymbol{x}) - \boldsymbol{x}$; if identity is optimal, the solver simply drives weights toward zero [s:010][s:021].
- **Counterfactual:** Without residual connections, a 34-layer plain net has higher training error than an 18-layer plain net, even though the 18-layer solution is a subspace of the 34-layer one—the solver cannot find the identity-mapping construction [s:008][s:042].

## 1. What Was the Problem?

Network depth is of central importance for visual recognition tasks, with leading results on ImageNet all exploiting very deep models of sixteen to thirty layers [s:004]. A natural question arises: is learning better networks as easy as stacking more layers? [s:005]. The answer turned out to be no. When deeper networks are able to start converging (thanks to normalized initialization and batch normalization layers), a degradation problem is exposed: accuracy saturates and then degrades rapidly with increasing depth [s:007]. Crucially, this degradation is **not caused by overfitting**—adding more layers to a suitably deep model leads to higher *training* error [s:007]. On CIFAR-10, a 56-layer plain network has higher training error than a 20-layer plain network [s:006]. On ImageNet, a 34-layer plain net has higher training error throughout the whole training procedure compared to an 18-layer plain net [s:042]. This means the deeper model's solution space contains the shallower model's solution (by construction, the added layers could be identity mappings), yet the optimizer cannot find it [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The notorious vanishing/exploding gradients problem had been largely addressed by normalized initialization and intermediate normalization layers, enabling networks with tens of layers to start converging with SGD and backpropagation [s:005]. But once convergence was possible, a different bottleneck emerged: the *degradation problem* [s:007]. The degradation indicates that not all systems are similarly easy to optimize [s:008]. Consider a shallower architecture and its deeper counterpart: there exists a solution by construction where added layers are identity mappings and other layers are copied from the shallower model, meaning the deeper model should produce no higher training error [s:008]. Yet current solvers are unable to find solutions comparably good or better than this constructed solution, or unable to do so in feasible time [s:008]. The bottleneck is that solvers have difficulties in approximating identity mappings by multiple nonlinear layers [s:021]. Prior shortcut connection practices—such as linear layers from input to output, auxiliary classifiers, or gated highway networks—did not solve this specific optimization difficulty; highway networks with data-dependent gates have not demonstrated accuracy gains with extremely increased depth over 100 layers [s:019].

## 3. What Solution Worked

The solution is a **deep residual learning framework**: instead of hoping each few stacked layers directly fit a desired underlying mapping $\mathcal{H}(\boldsymbol{x})$, explicitly let these layers fit a residual mapping $\mathcal{F}(\boldsymbol{x}) := \mathcal{H}(\boldsymbol{x}) - \boldsymbol{x}$, recasting the original mapping as $\mathcal{F}(\boldsymbol{x}) + \boldsymbol{x}$ [s:009]. This is realized by feedforward neural networks with shortcut connections that perform identity mapping, with outputs added element-wise to the outputs of stacked layers [s:010]. Identity shortcut connections add neither extra parameter nor computational complexity [s:010][s:025]. The building block is defined as $\boldsymbol{y} = \mathcal{F}(\boldsymbol{x}, \{W_i\}) + \boldsymbol{x}$, with a second nonlinearity (ReLU) applied after the addition [s:024]. When input/output dimensions differ, a linear projection $W_s$ matches dimensions via $1 \times 1$ convolutions [s:026][s:027]. The residual function $\mathcal{F}$ typically has two or three layers; a single-layer $\mathcal{F}$ shows no advantages [s:028]. This framework enabled training of 152-layer residual nets—8× deeper than VGG nets but still having lower complexity [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Reformulate the learning target.** Rather than expecting stacked nonlinear layers to approximate $\mathcal{H}(\boldsymbol{x})$, explicitly let them approximate a residual function $\mathcal{F}(\boldsymbol{x}) := \mathcal{H}(\boldsymbol{x}) - \boldsymbol{x}$ [s:020]. Both forms should asymptotically approximate the desired function, but the ease of learning differs [s:020].
2. **Implement via identity shortcuts.** Add a shortcut connection that passes $\boldsymbol{x}$ directly to the output, performing element-wise addition with the stacked layers' output $\mathcal{F}(\boldsymbol{x})$ [s:010]. This adds no extra parameters or computational cost [s:025].
3. **Precondition toward identity.** If identity mappings are optimal, the solver can simply drive the weights of the nonlinear layers toward zero to approach identity mappings—far easier than fitting identity through multiple nonlinear layers [s:021]. In real cases, learned residual functions generally have small responses, suggesting identity mappings provide reasonable preconditioning [s:022].
4. **Apply to every few stacked layers.** The residual block is applied repeatedly throughout the network architecture, with projection shortcuts ($1 \times 1$ convolutions) used only when matching dimensions [s:034].
5. **Train end-to-end with standard SGD.** The entire network is trained by SGD with backpropagation without modifying solvers; batch normalization is applied after each convolution and before activation [s:010][s:038].
6. **Scale depth successfully.** With residual learning, 152-layer networks train easily and gain accuracy from increased depth, achieving 3.57% top-5 error on ImageNet test set and winning 1st place in ILSVRC 2015 classification [s:002][s:014].

## 5. Concrete Walkthrough / Core Equation

Consider a toy residual block where the desired mapping is $\mathcal{H}(\boldsymbol{x}) = 2\boldsymbol{x} + 1$ (a simple linear function). The residual function should learn $\mathcal{F}(\boldsymbol{x}) = \mathcal{H}(\boldsymbol{x}) - \boldsymbol{x} = \boldsymbol{x} + 1$ [d:toy_check]. If we parameterize $\mathcal{F}$ as a single linear layer $W_1 \boldsymbol{x} + b_1$, then setting $W_1 = 1, b_1 = 1$ gives $\mathcal{F}(\boldsymbol{x}) = \boldsymbol{x} + 1$, and the block output is $\boldsymbol{y} = \mathcal{F}(\boldsymbol{x}) + \boldsymbol{x} = 2\boldsymbol{x} + 1 = \mathcal{H}(\boldsymbol{x})$ [d:toy_check]. Now suppose the optimal mapping is identity ($\mathcal{H}(\boldsymbol{x}) = \boldsymbol{x}$). The residual becomes $\mathcal{F}(\boldsymbol{x}) = 0$, so the solver just needs to drive weights to zero—trivially easy [d:toy_check]. Without the shortcut, fitting identity through stacked nonlinear layers (e.g., $W_2 \sigma(W_1 \boldsymbol{x})$) is much harder because ReLU is nonlinear and the solver must cooperatively tune multiple layers to approximate a linear identity function [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy residual block: y = F(x) + x
# Case 1: Optimal H(x) = 2x + 1, so F(x) = x + 1
x = np.array([3.0, -1.0, 5.0])

# Parameterize F as linear: F(x) = W1 * x + b1
W1 = np.eye(3)   # weight matrix (identity * 1)
b1 = np.ones(3)  # bias = 1

F_x = W1 @ x + b1          # residual function output
y = F_x + x                  # shortcut addition

H_x = 2 * x + 1             # desired mapping
assert np.allclose(y, H_x), "Residual block should reproduce H(x) = 2x + 1"

# Case 2: Optimal H(x) = x (identity), so F(x) = 0
W1_zero = np.zeros((3, 3))
b1_zero = np.zeros(3)

F_x_zero = W1_zero @ x + b1_zero  # residual = 0
y_zero = F_x_zero + x              # shortcut passes x through

assert np.allclose(y_zero, x), "Zero-weight residual block should pass input through"
print("All assertions passed: residual learning correctly reformulates the mapping.")
```

## 6. Verification & Where It Breaks

**Verification.** The degradation problem is empirically confirmed: on ImageNet, the 34-layer plain net has higher training error than the 18-layer plain net throughout training [s:042]. The 152-layer residual net achieves 3.57% top-5 error on ImageNet test, winning 1st place in ILSVRC 2015 classification [s:002][s:014]. On CIFAR-10, models with over 100 layers train successfully with residual learning [s:013]. The residual learning principle is generic, leading to 1st places on ImageNet detection, ImageNet localization, COCO detection, and COCO segmentation [s:014].

**Where it breaks.** The residual function $\mathcal{F}$ must have at least two layers; if $\mathcal{F}$ has only a single layer, the equation $\boldsymbol{y} = W_1\boldsymbol{x} + \boldsymbol{x}$ is similar to a linear layer and no advantages are observed [s:028]. The identity shortcut requires input and output dimensions to match; when they don't, a projection $W_s$ must be used, introducing extra parameters [s:026][s:027]. The theoretical justification rests on the hypothesis that multiple nonlinear layers can asymptotically approximate complicated functions—which remains an open question [s:020]. The framework addresses optimization difficulty, not fundamental capacity limits; it does not guarantee that arbitrarily deep networks will always improve accuracy indefinitely.
