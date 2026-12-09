---
schema_version: '2.1'
id: ARXIV-2102.02931
kind: solved_problem
title: Cutoff stability under distributional constraints with an application to summer
  internship matching
year: 2021
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f757dfb286222cd0103efecce1979aec83ef0a1d19130ef182bd0e9c8c09c269
one_sentence_insight: Modeling supervisor budgets as a divisible funding flow reduces
  matching feasibility to a polynomial-time network flow problem, enabling computation
  of a cutoff stable matching that always exists.
the_trick: The authors construct a funding flow graph where source-to-supervisor edges
  carry budget capacities and project-to-sink edges carry matched-applicant demands,
  turning the feasibility check into a max-flow computation solvable in polynomial
  time. They then define "cutoff stability"—an intermediate concept between weak and
  strong stability—guaranteed to exist whenever the model satisfies heredity, and
  provide a polynomial-time algorithm to compute it for the SIP model.
counterfactual: Without the network flow formulation, verifying whether a matching
  is feasible requires solving a system of linear inequalities with no polynomial-time
  guarantee, causing any search for a stable matching to face combinatorial explosion.
  Moreover, strongly stable matchings are proven NP-hard to even check for existence,
  so a solution might not exist at all.
enabling_conditions:
- Supervisor budgets are modeled as infinitely divisible continuous funding amounts
  rather than discrete units.
- The SIP model satisfies the heredity property (if a matching is feasible, any matching
  with fewer applicants per project is also feasible).
- A polynomial-time max-flow algorithm (Edmonds-Karp) is available for the funding
  flow graph construction.
- Cutoff stability is defined as a strictly weaker concept than strong stability,
  sidestepping the NP-hardness of strong stability existence.
problem_structure:
  objects: Two-sided matching market with applicants, projects, and supervisors; each
    supervisor has a divisible budget shared across their supervised projects; each
    project has a capacity for matched applicants.
  unknown: A stable matching assignment (applicant-to-project pairs) together with
    a feasible funding allocation from supervisors to projects.
  constraints: Each project can accept an applicant only if its supervisors collectively
    contribute at least one unit of funding per matched applicant; supervisor total
    contributions cannot exceed their budget; the matching must satisfy heredity (feasibility
    is downward-closed in matched applicants per project).
  objective: Find a matching that is cutoff stable (no blocking pair under minimal
    cutoff scores) and feasible (a valid funding allocation exists), computed in polynomial
    time.
  regime: Finite discrete matching market with continuous (divisible) budget allocations;
    polynomial-time regime in the number of supervisors and projects.
  invariants: The heredity property is invariant under the SIP model's budget constraints;
    total funding supply from supervisors is fixed; max-flow value in the funding
    graph equals total matched applicants if and only if the matching is feasible.
failed_attempts:
- approach: Strong stability as the target solution concept
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Checking the existence of a strongly stable matching is NP-hard for
    the Regional Quotas model (a special case of SIP), meaning no efficient algorithm
    can determine whether one exists, and a strongly stable matching may not exist
    at all.
  span: s:010
- approach: Deferred Acceptance algorithm applied directly
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard Deferred Acceptance cannot handle the complex, non-transferable
    budget constraints where supervisors share divisible funding across projects,
    making it inapplicable to the SIP model.
  span: s:008
- approach: Direct feasibility verification via linear inequality systems
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without a polynomial-time method to verify matching feasibility,
    any algorithm searching for a stable matching would be stuck in a combinatorial
    explosion of infeasible states, as checking feasibility involves solving a system
    of linear inequalities with no efficient guarantee.
  span: s:035
