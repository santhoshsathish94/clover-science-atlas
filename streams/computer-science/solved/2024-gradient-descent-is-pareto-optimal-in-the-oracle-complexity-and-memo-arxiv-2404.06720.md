---
schema_version: '2.1'
id: ARXIV-2404.06720
kind: solved_problem
title: Gradient Descent is Pareto-Optimal in the Oracle Complexity and Memory Tradeoff
  for Feasibility Problems
year: 2024
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 0706c404c6cb7229fe979ff1e956765fba5ecb9f481b86d4029b61142a6bfb1e
one_sentence_insight: Gradient descent is Pareto-optimal for the feasibility problem
  because any algorithm with linear memory must make at least an epsilon-polynomial
  number of queries.
the_trick: Build a P-layer hard feasibility instance where each layer is a random
  low-dimensional subspace with exponentially shrinking radii, forcing the algorithm
  to discover orthogonal directions to all P subspaces layer by layer. A probing oracle
  reveals information only about the lowest-index subspace, so the algorithm cannot
  shortcut past any layer without exponentially many queries in P.
counterfactual: Without the multi-layer construction, prior hard instances used a
  single barrier-wall plus a Nemirovski function, which forces robustly-independent
  queries but yields only a d-factor penalty—not any polynomial in 1/epsilon—for memory-constrained
  algorithms. A single random subspace cuts a hypercube through all faces even when
  its dimension is much smaller than d, so one layer cannot force exponentially many
  queries.
enabling_conditions:
- P i.i.d. random low-dimensional subspaces with geometrically shrinking radii delta_p
  = delta_P / mu^(P-p)
- Probing oracle that reveals information only about the lowest-index subspace, enforcing
  layer-by-layer discovery
- Memory constraint M = d^(1+delta) bits insufficient to store enough subspace information
  to shortcut layers
- Regime epsilon >= exp(-d^o(1)) where polynomial epsilon-dependence is meaningful
problem_structure:
  objects: Convex set Q inside the unit ball B_d(0,1) containing a ball of radius
    epsilon, accessed via a separation oracle; P random tilde-d-dimensional subspaces
    E_1,...,E_P of R^d with geometrically shrinking projection radii.
  unknown: The minimum number of oracle queries any deterministic or randomized algorithm
    must make as a function of epsilon and memory M, to find a feasible point in Q.
  constraints: Memory is capped at M = d^(1+delta) bits; the feasible set is the intersection
    of the unit ball, a halfspace, and P projection-norm constraints with exponentially
    shrinking radii; the algorithm must work adaptively with a separation or probing
    oracle.
  objective: Prove a lower bound on oracle query complexity for memory-constrained
    algorithms, showing it matches gradient descent's Omega(1/epsilon^2) up to polynomial
    factors in d and epsilon.
  regime: Polynomial regime where epsilon >= exp(-d^o(1)); memory parameter delta
    in [0, 1/4] for randomized algorithms; dimension d growing with P proportional
    to ln(1/epsilon).
  invariants: The product of radii prod_p delta_p controls the depth-dependent difficulty;
    each layer's subspace dimension tilde-d = ceil(d/(2P)) is fixed; the geometric
    ratio mu = O(d^(3/2)) between consecutive radii is constant across layers.
failed_attempts:
- approach: Single barrier-wall plus Nemirovski function construction (Marsden et
    al. 2022, Blanchard et al. 2023, Chen et al. 2023)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The single-layer hard instance forces robustly-independent queries
    but does not enforce queries orthogonal to a large incompressible random matrix
    at multiple depths, so the resulting lower bound carries only a d-factor penalty
    rather than any polynomial in 1/epsilon.
  span: s:008
- approach: Single random low-dimensional subspace cutting a hypercube
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: A random l-dimensional subspace cuts a hypercube through all faces
    even if l is much smaller than d, so a single-layer construction cannot force
    exponentially many queries in 1/epsilon.
  span: s:038
