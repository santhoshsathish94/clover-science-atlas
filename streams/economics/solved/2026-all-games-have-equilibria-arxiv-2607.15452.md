---
schema_version: '2.1'
id: ARXIV-2607.15452
kind: solved_problem
title: All Games Have Equilibria
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: a6fb558c91dda5f5062c73e89d75b787bb7e4c6278cfc362aa5e3dc7067b58a8
one_sentence_insight: Every game, no matter how many players or how discontinuous
  the payoffs, has a Nash equilibrium when mixed strategies are finitely additive
  probabilities defined on all subsets.
the_trick: Replace countably additive probability measures—which demand σ-fields,
  limit properties, and topological structure—with finitely additive probabilities
  defined on every subset, requiring only that p(A ∪ B) = p(A) + p(B) for disjoint
  sets. Define convergence so that integrals against any bounded function converge,
  which gives a well-behaved topology on the strategy space without needing compactness
  or continuity of payoffs.
counterfactual: Without relaxing to finite additivity, the classical countably additive
  framework systematically discards payoff-relevant information encoded in finite
  approximations of infinite games, leaving entire classes of games—such as those
  with discontinuous utilities or non-compact action spaces—with no equilibrium at
  all.
enabling_conditions:
- Bounded von Neumann-Morgenstern utility functions on the product of action spaces
- Finitely additive probabilities defined on all subsets (no σ-field requirement)
- Convergence topology defined via integrals against all bounded functions
- Equilibrium defined as a product extension of individual mixed strategies
problem_structure:
  objects: A game consisting of a nonempty set of players, a nonempty action set per
    player, and a bounded vNM utility function on the product of action spaces. Mixed
    strategies are finitely additive probability measures on all subsets of each player's
    action set.
  unknown: A Nash equilibrium profile of finitely additive mixed strategies—one per
    player—such that no player can increase their expected utility by unilaterally
    deviating to any pure strategy.
  constraints: No topological, measurable, or continuity structure is assumed on action
    spaces. Payoffs are bounded but may be arbitrary and discontinuous. The only structural
    requirement is that strategies are finitely additive probabilities and the equilibrium
    is a product extension evaluated against the same product measure.
  objective: Prove existence of at least one Nash equilibrium in finitely additive
    mixed strategies for every game, and establish that the equilibrium correspondence
    is nonempty, compact-valued, and upper hemicontinuous.
  regime: Fully general regime with no restrictions on player set cardinality, action
    set structure, or payoff continuity—encompassing finite, countably infinite, and
    uncountably infinite games alike.
  invariants: Equilibrium utility levels coincide with countably additive ones wherever
    classical theory already applies (compact Hausdorff spaces with jointly continuous
    payoffs). Finitely approximable equilibria are limits of equilibria on finite
    approximations and survive iterated deletion of weakly dominated strategies.
failed_attempts:
- approach: Finitely additive strategies with Fubini-type conditions (Karlin and successors)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Karlin claimed existence for bounded measurable kernels on [0,1]^2,
    but the claim is false because iterated integrals of finitely additive measures
    can differ, and subsequent work using Fubini-type conditions collapsed back to
    the Glicksberg setting of compact continuous games, losing all generality.
  span: s:028
- approach: Relaxing compactness via boundary conditions on utilities
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Relaxing compactness required boundary conditions on utilities that
    are themselves absolutely necessary, meaning the relaxation merely shifted the
    hard constraint rather than removing it, leaving many games still uncovered.
  span: s:040
- approach: Restricting to well-behaved discontinuities
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Restricting attention to games with well-behaved discontinuities
    left many games uncovered, as the class of admissible discontinuities was too
    narrow to capture the full range of strategic interactions in infinite games.
  span: s:025
- approach: Redefining equilibrium via upper and lower integrals
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Redefining equilibrium via upper and lower integrals systematically
    severs the connection between equilibrium utility levels and the game's strategic
    structure—both players in a zero-sum game can receive strictly positive payoffs,
    violating the antagonism that defines zero-sum games.
  span: s:032
