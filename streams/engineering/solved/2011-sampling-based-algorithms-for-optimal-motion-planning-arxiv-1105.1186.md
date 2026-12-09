---
schema_version: '2.1'
id: ARXIV-1105.1186
kind: solved_problem
title: Sampling-based algorithms for optimal motion planning
year: 2011
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bea89cc1b4dc05fc0ea8682b241eea25b325e26a0963d224e0e2a7d6dee06d11
one_sentence_insight: Scaling the connection radius as r_n = γ(log n / n)^(1/d) with
  sample count makes sampling-based planners provably converge to optimal paths.
the_trick: The authors connect sampling-based motion planning to random geometric
  graph theory, showing that a variable connection radius growing with sample count
  n guarantees both connectivity and sufficient local density to approximate optimal
  paths. This radius scaling r_n = γ(log n / n)^(1/d) ensures the roadmap edge count
  stays O(n log n) while the graph becomes dense enough near the optimal path to capture
  it, avoiding the combinatorial explosion of fully-connected or fixed-radius variants.
counterfactual: Without the specific log(n)/n radius scaling, standard PRM and RRT
  converge almost surely to a suboptimal cost because their fixed or heuristically
  biased connection rules never produce edges that efficiently approximate the optimal
  path topology, no matter how many samples are drawn.
enabling_conditions:
- Configuration space is a bounded subset of Euclidean space (0,1)^d
- Cost function is monotonic and bounded by total path length
- Uniform random sampling from the free configuration space
- Random geometric graph percolation theory applies (connectivity threshold nr^d ≈
  log n)
problem_structure:
  objects: A roadmap or tree built from randomly sampled points in a d-dimensional
    configuration space, with edges connecting nearby points that satisfy collision-free
    constraints.
  unknown: The minimum-cost collision-free path from an initial state to a goal state,
    represented as a sequence of connected vertices in the sampled graph.
  constraints: Paths must avoid the obstacle region X_obs; cost function must be monotonic
    and bounded by path length; samples are drawn uniformly from free space.
  objective: Prove that the solution cost converges almost surely to the optimal cost
    as the number of samples n approaches infinity (asymptotic optimality).
  regime: Asymptotic regime n → ∞ in a bounded d-dimensional space; finite-n performance
    is not guaranteed to be near-optimal.
  invariants: The roadmap remains collision-free by construction; edge count scales
    as O(n log n) under the prescribed radius; probabilistic completeness is maintained
    throughout.
failed_attempts:
- approach: Standard PRM with fixed connection radius
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Standard PRM's fixed connection radius does not scale with sample
    count, so the roadmap density near the optimal path never becomes sufficient to
    capture it, and the solution cost converges to a non-optimal value almost surely.
  span: s:002
- approach: Standard RRT with heuristic tree growth
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: RRT relies on heuristics like biasing tree growth toward the goal,
    but its connection rule does not scale to allow edges that approximate the optimal
    path efficiently, so it is not asymptotically optimal.
  span: s:017
- approach: PRM with k-nearest neighbors (fixed k)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The k-nearest variant of PRM is not necessarily probabilistically
    complete for small k (e.g., k=1) and is not asymptotically optimal for any fixed
    k, because a constant neighborhood size cannot capture the shrinking gap to the
    optimal path as density increases.
  span: s:017
- approach: Simplified PRM (connect all pairs within radius)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: While the simplified PRM achieves asymptotic optimality, its computational
    cost is prohibitively expensive because connecting all nearby pairs without a
    controlled scaling law leads to edge counts that grow too rapidly with sample
    density.
  span: s:017
- approach: Grid-based graph search (A* on discretized space)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Graph search on grids offers optimality only up to grid resolution,
    and the running time grows exponentially with the dimensionality of the configuration
    space, making it infeasible for high-dimensional planning problems.
  span: s:015