operator_interface:
  requires:
  - A bipartite assignment structure with a shared divisible resource pool across
    one side's sub-units
  - A heredity property (feasibility is downward-closed in demand)
  - Polynomial-time max-flow oracle on the induced funding graph
  produces:
  - A cutoff-stable matching guaranteed to exist under heredity
  - Polynomial-time feasibility certificate (max-flow equals total demand)
  - Egalitarian resource-allocation among sub-units
  conflicts_with:
  - Markets requiring strong stability (existence is NP-hard even to verify)
  - Instances where indivisible (integer) resource constraints are mandatory and budgets
    are non-integer
  - Settings where agents can strategically misreport resource endowments
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A constrained bipartite assignment problem with shared divisible
    budgets is reduced to a polynomial-time max-flow feasibility oracle, enabling
    the definition and computation of a new stability concept (cutoff stability) that
    is guaranteed to exist under heredity.

    '
  before_state: 'A two-sided assignment market where one side''s agents share a finite
    divisible resource pool across their assigned sub-units, with a stability notion
    (strong stability) that may not exist and whose existence is NP-hard to verify.

    '
  obstacle: 'Strong stability may fail to exist entirely, and verifying feasibility
    of a candidate matching requires solving a system of linear inequalities over
    the shared budget constraints — a combinatorial explosion without a polynomial-time
    oracle.

    '
  transformation: '(1) Construct a funding-flow graph mapping source→supervisors (capacity
    = budget)→projects (infinite capacity)→sink (capacity = matched demand). (2) Invoke
    max-flow min-cut to certify feasibility in O(max{|S|,|P|}³). (3) Define cutoff
    stability via minimal cutoff scores, sitting strictly between weak and strong
    stability. (4) Prove existence under heredity and provide a polynomial-time algorithm
    for the constrained model.

    '
  invariant_exploited: 'The heredity property — feasibility is downward-closed in
    per-project demand — guarantees that a cutoff-stable matching always exists, because
    any feasible matching can be relaxed to satisfy cutoff thresholds without violating
    budget constraints.

    '
  cost_paid: 'Finding the maximum-size cutoff-stable matching remains NP-hard (MILP
    required for optimality); the polynomial-time algorithm finds a cutoff-stable
    matching but not necessarily a maximum-cardinality one. Divisibility of budgets
    is assumed (though integer solutions exist when budgets are integers).

    '
  preconditions:
  - The assignment model satisfies heredity (downward-closed feasibility)
  - Resources are divisible (or budgets are integers guaranteeing integer allocations)
  - A polynomial-time max-flow algorithm is available on the induced graph
  - Agents do not strategically misreport resource endowments
  failure_modes:
  - If heredity is violated, cutoff stability may fail to exist
  - If budgets are indivisible and non-integer, the flow relaxation may produce fractional
    allocations with no integer rounding guarantee
  - Maximizing the size of the cutoff-stable matching is NP-hard, so the polynomial-time
    algorithm may return a suboptimal-cardinality matching
  - Strategic misreporting of budgets by resource holders can break incentive compatibility
sources:
- id: ARXIV-2102.02931
  title: Cutoff stability under distributional constraints with an application to
    summer internship matching
  url: https://arxiv.org/abs/2102.02931
solves:
- P-cutoff-stability-under-distributional-constraints-with-a
uses:
- max-flow-min-cut-feasibility-oracle
- heredity-monotone-feasibility
- cutoff-threshold-stability
breaks_obstacle:
- nonexistence-of-strong-stability-under-heredity
- combinatorial-explosion-of-feasibility-checking
depends_on: []
combines_with:
- ARXIV-2605.22865
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.65
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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

- **One-Sentence Insight:** By modeling supervisor budgets as a divisible funding flow, one can reduce the feasibility check of a matching to a polynomial-time network flow problem, enabling the computation of a new solution concept called cutoff stability that always exists under heredity constraints [s:035][s:037].
- **The Trick:** The authors introduce "cutoff stability," an intermediate stability concept between weak and strong stability, which is guaranteed to exist for any matching model satisfying heredity, and provide a polynomial-time algorithm to compute it for the Summer Internship Problem (SIP) [s:013][s:012].
- **Counterfactual:** Without the network flow formulation for budget feasibility, checking if a matching is valid would be computationally intractable in this model, and finding a strongly stable matching is proven to be NP-hard, meaning a solution might not even exist [s:010][s:037].

## 1. What Was the Problem?

