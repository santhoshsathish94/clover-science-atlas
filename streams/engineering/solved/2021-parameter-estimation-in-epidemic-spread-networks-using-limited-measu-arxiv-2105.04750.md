---
schema_version: '2.1'
id: ARXIV-2105.04750
kind: solved_problem
title: Parameter Estimation in Epidemic Spread Networks Using Limited Measurements
year: 2021
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 120d12ea1e1697ecce3bef5a11d4f634c62ba5c4fffe6adf3b4593938e7ec0a6
one_sentence_insight: A rank-2 structural lemma reduces the NP-hard epidemic sensor-selection
  problem to finding the cheapest pair of measurements that provably identifies infection
  and recovery rates.
the_trick: The SIR update equations can be rewritten as a linear system in [β, δ]ᵀ,
  so identifiability reduces to checking whether the stacked coefficient matrix has
  rank 2. The authors prove that pairing one infected-state equation from a self-looping
  node with one recovered-state equation from any reachable node always yields rank
  2, collapsing an exponential subset search into a polynomial-time minimum-cost pair
  selection.
counterfactual: Without the rank-2 structural lemma, verifying identifiability requires
  knowing actual measurement values before collection—a circular dependency that makes
  brute-force subset search infeasible. One would face a combinatorial explosion over
  all candidate measurement subsets with no tractable way to certify identifiability
  in advance.
enabling_conditions:
- Discrete-time SIR dynamics on a known directed graph with known adjacency weights
- At least one node with a self-loop (a_ii > 0) and nonzero initial infection
- Step size h and parameters satisfy hδ < 1 and hβ Σ a_ij < 1 to keep states in [0,1]
- Independent measurement noise across nodes and time steps (for PEMS Fisher information
  factorization)
- Known initial conditions for all nodes
problem_structure:
  objects: Directed graph G = {V, E} with adjacency weight matrix A; discrete-time
    SIR state vectors (s_i[k], x_i[k], r_i[k]) per node; coefficient rows Φ_{k,i}^x
    and Φ_{k,i}^r derived from SIR update equations; measurement cost assignments
    c_{k,i}, b_{k,i}.
  unknown: The infection rate β and recovery rate δ (two scalar parameters), or equivalently
    the rank-2 certification of the stacked coefficient matrix Φ(I).
  constraints: States must remain in [0,1]; measurement window restricted to k ∈ {t₁,…,t₂};
    PEMS variant imposes a knapsack budget constraint; PIMS requires exact identifiability
    (rank 2) not approximate estimation.
  objective: 'PIMS: minimize total measurement cost while guaranteeing rank(Φ) = 2
    for unique identifiability. PEMS: maximize estimation quality (trace or log-det
    of BCRLB) under a fixed budget.'
  regime: Finite directed graphs with discrete-time SIR dynamics; polynomial-time
    approximation regime where exact NP-hard optimization is intractable; measurement
    costs may be heterogeneous across nodes and time steps.
  invariants: Each node's states sum to 1 (s_i[k] + x_i[k] + r_i[k] = 1); the coefficient
    matrix Φ is always 2-column (one column per unknown parameter); rank-2 is guaranteed
    by the structural lemma for any valid self-loop-infected pair with a reachable
    recovered node.
failed_attempts:
- approach: Prior SIS-model identifiability conditions with unconstrained measurement
    count
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Prior work on SIS models provided necessary and sufficient conditions
    for unique parameter identification but imposed no constraint on the number of
    measurements collected, making them impractical when testing is costly and measurement
    budgets are limited.
  span: s:005
- approach: SIR-model Bernoulli testing for minimizing undetected asymptomatic cases
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Work on SIR models focused on minimizing undetected asymptomatic
    cases via Bernoulli testing models rather than optimizing measurement cost for
    parameter identifiability, leaving the cost-constrained identification problem
    unsolved.
  span: s:006
- approach: Brute-force subset search over candidate measurement sets to verify rank-2
    identifiability
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Verifying whether a candidate measurement set achieves rank 2 requires
    knowing actual measurement values before collection, creating a circular dependency;
    the paper proves PIMS is NP-hard, ruling out exact polynomial-time algorithms
    unless P = NP.
  span: s:025
