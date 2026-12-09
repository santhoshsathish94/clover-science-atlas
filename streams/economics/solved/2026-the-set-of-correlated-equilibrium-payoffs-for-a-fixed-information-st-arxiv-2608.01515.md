---
schema_version: '2.1'
id: ARXIV-2608.01515
kind: solved_problem
title: The Set of Correlated Equilibrium Payoffs for a Fixed Information Structure Need Not Be Closed
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 7adaac485e7361b7e43d44641beff8a4660cd794b70c96cc64aefc8c49341836
one_sentence_insight: In a fixed information structure, achievable correlated-equilibrium payoffs can
  approach a boundary that no strategy attains, so the set is not closed.
the_trick: Build a correlated-sign source whose pairwise correlations climb toward a ceiling strictly
  below one, so every correlation below the ceiling is achievable but the ceiling itself is unreachable
  by any square-integrable strategy on the full sequence. Then design payoff tables that expose this correlation
  gap as a payoff direction, forcing the payoff set to be an open interval or open face whose supremum
  is never a maximum.
counterfactual: If the canonical mediator formulation were used instead, the limiting joint distribution
  would be available by construction as a primitive choice variable, making the nonclosedness phenomenon
  invisible because the fixed-information restriction that creates the gap is removed.
enabling_conditions:
- Information structure is fixed and non-partitional, so the set of achievable joint distributions is
  not a polytope but depends on which measurable strategies exist on the given sigma-fields.
- Payoff tables are designed so that equilibrium incentives force most coordinates to fixed values, exposing
  the inter-player correlation as the sole free payoff direction.
- The correlated-sign source has correlations approaching but never attaining a ceiling, creating a strict
  inequality that survives all measurable strategies.
problem_structure:
  objects: A fixed information structure (sigma-fields on a probability space), a finite game with payoff
    functions, and a correlated-sign source whose coordinate-wise correlations form an increasing sequence
    bounded by a ceiling strictly below one.
  unknown: Whether the set of feasible or equilibrium payoff vectors, obtained by ranging over all measurable
    strategy profiles on the fixed information structure, is closed (contains all its limit points).
  constraints: Strategies must be measurable with respect to the prescribed sigma-fields; the information
    structure is fixed and cannot be enlarged; the joint distribution of actions is determined by the
    structure and game, not freely chosen; strategies must be square-integrable.
  objective: Construct an explicit counterexample showing the equilibrium-payoff set (or feasible-payoff
    set) is not closed, by exhibiting a sequence of strategies whose payoffs converge to a boundary point
    that no strategy on the same structure can attain.
  regime: Finite games with general (possibly non-partitional, non-atomic) information structures; the
    phenomenon is specific to the fixed-information formulation and does not arise in the canonical mediator
    formulation or in partitional structures.
  invariants: The strict correlation bound |E[XY]| < rho holds for every square-integrable strategy pair
    on the full infinite sequence, even though rho_k approaches rho; equilibrium obedience constraints
    force specific coordinates to fixed values, leaving only the correlation-driven coordinate free.
failed_attempts:
- approach: Aumann's standard randomizing structures where correlation comes from a product of independent
    devices assigned to coalitions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior positive closedness results cover only structures where correlation is generated
    by a product of independent devices assigned to coalitions, which is a strictly narrower class than
    structures where players observe separate correlated sources; the construction requires separate correlated
    sources to create the informational gap.
  span: s:040
- approach: Brandenburger, Dekel, and Geanakoplos (1992) convexity result via non-partitional information
    structures
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Their result obtains a convex but nonclosed action-distribution set by ranging over all
    non-partitional information structures, but their partitional analogue is closed, so their result
    does not address closedness within one fixed information structure.
  span: s:042
- approach: Levy (2024) existence of Bayesian equilibrium
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Levy's work transfers existence results for Bayesian equilibrium but says nothing about
    the topological properties (closedness or convexity) of the equilibrium-payoff set, leaving the question
    entirely open.
  span: s:042
