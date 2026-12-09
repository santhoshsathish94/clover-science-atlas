---
schema_version: '2.1'
id: ARXIV-1710.08864
kind: solved_problem
title: One Pixel Attack for Fooling Deep Neural Networks
year: 2019
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d68f4605eb8e315cbc9913fb9bc100c9c7bf3ca4b4aacbf97aebb171919b2d60
one_sentence_insight: A single pixel modification, optimized via differential evolution, can fool deep
  neural networks into misclassifying natural images with 67.97% success on Kaggle CIFAR-10 and 16.04%
  on ImageNet.
the_trick: Encode the one-pixel perturbation as a compact candidate solution consisting of x-y coordinates
  and RGB values, then search over this space using differential evolution's population-based diversity-preserving
  mechanism. This requires only black-box probability labels from the classifier rather than gradients
  or internal network access, making the attack applicable to any architecture.
counterfactual: Without differential evolution's diversity-preserving population search, the strict one-pixel
  constraint would trap gradient-based or greedy methods in local minima, making the attack intractable.
  The highly non-convex, low-dimensional search space defeats methods that assume smooth or linear decision
  boundaries.
enabling_conditions:
- Black-box access to classifier probability outputs (no gradients or internal structure required)
- Differential evolution's population diversity mechanism avoids local minima in non-convex search space
- Early stopping criterion based on probability thresholds (90% target class or 5% true class)
- Compact encoding of perturbation as (x-y coordinates, RGB values) tuple
problem_structure:
  objects: Natural images represented as pixel arrays, deep neural network classifiers, and single-pixel
    perturbation vectors with exactly one non-zero element.
  unknown: The optimal x-y coordinates and RGB values for a single pixel modification that maximizes target
    class probability or minimizes true class probability.
  constraints: Exactly one pixel can be modified (L0 sparsity constraint), RGB values must remain in [0,
    255] range, and only black-box probability labels are accessible (no gradients or network internals).
  objective: Maximize the probability of a target class (targeted attack) or minimize the probability
    of the true class (non-targeted attack) through single-pixel modification.
  regime: Black-box adversarial attack regime with strict one-pixel constraint, operating on both small
    (32×32 CIFAR-10) and large (227×227 ImageNet) images.
  invariants: The perturbation vector maintains exactly one non-zero element throughout optimization,
    and the modified image remains within valid RGB bounds [0, 255].
failed_attempts:
- approach: Gradient-based attacks like Fast Gradient Sign Method
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Gradient-based attacks require differentiable networks and full access to internal gradients,
    which is unrealistic in black-box scenarios and impossible for non-differentiable architectures.
  span: s:011
- approach: Greedy perturbation search methods
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Greedy methods assume linear decision boundaries and modify many pixels simultaneously,
    making perturbations perceptible and failing under the strict one-pixel constraint.
  span: s:011
- approach: Semi-black-box attacks using one-pixel as starting point
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Prior work used one-pixel modification merely as a starting point for semi-black-box
    attacks requiring approximately 30 pixel modifications, without systematic evaluation or quantitative
    results for the strict one-pixel case.
  span: s:013