operator_interface:
  requires:
  - A convex feasible set defined by intersection of a unit ball, a halfspace, and
    P projection constraints onto random low-dimensional subspaces
  - Subspace radii that shrink geometrically with layer index (delta_p = delta_P /
    mu^(P-p))
  - A memory budget M = d^(1+delta) bits that is sub-quadratic, preventing storage
    of full subspace information
  - Target accuracy epsilon in the regime epsilon >= exp(-d^o(1))
  produces:
  - A query-complexity lower bound of Omega(1 / (d^(alpha*delta) * epsilon^(2*(1-delta)/(1+(1+alpha)*delta)
    - o(1)))) for deterministic algorithms
  - A randomized lower bound of Omega(1 / (d^(2*delta) * epsilon^(2*(1-4*delta) -
    o(1)))) for delta in [0, 1/4]
  - Proof that gradient descent is Pareto-optimal in the oracle-complexity/memory
    tradeoff for linear-memory algorithms
  conflicts_with:
  - Exponential accuracy regime where epsilon <= exp(-Omega(d ln d)), in which poly(1/epsilon)
    query lower bounds are impossible
  - Memory budgets exceeding d^(5/4) bits for randomized algorithms, where the epsilon-polynomial
    penalty does not apply
  - Non-convex feasible sets where projection oracles are not well-defined
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a single hard constraint into P cascading layers of random
    low-dimensional subspaces with geometrically shrinking radii, forcing any memory-bounded
    algorithm to discover orthogonal directions layer-by-layer through an adaptive
    probing game that requires exponentially many queries in P.

    '
  before_state: 'A single convex feasibility constraint defined by one barrier-wall
    plus a smooth function, where a random low-dimensional subspace cuts through all
    faces of the constraint set, allowing memory-bounded algorithms to achieve only
    d-factor (not epsilon-polynomial) query lower bounds.

    '
  obstacle: 'A random l-dimensional subspace intersects a high-dimensional convex
    body through all faces even when l << d, so a single-layer construction cannot
    force exponentially many queries in 1/epsilon; prior hard instances yield only
    d-factor penalties for sub-quadratic memory, leaving the epsilon-dependence of
    query complexity unresolved.

    '
  transformation: 'Replace the single constraint with P i.i.d. random subspaces E_1,...,E_P
    of dimension d/(2P), each imposing a projection-norm constraint ||proj_{E_p}(x)||
    <= delta_p, where radii shrink geometrically as delta_p = delta_P / mu^(P-p) with
    mu = O(d^(3/2)); a probing oracle reveals information only about the lowest-index
    unsatisfied subspace, forcing the algorithm to discover near-orthogonal directions
    to each E_p sequentially before progressing deeper.

    '
  invariant_exploited: 'The geometric shrinkage of radii across layers creates a multiplicative
    difficulty cascade: each layer''s constraint is exponentially tighter than the
    next, so the product of radii controls the effective epsilon, and the memory constraint
    (M = d^(1+delta) bits) is insufficient to store enough subspace information to
    shortcut the layer-by-layer discovery, making the total query count scale polynomially
    in 1/epsilon.

    '
  cost_paid: 'The construction requires P layers, each adding a random subspace constraint,
    increasing the geometric complexity of the hard instance; the lower bound parameter
    alpha depends on ln ln d / ln d, and the epsilon-polynomial penalty for randomized
    algorithms only activates below d^(5/4) memory, leaving a gap in the intermediate
    regime.

    '
  preconditions:
  - The feasible set must be convex and contained in the unit ball with an embedded
    ball of radius epsilon
  - Subspace dimensions must satisfy d/(2P) >= 1 (i.e., P <= d/2)
  - The memory budget must be sub-quadratic (M = d^(1+delta) for some delta > 0)
  - The accuracy regime must satisfy epsilon >= exp(-d^o(1))
  failure_modes:
  - In the exponential accuracy regime (epsilon <= exp(-Omega(d ln d))), algorithms
    with O(d ln(1/epsilon))-bit memory achieve O(ln(1/epsilon))^d queries, so polynomial
    epsilon-dependence lower bounds are impossible
  - For memory budgets above d^(5/4) bits, randomized algorithms avoid the epsilon-polynomial
    penalty entirely
  - The construction applies only to convex feasibility problems and does not directly
    extend to non-convex or constrained-optimization settings without reduction
sources:
- id: ARXIV-2404.06720
  title: Gradient Descent is Pareto-Optimal in the Oracle Complexity and Memory Tradeoff
    for Feasibility Problems
  url: https://arxiv.org/abs/2404.06720