operator_interface:
  requires:
  - Configuration space is a bounded subset of R^d with known dimension d
  - A monotonic, bounded cost function defined on feasible paths
  - Ability to draw i.i.d. uniform samples from the free-space region
  - Collision-check oracle (feasibility test for candidate edges)
  produces:
  - Almost-sure asymptotic optimality of path cost as n -> infinity
  - O(n log n) edge complexity guarantee
  - Probabilistic completeness (feasible path found a.s. if one exists)
  conflicts_with:
  - Unbounded or rapidly growing configuration space where uniform sampling density
    vanishes
  - Spaces with differential (nonholonomic) constraints not yet embedded into the
    free-space formulation
  - Environments with pathological visibility where exponential failure-probability
    decay does not hold
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Scale the connectivity radius of a random geometric graph as r_n
    = gamma * (log n / n)^{1/d} so that the graph is simultaneously connected (percolation
    threshold) and locally dense enough to approximate optimal paths, while keeping
    edge count at O(n log n).

    '
  before_state: 'A random geometric graph built from n i.i.d. samples in a bounded
    d-dimensional space, with a fixed or heuristically chosen connection radius that
    yields either disconnected components (radius too small) or an explosion of edges
    (radius too large), and whose solution cost converges to a suboptimal value almost
    surely.

    '
  obstacle: 'No principled scaling law exists that simultaneously guarantees (a) graph
    connectivity via percolation, (b) sufficient local edge density to approximate
    short paths, and (c) sub-quadratic edge complexity — fixed-radius or k-nearest-neighbor
    rules fail at least one of these as n grows.

    '
  transformation: 'Derive the critical radius r_n = gamma * (log n / n)^{1/d} from
    random geometric graph percolation theory (connectivity threshold nr^d ~ log n),
    then apply it as a variable connection radius in an incremental or batch graph
    construction; additionally, rewire each new sample''s neighbors to minimize accumulated
    cost, converting the graph into an anytime-optimal structure.

    '
  invariant_exploited: 'The percolation threshold of random geometric graphs in d
    dimensions: a graph on n uniform points is connected with high probability when
    nr^d / log n exceeds a constant, and the cost of the shortest path in a dense
    enough random graph concentrates around the true geodesic distance as local edge
    density increases.

    '
  cost_paid: 'O(n log n) edge evaluations per construction step (vs. O(n) for fixed-radius
    PRM); the constant gamma must be tuned to the problem''s free-space volume fraction;
    optimality is asymptotic (convergence rate depends on dimension and geometry).

    '
  preconditions:
  - Configuration space is a bounded, measurable subset of R^d with known dimension
    d
  - Cost function is monotonic (subpath-closed) and bounded by path length
  - Samples are drawn i.i.d. from a distribution with support covering the free space
  - A deterministic collision/feasibility oracle is available for edge validation
  failure_modes:
  - In very high dimensions the (log n / n)^{1/d} radius shrinks slowly, requiring
    exponentially many samples for practical optimality (curse of dimensionality)
  - Non-uniform or adversarial sampling distributions break the random-geometric-graph
    percolation analysis, invalidating the radius scaling law
  - Differential or kinematic constraints on trajectories are not captured by the
    static geometric graph model, so the rewiring step may produce dynamically infeasible
    paths
  - For finite n the solution may remain far from optimal; no finite-sample bound
    is provided by the asymptotic proof
sources:
- id: ARXIV-1105.1186
  title: Sampling-based algorithms for optimal motion planning
  url: https://doi.org/10.1177/0278364911406761
solves:
- P-sampling-based-algorithms-for-optimal-motion-planning
uses:
- random-geometric-graph-percolation-threshold
- variable-radius-scaling-law
- incremental-graph-rewiring
breaks_obstacle:
- sampling-planner-suboptimal-convergence
- fixed-radius-roadmap-density-computation-tradeoff
depends_on: []
combines_with:
- ARXIV-1801.01290
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 53.39
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Standard sampling-based planners like PRM and RRT converge to non-optimal solutions, but by scaling the connection radius as $r_n = \gamma (\log n / n)^{1/d}$, the new PRM* and RRT* algorithms achieve almost sure asymptotic optimality while maintaining computational efficiency [s:002][s:018].
- **The Trick:** The authors establish a novel connection between sampling-based path planning and the theory of random geometric graphs, proving that a variable connection radius scaling with sample count $n$ ensures the roadmap density is sufficient to approximate optimal paths without exploding the number of edges [s:020][s:018].
- **Counterfactual:** Without this specific radius scaling, standard PRM and RRT algorithms would continue to return suboptimal paths almost surely, as their fixed or heuristically biased connection rules fail to capture the optimal path topology as sample density increases [s:002][s:017].