- approach: Standard greedy optimization under submodular assumptions for PEMS estimation
    metric
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Bayesian CRLB estimation metric for PEMS is non-submodular under
    knapsack constraints, breaking standard greedy approximation guarantees that rely
    on submodularity.
  span: s:008
operator_interface:
  requires:
  - A directed graph with known topology and weight matrix governing linear(izable)
    dynamics
  - A finite set of candidate measurement locations each with an associated cost
  - A structural lemma guaranteeing that a specific small subset (e.g., a pair) of
    candidate equations achieves full rank regardless of actual measurement values
  - Parameters enter the observation model linearly so that identifiability reduces
    to a rank condition on a coefficient matrix
  produces:
  - A minimum-cost (or budget-constrained near-optimal) set of measurement locations
    with a provable approximation ratio
  - A rank-2 (or full-rank) coefficient matrix enabling unique linear solution for
    the unknown parameters
  - A polynomial-time algorithm for a problem proven NP-hard in its exact form
  conflicts_with:
  - When the structural rank lemma does not apply (e.g., no node satisfies the required
    topological condition such as a self-loop with initial activation)
  - When measurement noise is correlated across nodes or time steps, breaking the
    Fisher information factorization
  - When the parameter-to-observation map is nonlinear in the parameters, so identifiability
    cannot be reduced to a rank condition on a fixed coefficient matrix
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A combinatorial subset-selection problem over a structured graph
    is reduced to a minimum-cost pair selection by proving a structural lemma that
    guarantees full-rank identifiability from any valid pair of equations, collapsing
    an NP-hard search into polynomial time.

    '
  before_state: 'A directed graph with known topology, a set of candidate measurement
    locations each with a cost, and unknown parameters entering the observation model
    linearly. The goal is to select a minimal-cost subset of measurements that guarantees
    unique parameter identification, but verifying identifiability of any candidate
    subset requires knowing the actual (uncollected) measurement values, creating
    a circular dependency.

    '
  obstacle: 'Verifying whether a candidate measurement subset achieves full-rank identifiability
    depends on the actual measurement values, which are unknown before collection.
    This circular dependency makes brute-force subset search infeasible, and the problem
    is proven NP-hard in its exact form.

    '
  transformation: 'Prove a structural lemma showing that a specific small subset (one
    equation from a topologically distinguished node and one from any reachable node)
    always yields a full-rank coefficient matrix regardless of actual values. This
    reduces the combinatorial subset search to finding the cheapest valid pair via
    BFS reachability and exhaustive pair enumeration, solvable in polynomial time
    with a provable approximation ratio.

    '
  invariant_exploited: 'The rank-2 structure of the coefficient matrix is invariant
    under the actual measurement values: any pair drawn from the two structurally
    defined equation sets (one from a self-looping node''s infected-state equation,
    one from any reachable node''s recovered-state equation) always produces a nonsingular
    2×2 submatrix, because the topological and initial-condition constraints guarantee
    nonzero entries in complementary positions.

    '
  cost_paid: 'The approximation ratio depends on the cost structure and graph topology;
    worst-case bounds can be loose when measurement costs are highly heterogeneous.
    The method requires known graph topology and initial conditions, and the structural
    lemma must hold (e.g., existence of a node with a self-loop and initial activation).

    '
  preconditions:
  - Parameters enter the observation model linearly so identifiability reduces to
    a rank condition on a coefficient matrix
  - A structural lemma exists guaranteeing full rank from a small, topologically characterized
    subset of equations
  - The graph topology and initial conditions are known a priori
  - Measurement noise is independent across nodes and time steps (for the stochastic
    estimation variant)
  failure_modes:
  - No node satisfies the topological condition required by the structural lemma (e.g.,
    no self-loop with initial activation), so the rank guarantee fails
  - Measurement noise is correlated across nodes or time steps, breaking the Fisher
    information factorization and invalidating the estimation objective
  - The parameter-to-observation map is nonlinear in the parameters, so identifiability
    cannot be reduced to a rank condition on a fixed coefficient matrix
  - Initial conditions are unknown or stochastic, violating the deterministic rank
    guarantee