operator_interface:
  requires:
  - A black-box target system exposing only probabilistic or scalar fitness labels (no gradient or internal-structure
    access)
  - A low-dimensional constrained search space where each candidate solution encodes a sparse perturbation
    tuple (position + magnitude)
  - A population-based stochastic optimizer capable of operating without differentiability assumptions
  produces:
  - A single-element sparse perturbation that flips the target system's output classification with quantified
    success probability
  - A fitness landscape characterization revealing which input directions are axis-parallel vulnerable
  conflicts_with:
  - Systems where no single-element perturbation can reach any alternative output (robustness along all
    axis-parallel directions)
  - Search spaces where the constrained dimensionality is too high for the population size to maintain
    diversity within the iteration budget
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'A population-based stochastic meta-heuristic optimizer searches a highly constrained
    low-dimensional parameter space by evolving candidate solutions through mutation, crossover, and parent-child
    fitness comparison, requiring only black-box scalar fitness labels rather than gradient information.

    '
  before_state: 'A deterministic target system with a high-dimensional input space subject to a strict
    sparsity constraint (exactly one element may be perturbed), where the decision boundary is non-convex
    and non-differentiable from the attacker''s perspective.

    '
  obstacle: 'The strict sparsity constraint creates a highly non-convex, discontinuous search landscape
    where gradient-based methods fail (no differentiable path) and greedy or coordinate-wise methods become
    trapped in local minima, making the optimal single-element perturbation intractable to find via deterministic
    search.

    '
  transformation: 'Encode each candidate solution as a tuple of (position indices, magnitude values) for
    the sparse perturbation; initialize a diverse population; iteratively generate offspring via DE mutation
    and crossover operators; evaluate offspring fitness using only black-box probability labels; retain
    parents that dominate offspring; apply early stopping on a fitness threshold.

    '
  invariant_exploited: 'The target system''s decision boundary contains axis-parallel directions along
    which a single-element perturbation suffices to cross the boundary; DE''s diversity-preserving population
    mechanism avoids premature convergence to local minima in the discontinuous constrained landscape.

    '
  cost_paid: 'O(population_size × iterations) black-box queries per attacked instance (e.g., 400 × 100
    = 40,000 evaluations); no gradient computation; success is probabilistic and instance-dependent, with
    some inputs having no valid single-element perturbation.

    '
  preconditions:
  - Black-box access to the target system's probabilistic output labels (no internal gradient or architecture
    knowledge required)
  - The search space dimensionality (position + magnitude parameters) is low enough for population-based
    search to maintain diversity within the iteration budget
  - The target system's decision boundary is not fully robust along all axis-parallel single-element directions
  failure_modes:
  - The target system is robust along all axis-parallel directions, meaning no single-element perturbation
    can flip any classification
  - The constrained search space is too high-dimensional relative to the population size, causing premature
    convergence or failure to locate the vulnerable direction
  - Increasing the sparsity constraint to multiple elements dramatically increases success rates, indicating
    the single-element constraint is near a sharp feasibility boundary
sources:
- id: ARXIV-1710.08864
  title: One Pixel Attack for Fooling Deep Neural Networks
  url: https://doi.org/10.1109/tevc.2019.2890858
solves:
- P-one-pixel-attack-for-fooling-deep-neural-networks
uses:
- population-based-stochastic-search
- black-box-fitness-evaluation
- constrained-parameter-encoding
breaks_obstacle:
- gradient-requires-differentiability
- greedy-search-local-minima-under-sparse-constraint
- perceptible-perturbation-under-sparsity-constraint
depends_on: []
combines_with:
- W2095705004
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 52.91
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A single pixel modification, optimized via differential evolution, can fool deep neural networks into misclassifying natural images with 67.97% success on Kaggle CIFAR-10 and 16.04% on ImageNet [s:002].
- **The Trick:** Encode the one-pixel perturbation (x-y coordinates and RGB values) as a candidate solution in a differential evolution optimizer, requiring only black-box probability labels rather than gradients or network internals [s:024][s:023].
- **Counterfactual:** Without differential evolution's diversity-preserving population search, the strict one-pixel constraint would trap gradient-based or greedy methods in local minima, making the attack intractable [s:022].

## 1. What Was the Problem?
Deep neural networks are vulnerable to small additive perturbations that cause misclassification, but prior attacks modified many pixels, producing visible noise artifacts detectable by human eyes or image processing defenses [s:004][s:010]. The challenge was to find whether an extremely limited scenario—modifying only a single pixel—could still fool DNNs, which would represent a fundamentally different and potentially more stealthy attack vector [s:002]. This required solving a constrained optimization problem: identifying which single pixel to modify and by how much, using only black-box access to the classifier's probability outputs [s:005][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Gradient-based attacks like Fast Gradient Sign Method require differentiable networks and full access to internal gradients, which is unrealistic in black-box scenarios and impossible for non-differentiable architectures [s:011][s:023]. Greedy perturbation search methods assume linear decision boundaries and modify many pixels simultaneously, making perturbations perceptible [s:011][s:010]. The only prior work mentioning one-pixel modification used it merely as a starting point for semi-black-box attacks requiring ~30 pixel modifications, without systematic evaluation or quantitative results [s:013]. The strict one-pixel constraint creates a highly non-convex, low-dimensional search space where gradient methods fail and greedy approaches get stuck [s:022].

