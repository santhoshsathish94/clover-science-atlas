---
schema_version: '2.1'
id: W2081278763
kind: solved_problem
title: Job Shop Scheduling by Simulated Annealing
year: 1992
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: b3cbfa7a852d1e4727a5e9e90a4fdbaf324bdeb1add9bf71889f69cadd6a5824
raw_observation:
  what_was_getting_in_the_way: The job shop scheduling problem is NP-hard and belongs to the more difficult
    members of that class; prior methods like priority dispatching rules and branch-and-bound get trapped
    in local minima when iterative improvement is applied to the disjunctive graph representation [s:003].
  what_changed: The authors generalized iterative improvement by allowing cost-increasing transitions
    with a non-zero probability governed by the Metropolis acceptance probability, so the search can escape
    local minima by occasionally accepting worse solutions [s:002].
  what_moved: For the notorious FIS2 instance (10 jobs × 10 machines), the algorithm found a globally
    minimal solution (cost 930) in 2 out of 5 runs, and for FIS3 the average best solution was almost
    11% better in cost than repeated iterative improvement [s:014][s:015].
one_sentence_insight: Accepting uphill moves with controlled probability lets the scheduler escape local
  optima in the disjunctive graph, turning a greedy search into an asymptotically convergent global optimizer.
the_trick: Restrict the neighbourhood to reversing only critical arcs in the disjunctive graph — this
  guarantees acyclicity (Lemma 2) and ensures every configuration can reach a globally minimal one via
  a finite sequence of transitions. Combined with the Metropolis acceptance rule, the search can climb
  out of local minima by occasionally accepting worse solutions, while the critical-arc restriction keeps
  every intermediate state feasible.
counterfactual: Without the probabilistic acceptance of cost-increasing moves, the algorithm degenerates
  to iterative improvement, which is easily outperformed by simulated annealing on larger instances, with
  the difference being significant and growing with problem size [s:015][s:016].
enabling_conditions:
- Disjunctive graph representation where orienting machine-conflict edges yields a feasible schedule iff
  the digraph is acyclic
- Critical-arc-only neighbourhood that guarantees acyclicity after reversal (Lemma 2) and bounds neighbourhood
  size to N − m
- Bellman-based longest-path labelling algorithm computing makespan in O(nm) time per configuration
- Metropolis acceptance criterion with tunable temperature controlling exploration-exploitation tradeoff
- Geometric cooling schedule with Markov chain length set to the largest neighbourhood size
- Proof that from any configuration a finite sequence of critical-arc reversals reaches a globally minimal
  configuration (asymptotic convergence without irreducibility)
problem_structure:
  objects: A disjunctive graph G = (V, A, E) where V contains operation nodes plus fictitious start/end
    nodes, A holds fixed precedence arcs within each job, and E holds undirected edges representing machine-conflict
    pairs; each configuration orients all edges in E to define a complete schedule.
  unknown: The orientation of machine-conflict edges (equivalently, the processing order π^k on each machine
    k) that minimizes the makespan, defined as the longest path from the fictitious start node 0 to the
    fictitious end node N+1.
  constraints: Precedence constraints within each job (fixed arcs A must be respected); disjunctive constraints
    for operations competing for the same machine (exactly one orientation per edge in E); acyclicity
    of the resulting digraph (required for feasibility); number of configurations grows as the product
    of factorials of machine loads.
  objective: Minimize the makespan (total completion time), computed as the longest path length in the
    oriented digraph.
  regime: NP-hard combinatorial optimization; instances range from 6×6 to 30 jobs × 10 machines; the problem
    belongs to the more difficult subset of NP-hard problems; exhaustive search is infeasible for all
    but the smallest instances.
  invariants: The set of nodes V and fixed precedence arcs A are invariant across configurations; only
    the orientation of machine-conflict edges E changes; acyclicity is preserved by critical-arc reversal
    (Lemma 2); the makespan equals the longest path from node 0 to node N+1 in any feasible orientation.