sources:
- id: ARXIV-2105.04750
  title: Parameter Estimation in Epidemic Spread Networks Using Limited Measurements
  url: https://arxiv.org/abs/2105.04750
solves:
- P-parameter-estimation-in-epidemic-spread-networks-using-l
uses:
- linear-algebraic-identifiability-via-rank-condition
- structural-lemma-reduces-combinatorial-search-to-pair-selection
- bfs-reachability-for-candidate-generation
- greedy-approximation-under-knapsack-constraint
breaks_obstacle:
- circular-dependency-of-identifiability-on-uncollected-measurements
- np-hard-combinatorial-subset-search-for-minimal-measurement-selection
- non-submodular-objective-under-budget-constraint
depends_on: []
combines_with:
- W2095705004
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 48.18
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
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
- **One-Sentence Insight:** The problem of choosing which epidemic measurements to collect—so that infection rate $\beta$ and recovery rate $\delta$ can be identified or optimally estimated—is NP-hard, but a polynomial-time approximation algorithm with provable performance guarantees exists by exploiting the rank-2 structure of the SIR coefficient matrix [s:001][s:024].
- **The Trick:** For exact identification, one only needs two linearly independent rows from the stacked coefficient matrix $\Phi(\mathcal{I})$ to solve for $[\beta, \delta]^\top$; the paper shows that picking one infected-state equation from a self-looping node and one recovered-state equation from any reachable node always yields rank 2, reducing the search to a minimum-cost pair selection [s:026][s:029].
- **Counterfactual:** Without this structural insight, one would need to exhaustively search all subsets of candidate measurements to check identifiability—a combinatorial explosion over $|\mathcal{Q}|$ equations—because verifying $\max_{\Phi \in \tilde{\Phi}(\mathcal{I})} \text{rank}(\Phi) = 2$ before collecting data is generally intractable [s:025].

## 1. What Was the Problem?
Estimating the infection rate $\beta$ and recovery rate $\delta$ in a networked SIR epidemic model requires collecting measurements of infected proportions $x_i[k]$ and recovered proportions $r_i[k]$ at various nodes and time steps [s:003]. Each measurement incurs a cost $c_{k,i}$ or $b_{k,i}$ depending on the node and time [s:017]. The core challenge is to select a minimal-cost set of measurements that still allows unique identification of $\beta$ and $\delta$ (the PIMS problem), or to maximize estimation quality under a fixed budget (the PEMS problem) [s:004]. Both problems are formulated over a directed graph $\mathcal{G} = \{\mathcal{V}, \mathcal{E}\}$ where each node represents a subpopulation evolving under discrete-time SIR dynamics with known topology and weight matrix $A$ [s:010]. The measurement window is restricted to $k \in \{t_1, \dots, t_2\}$, and the goal is to minimize total cost or optimize estimation metrics subject to budget constraints [s:023][s:035].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on SIS models provided necessary and sufficient conditions for unique parameter identification but imposed no constraint on the number of measurements collected, making them impractical when testing is costly [s:005]. Work on SIR models focused on minimizing undetected asymptomatic cases via Bernoulli testing models rather than optimizing measurement cost for parameter identifiability [s:006]. The fundamental bottleneck is that verifying whether a candidate measurement set $\mathcal{I}$ achieves $\max_{\Phi \in \tilde{\Phi}(\mathcal{I})} \text{rank}(\Phi) = 2$ requires knowing the actual measurement values before collection, which is impossible in advance [s:025]. This circular dependency makes brute-force search over subsets infeasible, and the paper proves PIMS is NP-hard, ruling out exact polynomial-time algorithms unless P = NP [s:024]. For the stochastic PEMS variant, the estimation metric involves the Bayesian CRLB, which is non-submodular under knapsack constraints, breaking standard greedy guarantees [s:008].

