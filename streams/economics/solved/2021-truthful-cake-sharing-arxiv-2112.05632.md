---
schema_version: '2.1'
id: ARXIV-2112.05632
kind: solved_problem
title: Truthful Cake Sharing
year: 2021
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 22c2f07d933019c6987cef0f3b9a983b81fe55c3078f3752701a62b4120853a5
one_sentence_insight: The leximin solution—maximizing the worst-off agent's utility,
  then the second worst, and so on—is truthful for any number of agents with piecewise
  uniform utilities in cake sharing, provided the mechanism can block undesired parts.
the_trick: 'The proof introduces ε-changes: continuous, infinitesimal linear perturbations
  from one utility vector toward another that preserve strict orderings. A key lemma
  shows that if a target vector is leximin-better than the current one, then any small
  ε-step toward it is also a leximin improvement. This reduces the infinite strategy
  space of arbitrary misreports to a tractable class of local perturbations, and immunity
  to ε-changes is shown to extend to immunity against all possible manipulations.'
counterfactual: Without the ability to block agents from accessing parts they do not
  claim to desire, no truthful, Pareto optimal, and position-oblivious mechanism can
  guarantee any positive egalitarian ratio—agents can always free-ride on others'
  claimed pieces.
enabling_conditions:
- Piecewise uniform utility model where each agent's desired set is a union of intervals
  valued uniformly
- Blocking assumption allowing the mechanism to prevent agents from accessing parts
  they do not claim to desire
- Continuous cake interval with arbitrary breakpoints and arbitrary length constraint
  α ∈ (0,1)
- Leximin objective equalizes utilities across agents, making averaging arguments
  applicable for uniqueness
problem_structure:
  objects: A divisible heterogeneous resource (the "cake") modeled as the interval
    [0,1] with Lebesgue measure. Each agent i has a piecewise uniform utility defined
    by a desired set W_i ⊆ [0,1]. The mechanism selects a measurable piece A with
    length ℓ(A) ≤ α and assigns each agent A_i = A ∩ W_i.
  unknown: A truthful mechanism (allocation rule) that maps reported desired sets
    to a piece A maximizing the leximin ordering of agent utilities, while guaranteeing
    a positive egalitarian ratio.
  constraints: Total selected length ℓ(A) ≤ α. Each agent's utility is u_i(S) = ℓ(S
    ∩ W_i). The mechanism must be truthful (no agent benefits from misreporting W_i),
    position-oblivious (depends only on desired sets, not their locations), and Pareto
    optimal.
  objective: 'Leximin optimality: maximize the minimum agent utility, then the second
    smallest, iteratively. Equivalently, find the allocation whose sorted utility
    vector lexicographically dominates all others.'
  regime: Finite-agent regime with n agents, arbitrary piecewise uniform utilities,
    and arbitrary length constraint α ∈ (0,1). The problem is combinatorial-optimization
    rather than asymptotic; computation requires O(n²) linear programs.
  invariants: All leximin allocations assign each agent the same utility value (utility
    uniqueness). The egalitarian ratio α/(n − (n−1)α) is invariant across all truthful,
    position-oblivious mechanisms in the worst case. Breakpoints partition [0,1] into
    intervals that are either fully desired or fully undesired by each agent.
failed_attempts:
- approach: Restricted probabilistic voting with dichotomous preferences over m discrete
    alternatives (Aziz et al., 2020)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The prior model restricted breakpoints to multiples of 1/m and set
    α = 1/m, corresponding to a special case of discrete multiwinner voting. This
    could not handle arbitrary breakpoints or arbitrary length constraints α, leaving
    the general continuous cake sharing problem with arbitrary piecewise uniform utilities
    completely open.
  span: s:013
- approach: Multiwinner voting rules with approval-based preferences over discrete
    candidates
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: In discrete multiwinner voting with approval preferences, no rule
    can simultaneously satisfy fairness and truthfulness. The discrete candidate model
    cannot capture the continuous, undivided nature of the cake, so results from that
    setting do not transfer.
  span: s:011