## 1. What Was the Problem?
The motion planning problem requires finding a sequence of control inputs to drive a robot from an initial state to a goal state while avoiding obstacles [s:005]. This problem is computationally hard; the basic generalized piano movers problem is PSPACE-hard [s:006]. Traditional complete algorithms exist but are unsuitable for practical applications due to their complexity [s:006]. Practical planners like cell decomposition and potential fields were limited to low-dimensional state spaces (up to five dimensions) or suffered from local minima [s:007]. These methods relied on explicit obstacle representation, which became a computational burden in high dimensions [s:008]. Sampling-based algorithms like PRM and RRT avoided explicit representation and offered probabilistic completeness, but they lacked guarantees on the quality of the solution [s:009]. Specifically, it was unknown if the cost of the solution returned by these algorithms converged to the optimal cost as the number of samples increased [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, sampling-based algorithms were widely used but their optimality properties were not systematically investigated [s:014]. Most implementations relied on heuristics to improve solution quality, such as biasing tree growth or running the algorithm multiple times [s:014]. The paper proves that standard PRM and RRT algorithms are **not** asymptotically optimal; their solution cost converges to a non-optimal value almost surely [s:002][s:017]. Even the "simplified" PRM algorithm, while asymptotically optimal, was computationally expensive [s:017]. The $k$-nearest variant of PRM was shown to be not necessarily probabilistically complete (e.g., for $k=1$) and not asymptotically optimal for any fixed $k$ [s:017]. Graph search algorithms like A* applied to grids offered optimality guarantees only up to grid resolution, and their running time grew exponentially with dimensionality [s:015]. The bottleneck was the lack of a mechanism to balance the density of the roadmap with computational cost to ensure convergence to the true optimum [s:016].

## 3. What Solution Worked
The paper introduces three new algorithms: **PRM***, **RRG**, and **RRT*** [s:018]. **PRM*** is a batch variable-radius PRM for multiple-query problems where the connection radius scales with the number of samples $n$ [s:018]. **RRG** is an incremental algorithm that builds a connected roadmap, suitable for single-query problems in an anytime fashion [s:018]. **RRT*** is a variant of RRG that incrementally builds a tree, providing anytime solutions that provably converge to the optimal solution with minimal computational requirements [s:018]. These algorithms are proven to be probabilistically complete, asymptotically optimal, and computationally efficient [s:018]. The analysis relies on establishing connections between sampling-based planning and the theory of random geometric graphs [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  The authors formalize the path planning problem in a configuration space $\mathcal{X}=(0,1)^d$ with an obstacle region $\mathcal{X}_{\mathrm{obs}}$ [s:025].
2.  They define the cost function $c:\Sigma\to\mathbb{R}_{\geq 0}$ as monotonic and bounded by the total variation (length) of the path [s:028].
3.  They map the sampling-based planning process to **random geometric graphs**, specifically the random $r$-disc graph $G^{\mathrm{disc}}(n,r)$ [s:030][s:036].
4.  They utilize percolation theory results, noting that for $G^{\mathrm{disc}}(n,r)$, connectivity and percolation occur when $nr^d \approx \log n$ [s:038][s:039].
5.  They prove that standard PRM/RRT fail optimality because their effective radius does not scale to allow edges that approximate the optimal path efficiently [s:017].
6.  They introduce the variable radius scaling $r_n = \gamma (\frac{\log n}{n})^{1/d}$ for PRM* [s:018].
7.  This scaling ensures the graph is connected (probabilistic completeness) and dense enough to capture optimal paths (asymptotic optimality) [s:018].
8.  They demonstrate that the number of edges in PRM* scales as $O(n \log n)$, making it computationally efficient compared to the "simplified" PRM [s:017][s:019].
9.  They adapt this logic to RRT* by rewiring the tree connections using the same radius scaling, ensuring the tree converges to the optimal path [s:018].

## 5. Concrete Walkthrough / Core Equation
The core equation governing the connection radius in PRM* to ensure asymptotic optimality is $r_n = \gamma \left( \frac{\log n}{n} \right)^{1/d}$. This formula balances the need for connectivity (which requires $r \sim \sqrt{\log n / n}$) with the need for local density to approximate short paths. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def calculate_prm_star_radius(n, d, gamma):
    """
    Calculates the connection radius r_n for PRM* 
    based on the formula: r_n = gamma * (log(n) / n)^(1/d)
    """
    if n <= 0:
        return 0.0
    # Calculate the scaling factor
    scaling_factor = np.log(n) / n
    # Apply the power 1/d and the constant gamma
    r_n = gamma * (scaling_factor ** (1.0 / d))
    return r_n

# Test Case: 2D space (d=2), 100 samples (n=100), gamma=1.0
n_test = 100
d_test = 2
gamma_test = 1.0

# Calculate radius
r_n = calculate_prm_star_radius(n_test, d_test, gamma_test)

# Verify against manual calculation: 1.0 * (ln(100)/100)^(1/2)
# ln(100) approx 4.60517
# 4.60517 / 100 = 0.0460517
# sqrt(0.0460517) approx 0.2145966
expected_r = 1.0 * np.sqrt(np.log(100) / 100)

# Assert equality within floating point tolerance
assert np.isclose(r_n, expected_r), f"Radius calculation failed: {r_n} != {expected_r}"
print(f"PRM* Radius for n={n_test}, d={d_test}: {r_n:.6f}")
```

## 6. Verification & Where It Breaks
The theoretical guarantees of PRM* and RRT* rely on the configuration space being a bounded subset of a Euclidean space, specifically modeled as $(0,1)^d$ [s:019][s:025]. The analysis assumes the use of random geometric graph theory, which holds for uniform sampling [s:030]. The proofs establish that the cost converges **almost surely** to the optimal cost as $n \to \infty$ [s:002]. However, this is an asymptotic property; for finite $n$, the solution may be far from optimal [s:002]. The paper notes that the extension to systems with differential constraints was deferred to future work (specifically citing Karaman and Frazzoli 2010a) [s:019]. If the environment has "bad visibility" properties, the exponential decay of failure probability (which holds for good visibility) might not apply, though asymptotic optimality of the new algorithms is proven generally for the defined class [s:009]. The computational efficiency $O(n \log n)$ holds for the fixed environment in a bounded space [s:019].
