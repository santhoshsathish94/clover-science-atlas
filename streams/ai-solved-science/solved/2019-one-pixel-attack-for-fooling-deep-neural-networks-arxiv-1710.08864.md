---
schema_version: '2.1'
id: ARXIV-1710.08864
kind: solved_problem
title: One Pixel Attack for Fooling Deep Neural Networks
year: 2019
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d68f4605eb8e315cbc9913fb9bc100c9c7bf3ca4b4aacbf97aebb171919b2d60
one_sentence_insight: A single pixel modification, optimized via differential evolution,
  can fool deep neural networks into misclassification with 67.97% success on CIFAR-10
  and 16.04% on ImageNet.
the_trick: Encode the one-pixel perturbation as a 5-element tuple (x-coordinate, y-coordinate,
  RGB values) and evolve a population of 400 candidate solutions using differential
  evolution, which requires only black-box probability labels without gradients or
  architecture knowledge. DE's diversity-preserving mutation and crossover mechanisms
  navigate the highly constrained search space by combining random parent differences,
  avoiding the local-minima traps that defeat gradient-based or greedy methods.
counterfactual: Without DE's population-based diversity preservation, gradient-based
  or greedy search methods would fail because the strict one-pixel constraint makes
  the problem non-differentiable and extremely constrained, trapping local optimizers
  in local minima. Prior work that mentioned one-pixel modification never systematically
  measured its effectiveness, leaving the vulnerability unquantified.
enabling_conditions:
- Black-box access to network probability labels (no gradients or architecture knowledge
  required)
- Differential evolution's population-based search with diversity-preserving mutation
  (scale parameter F=0.5)
- Low-dimensional encoding of perturbation as a 5-element tuple (x, y, R, G, B)
- Early stopping criterion based on confidence thresholds (90% target class or 5%
  true class)
problem_structure:
  objects: A digital image represented as a 2D grid of RGB pixel values (e.g., 32×32
    for CIFAR-10, 227×227 for ImageNet) and a deep neural network classifier mapping
    images to class probability distributions.
  unknown: The optimal single-pixel location (x, y coordinates) and replacement RGB
    value that maximally increases the probability of a target class (or minimizes
    the true class probability).
  constraints: Exactly one pixel may be modified per image; the perturbation is non-differentiable
    with respect to pixel location; only black-box probability labels are available
    as feedback; no access to gradients or internal network architecture.
  objective: Maximize the target class probability (targeted attack) or minimize the
    true class probability (non-targeted attack) by finding the best single-pixel
    modification.
  regime: Extreme low-dimensional attack regime (5 degrees of freedom) operating on
    high-dimensional input spaces (3,072 dimensions for CIFAR-10, 154,818 for ImageNet),
    in a black-box adversarial setting.
  invariants: The number of modified pixels is fixed at exactly one; the search space
    dimensionality is fixed at 5 (x, y, R, G, B); the network architecture and parameters
    remain unchanged during the attack.
failed_attempts:
- approach: Gradient-based methods (fast gradient sign algorithm, Jacobian saliency
    maps)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: These methods require differentiable networks and internal model
    information, but the one-pixel constraint makes the problem non-differentiable
    and extremely constrained, causing gradient descent to get trapped in local minima.
  span: s:011
- approach: Multi-pixel perturbation attacks modifying many pixels with small noise
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Prior attacks modified many pixels with small perturbations covering
    about 4% of total pixels, creating detectable noise patterns visible to human
    eyes or image processing defenses, failing to demonstrate vulnerability under
    extreme pixel constraints.
  span: s:010
- approach: Greedy search algorithms for pixel selection
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Greedy search algorithms get trapped in local minima on the highly
    constrained one-pixel search space, unable to escape suboptimal pixel-location
    and color combinations.
  span: s:022
- approach: Narodytska et al. one-pixel mention without systematic evaluation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior work by Narodytska et al. mentioned one-pixel modification
    only as a starting point but never systematically measured its effectiveness or
    obtained quantitative success rates, leaving the vulnerability unquantified.
  span: s:013
