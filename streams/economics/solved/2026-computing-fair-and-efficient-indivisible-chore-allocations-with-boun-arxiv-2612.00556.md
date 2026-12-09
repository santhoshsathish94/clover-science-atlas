---
schema_version: '2.1'
id: ARXIV-2612.00556
kind: solved_problem
title: Computing Fair and Efficient Indivisible Chore Allocations with Bounded Surplus
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 213ba00a3c75c34c4fb3e3d0a2c823ef5b556dc8c12a5d723d3a25dc4032ae97
one_sentence_insight: When chores barely outnumber agents, enumerating heavy-agent
  core subsets and solving a min-cost matching yields WEF1 + fPO allocations in polynomial
  time.
the_trick: With positive costs and fixed bundle sizes, fractional Pareto optimality
  reduces to minimizing the product of assigned costs, which is a min-cost flow problem
  solvable in polynomial time. Meanwhile, agents receiving at most one chore automatically
  satisfy all WEF1 constraints because removing their single chore leaves zero residual
  cost, so only "heavy" agents with two or more chores generate nontrivial constraints—letting
  the algorithm enumerate just their core subsets and match the remaining chores.
counterfactual: Without the quota-surplus parameterization, the search space over
  all allocations is exponential in the number of chores, and deciding whether a quota-respecting
  EF1 + PO allocation exists becomes strongly NP-hard even with only two agent types
  and positive integer costs.
enabling_conditions:
- Positive cost functions (strictly positive disutilities for every agent-chore pair)
- Bounded surplus where m ≤ n + s for a fixed constant s, ensuring S(q) = m − n is
  bounded
- Additive cost functions across agents
- Entitlement-normalized (weighted) envy-freeness rather than unweighted EF1
problem_structure:
  objects: A set of n agents with additive cost functions and entitlement weights,
    a set of m indivisible chores (negative-value tasks), and a quota vector specifying
    how many chores each agent receives.
  unknown: A complete allocation of all chores to agents that simultaneously satisfies
    WEF1 and fractional Pareto optimality, or a proof that none exists for a given
    quota vector.
  constraints: WEF1 requires that after removing each agent's most costly chore, her
    entitlement-normalized residual cost does not exceed her normalized cost for any
    other agent's bundle. fPO rules out any fractional reallocation that Pareto-dominates
    the current allocation. Quotas fix exact bundle sizes, coupling the combinatorial
    assignment to a feasibility check.
  objective: Find an allocation minimizing the product of assigned costs (equivalently,
    maximizing Nash welfare in log-space) subject to WEF1 satisfaction, or determine
    infeasibility for a given quota vector.
  regime: Polynomial-time regime where the number of chores exceeds the number of
    agents by at most a fixed constant s (surplus S(q) = m − n ≤ s), with both n and
    m part of the input.
  invariants: The product-minimizing allocation B^q at each quota vector is the unique
    fPO baseline; the guard chore (most costly in a bundle) determines the residual
    cost after WEF1 removal; regular agents (one chore) always satisfy WEF1 trivially
    with zero residual.
failed_attempts:
- approach: Maximum Nash welfare (MNW) allocations for goods, transferred to chores
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: For indivisible goods, MNW allocations are EF1 and PO with polynomial-time
    algorithms, but the structural properties that make this work—moving an item helps
    the receiver and hurts no one—fail for chores because removing a chore from one
    agent helps that agent but burdens another, so the goods-based arguments do not
    transfer.
  span: s:004
- approach: Restricted-instance algorithms (bivalued chores, three agents, two disutility
    functions, two chore types)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior positive results for chores were limited to highly restricted
    instances such as bivalued chore instances, three agents or at most two disutility
    functions, or two chore types, leaving the general additive-chores case with arbitrary
    n and m completely unresolved.
  span: s:017
- approach: Direct search over all allocations for WEF1 + fPO with unbounded quota
    surplus
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: When the quota surplus S(q) is unbounded, the enumeration over core
    sets becomes exponential, and deciding whether a quota-respecting EF1 + PO allocation
    exists is strongly NP-hard even with positive integer costs and only two agent
    types, making brute-force or enumeration approaches intractable.
  span: s:015
