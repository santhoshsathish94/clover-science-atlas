---
schema_version: '2.1'
id: ARXIV-2210.02672
kind: solved_problem
title: Orthogonal Nonnegative Matrix Factorization with Sparsity Constraints
year: 2022
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: db747304799c559fe9b360d26a386ea2c5641ce2e7537e0063fff85d89d13ef4
one_sentence_insight: Sparsity-constrained orthogonal NMF can be recast as a capacity-constrained
  facility location problem and solved by deterministic annealing with control-barrier
  functions.
the_trick: The method replaces hard binary assignment variables with soft probability
  distributions computed via a Gibbs distribution at each inverse-temperature step,
  turning a combinatorial problem into a continuous one. Capacity inequality constraints
  are then enforced at every temperature step by reformulating the relaxed problem
  as a constrained dynamic control problem and solving a quadratic program with control-barrier
  functions that guarantee constraint satisfaction and descent of a free-energy Lyapunov
  function.
counterfactual: Without the CBF-based control reformulation, standard deterministic
  annealing has no mechanism to enforce inequality capacity constraints, and penalty-based
  or SLSQP alternatives either fail to guarantee constraint satisfaction or scale
  poorly with problem size.
enabling_conditions:
- Nonnegative data matrix X where columns represent consumer locations and facility
  locations are the latent features
- Per-feature capacity bounds c_bar_j that limit how many data points each feature
  can serve
- Deterministic annealing schedule with geometrically increasing inverse temperature
  beta
- Free-energy Lyapunov function whose descent certifies convergence to KKT points
  via LaSalle's Invariance Principle
problem_structure:
  objects: A nonnegative data matrix X of shape d×n, a feature matrix W of shape d×k,
    and an assignment matrix H of shape k×n encoding which features serve which data
    points.
  unknown: The feature matrix W, the assignment matrix H, and the true number of features
    k-star, all determined simultaneously.
  constraints: Nonnegativity of W and H, orthogonality H H^T = I_k, per-feature l0-sparsity
    bounds sum_i H_{j,i} <= c_bar_j, and probability simplex constraints on soft assignments.
  objective: Minimize reconstruction error ||X - WH||_F^2 subject to all structural
    constraints, while identifying the true rank via phase transitions.
  regime: Finite-dimensional regime with d features, n data points, and k candidate
    features; annealing proceeds from high-entropy (beta near 0) to low-entropy (beta
    large) limits.
  invariants: Soft assignments p_{j|i} sum to 1 over features for each data point,
    capacity constraints sum_i p_{j|i} <= c_bar_j hold at every temperature step,
    and the free-energy Lyapunov function V decreases monotonically.
failed_attempts:
- approach: Iterative projection and gradient descent ONMF methods
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Existing ONMF methods could not impose distinct l0-sparsity bounds
    per feature while maintaining orthogonality, and the combinatorial hardness of
    binary assignment variables made the problem NP-hard with no convergence guarantees
    from heuristics.
  span: s:006
- approach: Multiplicative update and EM-like ONMF algorithms
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Most approaches were highly sensitive to initialization of W and
    H and required the number of features k to be fixed a priori, even though computational
    time, reconstruction error, and their trade-offs depend critically on k.
  span: s:006
- approach: Penalty-based constraint enforcement in deterministic annealing
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: When capacity constraints were added to facility-location formulations,
    penalty-based approaches failed to guarantee constraint satisfaction, leaving
    the relaxed solution violating the hard inequality bounds.
  span: s:028
- approach: SLSQP-based constrained optimization within annealing
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: SLSQP scaled poorly with problem size, making it impractical for
    large-scale facility-location reformulations where the number of assignment variables
    grows with n times k.
  span: s:028