failed_attempts:
- approach: Branch-and-bound methods (Lageweg, Lenstra & Rinnooy Kan 1977; Carlier & Pinson 1988)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Branch-and-bound methods can solve small instances exactly but scale poorly because the
    number of configurations grows as the product of factorials of machine loads, making exhaustive or
    systematic enumeration infeasible for realistic problem sizes [s:003].
  span: s:003
- approach: Priority dispatching rules (greedy heuristics picking next operation from unscheduled subset)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Priority dispatching rules are fast but produce solutions far from optimal; Adams, Balas
    & Zawack (1988) showed their shifting bottleneck procedure was superior to dispatching-rule approaches,
    demonstrating that greedy selection from a subset cannot navigate the rugged landscape of the disjunctive
    graph [s:015].
  span: s:015
- approach: Iterative improvement on the disjunctive graph (reversing single critical arcs until no improvement)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: 'Iterative improvement alone gets trapped in local minima: once no single critical-arc
    reversal improves the makespan, the search halts even if a much better schedule exists elsewhere in
    the solution space; the neighbourhood structure creates a rugged landscape with many local optima
    that deterministic descent cannot escape [s:005][s:015].'
  span: s:005
operator_interface:
  requires:
  - '{''A discrete configuration space with a well-defined cost function C'': ''Config → ℝ''}'
  - A neighbourhood structure where each neighbour is reachable by a single elementary move from the current
    configuration
  - A critical-path (or equivalent bottleneck) identification procedure computable in polynomial time
  - A proof or argument that a finite sequence of elementary moves connects any configuration to a globally
    optimal one (connectivity to R_opt)
  produces:
  - A near-optimal or globally optimal configuration with high probability given sufficiently slow cooling
  - An asymptotic convergence guarantee to the global optimum as temperature → 0
  - A stochastic trajectory through configuration space whose stationary distribution concentrates on
    R_opt at low temperature
  conflicts_with:
  - Problems where the neighbourhood is disconnected (no finite move sequence reaches R_opt from all configurations)
  - Problems where cost evaluation is too expensive for the large number of Markov chain steps required
  - Regimes where the cooling schedule is too aggressive, causing premature freezing into local minima
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'Generalize deterministic descent on a rugged cost landscape by accepting cost-increasing
    transitions with probability min(1, exp(−ΔC/c)), where c is a control parameter annealed toward zero,
    thereby sampling from a Boltzmann distribution that concentrates on globally optimal configurations
    as c → 0.

    '
  before_state: 'A discrete optimization problem with a rugged cost landscape containing exponentially
    many local minima; a deterministic iterative-improvement procedure that halts at the first local minimum
    with no improving single-move neighbour.

    '
  obstacle: 'The neighbourhood structure (single-element moves restricted to a bottleneck/critical subset)
    creates a landscape where deterministic descent is trapped in local minima, and the transition matrix
    over configurations is not irreducible, so classical Markov chain convergence to a unique stationary
    distribution does not apply.

    '
  transformation: 'Replace the deterministic acceptance rule (accept only ΔC ≤ 0) with the Metropolis
    stochastic acceptance rule: accept ΔC ≤ 0 unconditionally, accept ΔC > 0 with probability exp(−ΔC/c);
    anneal c geometrically from c₀ to c_final over successive Markov chains, each of length proportional
    to the maximum neighbourhood size.

    '
  invariant_exploited: 'The bottleneck/critical-path structure guarantees that (a) reversing a critical
    arc never creates a cycle (acyclicity invariant), and (b) from any configuration there exists a finite
    sequence of critical-arc reversals reaching a globally optimal configuration — establishing connectivity
    to R_opt without requiring full irreducibility of the transition matrix.

    '
  cost_paid: 'Additional computation proportional to the number of temperature levels times Markov chain
    length (each step requires O(nm) cost evaluation via longest-path computation); no approximation in
    the cost function itself, but the solution is stochastic — repeated runs may yield different results,
    and finite-time performance depends on cooling schedule parameters rather than being guaranteed by
    the asymptotic convergence theorem.

    '
  preconditions:
  - A cost function computable in polynomial time for any configuration
  - A neighbourhood definition where each move is a single elementary change (e.g., reversing one critical
    arc)
  - A polynomial-time procedure to identify the critical/bottleneck subset of the neighbourhood
  - A proof or constructive argument that any configuration can reach a globally optimal configuration
    via a finite sequence of elementary moves
  failure_modes:
  - If the cooling schedule is too fast, the system freezes into a local minimum before escaping (premature
    quenching)
  - If the neighbourhood is disconnected (no finite move sequence reaches R_opt), asymptotic convergence
    is not guaranteed regardless of cooling schedule
  - If cost evaluation is super-polynomial, the large number of Markov chain steps becomes computationally
    infeasible
  - The theoretical complexity bound O(r·L·ln|R|) requires infinite Markov chain lengths; finite-length
    chains provide no worst-case quality guarantee