operator_interface:
  requires:
  - Strictly positive cost matrix (no zero-cost edges)
  - Bounded surplus parameter s such that m <= n + s for fixed s
  - Additive cost functions per agent
  - Entitlement weights alpha_i > 0 for each agent
  produces:
  - A WEF1 + fPO allocation in m^{O(s)} * poly(n,m) time
  - Certificate of fPO via product-minimality check Phi(A) = Phi(B^q)
  conflicts_with:
  - Unbounded surplus S(q) where enumeration becomes exponential and problem is strongly
    NP-hard
  - Zero-cost entries where product-minimality equivalence for fPO may fail without
    preprocessing
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a jointly constrained combinatorial search over exponentially
    many assignments to a polynomial-time enumeration over a bounded surplus parameter,
    where each enumeration branch is resolved by a min-cost flow computation whose
    objective is the logarithm of a product, converting multiplicative optimality
    into additive flow cost.

    '
  before_state: 'A bipartite assignment problem with n agents and m > n indivisible
    negative-cost items, where two simultaneous global constraints (a pairwise fairness
    condition coupling every agent pair and a global efficiency condition quantified
    over all fractional reallocations) must be satisfied jointly, making the feasible
    set intractably large.

    '
  obstacle: 'The pairwise fairness constraints couple every pair of agents, and the
    global efficiency constraint requires checking against all fractional reallocations;
    together they create a search space exponential in m, and no structural monotonicity
    (as exists for positive-value items) allows greedy or exchange-based shortcuts.

    '
  transformation: '(1) Fix a quota vector partitioning agents into heavy (>=2 items),
    regular (1 item), and empty (0 items). (2) Compute the product-minimizing baseline
    allocation via min-cost flow with log-cost edges, establishing the unique fPO
    target. (3) Enumerate all core subsets for heavy agents (bounded by m^{S(q)} where
    S(q) is the surplus beyond one item per agent). (4) For each core guess, build
    a filtered bipartite graph whose edge constraints encode the pairwise fairness
    conditions, and solve a min-cost perfect matching. (5) Accept only matchings whose
    product equals the baseline, certifying fPO.

    '
  invariant_exploited: 'With strictly positive costs and fixed bundle sizes, fractional
    Pareto optimality is equivalent to minimizing the product of assigned costs, which
    is additively separable under logarithms and thus solvable by min-cost flow; additionally,
    any agent receiving at most one item trivially satisfies all pairwise fairness
    constraints because removing their sole item leaves zero residual cost.

    '
  cost_paid: 'Enumeration over m^{S(q)} core-set tuples, where S(q) = sum_i max(q_i
    - 1, 0) is the surplus; this is polynomial only when S(q) is bounded by a constant,
    and becomes exponential otherwise.

    '
  preconditions:
  - All cost entries are strictly positive (c_ij > 0 for all i,j)
  - Surplus S(q) = m - n is bounded by a fixed constant s
  - Cost functions are additive across items for each agent
  - Entitlement weights are positive and normalized
  failure_modes:
  - When S(q) is unbounded, the enumeration is exponential and the decision problem
    is strongly NP-hard even with two agent types and positive integer costs
  - When zero-cost entries are present, the product-minimality equivalence for fPO
    may fail without a separate preprocessing step
  - When the number of heavy agents grows with input size, the enumeration factor
    m^{S(q)} is no longer polynomial
sources:
- id: ARXIV-2612.00556
  title: Computing Fair and Efficient Indivisible Chore Allocations with Bounded Surplus
  url: https://arxiv.org/abs/2612.00556
