---
schema_version: '2.1'
id: ARXIV-2207.07605
kind: solved_problem
title: Algorithms to estimate Shapley value feature attributions
year: 2023
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6b4183aef33fc8067ee8fc2dd61ae5d65226046005021fbeed92de76bde796a4
raw_observation:
  what_was_getting_in_the_way: 'Shapley value feature attributions suffer from two intertwined sources
    of complexity: deciding how to remove absent features from a model input, and computing the exponentially
    many coalition values needed to average marginal contributions [s:002].'
  what_changed: The authors disentangled these two factors—feature removal approach and tractable estimation
    strategy—into an orthogonal taxonomy that maps 24 distinct algorithms onto a clear grid [s:002][s:009].
  what_moved: The field gained a unified lens showing that model-agnostic approximations (semivalue, random-order,
    multilinear extension, least-squares) and model-specific closed forms (linear, tree, deep) each make
    different, now-explicit assumptions about feature removal [s:006][s:040].
one_sentence_insight: Shapley value complexity is not one problem but two independent axes—how you define
  the coalitional game and how you approximate its exponential computation.
the_trick: By separating the coalitional game definition (baseline, marginal, conditional) from the estimation
  strategy (model-agnostic vs. model-specific), each of the 24 algorithms becomes a unique coordinate
  in a two-dimensional design space rather than an isolated method [s:009][s:040]. This decomposition
  reveals that algorithms previously thought to differ fundamentally often share the same removal strategy
  but use different approximations, or vice versa.
counterfactual: Without this decomposition, practitioners cannot tell whether two algorithms differ because
  of a different game definition or a different approximation, leading to misuse and conflation of fundamentally
  different explanations [s:008].
enabling_conditions:
- A well-defined set of feature removal strategies (baseline, marginal, conditional) that exhaust the
  space of how absent features can be handled
- A characterization of model-agnostic estimation strategies (semivalue, random-order, multilinear extension,
  least-squares) tied to equivalent formulations of the Shapley value
- Identification of model-specific structural assumptions (linearity, tree structure, deep architecture)
  that enable closed-form or fast computation
problem_structure:
  objects: 'A trained ML model f: ℝ^d → ℝ, a set of d features, an explicand x^e ∈ ℝ^d (the instance to
    explain), and a coalitional game v: 2^{[d]} → ℝ mapping feature subsets to model outputs.'
  unknown: The attribution vector φ ∈ ℝ^d assigning each feature its Shapley value—the average marginal
    contribution across all possible feature orderings or coalition structures.
  constraints: Exact Shapley computation requires evaluating 2^d coalition values, which is exponential
    in the number of features. Feature removal must respect the data distribution or a chosen baseline,
    and correlated features introduce dependencies that complicate the coalitional game definition.
  objective: Compute or approximate φ_i for each feature i such that the attributions satisfy the Shapley
    axioms (efficiency, symmetry, dummy, additivity) relative to the chosen coalitional game.
  regime: Local explanation regime for individual predictions in models with d features, where d is typically
    large enough that exact enumeration is infeasible but small enough that sampling or structural shortcuts
    are meaningful.
  invariants: All Shapley value variants satisfy the same four axioms (efficiency, symmetry, dummy, additivity)
    relative to their respective coalitional games, though the interpretation of what the attributions
    mean differs across removal strategies.
failed_attempts:
- approach: Baseline Shapley values with a single fixed reference sample
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Baseline Shapley values require choosing a single baseline sample, but the meaning of
    zero or any fixed value is often arbitrary—e.g., encoding gender as 0 vs. 1 flips the attribution
    sign for an identical model [s:029].
  span: s:029
- approach: Marginal Shapley values ignoring feature dependencies
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Marginal Shapley values ignore feature dependencies (assuming a flat causal graph), which
    means they perturb data off-manifold and may produce unrealistic model inputs that do not reflect
    true feature interactions [s:025][s:035].
  span: s:025