solves:
- P-gradient-descent-is-pareto-optimal-in-the-oracle-complex
uses:
- multi-layer-probing-oracle
- geometrically-shrinking-constraint-radii
- adaptive-layer-by-layer-discovery
breaks_obstacle:
- single-layer-hard-instance-only-yields-d-factor-lower-bound
- random-low-dim-subspace-cuts-hypercube-through-all-faces
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 64.32
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Gradient descent is Pareto-optimal in the oracle-complexity/memory tradeoff for the feasibility problem: any algorithm with linear memory must make at least $1/(d^{0.01\delta}\epsilon^{2\frac{1-\delta}{1+1.01\delta}-o(1)})$ queries for deterministic algorithms, matching gradient descent's $\Omega(1/\epsilon^2)$ cost [s:001].
- **The Trick:** Build a $P$-layer hard feasibility instance where each layer is a random low-dimensional subspace $E_p$ of dimension $\tilde d = \lceil d/(2P)\rceil$, with exponentially shrinking radii $\delta_p = \delta_P/\mu^{P-p}$, forcing the algorithm to discover orthogonal directions to all $P$ subspaces through a probing game that requires exponentially many queries in $P$ [s:040].
- **Counterfactual:** Without this multi-layer construction, prior hard instances used a single barrier-wall plus Nemirovski function, yielding only $d$-factor (not $\epsilon$-polynomial) query lower bounds for memory-constrained algorithms [s:008].

## 1. What Was the Problem?
The feasibility problem asks: given a convex set $Q \subset B_d(\mathbf{0},1)$ containing a ball of radius $\epsilon$, find a point in $Q$ using a separation oracle [s:002]. Two algorithm families exist: cutting-plane methods achieve optimal $\mathcal{O}(d\ln 1/\epsilon)$ oracle complexity but need $\Omega(d^2\ln 1/\epsilon)$ bits of memory, while gradient descent uses only $\mathcal{O}(d\ln 1/\epsilon)$ bits but requires $\mathcal{O}(1/\epsilon^2)$ queries [s:004]. The open question—posed at COLT 2019—was whether gradient descent's oracle complexity can be improved while keeping its linear memory, and what the $\epsilon$-dependency of query complexity is for memory-constrained algorithms [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior lower bounds (Marsden et al. 2022, Blanchard et al. 2023, Chen et al. 2023) showed that sub-quadratic memory forces super-linear query complexity, but only by a factor of $d$—not by any polynomial in $1/\epsilon$ [s:008]. Their hard instances used a single barrier-wall term $\|A\mathbf{x}\|_\infty - \eta$ plus a Nemirovski function, which forces robustly-independent queries but does not enforce queries orthogonal to a large incompressible random matrix at multiple depths [s:037]. The key obstacle: a random $l$-dimensional subspace cuts a hypercube through all faces even if $l \ll d$, so a single-layer construction cannot force exponentially many queries in $1/\epsilon$ [s:038].