sources:
- id: W2081278763
  title: Job Shop Scheduling by Simulated Annealing
  url: https://doi.org/10.1287/opre.40.1.113
solves:
- P-job-shop-scheduling-by-simulated-annealing
uses:
- metropolis_acceptance_criterion
- critical_path_restricted_neighbourhood
- geometric_cooling_schedule
breaks_obstacle:
- local_minima_trapping_in_deterministic_descent
- non_irreducible_transition_matrix
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ebd5f3841e9
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 64.97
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
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The job shop scheduling problem is NP-hard, and even within that class it belongs to the more difficult members; prior approximation algorithms relied on priority dispatching rules or branch-and-bound, both of which get trapped in local minima when iterative improvement is applied to the disjunctive graph representation [s:003].
- **What Changed:** The authors generalized iterative improvement by allowing cost-increasing transitions with a non-zero probability governed by the Metropolis acceptance probability, so the search can escape local minima by occasionally accepting worse solutions [s:002].
- **What Moved:** For the notorious FIS2 instance (10 jobs × 10 machines), the algorithm found a globally minimal solution (cost 930) in 2 out of 5 runs, and for FIS3 the average best solution was almost 11% better in cost than repeated iterative improvement [s:014][s:015].
- **One-Sentence Insight:** Accepting uphill moves with controlled probability lets the scheduler escape local optima in the disjunctive graph, turning a greedy search into an asymptotically convergent global optimizer [s:002].
- **The Trick:** Restrict the neighbourhood to reversing only critical arcs in the disjunctive graph — this guarantees acyclicity (Lemma 2) and ensures every configuration can reach a globally minimal one via a finite sequence of transitions, proving asymptotic convergence even though the transition matrix is not irreducible [s:011][s:012].
- **Counterfactual:** Without the probabilistic acceptance of cost-increasing moves, the algorithm degenerates to iterative improvement, which is easily outperformed by simulated annealing on larger instances, with the difference being significant and growing with problem size [s:015][s:016].

## 1. What Was the Problem?