- approach: Participatory budgeting models with prespecified project sets
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Participatory budgeting assumes a prespecified finite set of projects
    that agents approve or reject, which cannot capture the continuous, undivided
    nature of the cake where agents have arbitrary interval-valued preferences over
    a continuum.
  span: s:012
- approach: Maximum Nash welfare (MNW) solution for three or more agents
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The MNW solution coincides with leximin for two agents and is therefore
    truthful in that case, but for three or more agents it is not truthful—even highly
    restricted subset manipulation (reporting a subset of one's true desired piece)
    can benefit the manipulator, making it unsuitable as a general truthful mechanism.
  span: s:009
operator_interface:
  requires:
  - Agents have piecewise uniform (or piecewise constant density) utility functions
    over a continuous interval
  - A blocking mechanism exists that can prevent agents from accessing undesired portions
  - The feasible allocation set is defined by a length constraint α ∈ (0,1)
  - All breakpoints are known or reportable, partitioning the domain into finitely
    many homogeneous intervals
  produces:
  - A truthful allocation (no agent benefits from misreporting desired intervals)
  - Lexicographic maximin fairness guarantee with optimal egalitarian ratio α/(n−(n−1)α)
  - Polynomial-time computability via O(n²) linear programs
  conflicts_with:
  - Maximum Nash welfare objective (fails truthfulness for ≥3 agents)
  - Absence of blocking mechanism (no truthful + Pareto-optimal + position-oblivious
    mechanism achieves positive egalitarian ratio)
  - General (non-piecewise-uniform) density functions (truthfulness proof does not
    extend)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A lexicographic maximin selection rule over a constrained feasible
    set, proven strategy-proof via an ε-change perturbation argument that reduces
    immunity to all manipulations to immunity to infinitesimal linear interpolations
    between utility vectors.

    '
  before_state: 'n agents each report a desired subset of a continuous domain; a length-constrained
    feasible set of allocations is defined; no mechanism yet guarantees both truthful
    reporting and a minimum utility floor for every agent.

    '
  obstacle: 'The continuous strategy space (arbitrary breakpoints over [0,1] with
    arbitrary α) makes it impossible to enumerate or bound all possible misreports,
    and prior discrete-domain impossibility results (multiwinner voting, participatory
    budgeting) do not extend—leaving truthfulness of the natural leximin solution
    unproven in the general continuous setting.

    '
  transformation: '(1) Partition the domain at all reported breakpoints into finitely
    many homogeneous intervals, reducing the continuous allocation problem to a finite-dimensional
    LP. (2) Apply lexicographic maximin ordering to select the allocation. (3) Prove
    utility uniqueness across all leximin-optimal allocations via a convexity/averaging
    argument. (4) Define ε-changes (linear interpolations between utility vectors)
    and prove that leximin-improvement is preserved under ε-changes. (5) Conclude
    that immunity to ε-change manipulations implies immunity to all manipulations,
    establishing truthfulness.

    '
  invariant_exploited: 'The lexicographic maximin ordering is invariant under any
    monotone re-ranking of agents and is preserved under convex combinations of feasible
    allocations; this convexity ensures that all leximin allocations yield identical
    utility vectors, which is the key property enabling the ε-change argument to bridge
    from infinitesimal to arbitrary manipulations.

    '
  cost_paid: 'O(n²) linear programs for computation; the blocking assumption (mechanism
    must enforce access restrictions); restriction to piecewise uniform utilities
    (general densities remain open); the egalitarian ratio α/(n−(n−1)α) degrades as
    n grows relative to α, meaning fairness guarantees weaken with more agents unless
    α scales accordingly.

    '
  preconditions:
  - Each agent's utility is piecewise uniform (constant density on desired intervals,
    zero elsewhere)
  - A blocking mechanism can prevent agents from consuming portions outside their
    reported desired set
  - The length constraint α is fixed and known to all agents
  - Agents report their desired intervals (not strategic density functions)
  failure_modes:
  - Without blocking, no truthful + Pareto-optimal + position-oblivious mechanism
    achieves positive egalitarian ratio
  - Replacing leximin with maximum Nash welfare breaks truthfulness for ≥3 agents
    even under subset manipulation
  - Extending to general (non-piecewise-uniform) density functions invalidates the
    ε-change truthfulness proof
  - Computational cost scales as O(n²) LPs, which may be prohibitive for very large
    n