operator_interface:
  requires:
  - A black-box target system that accepts a single low-dimensional perturbation vector
    and returns scalar fitness (probability/confidence) labels
  - A continuous encoding of the perturbation (position + value) into a fixed-length
    real-valued vector
  - A bounded search space with known dimensionality for population initialization
  produces:
  - A single-element perturbation (position + value) that maximally reduces target-system
    confidence in the true label, found without gradient access
  - A population of evolved candidate solutions representing locally optimal perturbation
    directions
  conflicts_with:
  - Target systems that enforce strict input quantization incompatible with continuous
    DE encoding
  - Search spaces where the fitness landscape is fully flat (no gradient signal for
    any single-element perturbation)
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'Encode a minimal-dimensional perturbation as a continuous candidate
    vector, then evolve a population of candidates via mutation-difference-survival
    dynamics using only black-box scalar fitness feedback, to find a single-element
    input modification that maximally degrades a target system''s confidence.

    '
  before_state: 'A target system (classifier, detector, or decision function) that
    accepts high-dimensional inputs and produces confidence scores, with no accessible
    internal gradients or architecture information, and with a constraint that only
    one element of the input may be modified.

    '
  obstacle: 'The extreme sparsity constraint (single-element modification) renders
    the search space non-differentiable and highly multimodal, causing gradient-based
    or greedy methods to become trapped in local minima; additionally, black-box access
    eliminates gradient signals entirely.

    '
  transformation: 'Represent each candidate perturbation as a 5-dimensional continuous
    vector (2 position coordinates + 3 value channels). Initialize a population of
    N candidates uniformly over the position domain and normally over the value domain.
    At each generation, produce offspring via DE/best mutation v_i = x_r1 + F*(x_r2
    - x_r3), evaluate offspring fitness via black-box probability queries, and retain
    offspring only if fitness improves over the parent. Iterate for T generations
    with early stopping on a confidence threshold.

    '
  invariant_exploited: 'The diversity-preserving mechanism of differential evolution
    (random difference vectors between population members) provides implicit exploration
    of the combinatorial pixel-selection subproblem through continuous relaxation,
    allowing the population to simultaneously explore multiple discrete positions
    without explicit combinatorial enumeration.

    '
  cost_paid: 'O(N × T) black-box queries to the target system (e.g., 400 × 100 = 40,000
    queries), plus the approximation gap from continuous relaxation of a discrete
    position choice — the evolved continuous coordinates must be rounded to valid
    discrete positions, potentially degrading the optimal solution found.

    '
  preconditions:
  - Target system must accept perturbed inputs and return scalar confidence or probability
    labels (black-box query access)
  - Perturbation dimensionality must be low enough that the continuous encoding remains
    a meaningful proxy for the discrete search space
  - The target system's decision boundary must have at least one direction reachable
    by a single-element perturbation (i.e., the system is not trivially robust to
    single-element changes)
  failure_modes:
  - On high-resolution inputs (e.g., 227×227), the search space grows quadratically,
    reducing success rate to ~16% as the single pixel's influence on the output diminishes
    relative to total input dimensionality
  - For class pairs with large semantic distance (e.g., cat → automobile), no single-pixel
    perturbation exists that crosses the decision boundary, making the attack fundamentally
    impossible regardless of search quality
  - If the target system enforces input normalization or quantization that clips the
    evolved continuous values, the effective perturbation may differ from what was
    optimized, degrading fitness
sources:
- id: ARXIV-1710.08864
  title: One Pixel Attack for Fooling Deep Neural Networks
  url: https://doi.org/10.1109/tevc.2019.2890858
solves:
- P-one-pixel-attack-for-fooling-deep-neural-networks
uses:
- differential_evolution_population_search
- black_box_fitness_evaluation_via_probability_labels
- candidate_solution_encoding_as_continuous_vector
- diversity_preserving_survival_selection
breaks_obstacle:
- gradient_dependence_of_adversarial_attack
- local_minima_trapping_under_extreme_input_constraints
- non_differentiable_search_space_from_discrete_pixel_selection
depends_on: []
combines_with:
- ARXIV-2403.18607
provenance:
  memory_snapshot_sha: a10cfd255301
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.31
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A single pixel modification, optimized via differential evolution, can fool deep neural networks into misclassification with 67.97% success on Kaggle CIFAR-10 and 16.04% on ImageNet, proving that DNNs are vulnerable even to extreme low-dimensional attacks [s:002].
- **The Trick:** Encode the one-pixel perturbation (x-y coordinates + RGB value) as a candidate solution in a differential evolution population, evolving it using only black-box probability labels without requiring gradients or network architecture knowledge [s:024].
- **Counterfactual:** Without DE's diversity-preserving mechanisms, gradient-based or greedy methods would fail on this strict one-pixel constraint, as they are more prone to local minima in the highly constrained search space [s:022].

## 1. What Was the Problem?