- approach: Conditional Shapley values requiring conditional expectation estimation
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Conditional Shapley values require estimating conditional expectations p(x_S̄ | x^e_S)
    that are computationally challenging for correlated features, making the approach expensive and often
    intractable in practice [s:025][s:026].
  span: s:025
- approach: Model-agnostic estimation methods applied without structural assumptions
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Model-agnostic approaches are flexible but stochastic, requiring sampling over exponentially
    many coalitions, while model-specific approaches are faster but rely on restrictive assumptions (linearity,
    tree structure, or specific deep architectures) that do not hold for arbitrary models [s:006].
  span: s:006
- approach: Conflating feature removal choice with estimation strategy in algorithm design
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The choice of feature removal and the choice of estimation strategy were conflated in
    prior work, making it impossible to compare algorithms on equal footing or identify which design decisions
    drive performance differences [s:002][s:008].
  span: s:008
operator_interface:
  requires:
  - A set of d interchangeable contributors whose joint output is a scalar or vector-valued function
  - A well-defined mechanism to substitute or remove any subset of contributors (coalition definition)
  - A tractable or approximable evaluation oracle for arbitrary coalition configurations
  produces:
  - A unique attribution vector φ ∈ ℝ^d satisfying efficiency, symmetry, dummy, and additivity axioms
    relative to the chosen coalitional game
  - A taxonomy coordinate (removal-axis, estimation-axis) placing any Shapley variant in a two-dimensional
    design space
  conflicts_with:
  - When the coalitional game definition is ambiguous (e.g., arbitrary encoding of absent-feature values),
    attributions flip sign or become meaningless
  - When contributors are strongly correlated and conditional expectations are intractable, estimation
    variance explodes
  - When model-specific closed forms are used, structural assumptions (linearity, tree, specific architecture)
    must hold exactly
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Decompose a conflated attribution problem into two orthogonal axes—coalitional game
    definition (how absent contributors are handled) and estimation strategy (how exponential coalition
    enumeration is approximated)—mapping each algorithm to a unique coordinate in a two-dimensional design
    space.

    '
  before_state: 'A set of d contributors whose joint function output must be fairly allocated, with an
    exponentially large space of coalitional subsets, and no principled way to compare distinct attribution
    algorithms because their game definitions and estimation strategies are conflated.

    '
  obstacle: 'Two sources of complexity—defining what "absent" means for a contributor and computing exponentially
    many coalition values—are entangled, making it impossible to determine whether two algorithms differ
    because of a different game definition or a different approximation strategy.

    '
  transformation: 'Separate the coalitional game definition (baseline: fixed substitute; marginal: sample
    from unconditional distribution; conditional: sample from conditional distribution) from the estimation
    strategy (model-agnostic: sampling, semivalue, multilinear extension, least-squares; model-specific:
    closed-form exploiting linearity, tree structure, or architecture), yielding a 2D taxonomy where each
    algorithm occupies a unique (removal, estimation) coordinate.

    '
  invariant_exploited: 'The Shapley axioms (efficiency, symmetry, dummy, additivity) are satisfied by
    all variants relative to their respective coalitional games, so the axiomatic guarantee is invariant
    to the choice of removal strategy and estimation method—the two axes are genuinely orthogonal.

    '
  cost_paid: 'Conditional removal requires estimating conditional distributions (computationally expensive
    for correlated contributors); model-specific estimation requires structural assumptions that may not
    hold; model-agnostic estimation is stochastic and requires many samples; baseline removal with arbitrary
    encoding can flip attribution signs.

    '
  preconditions:
  - Contributors must be interchangeable players in a well-defined coalitional game
  - A coalition evaluation oracle must exist (exact or approximable) for any subset of contributors
  - The removal strategy must be chosen before estimation, and the two choices must be made independently
  failure_modes:
  - When the coalitional game definition is arbitrary (e.g., encoding a binary feature as 0 vs. 1), attributions
    are sign-flipped and meaningless
  - When contributors are strongly correlated and conditional expectations are intractable, conditional
    Shapley estimation variance explodes
  - When model-specific closed forms are applied to models violating their structural assumptions (e.g.,
    TreeSHAP on a non-tree model), results are incorrect
  - When marginal removal perturbs inputs off-manifold, model evaluations may be unrealistic and attributions
    misleading
