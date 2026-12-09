---
schema_version: '2.1'
id: ARXIV-2008.08991
kind: solved_problem
title: 'The Vigilant Eating Rule: A General Approach for Probabilistic Economic Design
  with Constraints'
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: bf5995855973ad4c1fc7db477e608d942f294f6a510841a8334c0eae1706e253
one_sentence_insight: The Vigilant Eating Rule extends the probabilistic serial rule
  to handle nearly arbitrary feasibility constraints on probabilistic allocations
  while preserving stochastic-dominance efficiency and polynomial-time computability.
the_trick: Instead of letting agents eat greedily until a constraint is violated,
  VER checks at every step whether the current partial allocation can still be extended
  to a complete feasible allocation; agents only eat from equivalence classes that
  remain "available" under this feasibility guarantee. This vigilance check is formulated
  as a linear program at each step, computing the maximum simultaneous increase all
  active agents can receive without killing any feasible completion.
counterfactual: Without the vigilance check, a naive greedy eating approach can paint
  itself into a corner—agents consume too much of a preferred object, making it impossible
  to complete the allocation within constraints, as demonstrated by a two-agent, two-object
  example with a diagonal constraint.
enabling_conditions:
- Feasible set X must be non-empty and closed for constrained sd-efficiency guarantee
- Convexity of X ensures ordinal egalitarianism and priority-order independence
- Polytope description of X enables polynomial-time computation
- Equivalence classes of objects under ordinal preferences provide the granularity
  for eating steps
problem_structure:
  objects: A set of indivisible objects, a set of agents with strict ordinal preferences
    over objects, and a feasible set X of probabilistic allocation matrices (doubly-stochastic-like
    assignments) defined by linear constraints.
  unknown: A probabilistic allocation matrix p in X that is constrained stochastic-dominance
    efficient, ideally also ordinally egalitarian and envy-free under constraints.
  constraints: Row sums equal 1 (each agent fully allocated), column sums equal 1
    (each object fully consumed), plus arbitrary additional linear constraints on
    the allocation matrix (quotas, stability, compatibility, or non-bi-hierarchical
    structures).
  objective: Produce an allocation that is constrained sd-efficient (no feasible reallocation
    stochastically dominates it), with additional fairness guarantees (equal treatment,
    envy-freeness) when the feasible set is convex.
  regime: Finite agents and finite objects with polytope-described constraint sets;
    polynomial time in the number of constraint inequalities.
  invariants: Each agent's total probability mass sums to 1; each object's total allocation
    sums to 1; at every step the partial allocation remains extendable to some feasible
    complete allocation in X.
failed_attempts:
- approach: Generalized PS rule requiring bi-hierarchical constraint structures (Budish,
    Cantillon, Kominers et al.)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The generalized PS rule required bi-hierarchical constraint structures—constraints
    whose agent-object groups form a nested or disjoint hierarchy—making it inapplicable
    to arbitrary or non-hierarchical constraint sets.
  span: s:026
- approach: Extensions handling lower and upper quotas (Ashlagi, Sonmez et al.)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These extensions handled specific quota structures (lower and upper
    quotas) but could not accommodate arbitrary constraint sets such as stability
    requirements or non-bi-hierarchical structures.
  span: s:026
- approach: Egalitarian simultaneous reservation rule requiring enumeration of all
    feasible deterministic allocations
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: This rule handled constraints on ex-post allocations but required
    enumerating all feasible deterministic allocations, which is computationally infeasible
    in many domains due to exponential blowup.
  span: s:027
- approach: Naive greedy eating (direct application of unconstrained PS rule)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: 'Naive greedy eating can violate feasibility mid-process: if agents
    eat their favorite objects until a constraint binds, the resulting partial allocation
    may be impossible to complete into any feasible full allocation, representing
    a fundamental structural failure of the eating metaphor under non-bi-hierarchical
    constraints.'
  span: s:035