Deep neural networks are vulnerable to adversarial perturbations, but prior attacks modified many pixels, creating visible noise that could be detected by human eyes or image processing defenses [s:004]. The problem was to determine whether DNNs remain vulnerable under an extremely limited scenario: modifying only one pixel while achieving successful misclassification [s:002]. This extreme constraint required finding both which pixel to modify and what RGB value to assign, creating a highly constrained optimization problem in a high-dimensional input space [s:016]. The attack needed to work in a black-box setting where only probability labels are available, without access to gradients or network architecture [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous adversarial attacks relied on gradient-based methods like fast gradient sign algorithm or Jacobian saliency maps, which require differentiable networks and internal model information [s:011]. These approaches modified many pixels with small perturbations, creating detectable noise patterns covering about 4% of total pixels [s:010]. The one-pixel constraint made the problem non-differentiable and extremely constrained, causing gradient descent and greedy search algorithms to get trapped in local minima [s:022]. Prior work by Narodytska et al. mentioned one-pixel modification only as a starting point but never systematically measured its effectiveness or obtained quantitative results [s:013].

## 3. What Solution Worked

Differential evolution solved the problem by treating the one-pixel perturbation as a 5-element tuple (x-coordinate, y-coordinate, RGB values) and evolving a population of 400 candidate solutions over 100 iterations [s:024]. DE's population-based search with diversity preservation mechanisms efficiently navigates the constrained search space without requiring gradient information [s:020]. The method requires only black-box feedback through probability labels, making it applicable to non-differentiable networks and realistic attack scenarios where internal model information is unavailable [s:023]. Early stopping triggers when target class probability exceeds 90% for targeted attacks or true class drops below 5% for non-targeted attacks [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Encode perturbation as candidate solution:** Each candidate represents one pixel modification with x-y coordinates and RGB values, initialized using uniform distributions U(1,32) for CIFAR-10 and U(1,227) for ImageNet, with RGB values from Gaussian N(μ=128, σ=127) [s:025].
2. **Generate children via DE formula:** At each iteration, produce 400 new candidate solutions using differential evolution with scale parameter F=0.5, combining parent vectors with random differences [s:025].
3. **Evaluate using probability labels only:** Query the target network for class probabilities, using target class probability for targeted attacks or true class probability for non-targeted attacks [s:025].
4. **Survival selection:** Compare each child with its corresponding parent; the child survives only if it achieves higher fitness (better probability label), maintaining population diversity while improving solutions [s:025].
5. **Iterate with early stopping:** Continue for maximum 100 iterations, stopping early when target class exceeds 90% confidence (targeted) or true class drops below 5% (non-targeted) [s:025].
6. **Achieve high success rates:** On Kaggle CIFAR-10, achieve 68.71%, 71.66%, and 63.53% success rates on AllConv, NiN, and VGG16 networks respectively, with each image perturbable to 1.8, 2.1, and 1.5 other classes on average [s:006].
7. **Generalize to ImageNet:** On ImageNet with 227×227 resolution (50 times larger than CIFAR-10), achieve 16.04% success rate with 22.91% confidence on BVLC AlexNet, breaking confidence to nearly uniform soft label distribution [s:034].

## 5. Concrete Walkthrough / Core Equation

Consider a 3-pixel image where we want to find the optimal one-pixel perturbation using differential evolution. The candidate solution encodes which pixel to modify and its RGB value. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# DE mutation formula from paper: v_i = x_r1 + F * (x_r2 - x_r3)
# Three parent candidate solutions (each encodes one pixel: x, y, R, G, B)
x_r1 = np.array([0, 0, 150, 80, 120])   # parent 1: pixel (0,0), RGB (150,80,120)
x_r2 = np.array([1, 0, 180, 60, 90])    # parent 2: pixel (1,0), RGB (180,60,90)
x_r3 = np.array([2, 0, 100, 100, 100])  # parent 3: pixel (2,0), RGB (100,100,100)

F = 0.5  # scale parameter from paper [s:025]

# Compute DE mutation: v_i = x_r1 + F * (x_r2 - x_r3)
diff = x_r2 - x_r3  # = [-1, 0, 80, -40, -10]
scaled_diff = F * diff  # = [-0.5, 0, 40, -20, -5]
v_i = x_r1 + scaled_diff  # = [-0.5, 0, 190, 60, 115]

# Verify each component matches manual calculation
assert np.isclose(v_i[0], -0.5), f"x-coord wrong: {v_i[0]} != -0.5"
assert np.isclose(v_i[1], 0.0), f"y-coord wrong: {v_i[1]} != 0.0"
assert np.isclose(v_i[2], 190.0), f"R channel wrong: {v_i[2]} != 190.0"
assert np.isclose(v_i[3], 60.0), f"G channel wrong: {v_i[3]} != 60.0"
assert np.isclose(v_i[4], 115.0), f"B channel wrong: {v_i[4]} != 115.0"
```

## 6. Verification & Where It Breaks

The attack achieves 67.97% success on Kaggle CIFAR-10 and 16.04% on ImageNet, with confidence values of 74.03% and 22.91% respectively [s:002]. On CIFAR-10, increasing to three and five pixels raises confidence to 79.39% and 77.09%, showing the attack scales with more degrees of freedom [s:033]. The method works across different network architectures (AllConv, NiN, VGG16, AlexNet), demonstrating architecture-agnostic vulnerability [s:035]. However, the attack breaks down on certain class pairs: for example, cat images (class 3) can easily be perturbed to dog (class 5) but hardly reach automobile (class 1), indicating shared vulnerable directions within classes [s:040]. Some classes like ship show asymmetric vulnerability—easy to craft adversarial images from them but hard to craft to them, suggesting boundary shape and proximity to natural images determine robustness [s:041]. The low confidence on ImageNet (22.91%) indicates the attack breaks confidence to nearly uniform distribution rather than achieving high-confidence misclassification, which would require different fitness functions [s:034].