sources:
- id: ARXIV-2207.07605
  title: Algorithms to estimate Shapley value feature attributions
  url: https://doi.org/10.1038/s42256-023-00657-x
solves:
- P-algorithms-to-estimate-shapley-value-feature-attribution
uses:
- exhaustive-single-feature-evaluation
breaks_obstacle:
- complexity-necessity-assumption
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 19449664030f
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 58.04
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Shapley value feature attributions suffer from two intertwined sources of complexity: deciding how to remove absent features from a model input, and computing the exponentially many coalition values needed to average marginal contributions [s:002].
- **What Changed:** The authors disentangled these two factors—feature removal approach and tractable estimation strategy—into an orthogonal taxonomy that maps 24 distinct algorithms onto a clear grid [s:002][s:009].
- **What Moved:** The field gained a unified lens showing that model-agnostic approximations (semivalue, random-order, multilinear extension, least-squares) and model-specific closed forms (linear, tree, deep) each make different, now-explicit assumptions about feature removal [s:006][s:040].
- **One-Sentence Insight:** Shapley value complexity is not one problem but two independent axes—how you define the coalitional game and how you approximate its exponential computation [s:002].
- **The Trick:** By separating the coalitional game definition (baseline, marginal, conditional) from the estimation strategy (model-agnostic vs. model-specific), each of the 24 algorithms becomes a unique coordinate in a two-dimensional design space rather than an isolated method [s:009][s:040].
- **Counterfactual:** Without this decomposition, practitioners cannot tell whether two algorithms differ because of a different game definition or a different approximation, leading to misuse and conflation of fundamentally different explanations [s:008].

## 1. What Was the Problem?