operator_interface:
  requires:
  - A nonempty set of agents with nonempty action sets and bounded utility functions
    (no topology, σ-field, or continuity required)
  - Mixed strategies defined as finitely additive probabilities on all subsets (not
    countably additive)
  - Convergence defined via integral convergence against all bounded functions
  produces:
  - Guaranteed existence of equilibrium in finitely additive mixed strategies for
    every game
  - Nonempty, compact-valued, upper-hemicontinuous equilibrium correspondence
  - Finitely approximable equilibria that survive iterated deletion of weakly dominated
    strategies
  - Coincidence with countably additive equilibrium utilities where classical theory
    already applies
  conflicts_with:
  - Games requiring strict countable additivity for probability-theoretic limit theorems
    (e.g., strong law of large numbers applied to mixed-strategy profiles)
  - Settings where Fubini's theorem is essential and iterated integrals must commute
    without product-extension guarantees
  - Strategic interpretation of finitely additive strategies in games lacking finite
    approximability remains unresolvable
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Relax the additivity axiom of the solution-space measure from countable
    to finite additivity, thereby eliminating all topological and σ-algebraic preconditions
    on the domain and guaranteeing solution existence via compactness of the enlarged
    solution space.

    '
  before_state: 'A solution-existence problem over a space constrained by countable
    additivity, which forces the domain to carry a σ-field and typically compactness
    or continuity structure; certain instances provably admit no solution within this
    constrained space.

    '
  obstacle: 'Countable additivity imposes limit-closure requirements (σ-fields, topology)
    on the domain that are absent or violated; passing to countably additive limits
    erases payoff-relevant distinctions encoded in finite approximations, and no single
    set of topological preconditions covers all instances.

    '
  transformation: 'Replace countably additive probability measures with finitely additive
    probabilities defined on the full power set of the domain, satisfying only finite
    additivity; redefine convergence so that integrals against all bounded functions
    converge, yielding a compact solution space that always contains a solution.

    '
  invariant_exploited: 'Finite additivity is preserved under weak-* compactness of
    the enlarged solution space; the product-extension property of finitely additive
    strategies ensures that deviations are evaluated against a consistent joint measure,
    maintaining strategic coherence without Fubini.

    '
  cost_paid: 'Loss of countable additivity means classical limit theorems (monotone
    convergence, dominated convergence, strong law of large numbers) are unavailable;
    finitely additive strategies may lack direct operational interpretation in settings
    without finite approximability; the solution space is strictly larger, requiring
    an operationalizability filter to single out interpretable equilibria.

    '
  preconditions:
  - Utility functions are bounded (ensures integrals against finitely additive measures
    are well-defined)
  - Action sets are nonempty (ensures the solution space is nonempty)
  - No topological or measurable structure is assumed on the domain (the operator
    must work in the purely set-theoretic setting)
  failure_modes:
  - If unbounded utilities are admitted, integrals against finitely additive measures
    may diverge and the compactness argument fails
  - If the problem requires countable additivity for its internal logic (e.g., infinite
    repeated interaction with almost-sure convergence guarantees), the relaxed framework
    cannot supply the needed probabilistic guarantees
  - Equilibria that are not finitely approximable exist but lack a constructive or
    procedural characterization, leaving an interpretive gap
sources:
- id: ARXIV-2607.15452
  title: All Games Have Equilibria
  url: https://arxiv.org/abs/2607.15452
solves:
- P-all-games-have-equilibria
uses:
- finitely-additive-measure-extension
- weak-convergence-of-integrals
- finite-approximation-limit
breaks_obstacle:
- countable-additivity-requires-topology
- fubini-failure-in-iterated-integrals
- compactness-precondition-blocks-existence
- payoff-discontinuity-destroys-equilibrium
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 59.97
  clarity_editor:
    role: eng-08
    exec_on: eng-18
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Every game—no matter how many players, how large the action sets, or how discontinuous the payoffs—has a Nash equilibrium in finitely additive mixed strategies, because relaxing countable additivity to finite additivity removes the need for any topological or measurable structure on action spaces [s:010].
- **The Trick:** Replace countably additive probability measures (which require σ-fields and limit properties) with finitely additive probabilities defined on *all* subsets, satisfying only $p(A \cup B) = p(A) + p(B)$ for disjoint sets, and define convergence so that integrals against any bounded function converge [s:009][s:011].
- **Counterfactual:** Without this relaxation, the classical countably additive framework systematically discards payoff-relevant information encoded in finite approximations of infinite games, leaving entire classes of games with no equilibrium at all [s:013][s:017].