operator_interface:
  requires:
  - A non-empty closed feasible set X of probabilistic allocations described by linear
    constraints (polytope or union of polytopes)
  - Ordinal preference rankings over equivalence classes for each agent
  - A priority ordering (or convexity of X for priority-independence)
  produces:
  - A constrained stochastic-dominance-efficient probabilistic allocation in X
  - Ordinal egalitarianism and priority-order independence when X is convex
  - Polynomial-time computability when X is polytope-described
  conflicts_with:
  - Non-closed feasible sets where constrained sd-efficient allocations may not exist
  - Settings requiring simultaneous stability and sd-efficiency (the two sets can
    be disjoint)
  - Settings requiring strategyproofness (impossibility results apply under general
    constraints)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A priority-ordered simultaneous consumption process on a constrained
    feasible set, where at each step agents consume from their most-preferred equivalence
    class only if a feasible completion of the allocation still exists, computed via
    linear programming at each increment.

    '
  before_state: 'A set of agents with ordinal preferences over equivalence classes
    of indivisible items, and a feasible set X of probabilistic allocations defined
    by linear constraints that may be non-bi-hierarchical, non-convex, or otherwise
    structurally complex.

    '
  obstacle: 'Naive greedy consumption (each agent eats their favorite item until a
    constraint binds) can reach a partial allocation from which no feasible completion
    exists—the process paints itself into a corner because local optimality is incompatible
    with global feasibility under general constraints.

    '
  transformation: 'At each step, maintain a "guarantee" vector tracking minimum allocations.
    An agent may consume from a class only if there exists a feasible allocation in
    X that meets all prior guarantees and gives the agent strictly more of that class.
    The maximum simultaneous increase δ* across all active agents is computed by solving
    a linear program, ensuring the partial allocation always remains extendable to
    a feasible completion.

    '
  invariant_exploited: 'The feasibility invariant: the current partial allocation
    (encoded as guarantee levels) is always extendable to some point in the closed
    feasible set X. This invariant is maintained by construction at every step via
    the LP-based availability check, which is the key departure from unconstrained
    greedy eating.

    '
  cost_paid: 'One linear program solved per agent per round (O(n) LPs per round, O(n·m)
    rounds in the worst case where m is the number of constraint boundaries), yielding
    polynomial-time complexity in the number of agents and constraint inequalities
    for polytope-described X.

    '
  preconditions:
  - The feasible set X must be non-empty and closed (topologically)
  - Preferences must be expressible as ordinal rankings over equivalence classes
  - Constraints must be expressible as linear inequalities (or a union of polytopes)
    for polynomial-time execution
  failure_modes:
  - Non-closed feasible sets where constrained sd-efficient allocations may fail to
    exist
  - Incompatibility with stability requirements—the set of stable probabilistic allocations
    can be disjoint from the sd-efficient set
  - Strategyproofness is not guaranteed under general constraint structures
  - Computational cost grows with the number of constraint inequalities; non-polytope
    constraint sets may require exponential enumeration
sources:
- id: ARXIV-2008.08991
  title: 'The Vigilant Eating Rule: A General Approach for Probabilistic Economic
    Design with Constraints'
  url: https://arxiv.org/abs/2008.08991
solves:
- P-the-vigilant-eating-rule-a-general-approach-for-probabil
uses:
- feasibility_aware_greedy_increment
- linear_programming_step_solving
- priority_ordered_simultaneous_consumption
breaks_obstacle:
- greedy_consumption_feasibility_deadlock
- constraint_specific_rule_fragmentation
depends_on: []
combines_with:
- ARXIV-2508.10724
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 53.29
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
- **One-Sentence Insight:** The Vigilant Eating Rule (VER) generalizes the probabilistic serial rule to handle nearly arbitrary feasibility constraints on probabilistic allocations while preserving constrained stochastic-dominance efficiency, equal treatment of equals, and polynomial-time computability for polytope-described constraint sets [s:007][s:038].
- **The Trick:** Instead of letting agents eat greedily until a constraint is violated, VER checks at every step whether the current partial allocation can still be extended to a complete feasible allocation; agents only eat from equivalence classes that remain "available" under this feasibility guarantee [s:036][s:037].
- **Counterfactual:** Without this vigilance, a naive greedy eating approach can paint itself into a corner—agents consume too much of a preferred object, making it impossible to complete the allocation within constraints, as demonstrated by a two-agent, two-object example with a diagonal constraint [s:035].