The core problem is the **Summer Internship Matching Problem (SIP)**, a two-sided matching market where students are matched to projects supervised by faculty members [s:005]. Unlike standard matching markets, this model introduces a critical constraint: supervisors have limited budgets ($q_s$) that they must share across their projects ($P_s$) [s:027]. A project $p$ can only accept an applicant if its supervisors collectively contribute enough funding (one unit per applicant) [s:031]. This creates a complex feasibility constraint where a matching is only valid if a feasible funding allocation exists [s:030]. The challenge lies in finding a matching that is both stable (no applicant-project pair prefers each other over their current assignments given the constraints) and feasible [s:008]. The authors note that standard algorithms like Deferred Acceptance fail here because they cannot handle these complex, non-transferable budget constraints [s:008]. Furthermore, the model sits between the "Regional Quotas" (REG) model and the general "Heredity" (HER) model of Kamada and Kojima, requiring a solution that respects the specific divisibility of supervisor budgets [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior approaches struggled because the standard definition of **strong stability** often fails to exist in constrained matching markets [s:010]. The authors prove that checking the existence of a strongly stable matching is **NP-hard** for the Regional Quotas (REG) model, which is a special case of their SIP model [s:010]. This implies that for the Summer Internship Problem, we cannot guarantee a solution that satisfies strong stability, nor can we efficiently check if one exists [s:003]. While **weak stability** was studied for the general HER model, the specific structure of SIP—with divisible budgets—required a more tailored approach [s:011]. The bottleneck was computational: verifying if a matching is feasible (i.e., if supervisors have enough money) involves checking a system of linear inequalities [s:030]. Without a polynomial-time method to verify this feasibility, any algorithm searching for a stable matching would be stuck in a combinatorial explosion of infeasible states [s:035].

## 3. What Solution Worked

The solution involves three key components: a **network flow formulation** for feasibility, the definition of **cutoff stability**, and a **polynomial-time algorithm** to find it [s:012]. First, the authors reduce the feasibility check to a max-flow problem on a "funding flow graph" $G_M$, proving it can be done in $O(\max\{|S|,|P|\}^3)$ time [s:036][s:037]. Second, they introduce **cutoff stability**, a concept where the matching is induced by "minimal cutoffs" (scores), sitting strictly between weak and strong stability [s:013]. Third, they demonstrate that a cutoff stable matching **always exists** for any model satisfying heredity (like SIP) [s:003]. They provide an algorithm to compute this matching, which runs in polynomial time for the SIP model [s:013]. Finally, they address fairness by providing a method for the **egalitarian allocation** of supervisor funds, ensuring the financial burden is shared fairly among projects [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1.  **Modeling as Network Flow:** The authors construct a graph $G_M$ where the source $s^*$ connects to supervisors $s$ with capacity equal to their budget $q_s$ [s:036]. Supervisors connect to their projects $p$ with infinite capacity, and projects connect to the sink $t^*$ with capacity equal to the number of matched applicants $|M(p)|$ [s:036].
2.  **Feasibility Verification:** A matching $M$ is feasible if and only if the maximum flow from $s^*$ to $t^*$ equals the total number of matched applicants $|M|$ [s:037]. This works because the flow represents the funding $x_{s,p}$ allocated from supervisors to projects [s:038].
3.  **Heredity Property:** The SIP model satisfies the **heredity** property, meaning if a matching is feasible, any matching with fewer applicants per project is also feasible [s:041]. This property is crucial because it guarantees the existence of the cutoff stable matching [s:003].
4.  **Cutoff Stability Definition:** The algorithm seeks a matching defined by cutoff scores where no applicant can improve by outbidding the cutoff (weak stability logic) but respects the minimal funding requirements (cutoff stability) [s:013].
5.  **Algorithm Execution:** The algorithm utilizes the polynomial-time feasibility oracle to search for this stable state [s:011].
6.  **Optimization (MILP):** For finding the *maximum size* cutoff stable matching, the problem is NP-hard, so the authors provide a Mixed Integer Linear Program (MILP) formulation to solve it optimally for smaller instances [s:003].

## 5. Concrete Walkthrough / Core Equation

We verify the feasibility of a matching using the **Max-Flow Min-Cut** logic described in the paper [s:037]. Consider the example instance from `[s:033]`: applicants $a_1, a_2$; projects $p_1, p_2$ (capacity $c=1$); supervisors $s_1$ (budget $0.7$) and $s_2$ (budget $0.5$); supervision $s_1 \to \{p_1, p_2\}$, $s_2 \to \{p_2\}$ [d:toy_check].

**Scenario A — Infeasible matching** $M = \{(a_1, p_2), (a_2, p_2)\}$: Project $p_2$ needs $|M(p_2)| = 2$ units of funding, but total supply for $p_2$ is only $0.7 + 0.5 = 1.2$, so $1.2 < 2$ and the matching is infeasible [d:toy_check].

**Scenario B — Feasible matching** $M' = \{(a_1, p_2)\}$: Project $p_2$ needs 1 unit, and total supply is $1.2 \ge 1$, so the matching is feasible [d:toy_check].

The Python code below implements a pure-Python Edmonds-Karp max-flow (no external dependencies beyond `numpy`) to verify the core feasibility relation from `[s:037]`: a matching is feasible if and only if the max-flow in $G_M$ equals $|M|$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from collections import defaultdict

def edmonds_karp(capacity, source, sink):
    """Pure-Python Edmonds-Karp max-flow (BFS augmenting paths)."""
    residual = defaultdict(float)
    nodes = set()
    for (u, v), c in capacity.items():
        residual[(u, v)] += c
        residual[(v, u)]  # ensure reverse key exists with 0
        nodes.add(u)
        nodes.add(v)

    total_flow = 0.0
    while True:
        # BFS to find augmenting path from source to sink
        parent = {source: None}
        queue = [source]
        found = False
        for node in queue:
            if node == sink:
                found = True
                break
            for neighbor in nodes:
                if neighbor not in parent and residual[(node, neighbor)] > 1e-9:
                    parent[neighbor] = node
                    queue.append(neighbor)
        if not found:
            break
        # Find bottleneck along augmenting path
        path_flow = float('inf')
        node = sink
        while parent[node] is not None:
            path_flow = min(path_flow, residual[(parent[node], node)])
            node = parent[node]
        # Update residual capacities along path
        node = sink
        while parent[node] is not None:
            residual[(parent[node], node)] -= path_flow
            residual[(node, parent[node])] += path_flow
            node = parent[node]
        total_flow += path_flow
    return total_flow

INF = 1e9

# Instance from [s:033]: s1 budget=0.7, s2 budget=0.5
# s1 supervises {p1, p2}, s2 supervises {p2}
# Scenario B: matching M' = {(a1, p2)} -> p2 demand=1, p1 demand=0
capacity_feasible = {
    ('s*', 's1'): 0.7,   # s1 budget [s:033]
    ('s*', 's2'): 0.5,   # s2 budget [s:033]
    ('s1', 'p1'): INF,   # s1 supervises p1 [s:033]
    ('s1', 'p2'): INF,   # s1 supervises p2 [s:033]
    ('s2', 'p2'): INF,   # s2 supervises p2 [s:033]
    ('p1', 't*'): 0,     # p1 demand = 0 (no applicant matched to p1)
    ('p2', 't*'): 1,     # p2 demand = 1 (one applicant matched)
}

max_flow_feasible = edmonds_karp(capacity_feasible, 's*', 't*')
demand_feasible = 1  # |M'| = 1

# Core theorem [s:037]: M feasible iff max-flow == |M|
assert abs(max_flow_feasible - demand_feasible) < 1e-9, \
    f"Feasible matching check failed: max_flow={max_flow_feasible}, demand={demand_feasible}"

# Scenario A: matching M = {(a1,p2),(a2,p2)} -> p2 demand=2 (infeasible)
capacity_infeasible = dict(capacity_feasible)
capacity_infeasible[('p2', 't*')] = 2  # demand = 2

max_flow_infeasible = edmonds_karp(capacity_infeasible, 's*', 't*')
demand_infeasible = 2

# Should be infeasible: max_flow < demand
assert max_flow_infeasible < demand_infeasible - 1e-9, \
    f"Should be infeasible: max_flow={max_flow_infeasible}, demand={demand_infeasible}"

print(f"Feasible matching:   max_flow={max_flow_feasible}, demand={demand_feasible} -> FEASIBLE")
print(f"Infeasible matching: max_flow={max_flow_infeasible}, demand={demand_infeasible} -> INFEASIBLE")
print("All assertions passed.")
```

## 6. Verification & Where It Breaks

The solution is verified by the **polynomial time complexity** of the feasibility check, $O(\max\{|S|,|P|\}^3)$, which allows the algorithm to scale efficiently with the number of supervisors and projects [s:037]. The existence of the cutoff stable matching is theoretically guaranteed by the **heredity property** of the SIP model, which the authors prove holds for their budget constraints [s:041][s:003]. However, the solution breaks down or faces hardness when trying to find the **maximum size** cutoff stable matching; the authors prove this optimization problem is **NP-hard**, even for the simpler REG model [s:013]. Additionally, while the funding is modeled as infinitely divisible, real-world constraints might require integer allocations, though the authors note that integer funding allocations exist if supervisor budgets are integers [s:040]. The model also assumes supervisors cannot strategize by misreporting budgets, which is a strong assumption [s:027].