## 3. What Solution Worked
Differential evolution—a population-based meta-heuristic optimizer—was used to search the one-pixel perturbation space [s:020][s:024]. Each candidate solution encodes a tuple of (x-y coordinates, RGB values) for one pixel, with an initial population of 400 candidates evolving over 100 iterations [s:024][s:025]. DE's diversity-preserving mechanisms and parent-child comparison avoid local minima better than gradient descent, while requiring only probability labels (black-box feedback) rather than gradients or network structure [s:022][s:023]. Early stopping triggers when the target class probability exceeds 90% (targeted attacks) or true class drops below 5% (non-targeted attacks) [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Encode perturbation as candidate solution:** Each candidate holds x-y coordinates and RGB values for one pixel, initialized with uniform distributions for coordinates and Gaussian distributions for RGB values [s:024][s:025].
2. **Generate children via DE formula:** At each iteration, produce 400 new candidates using differential evolution's mutation and crossover operators with scale parameter F=0.5 [s:024][s:025].
3. **Evaluate fitness using probability labels:** Compare children to parents; survivors are those with higher probability of the target class (targeted) or lower probability of true class (non-targeted) [s:025][s:031].
4. **Iterate with early stopping:** Run up to 100 iterations, stopping early when target class probability exceeds 90% or true class drops below 5% [s:025].
5. **Check success:** Compare the highest non-true class probability to the true class probability; if the target class is highest, the attack succeeded [s:025].

## 5. Concrete Walkthrough / Core Equation
Consider a 3-pixel image (toy example) where we want to find which pixel to modify to change classification from class A to class B. The perturbation vector is e(x) = (e₁, e₂, e₃) with exactly one non-zero element [s:016]. For pixel 1 modification, e(x) = (δ, 0, 0) where δ is the RGB change. The fitness function evaluates f_B(x + e(x)) using only the classifier's probability output [s:025]. Differential evolution searches over δ ∈ [-255, 255] for each pixel position, comparing 400 candidates per iteration [s:024].

```python
# [d:toy_check]
import numpy as np

# Toy 3-pixel image with one-pixel perturbation
original_image = np.array([128, 64, 192])  # RGB values for 3 pixels
perturbation = np.array([45, 0, 0])  # Only pixel 1 modified by +45

# Verify exactly one pixel modified (L1 norm constraint)
assert np.count_nonzero(perturbation) == 1, "Must modify exactly one pixel"

# Verify perturbation magnitude within valid RGB range
modified_image = original_image + perturbation
assert np.all(modified_image >= 0) and np.all(modified_image <= 255), "RGB values must be in [0, 255]"

# Verify the perturbation vector has exactly one non-zero dimension
assert np.sum(perturbation != 0) == 1, "One-pixel attack modifies exactly one dimension"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The attack achieves 67.97% success on Kaggle CIFAR-10 (AllConv, NiN, VGG16 networks) and 16.04% on ImageNet with BVLC AlexNet, with average confidence of 74.03% and 22.91% respectively [s:002][s:034]. Success rates vary by network: AllConv 68.71%, NiN 71.66%, VGG16 63.53% on Kaggle CIFAR-10 [s:006]. The attack generalizes to larger images (227×227 for ImageNet vs 32×32 for CIFAR-10) despite a 50× larger search space [s:034]. However, some images cannot be perturbed to any other class with one pixel, indicating robustness along axis-parallel directions [s:040]. The attack breaks down when increasing to three or five pixels, as success rates and reachable target classes increase significantly [s:038][s:040]. Certain class pairs (e.g., cat→dog) are more vulnerable than others (cat→automobile), revealing shared vulnerability directions within classes [s:040].