The job shop scheduling problem asks: given N jobs each requiring a sequence of operations on specific machines, find a schedule assigning each operation to a time interval on its machine such that the makespan (total completion time) is minimized, subject to precedence constraints within each job and disjunctive (either-or) constraints for operations competing for the same machine [s:002][s:004]. The problem is formulated via a disjunctive graph G = (V, A, E), where A contains fixed arcs for job precedence and E contains undirected edges for machine conflicts; orienting each edge in E yields a feasible schedule if and only if the resulting digraph is acyclic, and the makespan equals the longest path from the fictitious start node 0 to the fictitious end node N+1 [s:004]. The number of configurations grows as the product of factorials of machine loads, making exhaustive search infeasible for all but the smallest instances [s:010]. The problem is among the hardest in NP — not only NP-hard but belonging to the more difficult subset of that class [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Branch-and-bound methods (Lageweg, Lenstra & Rinnooy Kan 1977; Carlier & Pinson 1988) can solve small instances exactly but scale poorly [s:003]. Priority dispatching rules — heuristics that greedily pick the next operation from a subset of unscheduled operations — are fast but produce solutions far from optimal, as demonstrated by Adams, Balas & Zawack (1988) who showed their shifting bottleneck procedure was superior to dispatching-rule approaches [s:015]. The shifting bottleneck procedure itself combines schedule construction with iterative improvement guided by single-machine subproblems, but iterative improvement alone gets trapped in local minima: once no single critical-arc reversal improves the makespan, the search halts even if a much better schedule exists elsewhere in the solution space [s:005][s:015]. The fundamental bottleneck is that the neighbourhood structure of the disjunctive graph — reversing one critical arc at a time — creates a rugged landscape with many local optima, and deterministic descent cannot escape them [s:005][s:011].

## 3. What Solution Worked

The authors applied simulated annealing to the job shop scheduling problem by representing each configuration as a set of machine permutations π = {π¹, …, π^m}, where each π^k gives the processing order of operations on machine k [s:010]. The cost of a configuration is computed as the longest path in the oriented digraph D_i using a Bellman-based labelling algorithm in O(nm) time [s:010]. The neighbourhood consists of all acyclic digraphs obtained by reversing a single critical arc in E_i, giving a neighbourhood size bounded by N − m [s:011]. Transitions are accepted via the Metropolis criterion: cost-decreasing moves are always accepted, and cost-increasing moves are accepted with probability min(1, exp(−(C(j) − C(i))/c)), where c is the control parameter (temperature) [s:006]. The cooling schedule uses three parameters: initial temperature c₀, decrement rule, and final temperature, with Markov chain length set to the size of the largest neighbourhood [s:008][s:009]. The algorithm was tested on instances from 6×6 up to 30 jobs × 10 machines, with parameters c₀ and ε set to 0.95 and 10⁶ respectively [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Disjunctive graph construction:** Build G = (V, A, E) with fixed precedence arcs A from job sequences and undirected edges E for machine conflicts; each configuration orients all edges in E to define a complete schedule [s:004].
2. **Cost evaluation via longest path:** For configuration i, orient E according to π_i to get digraph D_i; compute the longest path from node 0 to node N+1 using Bellman's labelling algorithm in O(nm) time — this path length is the makespan [s:010].
3. **Critical-arc-only neighbourhood:** Identify the critical path in D_i and select only arcs on that path belonging to E_i for reversal; reversing a non-critical arc cannot improve the makespan, and reversing a critical arc never creates a cycle (Lemma 2), so the neighbourhood is both efficient and always feasible [s:011][s:012].
4. **Metropolis acceptance:** Accept cost-decreasing transitions unconditionally; accept cost-increasing transitions with probability min(1, exp(−ΔC/c)), where ΔC > 0 and c is the current temperature [s:006].
5. **Cooling schedule:** Start at temperature c₀, decrement geometrically, and run each temperature level for a Markov chain of length equal to the largest neighbourhood size; this three-parameter schedule balances exploration and convergence [s:008][s:009].
6. **Asymptotic convergence proof:** Even though the transition matrix G is not irreducible for this neighbourhood structure, the authors prove that from any configuration i there exists a finite sequence of critical-arc reversals leading to a globally minimal configuration i° ∈ R_opt, using the sets M_λ(i°) and K_λ(i°) to show that after at most |M(i°)| steps a globally minimal configuration is reached [s:007][s:011][s:012][s:013].
7. **Empirical performance:** On FIS2 (10×10), the algorithm found cost 930 (the known optimum) twice out of five runs at ε = 10⁴; on FIS3, simulated annealing's average best solution was almost 11% better than repeated iterative improvement; results were robust with small standard deviations across runs [s:014][s:015].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny 2-job, 2-machine instance to verify the Metropolis acceptance probability formula from equation (7) in the paper [d:toy_check]. Let configuration i have cost C(i) = 10 and configuration j have cost C(j) = 12 (a cost-increasing move). At temperature c = 4, the acceptance probability should be min(1, exp(−(12 − 10)/4)) = exp(−0.5). For a cost-decreasing move where C(j) = 8, the acceptance probability should be exactly 1. We verify these two cases deterministically using numpy.

```python
# [d:toy_check]
import numpy as np

# Metropolis acceptance probability: A_ij(c) = min(1, exp(-(C(j)-C(i))/c))
def metropolis(C_i, C_j, c):
    delta = C_j - C_i
    return min(1.0, np.exp(-delta / c))

# Case 1: cost-increasing move (C_i=10, C_j=12, c=4)
# Expected: exp(-2/4) = exp(-0.5)
p_uphill = metropolis(10, 12, 4)
assert np.isclose(p_uphill, np.exp(-0.5)), f"Expected {np.exp(-0.5)}, got {p_uphill}"

# Case 2: cost-decreasing move (C_i=10, C_j=8, c=4)
# Expected: min(1, exp(2/4)) = 1.0
p_downhill = metropolis(10, 8, 4)
assert np.isclose(p_downhill, 1.0), f"Expected 1.0, got {p_downhill}"

# Case 3: zero-cost move (C_i=10, C_j=10, c=4)
# Expected: min(1, exp(0)) = 1.0
p_flat = metropolis(10, 10, 4)
assert np.isclose(p_flat, 1.0), f"Expected 1.0, got {p_flat}"

# Case 4: very low temperature, large uphill — probability should be near zero
p_cold = metropolis(10, 20, 0.01)
assert p_cold < 1e-10, f"Expected near-zero, got {p_cold}"

# Case 5: very high temperature, large uphill — probability should approach 1
# exp(-10/1000) = exp(-0.01) ≈ 0.99005, which is close to 1 but not within default tolerance
p_hot = metropolis(10, 20, 1000)
assert np.isclose(p_hot, np.exp(-0.01)), f"Expected {np.exp(-0.01)}, got {p_hot}"
assert p_hot > 0.99, f"Expected >0.99, got {p_hot}"

print("All Metropolis acceptance checks passed.")
```

The acceptance probability formula A_ij(c) = min(1, exp(−(C(j) − C(i))/c)) is the core stochastic mechanism: at high temperature the algorithm behaves like a random walk (accepting almost anything), while at low temperature it behaves like greedy descent (rejecting almost all uphill moves) [s:006].

## 6. Verification & Where It Breaks

The algorithm's asymptotic convergence is proved under the condition that from every configuration there exists a finite sequence of critical-arc reversals reaching a globally minimal configuration — this holds despite the transition matrix not being irreducible [s:007][s:011]. The proof constructs sets M_λ(i°) and K_λ(i°) showing that after at most |M(i°)| reversal steps, a globally minimal configuration is reached, and Lemma 1 guarantees that any configuration whose critical arcs all belong to the optimal digraph D_i° is itself globally minimal [s:012][s:013]. Empirically, the quality of solutions improves as the distance parameter ε is decreased, consistent with the theoretical prediction that smaller ε better approximates asymptotic behaviour [s:014]. However, the theoretical time-complexity bound O(r·L·ln|R|) requires infinite Markov chain lengths that cannot be met in practice, so finite-time performance depends on the cooling schedule parameters [s:009]. The algorithm breaks down computationally on very large instances: while the difference between average best solution and global optimum does not deteriorate significantly with problem size, computation times grow, and the authors note that the shifting bottleneck heuristic's performance could improve with more computation time [s:016]. The neighbourhood structure guarantees acyclicity after critical-arc reversal (Lemma 2), but the authors acknowledge that problem instances exist where pairs of configurations cannot be connected by any finite sequence of transitions — the convergence proof relies on reaching R_opt, not on full irreducibility [s:011].