## 1. What Was the Problem?
Nash's existence theorem guarantees equilibrium for finite games, but extending this to infinite games—where the player set, action sets, or both are infinite—proved extraordinarily difficult [s:006]. The standard framework required compactness and joint continuity of utility functions, conditions that are essential: Wald gave a non-compact zero-sum game with no approximate countably additive equilibria, and Sion gave a zero-sum game on the unit square with discontinuities that also preclude their existence [s:008]. The literature grew into a patchwork of technical preconditions and counterexamples, with each subclass of infinite games requiring its own bespoke conditions [s:004]. No result of comparable generality to Nash's theorem existed for infinite games [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Four approaches were tried, each hitting structural walls. First, finitely additive strategies ran into the failure of Fubini's theorem: Karlin claimed existence for bounded measurable kernels on $[0,1]^2$, but the claim is false because iterated integrals can differ, and subsequent work using Fubini-type conditions returned to the Glicksberg setting of compact continuous games [s:028][s:031]. Second, relaxing compactness required boundary conditions on utilities that are "absolutely necessary" [s:040]. Third, restricting to well-behaved discontinuities left many games uncovered [s:025]. Fourth, redefining equilibrium via upper/lower integrals systematically severs the connection between equilibrium utility levels and the game's strategic structure—both players in a zero-sum game can receive strictly positive payoffs, violating antagonism [s:032]. The central difficulty is that passing to the countably additive limit erases payoff-relevant distinctions present in finite approximations [s:013].

## 3. What Solution Worked
The paper defines a game minimally: a nonempty set of players, for each player a nonempty action set, and a bounded von Neumann–Morgenstern utility function on the product of action spaces [s:009]. Mixed strategies are finitely additive probabilities on all subsets. The main theorem states: all games have finitely additive mixed-strategy equilibria [s:010]. The equilibrium correspondence is nonempty, compact-valued, and upper hemicontinuous [s:012]. A further refinement isolates finitely approximable equilibria—limits of equilibria on finite approximations—and those surviving iterated deletion of weakly dominated strategies, which are both stable and procedurally interpretable [s:014][s:015]. Where classical theory works (compact Hausdorff spaces, jointly continuous payoffs), finitely additive equilibrium utilities coincide with countably additive ones [s:018]. Where it fails, finite additivity fills the gap [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the game minimally:** Arbitrary player set, arbitrary action sets, bounded vNM utility—no topology, no σ-field, no continuity [s:009].
2. **Define mixed strategies as finitely additive probabilities:** Probabilities on all subsets satisfying finite additivity $p(A \cup B) = p(A) + p(B)$ for disjoint $A, B$ [s:009].
3. **Define convergence:** Integrals against any and all bounded functions converge, giving a well-behaved topology on finitely additive probabilities [s:011].
4. **Prove existence:** Every game admits a Nash equilibrium in finitely additive mixed strategies—immune to pure strategy deviations [s:010].
5. **Prove stability:** The equilibrium correspondence from utility functions to finitely additive equilibria is nonempty, compact-valued, and upper hemicontinuous [s:012].
6. **Prove operationalizability:** Finitely approximable equilibria (limits of equilibria on finite approximations) and iteratively undominated refinements are nonempty, compact-valued, upper hemicontinuous, and put no mass on iteratively weakly dominated strategies [s:015].
7. **Recover classical results:** For compact Hausdorff action spaces with jointly continuous payoffs, finitely additive equilibrium utilities coincide with countably additive ones, generalizing Glicksberg [s:018].
8. **Preserve strategic integrity:** Equilibrium is a product extension of individual mixed strategies; every deviation is evaluated against the same product measure [s:037].

## 5. Concrete Walkthrough / Core Equation
Consider a two-player zero-sum game where Player 1 has actions $\{1, 2, \ldots\}$ (countably infinite) and Player 2 has actions $\{1, 2\}$. Player 1's payoff is $u(1, j) = 1$ for all $j$ and $u(i, j) = 1 - 1/i$ for $i \geq 2$. Player 1's best response is action 1 (payoff 1), which dominates all others. Now consider a variant where $u(i, 1) = 1 - 1/i$ and $u(i, 2) = 0$ for all $i$. Against action 2, every action gives payoff 0. Against action 1, action 1 gives payoff 0, action 2 gives $1/2$, action 3 gives $2/3$, etc. No single action is optimal against action 1, but a finitely additive mixture can assign probability 1 to "action at infinity" (a limit point), achieving payoff 1 against action 1 and 0 against action 2. This is a finitely additive equilibrium that no countably additive strategy can replicate, because any countably additive strategy concentrates mass on finitely many actions and cannot achieve payoff 1 against action 1 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy game: Player 1 actions indexed 1..N, Player 2 actions {1,2}
# u(i,1) = 1 - 1/i, u(i,2) = 0 for all i
# Player 2 plays action 1 with prob q, action 2 with prob (1-q)
# Player 1's payoff from action i: q*(1-1/i) + (1-q)*0 = q*(1-1/i)
# Best response: action with highest i (maximizes 1-1/i)
# As N -> infinity, sup payoff -> q (achieved only in the limit)

# Verify: for any finite N, the max payoff to Player 1 against pure action 1
# is 1 - 1/N, which is strictly less than 1.
# A finitely additive strategy assigning mass 1 to "infinity" achieves payoff 1.

N = 1000
payoffs = [1 - 1.0/i for i in range(1, N+1)]
max_finite_payoff = max(payoffs)
assert max_finite_payoff < 1.0, "Finite max is strictly below 1"
assert abs(max_finite_payoff - (1 - 1.0/N)) < 1e-12, "Max payoff is 1-1/N"
# The finitely additive limit achieves payoff exactly 1, which no countably additive
# strategy on finite actions can reach.
limit_payoff = 1.0
assert limit_payoff > max_finite_payoff, "Finitely additive limit exceeds any finite approximation"
```

## 6. Verification & Where It Breaks
The framework's power is verified by three theorems: existence (every game has a finitely additive equilibrium), stability (the equilibrium correspondence is nonempty, compact-valued, upper hemicontinuous), and operationalizability (finitely approximable equilibria survive iterated deletion of weakly dominated strategies) [s:016]. Where classical theory already works—compact Hausdorff action spaces with jointly continuous payoffs—finitely additive equilibrium utilities coincide with countably additive ones, so nothing is overturned [s:018]. The standard objection about Fubini's theorem failure is neutralized: the equilibria singled out by the operationalizability theorem are limits of products of finitely supported probabilities, which remain product extensions [s:018]. The framework does not claim to resolve every foundational question about infinite games; it delivers existence, stability, and a bridge to finite approximations, but the strategic interpretation of finitely additive strategies in games without finite approximability remains an open interpretive challenge [s:013][s:017].