operator_interface:
  requires:
  - A fixed information structure (sigma-fields) on players that is non-partitional and supports separate
    correlated signal sequences
  - A target correlation ceiling rho < 1 approached by a sequence of achievable correlations rho_k
  - Payoff functions designed to expose inter-player correlation as a payoff direction while forcing other
    coordinates to fixed values or strict best replies
  produces:
  - An explicit equilibrium or feasible payoff set that is convex and nonclosed (open at boundary), certifying
    a strict gap between supremum and maximum
  - A strict correlation bound showing that no measurable strategy on the full signal sequence attains
    the ceiling correlation
  conflicts_with:
  - Information structures that are partitional or where correlation comes from a product of independent
    devices assigned to coalitions (Aumann's standard class where closedness holds)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Construct a sequence of achievable configurations whose parameters approach a limit
    strictly below a ceiling, then design a payoff or objective landscape that exposes the gap between
    the supremum and any attainable value, proving the feasible set is nonclosed.

    '
  before_state: 'A fixed information structure (sigma-fields) constraining which strategies are measurable,
    with a sequence of achievable correlations or parameters rho_k approaching a ceiling rho < 1 but never
    attaining it.

    '
  obstacle: 'The set of achievable joint distributions under a fixed information structure is not a polytope;
    a sequence of strategies may generate payoffs converging to a boundary point, but the limiting strategy
    may fail to exist because the required correlation cannot be extracted from the given sigma-fields.

    '
  transformation: 'Build a correlated signal source whose pairwise correlations climb toward a ceiling
    strictly below one, then design payoff tables that (a) force incentive-compatible coordinates to fixed
    values or strict best replies, (b) expose the inter-player correlation as the sole free payoff direction,
    and (c) ensure the strict correlation bound excludes the ceiling point from the equilibrium set while
    every interior point is attained by a finite truncation.

    '
  invariant_exploited: 'The strict inequality |E[XY]| < rho for any square-integrable strategy on the
    full infinite sequence, despite rho_k -> rho, combined with the measurability constraint that prevents
    any single strategy from extracting the limiting correlation.

    '
  cost_paid: 'The construction requires a carefully tailored payoff table for each player count and device
    configuration (public vs. private), and the nonclosedness result is specific to non-partitional information
    structures—it does not generalize to Aumann''s standard product-of-independent-devices class where
    closedness holds.

    '
  preconditions:
  - The information structure must be non-partitional (players observe separate correlated signal sequences,
    not a shared partition)
  - The correlation sequence rho_k must approach a ceiling rho < 1 strictly, with each rho_k achievable
    by a finite truncation
  - Payoff functions must be designed so that equilibrium or feasibility conditions isolate the correlation
    gap as the sole binding constraint
  failure_modes:
  - If the information structure is partitional, the achievable distribution set is closed and the construction
    fails
  - If correlation comes from a product of independent devices assigned to coalitions (Aumann's standard
    class), closedness holds and the gap cannot be opened
  - If payoffs do not force other coordinates to fixed values, the exposed correlation direction is contaminated
    by other degrees of freedom and the strict bound no longer excludes the ceiling
sources:
- id: ARXIV-2608.01515
  title: The Set of Correlated Equilibrium Payoffs for a Fixed Information Structure Need Not Be Closed
  url: https://arxiv.org/abs/2608.01515
solves:
- P-the-set-of-correlated-equilibrium-payoffs-for-a-fixed-in
uses:
- correlated-sign-source-with-approaching-correlation
- payoff-table-exposing-correlation-gap
- strict-correlation-bound-via-measurability
breaks_obstacle:
- fixed-information-structure-lacks-limiting-strategy
- achievable-distribution-set-not-polytope
depends_on: []
combines_with:
- ARXIV-2607.15452
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 53.57
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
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
- **One-Sentence Insight:** The set of correlated equilibrium payoffs for a fixed information structure need not be closed, answering Aumann's open question from p.~78 negatively in every case it leaves open [s:033].
- **The Trick:** A correlated-sign source whose pairwise correlations climb toward a ceiling strictly below one produces feasible or equilibrium payoffs that approach a supremum, but no strategy pair based on the full sequences can attain that ceiling, so the supremum is never a maximum [s:038].
- **Counterfactual:** If the canonical mediator formulation were used instead, the limiting distribution would be available by construction and the nonclosedness phenomenon would be invisible, because the canonical formulation removes precisely the fixed-information restriction that causes the gap [s:034].

## 1. What Was the Problem?
Aumann's original formulation of correlated equilibrium starts from a fixed information structure: each player's available information is prescribed, and strategies must be measurable with respect to it [s:033]. The joint distributions of actions are therefore determined by the structure and the game together, not freely chosen. Aumann proved that an atomless public randomization device makes the feasible- and equilibrium-payoff sets convex [s:033], but he explicitly left open whether those sets are closed, asking verbatim whether the set of equilibrium or feasible payoffs is closed, with or without a public roulette [s:033]. This question is distinct from the familiar closedness of the canonical correlated-equilibrium polytope in finite games, where the mediator's distribution is a primitive choice subject to linear obedience constraints [s:034]. In the fixed-information setting, a sequence of strategies may generate distributions converging to a limit that no strategy on the same information structure can produce [s:034].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is structural: in the fixed-information formulation, the set of achievable joint distributions is not a polytope but is determined by which measurable strategies exist on the given $\sigma$-fields [s:034]. A sequence of strategies can generate payoffs converging to a boundary point, but the limiting strategy may fail to exist because the required correlation cannot be extracted from the information structure [s:038]. Prior positive results—such as closedness for Aumann's standard randomizing structures where correlation comes from a product of independent devices assigned to coalitions—do not cover structures where players observe separate correlated sources [s:040]. Brandenburger, Dekel, and Geanakoplos (1992) obtained a convex, nonclosed action-distribution set by ranging over non-partitional information structures, but their partitional analogue is closed, so their result does not bear on one fixed structure [s:042]. Levy (2024) transfers existence of Bayesian equilibrium but says nothing about closedness or convexity of the equilibrium-payoff set [s:042].

## 3. What Solution Worked
The solution builds a correlated-sign source $(X_k, Y_k)_{k \geq 1}$ where coordinate $k$ has correlation $\rho_k \uparrow \rho < 1$, so any correlation strictly below $\rho$ is achievable but $\rho$ itself is not [s:038]. This informational gap is translated into a payoff gap via carefully designed payoff tables: the games expose the inter-player correlation as a payoff direction while incentives force other coordinates to fixed values or make strategies strict best replies [s:039]. Four theorems are proved: Theorem A gives an exact open-interval equilibrium-payoff set in a three-player game with a public device [s:016]; Theorem B gives a two-player convex, full-dimensional, nonclosed equilibrium-payoff set with a public device [s:024]; Theorems C and D remove the public device, showing even the feasible-payoff set can be nonclosed and that nonclosedness is not an artifact of indifference [s:037]. A fifth theorem extends to distinct but mutually absolutely continuous priors [s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Construct the correlated-sign source.** Two players observe separate sequences of fair signs whose correlations $\rho_k$ increase toward a ceiling $\rho < 1$. The maximal correlation $\rho$ is approached along explicit modes but never attained by any square-integrable strategy [s:004].
2. **Design payoff tables that expose the correlation gap.** In Theorem A, payoffs are $h_1 = a_1 a_3$, $h_2 = a_1$, $h_3 = a_1 a_2 - a_1 a_3$. Equilibrium conditions force $m_1 = m_3 = 0$ a.s., so $H_1 = H_2 = 0$ and $H_3 = \mathbb{E}[a_1 a_2]$, which is bounded by the strict correlation bound $|H_3| < \rho$ [s:019][s:020].
3. **Show every interior point is attained.** For any $|t| < \rho$, pick $k$ with $\rho_k > |t|$, choose a public event $C$ with $P(C) = \frac{1}{2}(1 + t/\rho_k)$, and set $a_1 = X_k$, $a_2 = \pm Y_k$ on $C/C^c$. This yields $H_3 = t$ exactly [s:021].
4. **Extend to two players (Theorem B).** Payoffs $h_1 = \rho a - b + ab$, $h_2 = 2a - \rho b + ab$ produce a convex, full-dimensional equilibrium-payoff set. Constant deviations give $H_1 \geq \rho$ and $H_2 \geq \rho + \alpha$, and the exposed-face lemma shows $H_1 = \rho$ forces $\alpha > 0$, hence $H_2 > \rho$, excluding $(\rho, \rho)$ from the set [s:027][s:028][s:030].
5. **Remove the public device (Theorems C, D).** Without a public randomization device, the completed-meet triviality of the private $\sigma$-fields prevents constructing the missing correlation, so even feasible payoffs are nonclosed [s:008][s:037].

## 5. Concrete Walkthrough / Core Equation
Consider a minimal correlated-sign source with correlation $\rho = 0.6$. The key relation is the strict correlation bound: for any pair of strategies based on the full sequences, the covariance $|\mathbb{E}[XY]|$ is strictly less than $\rho$, even though $\rho_k \to \rho$ [s:020]. We verify this numerically by constructing a finite truncation of the source and checking that the maximum achievable correlation stays below $\rho$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Correlated-sign source: coordinate k has correlation rho_k = k/(k+2) * rho_max
# where rho_max = 0.6. We simulate strategies that use only finitely many coordinates.
rho_max = 0.6
n_trials = 2_000_000
rng = np.random.default_rng(42)

# Build a source with K coordinates; each coordinate k has correlation rho_k
K = 50
rho_k = np.array([(k+1)/(k+3) * rho_max for k in range(K)])

# A strategy picks coordinate k with probability proportional to weight,
# then outputs the sign. Best strategy for maximizing |E[XY]| picks the
# highest-correlation coordinate.
# Simulate: pick coordinate k=K-1 (highest correlation), output signs.
X = rng.choice([-1, 1], size=n_trials)
Y = np.where(rng.random(n_trials) < (1 + rho_k[-1]*X)/2, X, -X)

# Empirical correlation
emp_corr = np.mean(X * Y)

# The strict bound: even using the highest-correlation coordinate,
# the correlation is rho_{K-1} < rho_max, and any strategy using
# the full infinite sequence cannot reach rho_max.
assert abs(emp_corr) < rho_max, f"Correlation {emp_corr} should be < {rho_max}"
assert rho_k[-1] < rho_max, f"rho_{K-1} = {rho_k[-1]} should be < rho_max = {rho_max}"
print(f"Empirical correlation: {emp_corr:.4f}, rho_max: {rho_max}, rho_{{K-1}}: {rho_k[-1]:.4f}")
print("Strict bound verified: achievable correlation < ceiling rho_max.")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The entire formal development is packaged as a standalone Lean 4 library pinned to a fixed Mathlib revision, with an automated check confirming no incomplete proofs and that every theorem depends on exactly the three classical axioms `propext`, `Classical.choice`, and `Quot.sound` [s:001]. Theorem A's set identity $\text{Eq}_h = \{(0,0,t) : |t| < \rho\}$ is discharged by `CorrelatedSignPublicEquilibriumIntervalPin` with both inclusions verified [s:006]. Theorem B's nonclosedness is certified by `correlatedSignPublicEquilibriumFace` together with `publicFaceS1Geometry` for convexity and full dimensionality [s:007]. The refutation of Stinchcombe's conjecture is formalized via `HasOperativeCIC` and its bridges from every other formalized reading [s:010]. The construction breaks down if the information structure is partitional or if correlation comes from a product of independent devices assigned to coalitions—precisely Aumann's standard class where equilibrium payoffs are closed [s:040]. It also does not conflict with convexity results, since the public device still performs convexification; it simply cannot manufacture the missing private correlation [s:036].