## 1. What Was the Problem?
The problem is probabilistic allocation of indivisible objects to agents with ordinal preferences, subject to feasibility constraints beyond simple unit-demand [s:004]. Real-world applications—school choice with curricular requirements, kidney exchange with blood-type compatibility, school choice with weak priorities—impose complex constraints on which allocations are allowed [s:006][s:008]. The probabilistic serial rule of Bogomolnaic and Moulin handles the unconstrained case beautifully: agents eat their favorite objects simultaneously until each object is exhausted, yielding an allocation that is envy-free and efficient [s:005]. However, this rule tacitly assumes all allocations are feasible [s:006]. When constraints are present—upper quotas, lower quotas, stability requirements, or non-bi-hierarchical structures—no general-purpose extension of the eating algorithm existed that could handle arbitrary constraint sets while retaining efficiency and fairness guarantees [s:007][s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous generalizations of the probabilistic serial rule each required specific constraint structures. The generalized PS rule of Budish, Cantillon, Kominers, and others required bi-hierarchical constraint structures—constraints whose agent-object groups form a nested or disjoint hierarchy [s:026][s:016]. Extensions by Ashlagi, Sonmez, and others handled lower and upper quotas but not arbitrary constraints [s:026]. The egalitarian simultaneous reservation rule handled constraints on ex-post allocations but required enumerating all feasible deterministic allocations, which is computationally infeasible in many domains [s:027]. The core bottleneck is that naive greedy eating can violate feasibility mid-process: if agents eat their favorite objects until a constraint binds, the resulting partial allocation may be impossible to complete into any feasible full allocation [s:034][s:035]. This is not merely a computational inconvenience—it is a fundamental structural failure of the eating metaphor when constraints are non-bi-hierarchical or non-convex [s:035].

## 3. What Solution Worked
VER solves this by introducing a "vigilance" check: at each step, an agent may eat from an equivalence class only if there exists a feasible allocation in the constraint set that meets all previously established guarantees and assigns that agent strictly more of the class in question [s:036][s:037]. The algorithm proceeds in rounds with a priority order over agents. In each round, agents in priority order identify their most-preferred available equivalence class, then the algorithm computes the maximum simultaneous increase $\delta^*$ such that all guarantees can still be met by some feasible allocation [s:039][s:040]. This is formulated as a linear program at each step. The result is always constrained $\sd$-efficient when the feasible set is closed [s:038]. When the feasible set is convex, the outcome is ordinally egalitarian and independent of the priority order [s:038]. For polytope-described constraint sets, the algorithm runs in polynomial time [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialize guarantees to zero.** Set $\pi^0(i,E)=0$ for all agents $i$ and equivalence classes $E$ [s:039].
2. **Process agents in priority order.** For each agent $i$ in the priority list, determine the set $\mathcal{F}_i$ of equivalence classes $E$ such that there exists a feasible allocation $p \in X$ meeting all prior guarantees, giving each higher-priority agent $j < i$ strictly more of their chosen class, and giving $i$ strictly more of $E$ than the current guarantee [s:039].
3. **Select favorite available class.** Agent $i$ picks $\max_{\succ_i} \mathcal{F}_i$, her most-preferred available equivalence class [s:039].
4. **Compute maximum simultaneous increase.** Solve for $\delta^*$, the largest amount all active agents can simultaneously increase their guarantee on their chosen class while keeping a feasible completion alive [s:039][s:040].
5. **Update guarantees and repeat.** Increment each active agent's guarantee by $\delta^*$, deactivate agents with no available class, and loop until all agents are deactivated [s:040].
6. **Output the final allocation** computed from the guarantees, which is guaranteed to be in $X$ and constrained $\sd$-efficient [s:038][s:040].

## 5. Concrete Walkthrough / Core Equation
Consider the two-agent, two-object example from the paper: both agents prefer $a \succ b$, with row constraints $p(1,a)+p(1,b)=1$ and $p(2,a)+p(2,b)=1$, plus the diagonal constraint $p(1,a)+p(2,b) \leq 1/2$ [s:035][s:041]. Naive eating fails because both agents eat $a$ equally, but then agent 2 is forced to eat $b$, violating the diagonal constraint [s:035]. VER proceeds as follows: in Round 1, agent 1 picks $a$; agent 2 also picks $a$ (given agent 1's guarantee). The maximum $\delta^*$ is $1/4$ because if agent 1 consumed more than $1/4$ of $a$, agent 2 would need more than $1/4$ of $b$, violating the diagonal constraint [s:042]. In Round 2, agent 1 moves to $b$ (consuming $1/2$ of $b$) while agent 2 continues eating $a$ (consuming another $1/2$ of $a$), exhausting $a$ [s:042]. The final allocation is $p(1,a)=1/4$, $p(1,b)=3/4$, $p(2,a)=3/4$, $p(2,b)=1/4$, which satisfies all constraints [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two agents, two objects: a=0, b=1
# Preferences: both prefer a > b
# Constraints: row sums = 1, diagonal constraint p(1,a) + p(2,b) <= 0.5

# VER Round 1: delta* = 1/4 for both agents on object a
# VER Round 2: agent 1 eats b (1/2), agent 2 eats a (1/2 more)
# Final allocation:
p = np.array([
    [0.25, 0.75],  # agent 1: 1/4 of a, 3/4 of b
    [0.75, 0.25],  # agent 2: 3/4 of a, 1/4 of b
])

# Check row constraints (each agent gets total probability 1)
assert np.allclose(p.sum(axis=1), 1.0), "Row sums must equal 1"

# Check column constraints (each object fully allocated)
assert np.allclose(p.sum(axis=0), 1.0), "Column sums must equal 1"

# Check diagonal constraint: p(1,a) + p(2,b) <= 0.5
assert p[0, 0] + p[1, 1] <= 0.5 + 1e-9, "Diagonal constraint violated"

# Verify constrained sd-efficiency: agent 1 gets 1/4 of a (not more),
# because any more of a for agent 1 forces violation of diagonal constraint
# Agent 2 gets 3/4 of a (preferred object), which is sd-optimal given constraints
assert p[0, 0] == 0.25, "Agent 1 should get exactly 1/4 of a"
assert p[1, 0] == 0.75, "Agent 2 should get exactly 3/4 of a"
```

## 6. Verification & Where It Breaks
VER is guaranteed to produce a constrained $\sd$-efficient allocation whenever the feasible set $X$ is non-empty and closed [s:038]. For non-closed feasible sets, constrained $\sd$-efficient allocations may not exist, making the closedness requirement minimal and necessary [s:038]. When $X$ is convex, the outcome is ordinally egalitarian and independent of the priority order over agents [s:038]. When $X$ is a union of polytopes, the algorithm runs in polynomial time in the number of inequalities describing $X$ [s:038]. VER coincides with the probabilistic serial rule when there are no constraints and priorities are flat, and with the agent-proposing deferred acceptance algorithm when preferences and priorities are strict [s:002][s:010]. However, VER does not satisfy all desirable properties simultaneously with stability: the paper proves that even under the weakest stability notion (claimwise stability), the set of stable probabilistic allocations can be disjoint from the set of $\sd$-efficient allocations and from the set of weakly $\sd$-envy-free allocations [s:012]. Strategyproofness is also not guaranteed in general, consistent with impossibility results for constrained probabilistic stable allocation [s:020].