## 3. What Solution Worked
For PIMS, the authors exploit a structural lemma showing that any pair consisting of one infected-state equation $(k_1, i_1, x)$ from a node with self-loop ($i_1 \in \mathcal{S}_I'$) and one recovered-state equation $(k_2, i_2, r)$ from any reachable node ($d_{i_2} \neq \infty$, $k_2 \ge d_{i_2}$) always produces a rank-2 coefficient matrix [s:026]. This reduces the problem to finding the cheapest such pair, solvable in $O(|\mathcal{Q}|^2 + |\mathcal{S}_I||\mathcal{E}|)$ time via BFS and exhaustive pair search [s:029][s:031]. The returned solution has a provable approximation ratio bounded by the minimum cost among valid pairs divided by three times the global minimum measurement cost [s:030]. For PEMS, the problem is transformed into maximizing a set function under a knapsack constraint, and a greedy algorithm is applied with generalized approximation guarantees extending beyond submodular settings [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Model the discrete-time SIR dynamics on directed graph $\mathcal{G}$ with states $s_i[k], x_i[k], r_i[k]$ summing to 1, governed by infection rate $\beta$, recovery rate $\delta$, sampling $h$, and adjacency weights $a_{ij}$ [s:010][s:012].
2. Rewrite the SIR update as a linear equation in $[\beta, \delta]^\top$: $x_i[k+1] - x_i[k] = h[s_i[k]\sum_j a_{ij}x_j[k], -x_i[k]] [\beta, \delta]^\top$, defining coefficient rows $\Phi_{k,i}^x$ and $\Phi_{k,i}^r$ [s:018][s:019].
3. Stack all usable coefficient rows into $\Phi(\mathcal{I}) \in \mathbb{R}^{|\bar{\mathcal{I}}| \times 2}$; unique identifiability holds iff some $2\times2$ submatrix formed from algebraic combinations of rows has rank 2 [s:020][s:021].
4. Prove Lemma: for any $i_1 \in \mathcal{S}_I'$ (self-loop node with initial infection) and any reachable $i_2$ at time $k_2 \ge d_{i_2}$, the matrix $[(\Phi_{k_1,i_1}^x)^\top, (\Phi_{k_2,i_2}^r)^\top]$ has rank 2 for all valid $k_1, k_2$ [s:026].
5. Define equation sets $\mathcal{Q}_1$ (infected-state equations from $\mathcal{S}_I' \cup \mathcal{S}'$) and $\mathcal{Q}_2$ (recovered-state equations from reachable nodes), then select minimum-cost pair $(k_1,i_1,x) \in \mathcal{Q}_1$, $(k_2,i_2,r) \in \mathcal{Q}_2$ [s:028][s:029].
6. For PEMS, formulate Fisher information matrix $F_\theta(\mu)$ under independent noise assumption, use trace or log-det of BCRLB as objective, transform to knapsack-constrained set maximization, and apply greedy with approximation guarantees [s:038][s:039][s:008].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a 2-node network where node 1 has a self-loop ($a_{11} > 0$) and starts infected ($x_1[0] > 0$), and node 2 receives infection from node 1 ($a_{21} > 0$). Set $h=0.1$, $\beta=0.3$, $\delta=0.2$, $a_{11}=0.5$, $a_{21}=0.4$, all other weights zero. Initial conditions: $x_1[0]=0.5$, $r_1[0]=0$, $x_2[0]=0$, $r_2[0]=0$. At $k=0$: $s_1[0]=0.5$. The infected-state equation at node 1 gives coefficient row $\Phi_{0,1}^x = [0.5 \cdot 0.5 \cdot 0.5, -0.5] = [0.125, -0.5]$. At $k=1$, node 2 becomes infected ($x_2[1]>0$), so $r_2[2]>0$ eventually; take $k_2=2$ for recovered equation. The recovered-state row is $\Phi_{2,2}^r = [0, x_2[2]]$. Since $x_2[2] > 0$, the second row is $[0, \text{positive}]$. The stacked matrix $\begin{bmatrix} 0.125 & -0.5 \\ 0 & x_2[2] \end{bmatrix}$ has determinant $0.125 \cdot x_2[2] \neq 0$, confirming rank 2. This verifies the lemma’s claim that a self-loop infected node paired with any reachable recovered node yields identifiable parameters. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters
h, beta, delta = 0.1, 0.3, 0.2
a11, a21 = 0.5, 0.4
x1_0, r1_0 = 0.5, 0.0
x2_0, r2_0 = 0.0, 0.0
s1_0 = 1 - x1_0 - r1_0  # 0.5

# Step k=0 -> k=1: update x1, x2
# x_i[k+1] = x_i[k] + h * (s_i[k] * sum_j a_ij x_j[k] - delta * x_i[k])
# r_i[k+1] = r_i[k] + h * delta * x_i[k]

# Node 1 at k=0
sum_a_x_1 = a11 * x1_0  # only self-loop contributes
dx1_0 = h * (s1_0 * sum_a_x_1 - delta * x1_0)
x1_1 = x1_0 + dx1_0
r1_1 = r1_0 + h * delta * x1_0

# Node 2 at k=0
sum_a_x_2 = a21 * x1_0  # edge from 1 to 2
dx2_0 = h * (s1_0 * sum_a_x_2 - delta * x2_0)  # s2[0]=1 since x2[0]=0,r2[0]=0
x2_1 = x2_0 + dx2_0
r2_1 = r2_0 + h * delta * x2_0

# Coefficient row for infected eq at node 1, k=0
Phi_x_0_1 = np.array([[s1_0 * sum_a_x_1, -x1_0]])

# Now get x2 at k=2 to form recovered eq at k=2
# First update to k=2
s2_1 = 1 - x2_1 - r2_1
sum_a_x_1_k1 = a11 * x1_1
dx1_1 = h * (s1_0 * sum_a_x_1_k1 - delta * x1_1)  # s1[1] changes but we use s_i[k]
# Actually need s1[1] = 1 - x1[1] - r1[1]
s1_1 = 1 - x1_1 - r1_1
dx1_1 = h * (s1_1 * sum_a_x_1_k1 - delta * x1_1)
x1_2 = x1_1 + dx1_1

sum_a_x_2_k1 = a21 * x1_1
dx2_1 = h * (s2_1 * sum_a_x_2_k1 - delta * x2_1)
x2_2 = x2_1 + dx2_1

# Recovered eq at node 2, k=2: Phi_r = [0, x2[2]]
Phi_r_2_2 = np.array([[0, x2_2]])

# Stack and check rank
M = np.vstack([Phi_x_0_1, Phi_r_2_2])
det_M = np.linalg.det(M)

assert abs(det_M) > 1e-10, f"Matrix should be rank 2, got det={det_M}"
print(f"Det = {det_M:.6f}, Rank = {np.linalg.matrix_rank(M)}")
```

## 6. Verification & Where It Breaks
The PIMS algorithm’s approximation guarantee holds under Assumptions 1–2: initial conditions satisfy $s_i[0] \in (0,1]$, $x_i[0] \in [0,1)$, $r_i[0]=0$, and model parameters satisfy $h\delta < 1$ and $h\beta \sum_{j \in \bar{\mathcal{N}}_i} a_{ij} < 1$ [s:011][s:012]. These ensure states remain in $[0,1]$ and infections propagate properly [s:015]. The rank-2 guarantee fails if node $i_1$ lacks a self-loop ($a_{11}=0$) and is not in $\mathcal{S}'$ (no neighbor with finite distance), because then $\Phi_{k,i_1}^x$ may have zero first component [s:026]. For PEMS, the greedy approximation relies on Assumption 3 (independent measurements across nodes and time steps); correlated noise violates the Fisher information factorization and invalidates the BCRLB-based objective [s:036][s:037]. The analysis also assumes known initial conditions $l$; extension to probabilistic initial conditions is noted as future work [s:032]. Finally, the approximation ratio for PIMS depends on the cost structure and graph topology, so worst-case bounds can be loose when measurement costs are highly heterogeneous [s:030].
