---
schema_version: '2.1'
id: ARXIV-1611.10080
kind: solved_problem
title: 'Wider or Deeper: Revisiting the ResNet Model for Visual Recognition'
year: 2019
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e793c96a56ff7e595a804d6ade52629c540e705f335753b249f92f0eee8f0920
one_sentence_insight: Deep ResNets are linearly growing ensembles whose effective
  depth is far smaller than nominal depth, so most layers are never fully end-to-end
  trained.
the_trick: Remove residual units beyond the effective depth (roughly seventeen units)
  so every remaining layer is fully end-to-end trained, then compensate for lost capacity
  by widening convolution stages. This shallow-wide design ensures all sub-networks
  in the ensemble receive meaningful gradients and contribute fully trained features.
counterfactual: Without this insight, stacking layers past the effective depth yields
  sub-networks that are not fully end-to-end trained, wasting parameters and memory
  while producing worse features that cannot even fit on mainstream 12 GB GPUs for
  fine-tuning tasks like semantic segmentation.
enabling_conditions:
- Residual connections provide identity shortcut paths that allow backward gradients
  to bypass non-linear blocks, making effective depth measurable.
- Non-linearity of residual mappings f_i prevents exponential sub-network decomposition,
  limiting the ensemble to linear growth.
- Weight sharing across sub-networks at different effective depths acts as inherent
  regularization, allowing wider models to train without extra regularization.
problem_structure:
  objects: Residual networks composed of stacked residual units, each containing non-linear
    mappings f_i connected via additive identity shortcuts; sub-networks formed by
    different effective-depth paths through the network.
  unknown: The true effective depth l of a deep ResNet (how many residual units backward
    gradients actually traverse) and the optimal width-depth configuration that maximizes
    fully end-to-end trained capacity.
  constraints: Each residual block f_i is non-linear, so f(a+b) ≠ f(a)+f(b), preventing
    exponential sub-network decomposition. Gradients vanish exponentially with path
    length, bounding effective depth far below nominal depth. GPU memory limits total
    trainable parameters.
  objective: Maximize feature quality (measured by classification accuracy and downstream
    segmentation IoU) per unit of GPU memory by finding the shallowest architecture
    where all layers are fully end-to-end trained.
  regime: Deep supervised visual recognition on large-scale datasets (ImageNet, PASCAL
    VOC, Cityscapes) under practical GPU memory constraints (12 GB).
  invariants: The identity shortcut paths in residual connections guarantee a minimum
    gradient flow regardless of depth. The number of residual units at each effective
    depth is fixed by the network topology, making the linear ensemble growth an invariant
    property of the architecture.
failed_attempts:
- approach: Stacking ever-deeper ResNets (up to 1,202 layers on CIFAR-10, 200-layer
    ResNets on ImageNet) to improve performance through depth alone.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Marginal gains diminish with each additional layer while memory and
    training costs grow, and layers beyond the effective depth are not fully end-to-end
    trained, wasting parameters without contributing fully trained features.
  span: s:003
- approach: Treating deep ResNets as exponential ensembles of shallow sub-networks
    (following Veit et al.'s interpretation).
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Because residual blocks contain non-linear mappings f_i(·), the forward
    pass cannot be decomposed into independent sub-networks since f₂(a+b) ≠ f₂(a)+f₂(b),
    so the ensemble grows only linearly, not exponentially, invalidating the exponential
    ensemble assumption.
  span: s:005
- approach: Relying on very deep ResNets (e.g., 110-layer) for downstream fine-tuning
    tasks like semantic segmentation.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Layers beyond the effective depth act as shallow sub-networks on
    top of preprocessed representations rather than being fully end-to-end trained,
    producing features that underperform shallower but fully trained architectures
    on dense prediction tasks.
  span: s:018
operator_interface:
  requires:
  - A composite architecture whose forward pass is a chain of residual (identity-plus-nonlinear)
    blocks
  - A measurable or estimable effective depth l (the number of blocks through which
    backward gradients propagate with non-negligible magnitude)
  - A width parameter (channels or hidden dimension) that can be increased independently
    of depth
  produces:
  - A composite architecture where every block is fully end-to-end trained (effective
    depth equals nominal depth)
  - Increased model capacity via width scaling while keeping all parameters under
    active gradient flow
  conflicts_with:
  - Tasks where nominal depth below effective depth is required (too-shallow architectures
    lose feature hierarchy)
  - Regimes where width scaling is bottlenecked by memory or where wider layers overfit
    without sufficient regularization
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'Truncate a residual composite chain at its effective depth l (where
    backward gradients remain non-negligible) and compensate by widening each retained
    block, ensuring all parameters receive full end-to-end gradient signal.

    '
  before_state: 'A composite architecture with nominal depth d >> effective depth
    l, where blocks beyond position l are coupled through non-linear mappings and
    receive only identity-path gradients, rendering them shallow sub-networks that
    are not fully end-to-end trained.

    '
  obstacle: 'In a residual chain y_i = y_{i-1} + f_i(y_{i-1}), backward gradients
    decay exponentially with path length, so the effective depth l is far smaller
    than nominal depth d; blocks beyond l contribute parameters and memory cost without
    being fully trained, capping feature quality.

    '
  transformation: '(1) Trace backward gradients through the residual chain to identify
    effective depth l where gradient magnitude from deeper blocks becomes negligible.
    (2) Set nominal depth equal to l so every block is fully end-to-end trained. (3)
    Increase per-block width (channel count) to recover model capacity lost by reducing
    depth.

    '
  invariant_exploited: 'The additive identity path in residual blocks guarantees a
    gradient highway from output to input; however, non-linearity f_i(a+b) ≠ f_i(a)
    + f_i(b) means the ensemble of sub-networks grows linearly, not exponentially,
    with depth—so only l blocks can be jointly optimized end-to-end.

    '
  cost_paid: 'Wider layers increase per-layer memory and are more prone to overfitting,
    requiring careful regularization (e.g., dropout on very wide stages); total parameter
    count may remain similar to the deep model but is redistributed from depth to
    width.

    '
  preconditions:
  - The architecture must use residual (identity-plus-nonlinear) connections so that
    gradient flow can be analytically traced
  - The effective depth l must be estimable (via gradient magnitude profiling or ablation)
  - The task must benefit from wider feature representations (i.e., width is a viable
    capacity axis)
  failure_modes:
  - If nominal depth is set below effective depth (too shallow), feature hierarchy
    is insufficient and downstream task performance degrades
  - If width is increased without adequate regularization, overfitting negates the
    capacity gain
  - Classification accuracy alone may not predict transfer-task (e.g., dense prediction)
    performance; a model matching on classification can underperform on segmentation