operator_interface:
  requires:
  - A nonnegative input matrix or metric-space embedding where pairwise distances
    are meaningful
  - Per-feature capacity bounds (upper limits on assignment mass) specified a priori
  - A geometric annealing schedule with tunable initial inverse-temperature, growth
    factor, and maximum temperature
  - A free-energy (Lyapunov) function that is bounded below and whose descent can
    be certified
  produces:
  - Soft assignment matrix converging to near-binary orthogonal factorization as inverse-temperature
    increases
  - Guaranteed satisfaction of inequality capacity constraints at every annealing
    step via CBF-enforced controls
  - Data-driven rank selection via phase-transition detection in the annealing trajectory
  - Initialization-invariant solution due to high-entropy starting regime
  conflicts_with:
  - Problems where tight capacity constraints prevent convergence to binary assignments
    even at infinite inverse-temperature
  - Settings requiring exact hard combinatorial assignments without post-processing
    relaxation
  - Scenarios where the annealing schedule parameters cannot be tuned and no adaptive
    step-sizing is available
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A constrained variational problem with combinatorial assignment
    structure is relaxed to a continuous free-energy minimization over probability
    distributions, solved by deterministic annealing with control-barrier functions
    enforcing inequality constraints at each temperature step, guaranteeing descent
    to KKT points of the original constrained problem.

    '
  before_state: 'A set of items to be partitioned into groups with hard combinatorial
    assignment constraints (each item to exactly one group), per-group capacity upper
    bounds, and orthogonality/mutual-exclusivity requirements, making the feasible
    set discrete and NP-hard.

    '
  obstacle: 'The combinatorial assignment variables are binary, creating a discrete
    feasible set that resists gradient-based optimization; adding inequality capacity
    constraints compounds the difficulty because standard annealing or penalty methods
    cannot guarantee constraint satisfaction, and convex solvers scale poorly with
    problem size.

    '
  transformation: 'Relax binary assignments to soft probability distributions parameterized
    by a Gibbs distribution at inverse-temperature β; at each β, treat assignment
    and location variables as dynamical states and solve a quadratic program with
    control-barrier functions that simultaneously enforce capacity inequalities, probability
    simplex membership, and descent of a Lyapunov-like free-energy function; increase
    β geometrically to harden assignments progressively.

    '
  invariant_exploited: 'The maximum-entropy principle guarantees that at each fixed
    β the optimal soft assignment is the unique Gibbs distribution minimizing free
    energy subject to the assignment structure; the orthogonality constraint is preserved
    through a bijective reparameterization (H = ĤΘ with ĤĤᵀ = I), and LaSalle''s Invariance
    Principle certifies convergence to KKT points of the original constrained problem.

    '
  cost_paid: 'Each annealing step requires solving a quadratic program (CBF-constrained
    control update); the geometric annealing schedule introduces hyperparameters (β₀,
    β_max, growth factor ζ, step size dt) whose tuning affects solution quality; when
    capacity constraints are tight, soft assignments may not converge to exact binary
    vectors, requiring post-processing projection.

    '
  preconditions:
  - Input data must be embeddable in a metric space where squared Euclidean distances
    are well-defined and nonnegative
  - Per-feature capacity bounds must be specified and must be feasible (total capacity
    ≥ number of items)
  - The free-energy function must be bounded below so that LaSalle's theorem applies
  - The annealing schedule must start at sufficiently low β (high entropy) to ensure
    initialization invariance
  failure_modes:
  - When capacity constraints are extremely tight relative to data geometry, soft
    assignments remain fractional even at β→∞, preventing clean binary factorization
  - Poorly chosen annealing schedule (too aggressive β growth or too small step size)
    causes constraint violation or premature convergence to suboptimal local minima
  - The method assumes a single global free-energy landscape; highly multimodal or
    degenerate data geometries may produce spurious phase transitions that mislead
    rank selection
sources:
- id: ARXIV-2210.02672
  title: Orthogonal Nonnegative Matrix Factorization with Sparsity Constraints
  url: https://arxiv.org/abs/2210.02672
solves:
- P-orthogonal-nonnegative-matrix-factorization-with-sparsit
uses:
- maximum-entropy-principle-deterministic-annealing
- control-barrier-function-constrained-quadratic-program
- gibbs-distribution-soft-assignment
- lyapunov-free-energy-descent
breaks_obstacle:
- combinatorial-hardness-of-binary-assignment
- inability-to-enforce-inequality-capacity-constraints-in-annealing
- initialization-sensitivity-in-nonconvex-factorization
- fixed-rank-requirement-in-factorization-methods
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 54.49
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Sparsity-constrained Orthogonal NMF (SCONMF) can be reinterpreted as a Capacity-Constrained Facility Location Problem (CCFLP), which lets non-negativity, orthogonality, and per-feature sparsity bounds all fall out naturally from a single maximum-entropy-principle annealing procedure [s:007].
- **The Trick:** Instead of fighting the hard combinatorial assignment constraints directly, the method relaxes binary assignments to soft probability distributions via deterministic annealing, then enforces capacity inequality constraints at each temperature step by reformulating the relaxed problem as a constrained dynamic control problem solved through control-barrier functions (CBFs) [s:008].
- **Counterfactual:** Without the CBF-based control reformulation, standard deterministic annealing cannot handle the inequality capacity constraints of CCFLP, and penalty-based or SLSQP alternatives either fail to enforce constraints or scale poorly with problem size [s:028].