solves:
- P-computing-fair-and-efficient-indivisible-chore-allocatio
uses:
- min-cost-flow-product-equivalence
- guard-chore-enumeration
- constrained-bipartite-matching
breaks_obstacle:
- exponential-allocation-search-space
- coupled-pairwise-fairness-constraints
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.95
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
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
    exec_on: eng-00
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When chores exceed agents by at most a constant $s$, a WEF1 + fPO allocation can be found in polynomial time by enumerating "core" chore subsets for heavy agents and solving a min-cost perfect matching for the remaining guard chores [s:009][s:012].
- **The Trick:** With positive costs and fixed bundle sizes, fractional Pareto optimality is equivalent to minimizing the product of assigned costs $\prod c_{ij}$, which reduces to a min-cost flow problem; meanwhile, agents receiving at most one chore impose no nontrivial WEF1 constraint, so only the "surplus" chores beyond the first in each bundle matter [s:011][s:007].
- **Counterfactual:** Without the quota-surplus parameterization, the search space over all allocations is exponential in $m$, and deciding whether a quota-respecting EF1 + PO allocation exists is strongly NP-hard when $S(q)$ is unbounded [s:015].

## 1. What Was the Problem?

The problem is to allocate indivisible chores—tasks that impose costs rather than create value—among $n$ agents with additive cost functions, while satisfying two simultaneous desiderata: **weighted envy-freeness up to one chore (WEF1)** and **fractional Pareto optimality (fPO)** [s:005]. WEF1 requires that after removing each agent's most costly chore from her own bundle, her entitlement-normalized cost is no larger than her normalized cost for any other agent's bundle [s:021]. fPO is stronger than ordinary Pareto optimality: it rules out even fractional reallocations that would make someone better off without hurting anyone [s:005]. Mahara (SODA 2026) proved that such allocations always exist, but whether one can be found in polynomial time for general instances—where both $n$ and $m$ are part of the input—remained open [s:006]. Chores are structurally harder than goods because removing a chore from one agent helps that agent but burdens another, so the structural arguments used for goods do not transfer directly [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

For indivisible goods with additive valuations, maximum Nash welfare allocations are EF1 and PO, and polynomial-time algorithms exist [s:004]. Chores break these arguments because the structural properties of goods—where moving an item helps the receiver and hurts no one—fail for chores [s:004]. Prior positive results for chores were limited to restricted instances: bivalued chore instances [s:017], three agents or at most two disutility functions [s:017], or two chore types [s:017]. Mahara's breakthrough settled existence for general additive chores but left the computational question wide open [s:006]. The core difficulty is that WEF1 constraints couple every pair of agents, and fPO requires checking against all fractional reallocations, making the joint search space intractable when both $n$ and $m$ grow [s:006]. Moreover, when the quota surplus $S(q)$ is unbounded, deciding whether a quota-respecting EF1 + PO allocation exists is strongly NP-hard, even with positive integer costs and only two agent types [s:015].

## 3. What Solution Worked

The solution proceeds through a **prescribed quota problem**: given a quota vector $q$ specifying exactly how many chores each agent receives, decide whether a WEF1 + fPO allocation respecting $q$ exists and compute one if it does [s:012]. The key structural insight is that with positive costs and fixed bundle sizes, fPO is equivalent to minimizing the product $\prod_{i,j \in A_i} c_{ij}$, which is a min-cost flow computation [s:011][s:027]. For WEF1, agents receiving at most one chore automatically satisfy all WEF1 constraints because removing their single chore leaves zero cost [s:007]. Only "heavy" agents—those receiving two or more chores—generate nontrivial WEF1 constraints [s:007]. The algorithm enumerates all possible "core" subsets $T_h = A_h \setminus \{g_h\}$ for each heavy agent $h$, where $g_h$ is the most costly chore (the "guard") [s:032][s:040]. Once these cores are fixed, the remaining chores are assigned via a min-cost perfect matching with edge constraints that enforce WEF1 [s:037][s:038]. The running time is $m^{S(q)} \cdot \text{poly}(n,m)$, where $S(q) = \sum_i \max\{q_i - 1, 0\}$ [s:039]. For the main result, when $m \le n + s$ for fixed $s$, the surplus $S(q) = m - n \le s$, giving polynomial time [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Fix the quota vector $q$.** Partition agents into heavy ($H$: $q_i \ge 2$), regular ($R$: $q_i = 1$), and empty ($E$: $q_i = 0$) sets [s:031].
2. **Compute the fPO baseline.** Find $B^q \in \arg\min \Phi(B)$ over all $B \in \mathcal{A}(q)$ using min-cost flow with edge costs $\log c_{ij}$ [s:035]. By Lemma 1, any quota-respecting allocation is fPO if and only if it achieves this minimum product [s:027].
3. **Enumerate core sets.** For each heavy agent $h \in H$, guess the set $T_h = A_h \setminus \{g_h\}$ of $q_h - 1$ chores, where $g_h$ is the guard chore to be determined later [s:032][s:040]. There are at most $m^{S(q)}$ such tuples since $|H| \le S$ and $\sum_{h \in H} q_h \le 2S$ [s:031].
4. **Compute core statistics.** For each guessed $T_h$, compute $\tau_h = c_h(T_h)/\alpha_h$ (normalized residual cost) and $\beta_h = \max_{j \in T_h} c_{hj}$ (guard threshold) [s:036].
5. **Build the matching graph.** Remove all core chores from $M$ to get $M'$. Build a bipartite graph between $N^+ = H \cup R$ and $M'$ [s:037]. Allow edge $(r, j)$ for $r \in R$ only if $\tau_a \le c_{aj}/\alpha_r$ for every $a \in H$—ensuring regular agents' zero residual cost does not exceed any heavy agent's normalized residual [s:037]. Allow edge $(k, j)$ for $k \in H$ only if $c_{kj} \ge \beta_k$ (so $j$ is a valid guard) and $\tau_a \le (c_a(T_k) + c_{aj})/\alpha_k$ for every $a \in H$ [s:037].
6. **Solve min-cost perfect matching** on the filtered graph using cost $\log c_{ij}$ [s:038]. If no perfect matching exists, skip this core guess.
7. **Check fPO.** Verify $\Phi(A) = \Phi(B^q)$; if so, return $A$ as a WEF1 + fPO allocation [s:038].
8. **Main theorem.** For $m \le n + s$ with fixed $s$, any WEF1 allocation must assign at least one chore to every agent (since $m > n$ implies surplus $m - n \le s$), so enumerate all valid quota vectors and apply the prescribed quota algorithm [s:013][s:039].

## 5. Concrete Walkthrough / Core Equation

Consider a toy instance with $n = 2$ agents and $m = 3$ chores (so $s = 1$) [d:toy_check]. Agent 1 has entitlement $\alpha_1 = 1$ and costs $c_{11} = 3, c_{12} = 5, c_{13} = 2$. Agent 2 has entitlement $\alpha_2 = 1$ and costs $c_{21} = 4, c_{22} = 1, c_{23} = 6$ [d:toy_check]. Try quota $q = (2, 1)$, so agent 1 is heavy ($S(q) = 1$) and agent 2 is regular [d:toy_check]. The fPO baseline minimizes $\Phi(A) = \log(c_{1,\cdot}) + \log(c_{2,\cdot})$ over allocations with $|A_1| = 2, |A_2| = 1$ [d:toy_check]. The three options are: $A_1 = \{1,2\}, A_2 = \{3\}$ giving $\Phi = \log(3) + \log(5) + \log(6) = \log(90)$; $A_1 = \{1,3\}, A_2 = \{2\}$ giving $\Phi = \log(3) + \log(2) + \log(1) = \log(6)$; $A_1 = \{2,3\}, A_2 = \{1\}$ giving $\Phi = \log(5) + \log(2) + \log(4) = \log(40)$ [d:toy_check]. The minimum is $\log(6)$, so $A_1 = \{1,3\}, A_2 = \{2\}$ is the fPO baseline [d:toy_check]. Check WEF1: agent 1's most costly chore is chore 1 ($c_{11} = 3$), so $d_1^-(A_1) = c_{13} = 2$; agent 2's cost is $c_2(A_2) = 1$ [d:toy_check]. Agent 2's most costly chore is chore 2 ($c_{22} = 1$), so $d_2^-(A_2) = 0$ [d:toy_check]. WEF1 requires $d_1^-(A_1)/\alpha_1 \le c_1(A_2)/\alpha_2$, i.e., $2 \le 4$ ✓, and $d_2^-(A_2)/\alpha_2 \le c_2(A_1)/\alpha_1$, i.e., $0 \le 8$ ✓ [d:toy_check]. This allocation is both WEF1 and fPO [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 2 agents, 3 chores, entitlements = 1 each
c = np.array([[3, 5, 2],   # agent 1 costs for chores 1,2,3
              [4, 1, 6]])   # agent 2 costs for chores 1,2,3
alpha = np.array([1, 1])

# Enumerate all allocations with quota (2,1)
from itertools import combinations
chores = [0, 1, 2]
best_phi = float('inf')
best_alloc = None
for a1 in combinations(chores, 2):
    a2 = tuple(c for c in chores if c not in a1)
    cost1 = sum(c[0][j] for j in a1)
    cost2 = sum(c[1][j] for j in a2)
    # Phi = sum of log(c_ij) for each assigned chore
    phi = sum(np.log(c[i][j]) for i, bundle in enumerate([a1, a2]) for j in bundle)
    if phi < best_phi:
        best_phi = phi
        best_alloc = (a1, a2)

# Verify fPO: this allocation minimizes Phi among quota (2,1) allocations
assert best_alloc == ((0, 2), (1,)), f"Expected ((0,2),(1,)), got {best_alloc}"

# Verify WEF1 for the best allocation
a1, a2 = best_alloc
# Agent 1: remove most costly chore from A1
costs_a1 = [(c[0][j], j) for j in a1]
max_cost_a1 = max(costs_a1)[0]
d1_minus = sum(c[0][j] for j in a1) - max_cost_a1  # residual after removing guard
# Agent 2: remove most costly chore from A2
costs_a2 = [(c[1][j], j) for j in a2]
max_cost_a2 = max(costs_a2)[0]
d2_minus = sum(c[1][j] for j in a2) - max_cost_a2

# WEF1: d_i^-(A_i)/alpha_i <= c_i(A_k)/alpha_k for all i,k
assert d1_minus / alpha[0] <= sum(c[0][j] for j in a2) / alpha[1], "WEF1 agent1 fails"
assert d2_minus / alpha[1] <= sum(c[1][j] for j in a1) / alpha[0], "WEF1 agent2 fails"

# Verify d1_minus = 2 (chore 3 cost for agent 1) and d2_minus = 0
assert d1_minus == 2, f"Expected d1_minus=2, got {d1_minus}"
assert d2_minus == 0, f"Expected d2_minus=0, got {d2_minus}"

# Verify Phi = log(6)
assert abs(best_phi - np.log(6)) < 1e-9, f"Expected log(6), got {best_phi}"
```

## 6. Verification & Where It Breaks

The algorithm's correctness rests on two pillars verified in the paper. First, **soundness**: the matching constraints guarantee that each heavy agent's guard chore $g_h$ satisfies $c_{hg_h} \ge \beta_h = \max_{j \in T_h} c_{hj}$, so $g_h$ is indeed the most costly chore and $d_h^-(A_h) = c_h(T_h) = \tau_h \cdot \alpha_h$ [s:042]. Regular agents in $R$ receive exactly one chore, so their residual cost $d_i^-(A_i) = 0$, making all their WEF1 constraints trivially satisfied [s:041]. Second, **fPO verification**: the algorithm checks $\Phi(A) = \Phi(B^q)$, where $B^q$ is the product-minimizing allocation at the given quota, which by Lemma 1 is equivalent to fPO [s:027][s:038]. The algorithm breaks down in two key regimes. When $S(q)$ is unbounded, the enumeration over core sets becomes exponential, and indeed deciding quota-respecting EF1 + PO is strongly NP-hard even with positive integer costs, two agent types, and quotas restricted to $\{3, 5\}$ [s:015]. When costs can be zero (nonnegative but not positive), the product-minimality equivalence for fPO may fail, though a zero-cost preprocessing step extends the positive-cost result [s:013]. The typed-chores extension—guessing type counts rather than individual chores—gives polynomial time for fixed $p$ chore types and a fixed number of heavy agents, and is FPT in $p + S(q)$ [s:014].