sources:
- id: ARXIV-1611.10080
  title: 'Wider or Deeper: Revisiting the ResNet Model for Visual Recognition'
  url: https://doi.org/10.1016/j.patcog.2019.01.006
solves:
- P-wider-or-deeper-revisiting-the-resnet-model-for-visual-r
uses:
- effective_depth_gradient_truncation
breaks_obstacle:
- nominal_depth_exceeds_effective_depth
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6c11f98eda6e
  domain_engineer:
    role: eng-01
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.43
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Deep ResNets do not function as exponentially growing ensembles of sub-networks; they are actually linearly growing ensembles whose effective depth is far smaller than their nominal depth, meaning most layers are never fully end-to-end trained [s:005][s:012].
- **The Trick:** Remove the excess residual units that exceed the effective depth, keeping only a shallow but wide architecture (e.g., exactly seventeen residual units) so that every layer is fully end-to-end trained, and compensate by widening convolution stages to increase model capacity [s:023][s:020].
- **Counterfactual:** Without this insight, one would continue stacking layers past the effective depth, gaining nominal depth but producing sub-networks that are not fully end-to-end trained—yielding worse features that cannot even fit on mainstream 12 GB GPUs for fine-tuning tasks like semantic segmentation [s:018][s:038].

## 1. What Was the Problem?
The computer vision community had been chasing ever-deeper networks, reaching 1,202 trainable layers on CIFAR-10 and 200-layer ResNets on ImageNet [s:003]. Each additional layer demands more memory and more training time, yet the marginal gains diminish [s:003]. The core question was whether simply increasing depth is the best way to improve performance, especially given practical GPU memory constraints [s:002]. Existing very deep ResNets like the 200-layer ResNet and 96-layer Inception-ResNet were suspected of being over-deepened, meaning most of their layers were not actually trained in a fully end-to-end manner [s:023]. The paper sought to understand the real mechanism behind ResNets and derive a shallower, more effective architecture [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Veit et al. had claimed ResNets behave as exponential ensembles of shallow sub-networks [s:008][s:012]. However, because residual blocks contain non-linear mappings $f_i(\cdot)$, the forward pass cannot be decomposed into independent sub-networks—$f_2(a+b) \neq f_2(a) + f_2(b)$—so the ensemble grows only linearly, not exponentially [s:005][s:012]. Gradients vanish exponentially with path length, so in a very deep ResNet the effective depth $l$ (the number of residual units that backward gradients actually traverse) is far smaller than the total depth $d$ [s:013][s:022]. For example, a 110-layer ResNet has an effective depth of only about seventeen residual units [s:022]. Layers beyond the effective depth are not fully end-to-end trained; they act as shallow sub-networks on top of preprocessed representations, wasting parameters and memory without contributing fully trained features [s:014][s:018].

## 3. What Solution Worked
The authors designed shallow but wide ResNets where the number of residual units matches or stays below the effective depth, ensuring every layer is fully end-to-end trained [s:021][s:023]. Their best model, Model A, uses exactly seventeen residual units—matching the observed effective depth of much deeper networks [s:023]. Each residual unit consists of two wide $3 \times 3$ convolution stages, maximizing model capacity through width rather than depth [s:020]. Wider layers are more prone to over-fitting, but Zagoruyko and Komodakis showed that wide ResNets can be trained effectively without extra regularization, partly because weight sharing across sub-networks at different effective depths acts as inherent regularization [s:019]. The resulting networks achieve state-of-the-art ImageNet classification and dramatically outperform ResNet-152 on semantic segmentation tasks like PASCAL VOC and Cityscapes [s:006][s:034][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Unravel the ResNet forward pass.** Expand $y_i = y_{i-1} + f_i(y_{i-1}, \boldsymbol{w}_i)$ recursively to see that the output is a sum of sub-network outputs, but because each $f_i$ is non-linear, these sub-networks are coupled—yielding a linearly, not exponentially, growing ensemble [s:011][s:012].
2. **Identify effective depth $l$.** Trace backward gradients: when $l \geq 2$, earlier blocks receive gradients from multiple sub-networks and are fully trained; when $d \gg l$, deeper sub-networks like $M_2^1$ receive no gradient to earlier blocks, making them shallow and not end-to-end trained [s:013][s:014][s:018].
3. **Recognize the width-depth trade-off.** Going deeper past $l$ adds sub-networks that are not fully end-to-end trained; going wider keeps the network fully end-to-end trained while increasing parameter count and capacity [s:021].
4. **Design shallow-wide architectures.** Use exactly seventeen residual units (matching observed effective depth), with two wide $3\times3$ convolutions per unit, bottleneck structures at the deepest levels, and dropout on very wide units (0.3 for 2,048 channels, 0.5 for 4,096 channels) [s:023][s:025][s:031].
5. **Validate on classification and segmentation.** Model A outperforms ResNet-152 on ImageNet single-crop evaluation and beats ResNet-152 by 3.4% mean IoU on PASCAL VOC 2012, while running faster and fitting in less GPU memory [s:034][s:038][s:040].

## 5. Concrete Walkthrough / Core Equation

Consider a two-unit ResNet where each block $f_i$ is a simple scalar function. The forward pass unfolds as $y_2 = y_0 + f_1(y_0) + f_2(y_0 + f_1(y_0))$ [s:012]. The backward gradient with respect to $y_1$ is $\Delta y_1 = \Delta y_2 + f_2'(y_1) \cdot \Delta y_2$ [s:013]. When $f_2' \cdot \Delta y_2 \to 0$ (effective depth $l=1$), Block 1 receives gradient only through the identity path, meaning $M_e^1$ does not end-to-end train Block 1 [s:014]. We verify this algebraically with a toy example:

```python
# [d:toy_check]
import numpy as np

# Toy two-unit ResNet: y_i = y_{i-1} + f_i(y_{i-1})
# Let f_i(x) = a_i * x^2 (non-linear, so f(a+b) != f(a)+f(b))
y0 = 2.0
a1, a2 = 0.5, 0.3

# Forward pass
f1_y0 = a1 * y0**2          # f1(y0)
y1 = y0 + f1_y0              # y1 = y0 + f1(y0)
f2_y1 = a2 * y1**2          # f2(y1)
y2 = y1 + f2_y1              # y2 = y1 + f2(y1)

# Backward gradient dL/dy1 via chain rule
# dL/dy1 = dL/dy2 * (1 + f2'(y1))
# f2'(y1) = 2*a2*y1
dy2 = 1.0  # upstream gradient
f2_prime = 2 * a2 * y1
dy1_full = dy2 * (1 + f2_prime)  # full gradient to y1

# When effective depth l=1: f2' * dy2 -> 0, so dy1 ~ dy2 (identity only)
# Verify non-linearity: f2(y0 + f1(y0)) != f2(y0) + f2(f1(y0))
lhs = a2 * (y0 + f1_y0)**2
rhs = a2 * y0**2 + a2 * f1_y0**2
assert not np.isclose(lhs, rhs), "Non-linearity must break additivity"

# Verify full gradient differs from identity-only gradient
identity_only = dy2  # just dy2, no f2' contribution
assert not np.isclose(dy1_full, identity_only), "f2' term must matter"
print("All checks passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
On ImageNet ILSVRC 2012 validation with single-crop testing, Model A achieves the best top-1 and top-5 error rates among all compared networks, outperforming ResNet-152 while running faster [s:034][s:036]. On PASCAL VOC 2012 test set, Model A achieves 82.5% mean IoU using only augmented PASCAL VOC training data, beating the previous best by 3.4%—a margin larger than the gap between ResNet-based and VGGNet-based methods [s:040]. On Cityscapes, Model A1 outperforms ResNet-101 by 4.2% in mean IoU [s:042]. However, the approach has limits: Model B, which is shallower, underperforms ResNet-101 on segmentation despite matching ResNet-152 on classification, showing that classification accuracy alone is not a reliable proxy for feature quality [s:038]. Models C, D, and E perform comparably despite different depths, indicating that placing too many layers on low-resolution levels (7×7) wastes capacity [s:035]. The paper also notes that going too shallow (e.g., eight units) is inadvisable because appropriate depth is vital for training good features [s:024].