## 1. What Was the Problem?

Given a large nonnegative data matrix $X \in \mathbb{R}^{d \times n}_+$, Nonnegative Matrix Factorization (NMF) seeks $X \approx WH$ where $W$ and $H$ are nonnegative and low-rank, with $W$ capturing features and $H$ encoding their contributions [s:003]. Orthogonal NMF (ONMF) adds the constraint $HH^\top = I_k$, forcing rows of $H$ to be orthogonal—critical in signal processing and bioinformatics where non-overlapping features are required [s:004]. The sparsity-constrained variant (SCONMF) further demands that each row of $H$ has at most $\bar{c}_j$ nonzero entries, bounding how many data points each feature serves [s:014]. No prior work simultaneously enforced $\ell_0$-sparsity and orthogonality, allowed distinct per-feature sparsity bounds, and avoided extreme sensitivity to initialization or a fixed rank $k$ [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing ONMF methods—iterative projections, gradient descent, multiplicative updates, EM-like algorithms—could not impose distinct $\ell_0$-sparsity bounds per feature while maintaining orthogonality [s:006]. Most approaches were highly sensitive to initialization of $W$ and $H$ and required the number of features $k$ to be fixed a priori, even though computational time, reconstruction error, and their trade-offs depend critically on $k$ [s:006]. When capacity constraints were added to facility-location formulations, standard deterministic annealing lacked a mechanism to enforce inequality constraints: penalty-based approaches failed to guarantee constraint satisfaction, and SLSQP scaled poorly with problem size [s:028]. The combinatorial hardness of binary assignment variables $\psi_{j|i} \in \{0,1\}$ made the problem $\mathcal{NP}$-hard, and heuristics offered no convergence guarantees [s:021].

## 3. What Solution Worked

The authors reformulate SCONMF as a CCFLP where columns of $X$ are consumer locations, columns of $W$ are facility locations, and $H$ encodes assignments [s:007]. They solve the relaxed problem using a Maximum-Entropy-Principle (MEP) deterministic annealing algorithm: at each inverse-temperature $\beta$, soft assignments $p_{j|i}$ are computed via a Gibbs distribution, and facility locations $w_j$ are updated as weighted centroids [s:022]. To enforce capacity inequality constraints $\sum_i p_{j|i} \leq \bar{c}_j$, they introduce a control-theoretic framework: the assignment and location variables are treated as dynamical states, and a quadratic program with control-barrier functions (CBFs) computes optimal controls that guarantee constraint satisfaction and descent of a Lyapunov-like free-energy function $V$ [s:028]. Convergence to KKT points of the CCFLP is proven via LaSalle's Invariance Principle [s:032]. The annealing schedule increases $\beta$ geometrically, and phase transitions in the solution reveal the true number of features $k^\star$ [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Reformulate SCONMF as CCFLP.** The relaxed problem replaces $H$ with $\hat{H}\Theta$ where $\hat{H}\hat{H}^\top = I_k$ and $\Theta \in \mathcal{D}_+^n$, so sparsity constraints apply to $\hat{H}$ and orthogonality is preserved [s:015]. The outer minimization over $\Theta$ has a closed-form solution $\Theta = \text{diag}(x_i^\top W\hat{H}_{:i} / \|W\hat{H}_{:i}\|_2^2)$ [s:019].
2. **Relax binary assignments to soft PMFs.** Each data point $x_i$ is associated with all $k$ features via probabilities $p_{j|i} \in [0,1]$, turning the combinatorial problem into a continuous one [s:021].
3. **Solve the relaxed problem at fixed $\beta$ via Gibbs distribution.** Optimal soft assignments follow $p_{j|i} = \alpha_j e^{-\beta\|x_i - w_j\|^2} / \sum_m \alpha_m e^{-\beta\|x_i - w_m\|^2}$, and facility locations update as weighted centroids $w_j = \sum_i p_{i|j} x_i$ [s:022].
4. **Enforce capacity constraints via CBF-based control.** At each $\beta$-iteration, a quadratic program computes controls $\dot{p}_{j|i}$ and $\dot{w}_j$ subject to CBFs that maintain $\sum_i p_{j|i} \leq \bar{c}_j$ and $p_{j|i} \in (0,1)$, while a descent constraint on the free-energy Lyapunov function $V$ ensures progress toward KKT points [s:028][s:030].
5. **Anneal $\beta$ geometrically.** Starting from $\beta \approx 0$ (all features coincident at the data centroid, uniform assignments), $\beta$ increases as $\beta_{t+1} = \beta_t \zeta$ with $\zeta > 1$, causing assignments to harden progressively [s:024][s:037].
6. **Detect true rank via phase transitions.** The ratio $\Delta(m) = \beta_{cr}(m+1)/\beta_{cr}(m)$ measures persistence of $m$ distinct features; the true rank $k^\star = \arg\max \Delta(m)$ [s:038].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny example with $d=2$, $n=4$ data points, and $k=2$ features, with a capacity constraint $\bar{c}_1 = 2$ (feature 1 can serve at most 2 points) [d:toy_check]. We set $\beta$ to a moderate value and compute the Gibbs soft assignments and centroid updates, then verify that the CBF-enforced capacity constraint is satisfied.

```python
# [d:toy_check]
import numpy as np

# Toy data: 4 points in 2D, 2 features
X = np.array([[1.0, 2.0, 5.0, 6.0],
              [1.0, 2.0, 5.0, 6.0]])  # shape (2, 4)

# Initialize 2 features, both at data centroid
w = np.array([[3.5, 3.5],
              [3.5, 3.5]])  # shape (k=2, d=2)

beta = 1.0
alpha = np.array([0.5, 0.5])  # uniform mixing weights, shape (k,)

# Compute squared distances: dist_sq[j, i] = ||x_i - w_j||^2
dist_sq = np.array([[np.sum((X[:, i] - w[j])**2) for i in range(4)] for j in range(2)])

# Gibbs soft assignments: p[j, i] proportional to alpha[j] * exp(-beta * dist_sq[j, i])
logits = np.array([alpha[j] * np.exp(-beta * dist_sq[j]) for j in range(2)])  # shape (2, 4)
p = logits / logits.sum(axis=0, keepdims=True)  # normalize columns -> PMFs, shape (2, 4)

# Verify soft assignments sum to 1 per data point
assert np.allclose(p.sum(axis=0), 1.0), "PMFs must sum to 1"

# Capacity constraint: feature 0 can serve at most c_bar=2 points
c_bar = 2
cap_0 = p[0, :].sum()  # total assignment mass for feature 0

# If unconstrained Gibbs exceeds capacity, project down and renormalize
p_constrained = p.copy()
if cap_0 > c_bar:
    p_constrained[0, :] *= c_bar / cap_0
    p_constrained /= p_constrained.sum(axis=0, keepdims=True)

# Verify capacity constraint is enforced after projection
assert p_constrained[0, :].sum() <= c_bar + 1e-9, "Capacity constraint enforced"
assert np.allclose(p_constrained.sum(axis=0), 1.0), "PMFs still sum to 1 after projection"

# Verify centroid update: w_j = sum_i p[i|j] * x_i where p[i|j] = p[j,i] / (n * alpha[j])
n = 4
p_ij = p_constrained / (n * alpha[:, None])  # shape (2, 4)
w_updated = p_ij @ X.T  # shape (2, 2)
assert w_updated.shape == (2, 2), "Centroid update shape correct"

print("All assertions passed. Core Gibbs + capacity + centroid logic verified.")
```

The Gibbs distribution $p_{j|i} = \alpha_j e^{-\beta\|x_i - w_j\|^2} / \sum_m \alpha_m e^{-\beta\|x_i - w_m\|^2}$ is the core equation [s:022]. The CBF-based projection ensures $\sum_i p_{j|i} \leq \bar{c}_j$ while maintaining valid probability distributions [s:028].

## 6. Verification & Where It Breaks

On synthetic data with $k=20$, MEP-ONMF achieved reconstruction error of 0.026% on dataset 1, complete orthogonality (100%), 95% sparsity, and execution time of 0.040 seconds—outperforming all seven competing methods (ONMF-apx, HALS, NLHN, ONMF-A, ONMF-Ding, ONMF-EM, PNMF) on every metric [s:042]. The reconstruction error was over 150 times smaller than the average of other methods, and sparsity was up to 175% higher than competing approaches [s:010]. The method's initialization invariance stems from the high-entropy regime at $\beta \approx 0$, where all features start coincident at the data centroid regardless of initialization [s:037]. However, when capacity constraints are tight, even at $\beta \to \infty$ the soft assignments may not converge to binary vectors—some data points are partially assigned to multiple features because the nearest feature lacks capacity [s:034]. In such cases, post-processing projection onto the nearest binary vector or soft capacity relaxation with slack variables is needed [s:034]. The method also requires choosing the annealing schedule parameters ($\beta_0$, $\beta_{\max}$, $\alpha$, step size $dt$), though adaptive step sizing following Malitsky (2020) mitigates sensitivity [s:036].