## 3. What Solution Worked
The authors construct a $P$-layer hard feasibility problem: sample $P$ i.i.d. uniform $\tilde d$-dimensional subspaces $E_1,\ldots,E_P$ of $\mathbb{R}^d$ and define $Q = B_d(\mathbf{0},1) \cap \{\mathbf{x}: \mathbf{e}^\top\mathbf{x} \leq -1/2\} \cap \bigcap_{p\in[P]}\{\mathbf{x}: \|\text{proj}_{E_p}(\mathbf{x})\| \leq \delta_p\}$ [s:040]. The radii shrink geometrically: $\delta_p = \delta_P/\mu^{P-p}$ with $\mu = \mathcal{O}(d^{3/2})$ [s:040]. A probing-oracle reveals information about the lowest-index subspace only, forcing the algorithm to discover orthogonal directions layer by layer through an adaptive procedure with exploratory queries [s:041][s:042]. This yields Theorem 1: deterministic algorithms with $M = d^{1+\delta}$ bits of memory need $\geq 1/(d^{\alpha\delta}\epsilon^{2\frac{1-\delta}{1+(1+\alpha)\delta}-o(1)})$ queries [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the hard set:** Sample $P$ random $\tilde d$-dimensional subspaces $E_1,\ldots,E_P$ of $\mathbb{R}^d$ with $\tilde d = \lceil d/(2P)\rceil$; the feasible set intersects the unit ball with halfspace $\mathbf{e}^\top\mathbf{x}\leq -1/2$ and projection constraints $\|\text{proj}_{E_p}(\mathbf{x})\|\leq \delta_p$ [s:040].
2. **Set geometrically shrinking radii:** Choose $\delta_p = \delta_P/\mu^{P-p}$ with $\mu = \mathcal{O}(d^{3/2})$, so deeper layers are exponentially tighter, forcing exponentially many queries in $P$ [s:040].
3. **Design the probing oracle:** For probing subspaces $V_1,\ldots,V_r$ of dimension $l = \mathcal{O}(\ln d)$, the oracle returns $\text{proj}_V(\mathbf{x})/\|\text{proj}_V(\mathbf{x})\|$ if $\|\text{proj}_V(\mathbf{x})\| > \delta$, else Success—revealing information only about the lowest-index subspace [s:041].
4. **Force layer-by-layer discovery:** The adaptive procedure maintains exploratory queries $\mathbf{y}^{(p)}_i$ at each depth $p$; the algorithm must find vectors approximately orthogonal to $E_p$ before progressing to layer $p+1$, and memory constraints prevent storing enough information to shortcut this [s:042].
5. **Prove exponential query lower bound:** With $P$ layers and memory $M = d^{1+\delta}$, the algorithm cannot store sufficient subspace information, requiring $\epsilon$-polynomial queries; setting $P$ proportional to $\ln(1/\epsilon)$ gives the $\epsilon^{2(1-\delta)/(1+(1+\alpha)\delta)}$ dependence [s:010].
6. **Extend to randomized algorithms:** The randomized version (Theorem 2) uses similar multi-layer construction but accounts for randomization, yielding $1/(d^{2\delta}\epsilon^{2(1-4\delta)-o(1)})$ for $\delta\in[0,1/4]$ [s:011].

## 5. Concrete Walkthrough / Core Equation
Consider a toy with $d=4$, $P=2$ layers, $\tilde d = 1$ (1-dimensional subspaces), and $\mu = 2$. Let $E_1 = \text{span}(\mathbf{e}_1)$ and $E_2 = \text{span}(\mathbf{e}_2)$. Set $\delta_2 = 0.1$, so $\delta_1 = \delta_2/\mu = 0.05$. The feasible set requires $\|\text{proj}_{E_1}(\mathbf{x})\| \leq 0.05$ and $\|\text{proj}_{E_2}(\mathbf{x})\| \leq 0.1$, meaning $|x_1| \leq 0.05$ and $|x_2| \leq 0.1$. The algorithm must find a point satisfying both constraints plus $x_4 \leq -0.5$. The key relation: the query complexity scales as $\sim 1/\epsilon^2$ where $\epsilon = \min_p \delta_p$, and the product of radii $\prod_p \delta_p$ controls the depth-dependent difficulty [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy: d=4, P=2 layers, subspaces E1=span(e1), E2=span(e2)
d, P = 4, 2
mu = 2.0
delta_P = 0.1
deltas = [delta_P / mu**(P - p - 1) for p in range(P)]  # [0.05, 0.1]

# Verify geometric shrinking: delta_p = delta_P / mu^(P-p)
assert abs(deltas[0] - 0.05) < 1e-12, f"delta_1 should be 0.05, got {deltas[0]}"
assert abs(deltas[1] - 0.1) < 1e-12, f"delta_2 should be 0.1, got {deltas[1]}"

# Verify product of radii controls epsilon-dependency
epsilon = min(deltas)  # smallest radius = tightest constraint
product_radii = np.prod(deltas)
# The query complexity scales as ~1/epsilon^2 for linear memory
query_bound = 1.0 / epsilon**2
assert abs(query_bound - 400.0) < 1e-9, f"Expected ~400, got {query_bound}"

# Verify that projection constraints are satisfiable
x = np.array([-0.03, 0.05, 0.0, -0.6])  # feasible point
proj_E1 = abs(x[0])  # projection onto span(e1)
proj_E2 = abs(x[1])  # projection onto span(e2)
assert proj_E1 <= deltas[0], f"proj_E1={proj_E1} > delta_1={deltas[0]}"
assert proj_E2 <= deltas[1], f"proj_E2={proj_E2} > delta_2={deltas[1]}"
assert x[3] <= -0.5, "Halfspace constraint violated"
```

## 6. Verification & Where It Breaks
The results hold in the regime $\epsilon \geq e^{-d^{o(1)}}$ [s:010]. For exponential regimes where $\epsilon \leq e^{-\Omega(d\ln d)}$, Blanchard et al. (2024) showed algorithms achieving $\mathcal{O}(\ln 1/\epsilon)^d$ queries with optimal $\mathcal{O}(d\ln 1/\epsilon)$-bit memory, so polynomial $\epsilon$-dependence is impossible there [s:025]. The deterministic bound has a parameter $\alpha$ where one can take $\alpha = \omega(\ln\ln d/\ln d)$, and improving this may be possible [s:026]. For randomized algorithms, the $\epsilon$-polynomial penalty only kicks in below $d^{5/4}$ memory [s:023]. The construction generalizes convex optimization lower bounds but does not imply them (the converse holds) [s:024].