Machine learning models are increasingly opaque, creating demand for local feature attribution methods that explain individual predictions via an attribution vector φ ∈ ℝ^d [s:003][s:004]. Shapley values offer a unique, axiomatic solution for allocating credit among features in a coalitional game, but applying them to ML models introduces two hard problems [s:005][s:016]. First, ML models are not coalitional games by default—you must define what "absent" means for a feature, which requires choosing how to remove or replace it [s:017][s:018]. Second, exact Shapley value computation is exponential in the number of features, making brute-force enumeration infeasible for any realistic model [s:006]. The abundance of algorithms addressing these challenges—24 distinct methods—has made the literature difficult to navigate, leading to misuse especially given the popularity of Shapley explanations [s:008][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck is that the choice of feature removal and the choice of estimation strategy were conflated in prior work, making it impossible to compare algorithms on equal footing [s:002][s:008]. For feature removal, baseline Shapley values require choosing a single baseline sample, but the meaning of zero or any fixed value is often arbitrary—e.g., encoding gender as 0 vs. 1 flips the attribution sign for an identical model [s:029]. Marginal Shapley values ignore feature dependencies (assuming a flat causal graph), while conditional Shapley values require estimating conditional expectations that are computationally challenging [s:025][s:026]. For estimation, model-agnostic approaches are flexible but stochastic, while model-specific approaches are faster but rely on restrictive assumptions (linearity, tree structure, or specific deep architectures) [s:006]. No prior framework systematically mapped which removal approach each algorithm uses or what assumptions its estimation strategy requires [s:009].

## 3. What Solution Worked

The authors provide a comprehensive taxonomy decomposing Shapley value algorithms along two axes: (1) feature removal approach (baseline, marginal, conditional) and (2) estimation strategy (model-agnostic vs. model-specific) [s:002][s:040]. For model-agnostic estimation, they characterize four strategies—semivalue, random-order value, multilinear extension, and least-squares value—and tie them to equivalent characterizations of the Shapley value [s:006][s:040]. For model-specific estimation, they clarify the assumptions crucial to tractability for linear models (closed-form via coefficients), tree models (TreeSHAP), and deep models (DeepSHAP) [s:006]. Baseline Shapley values can be computed exactly since the coalitional game requires only a single model evaluation per coalition [s:042]. Marginal Shapley values are always estimated empirically by sampling from the data distribution, while conditional Shapley values require estimating conditional expectations [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the coalitional game:** Map each feature to a player; present features take the explicand value x^e_i, absent features are replaced according to a chosen strategy (baseline, marginal, or conditional) [s:018][s:022].
2. **Choose feature removal:** Baseline uses a fixed sample x^b; marginal samples from p(x_S̄); conditional samples from p(x_S̄ | x^e_S) [s:022][s:025][s:026].
3. **Marginal vs. conditional tradeoff:** Conditional Shapley values spread credit among correlated features (surfacing hidden dependencies), while marginal Shapley values describe the model's functional form by perturbing off-manifold [s:035].
4. **Select estimation strategy:** Model-agnostic methods (KernelSHAP, permutation sampling, multilinear extension) work for any model but are stochastic; model-specific methods (LinearSHAP, TreeSHAP, DeepSHAP) exploit structure for exact or fast computation [s:006][s:040].
5. **Compute Shapley values:** For baseline games, evaluate f(x^e_S, x^b_S̄) for each coalition and apply the Shapley formula exactly; for marginal/conditional games, estimate expectations via sampling or model-specific shortcuts [s:042][s:006].
6. **Validate via axioms:** All variants satisfy the same Shapley axioms (efficiency, symmetry, dummy, additivity) relative to their respective coalitional games, though interpretations differ [s:034][s:016].

## 5. Concrete Walkthrough / Core Equation

Consider a linear model f(x) = β₀ + β₁x₁ + β₂x₂ with explicand x^e = (3, 4) and baseline x^b = (0, 0). For baseline Shapley values, the coalitional game is v(S) = f(x^e_S, x^b_S̄). The Shapley value for feature 1 is the average marginal contribution over both orderings: φ₁ = ½[f(x₁^e, x₂^b) − f(x₁^b, x₂^b)] + ½[f(x₁^e, x₂^e) − f(x₁^b, x₂^e)]. For a linear model this simplifies to φ₁ = β₁x₁^e, which is the exact algebraic identity we verify below [d:toy_check].

```python
# [d:toy_check]
import numpy as np

beta = np.array([2.0, 3.0, 1.5])  # beta_0, beta_1, beta_2
x_e = np.array([3.0, 4.0])        # explicand
x_b = np.array([0.0, 0.0])        # baseline

def f(x):
    return beta[0] + beta[1]*x[0] + beta[2]*x[1]

# Shapley value for feature 1 via exact formula (2 permutations)
# Permutation 1: feature 1 enters first
phi1_perm1 = f(np.array([x_e[0], x_b[1]])) - f(np.array([x_b[0], x_b[1]]))
# Permutation 2: feature 1 enters second
phi1_perm2 = f(x_e) - f(np.array([x_b[0], x_e[1]]))

phi1 = 0.5 * phi1_perm1 + 0.5 * phi1_perm2

# For a linear model with zero baseline, Shapley value = beta_i * x_i^e
assert np.isclose(phi1, beta[1] * x_e[0]), "Shapley value identity failed"
```

## 6. Verification & Where It Breaks

The taxonomy is verified by mapping each of the 24 algorithms to a unique (removal, estimation) coordinate and confirming that no two algorithms occupy the same cell without being minor variations [s:040][s:009]. Baseline Shapley values are exact by construction since each coalition requires only one model evaluation [s:042]. However, the approach breaks down in several scenarios: (1) baseline Shapley values produce counterintuitive results when the baseline encoding is arbitrary (e.g., gender coded as 0 vs. 1) [s:029]; (2) conditional Shapley values are computationally expensive because estimating p(x_S̄ | x^e_S) is challenging for correlated features [s:025]; (3) marginal Shapley values perturb data off-manifold, which may produce unrealistic model inputs [s:035]; (4) model-specific methods require structural assumptions (linearity, tree structure) that do not hold for arbitrary models [s:006]. Causal Shapley values address correlated features but require prior knowledge of causal graphs, which is unknown in most applications [s:037].