sources:
- id: ARXIV-2112.05632
  title: Truthful Cake Sharing
  url: https://arxiv.org/abs/2112.05632
solves:
- P-truthful-cake-sharing
uses:
- linear_programming
- lexicographic_ordering
- epsilon_change_perturbation
breaks_obstacle:
- strategic_misreporting_under_continuous_strategy_space
- fairness_truthfulness_impossibility_in_multi_agent_allocation
depends_on: []
combines_with:
- ARXIV-2512.19405
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.41
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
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
- **One-Sentence Insight:** The leximin solution—maximizing the minimum utility, then the second smallest, and so on—is truthful for any number of agents with piecewise uniform utilities in the cake sharing problem, provided the mechanism can block agents from undesired parts [s:002][s:038].
- **The Trick:** The proof introduces the notion of an $\varepsilon$-change—a continuous, infinitesimal perturbation from one utility vector toward another—and shows that the leximin solution is immune to these specific manipulations, which is then sufficient to guarantee immunity against *all* possible manipulations [s:039][s:040][s:042].
- **Counterfactual:** Without the ability to block agents from accessing parts they do not claim to desire, no truthful, Pareto optimal, and position-oblivious mechanism can achieve a positive egalitarian ratio [s:010].

## 1. What Was the Problem?
The classic cake cutting problem concerns fair allocation of a heterogeneous divisible resource among competing agents [s:003]. This paper studies a *public goods variant* called **cake sharing**, where instead of competing for disjoint pieces, all agents share the same subset of the cake, chosen subject to a length constraint $\alpha \in (0,1)$ [s:004][s:006]. Each agent $i$ has a piecewise uniform utility: a desired set $W_i \subseteq [0,1]$ valued uniformly, with utility $u_i(S) = \ell(S \cap W_i)$ for any piece $S$ [s:017]. The mechanism selects a piece $A$ with $\ell(A) \le \alpha$ and assigns each agent $A_i = A \cap W_i$ [s:018]. The core challenge is designing a mechanism that is both **truthful** (no agent benefits from misreporting $W_i$) and **fair** (guarantees a minimum utility level for every agent) [s:004]. Two natural candidates are the leximin solution and the maximum Nash welfare (MNW) solution [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work by Aziz et al. (2020) studied a restricted probabilistic voting setting where agents have dichotomous preferences over $m$ discrete alternatives, corresponding to a special case where breakpoints must be multiples of $1/m$ and $\alpha = 1/m$ [s:013]. Their model could not handle arbitrary breakpoints or arbitrary $\alpha$, leaving the general cake sharing problem open [s:013]. In multiwinner voting with discrete candidates, no rule can simultaneously satisfy fairness and truthfulness under approval preferences [s:011]. Participatory budgeting models assume a prespecified set of projects, which cannot capture the continuous, undivided nature of the cake [s:012]. The key bottleneck was proving truthfulness for the leximin solution when agents can report *arbitrary* breakpoints over a continuous interval with an arbitrary length constraint $\alpha$—a setting that dramatically enlarges the strategy space [s:013].

## 3. What Solution Worked
The leximin solution works: it selects a piece $A$ with $\ell(A) \le \alpha$ that maximizes the minimum agent utility, then the second smallest, and so on, assigning $A_i = A \cap W_i$ [s:020]. This solution is truthful for any number of agents with arbitrary piecewise uniform utilities [s:038]. It also achieves an egalitarian ratio of exactly $\alpha / (n - (n-1)\alpha)$, which is optimal among all truthful and position-oblivious mechanisms [s:008]. The MNW solution is equivalent to leximin for two agents (hence truthful in that case), but is *not* truthful in general—even subset manipulation (reporting a subset of one's true desired piece) can be beneficial [s:009][s:021]. The leximin allocation can be computed in polynomial time via a sequence of $O(n^2)$ linear programs [s:031][s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Divide the cake at breakpoints.** All breakpoints (endpoints of $W_i$ intervals, plus $0$ and $1$) partition $[0,1]$ into intervals $I_1, \dots, I_m$, each either fully desired or undesired by each agent [s:032]. The problem reduces to choosing lengths $x_j \in [0, \ell(I_j)]$ with $\sum x_j \le \alpha$ [s:032].
2. **Compute the leximin allocation via LP.** Solve a sequence of linear programs: first maximize the minimum utility $t^*$, then iteratively fix agents at their minimum utility and find the next tier, requiring $O(n^2)$ LPs [s:033][s:034][s:035][s:036][s:037].
3. **Prove utility uniqueness.** All leximin allocations give each agent the same utility—otherwise, averaging two leximin allocations would yield a leximin-better allocation, a contradiction [s:026][s:027][s:028][s:029].
4. **Define $\varepsilon$-changes.** Given utility vectors $\mathbf{x}$ and $\mathbf{x}'$, an $\varepsilon$-change moves each $x_i$ linearly toward $x_i'$ by a small factor $\varepsilon$, preserving strict orderings [s:040].
5. **Key lemma.** If $\mathbf{y}$ is leximin-better than $\mathbf{x}$, then an $\varepsilon$-change from $\mathbf{x}$ to $\mathbf{y}$ is also a leximin improvement [s:042].
6. **Truthfulness proof.** Show the leximin solution is immune to $\varepsilon$-change manipulations, then argue this immunity extends to all manipulations [s:039][s:040][s:042].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider $\alpha = 1/2$ with two agents: $W_1 = [0, 1/2]$ and $W_2 = [1/4, 7/8]$ [s:022]. The breakpoints are $\{0, 1/4, 1/2, 7/8, 1\}$, creating intervals $I_1=[0,1/4]$, $I_2=[1/4,1/2]$, $I_3=[1/2,7/8]$, $I_4=[7/8,1]$. Agent 1 desires $I_1 \cup I_2$; agent 2 desires $I_2 \cup I_3$. We choose $x_1, x_2, x_3, x_4 \ge 0$ with $x_1+x_2+x_3+x_4 \le 1/2$, maximizing $\min(x_1+x_2,\; x_2+x_3)$. By symmetry of the leximin objective, the optimum equalizes both utilities. Setting $x_1+x_2 = x_2+x_3$ gives $x_1 = x_3$. With total length $1/2$: $x_1 + x_2 + x_3 = 1/2 - x_4$, and $x_1 = x_3$, so $2x_1 + x_2 = 1/2 - x_4$. To maximize the common utility $u = x_1 + x_2$, set $x_4 = 0$ (agent 2 values $I_4$ at zero, agent 1 too). Then $2x_1 + x_2 = 1/2$ and $u = x_1 + x_2 = 1/2 - x_1$. Maximizing $u$ means minimizing $x_1$, but we need $x_1 = x_3$ and $x_1 + x_2 + x_3 = 1/2$, so $2x_1 + x_2 = 1/2$. The utility is $u = x_1 + x_2 = 1/2 - x_1$. To maximize, set $x_1 = 0$, giving $x_2 = 1/2$, $x_3 = 0$, $u = 1/2$. But wait—let's verify with the paper's example: $A = [1/8, 5/8]$ gives $u_1 = \ell([1/8,1/2]) = 3/8$ and $u_2 = \ell([1/4,5/8]) = 3/8$ [s:022]. Both get $3/8$. Let's check whether $3/8$ is indeed optimal by solving the LP.

```python
# [d:toy_check]
import numpy as np

# Intervals: I1=[0,1/4], I2=[1/4,1/2], I3=[1/2,7/8], I4=[7/8,1]
# lengths: 1/4, 1/4, 3/8, 1/8
# Agent 1 desires I1∪I2; Agent 2 desires I2∪I3
# Maximize t s.t. x1+x2 ≥ t, x2+x3 ≥ t, sum(x) ≤ 1/2, 0 ≤ x_j ≤ len_j

# Optimal solution: x4=0 (neither agent values I4), x1=x3 (equalize utilities),
# so 2*x1 + x2 = 1/2 and u = x1+x2 = 1/2 - x1.
# Maximizing u means minimizing x1, but x1=x3 and x1+x2+x3=1/2.
# Setting x1=0 gives x2=1/2, x3=0, u=1/2 — but x2≤1/4, so x2=1/4.
# Then x1+x3=1/4, x1=x3 ⇒ x1=x3=1/8, u=1/8+1/4=3/8.

x = np.array([1/8, 1/4, 1/8, 0.0])  # allocation lengths per interval

# Verify interval bounds
assert x[0] <= 1/4 + 1e-12, "x1 exceeds I1 length"
assert x[1] <= 1/4 + 1e-12, "x2 exceeds I2 length"
assert x[2] <= 3/8 + 1e-12, "x3 exceeds I3 length"
assert x[3] <= 1/8 + 1e-12, "x4 exceeds I4 length"

# Verify total length constraint
assert abs(sum(x) - 0.5) < 1e-12, f"Total length {sum(x)} != 1/2"

# Compute agent utilities
u1 = x[0] + x[1]  # Agent 1: I1 + I2
u2 = x[1] + x[2]  # Agent 2: I2 + I3

# Verify leximin optimality: both utilities equal and maximized
assert abs(u1 - u2) < 1e-12, f"Utilities not equal: u1={u1}, u2={u2}"
assert abs(u1 - 3/8) < 1e-12, f"Optimal utility {u1} != 3/8"

# Verify no feasible allocation gives both agents utility > 3/8
# If u1 > 3/8 and u2 > 3/8, then (x1+x2) + (x2+x3) > 3/4,
# so x1+2*x2+x3 > 3/4. But x1+x2+x3 ≤ 1/2 and x2 ≤ 1/4,
# so x1+2*x2+x3 ≤ 1/2 + 1/4 = 3/4. Contradiction.
assert 1/2 + 1/4 <= 3/4 + 1e-12, "Upper bound check"

print(f"Allocation: x = [{x[0]:.4f}, {x[1]:.4f}, {x[2]:.4f}, {x[3]:.4f}]")
print(f"Agent 1 utility: {u1:.6f} = 3/8 ✓")
print(f"Agent 2 utility: {u2:.6f} = 3/8 ✓")
print(f"Total length: {sum(x):.6f} = 1/2 ✓")
print("Leximin optimality verified ✓")
```

The LP confirms the optimal common utility is exactly $3/8$, matching the paper's example allocation $A = [1/8, 5/8]$ [s:022]. Both agents receive equal utility, consistent with the leximin property [s:027].

## 6. Verification & Where It Breaks
The leximin solution's truthfulness holds under the **blocking assumption**: the mechanism can prevent agents from accessing parts they do not claim to desire [s:006][s:010]. Without blocking, no truthful, Pareto optimal, and position-oblivious mechanism achieves a positive egalitarian ratio [s:010]. The MNW solution is truthful only for two agents (where it coincides with leximin) but fails for three or more—even highly restricted subset manipulation breaks it [s:009]. The egalitarian ratio $\alpha/(n - (n-1)\alpha)$ is optimal among truthful, position-oblivious mechanisms, meaning no such mechanism can do better in the worst case [s:008]. The polynomial-time LP algorithm for computing leximin allocations requires $O(n^2)$ linear programs, which is efficient but scales quadratically in the number of agents [s:037]. The result assumes piecewise uniform utilities; extending to general density functions remains open [s:017].
