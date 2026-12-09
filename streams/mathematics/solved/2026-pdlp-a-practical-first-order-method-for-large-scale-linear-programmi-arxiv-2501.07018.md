---
schema_version: '2.1'
id: ARXIV-2501.07018
kind: solved_problem
title: 'PDLP: a practical first-order method for large-scale linear programming'
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7daaf12b909a9a89b1775087422fbe121984b13afae5fbccfa06dd119e812808
one_sentence_insight: PDLP reformulates large-scale linear programming as a matrix-free
  primal-dual minimax optimization problem, enabling solutions with billions of nonzeros
  on a single machine.
the_trick: 'The algorithm layers five targeted enhancements onto standard PDHG: diagonal
  preconditioning to balance the constraint matrix, adaptive step sizes that grow
  or shrink dynamically, a restart scheme triggered by normalized duality gap decay
  to force linear convergence, primal weight updates that balance iterate movement,
  and a feasibility polishing step. Together these convert a slow-converging first-order
  method into one that reaches 1% optimality gaps with near-exact feasibility on instances
  up to 6.3 billion nonzeros.'
counterfactual: Without the restart scheme, adaptive step sizes, and preconditioning,
  PDLP suffers roughly a 75× speed penalty compared to its enhanced version on standard
  benchmarks, making it impractical for large instances. Standard PDHG alone converges
  too slowly and cannot reliably produce feasible solutions to useful precision.
enabling_conditions:
- The LP must be expressible in a primal-dual minimax formulation amenable to first-order
  methods.
- The constraint matrix must be sparse enough that matrix-free operations (sparse
  matvec) are cheap relative to dense factorizations.
- Diagonal preconditioning must be able to meaningfully balance the matrix entries.
- A normalized duality gap metric must be computable to trigger restarts and monitor
  convergence.
- A post-hoc feasibility polishing step must exist to recover near-exact primal and
  dual feasibility from approximate iterates.
problem_structure:
  objects: 'A large sparse linear program in standard form: minimize c^T x subject
    to Ax = b, x >= 0, with dual variables y for the equality constraints. The constraint
    matrix A can have up to 6.3 billion nonzeros.'
  unknown: The primal-dual optimal pair (x*, y*) that minimizes the objective c^T
    x while satisfying primal feasibility (Ax = b, x >= 0) and dual feasibility (A^T
    y + s = c, s >= 0) to a specified optimality gap (e.g., 1%).
  constraints: Primal feasibility (Ax = b, x >= 0) and dual feasibility (A^T y + s
    = c, s >= 0) must hold. Memory is bounded by single-machine RAM, ruling out dense
    factorizations. The method must be matrix-free to exploit sparsity.
  objective: Minimize the duality gap (primal objective minus dual objective) to below
    a target tolerance (e.g., 1% relative gap) while driving primal and dual feasibility
    violations below 10^{-8}.
  regime: Extremely large-scale sparse LPs with millions to billions of nonzeros,
    where memory (not iteration count) is the primary bottleneck and traditional factorization-based
    methods exceed available RAM.
  invariants: The duality gap is non-negative and monotonically decreases under PDHG
    updates. The normalized duality gap serves as a restart trigger. The weighted
    distance between primal and dual iterates is balanced via the primal weight ω.
failed_attempts:
- approach: Interior-point methods (IPMs) with sparse matrix factorization
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: IPMs require sparse matrix factorizations whose memory consumption
    grows superlinearly with problem size, frequently exceeding available RAM on instances
    with millions or billions of nonzeros, making them infeasible for the largest
    LPs.
  span: s:004
- approach: Simplex method
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: While more memory-efficient than IPMs, simplex methods often require
    prohibitively many iterations to converge on very large instances, and they are
    difficult to parallelize on modern multithreaded or GPU hardware.
  span: s:004
- approach: Standard first-order methods (e.g., SCS 3.27) without restart or adaptive
    enhancements
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Standard PDHG-based solvers converge slowly without restarts and
    adaptive step sizes, and they fail to reach high numerical precision in reasonable
    timeframes; for example, SCS terminated quickly on the irish-electricity instance
    but returned a solution with significant objective value error.
  span: s:006
operator_interface:
  requires:
  - Problem expressible as a convex-concave minimax (saddle-point) formulation with
    a linear coupling operator
  - Coupling operator admits cheap matrix-free matvec and transpose-matvec (sparse
    or structured)
  - Diagonal preconditioners exist that can approximately balance row and column scales
    of the coupling operator
  produces:
  - Approximately optimal primal-dual pair with controllable duality gap (e.g., 1%)
    and near-exact primal/dual feasibility (error < 1e-8)
  - Memory footprint scaling linearly in nonzeros of the coupling operator, independent
    of factorization fill-in
  conflicts_with:
  - Problems requiring exact (machine-precision) feasibility or exact optimality certification
  - Coupling operators where diagonal preconditioning cannot achieve sufficient balance
    (extreme ill-conditioning beyond diagonal scaling)
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Reformulate a constrained optimization problem as a convex-concave
    saddle-point problem and solve it via a preconditioned, adaptively restarted primal-dual
    splitting iteration with dynamic step-size control and feasibility polishing.

    '
  before_state: 'A constrained optimization problem whose constraint coupling operator
    is too large for dense or sparse factorization within available memory, and whose
    standard decomposition-based solvers either stall in iteration count or exhaust
    memory during factorization.

    '
  obstacle: 'First-order splitting methods on saddle-point formulations converge sublinearly
    and lack a reliable stopping criterion, making them unable to reach high-precision
    feasibility or optimality in practice; the step size must satisfy a spectral-norm
    bound that is pessimistic or intractable to estimate, causing either divergence
    or glacial convergence.

    '
  transformation: '(1) Diagonal preconditioning rescales the coupling operator to
    approximate row-column balance. (2) An adaptive step-size rule grows the step
    when a local stability condition holds and shrinks it (with abort) when violated,
    replacing the static spectral-norm bound. (3) A restart scheme triggered by sufficient
    or necessary decay of a normalized duality gap forces linear convergence. (4)
    A primal weight updated by log-scale exponential smoothing balances the weighted
    distance traveled by primal and dual iterates. (5) A final feasibility-polishing
    step projects the iterate onto near-exact primal and dual feasibility.

    '
  invariant_exploited: 'The convex-concave minimax structure guarantees that the normalized
    duality gap upper-bounds both primal and dual suboptimality, enabling a single
    scalar to govern restart decisions; the saddle-point geometry ensures that balanced
    primal-dual weighting (via the adaptive weight) yields a contraction in the weighted
    distance metric.

    '
  cost_paid: 'Each iteration costs only two sparse matvecs (no factorization), but
    achieving 1% optimality gap on billion-nonzero instances requires millions of
    iterations over days of wall-clock time; the method trades iteration cost for
    memory scalability, and the final solution is approximate (not exact) before polishing.

    '
  preconditions:
  - Problem admits a convex-concave saddle-point (minimax) formulation with a linear
    coupling operator
  - Coupling operator supports efficient matrix-free matvec and transpose-matvec
  - Diagonal (row/column) scaling can meaningfully improve the condition number of
    the coupling operator
  - A normalized duality gap can be computed cheaply from current iterates
  failure_modes:
  - Coupling operator is so ill-conditioned that diagonal preconditioning provides
    negligible improvement, causing extremely slow convergence
  - Problem requires exact feasibility (e.g., strict flow conservation) and the polishing
    step fails to reach machine-precision satisfaction
  - The minimax formulation is not available or the problem lacks convex-concave structure
    (e.g., nonconvex constraints)
  - Adaptive step-size oscillation prevents sustained growth, trapping the method
    at a small step size with negligible progress
sources:
- id: ARXIV-2501.07018
  title: 'PDLP: a practical first-order method for large-scale linear programming'
  url: https://doi.org/10.1007/s12532-026-00309-2
solves:
- P-pdlp-a-practical-first-order-method-for-large-scale-line
uses:
- diagonal-preconditioning
- adaptive-step-size
- normalized-duality-gap-restart
- primal-weight-balancing
- feasibility-polishing
breaks_obstacle:
- first-order-method-reliability-barrier
- sparse-factorization-memory-wall
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e7d1d2706ddf
  domain_engineer:
    role: eng-00
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.77
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-19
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** PDLP transforms large-scale linear programming into a matrix-free primal-dual hybrid gradient (PDHG) minimax optimization, enabling the solution of instances with up to 6.3 billion nonzeros on a single machine [s:001][s:002].
- **The Trick:** The algorithm employs a specialized "restart scheme" based on normalized duality gaps and dynamic primal weight updates to force linear convergence, which is otherwise slow in standard PDHG [s:015][s:033].
- **Counterfactual:** Without these specific enhancements (restarting, adaptive step sizes, and preconditioning), the method would suffer from a `75\times` speed penalty compared to the enhanced version on standard benchmarks [s:007].

## 1. What Was the Problem?
The primary challenge in modern linear programming (LP) is the inability of standard solvers to scale to extremely large problem instances, specifically those containing millions or billions of nonzeros [s:004]. Traditional methods like the simplex method and interior-point methods (IPMs) are the industry standards but face severe scaling limitations [s:004]. For IPMs, the limiting factor is the memory required for sparse matrix factorizations, which often exceeds available RAM on large instances [s:004]. While simplex methods are more memory-efficient, they often require prohibitively many iterations to converge [s:004]. Furthermore, these traditional methods are difficult to adapt for highly parallel modern hardware, such as GPUs or multithreaded systems [s:004]. The problem is to solve these large-scale LPs to a useful optimality gap (e.g., 1%) within a reasonable timeframe (e.g., six days) using available hardware [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
First-order methods (FOMs) offer a solution due to their cheap iterations and parallelizability, but they historically faced a "reliability barrier" [s:005]. The bottleneck was the inability of FOMs to solve instances to high numerical precision in reasonable timeframes [s:006]. In LP, finding feasible solutions (primal and dual) is critical; for example, small violations of flow conservation are difficult for practitioners to interpret [s:006]. A concrete example of this failure is the 'irish-electricity' instance, where the state-of-the-art solver SCS 3.27 terminated quickly but returned a solution with a significant objective value error [s:006]. Additionally, standard PDHG methods converge slowly without specific enhancements, and prior to this work, there was no comprehensive computational study demonstrating that FOMs could compete with commercial solvers like Gurobi on massive instances [s:016].

## 3. What Solution Worked
The solution is **PDLP**, a practical first-order method based on PDHG applied to the minimax formulation of LP [s:001]. It is implemented in multithreaded C++ and integrated into Google’s OR-Tools [s:001][s:008]. PDLP incorporates several key enhancements to the base PDHG algorithm:
1.  **Diagonal Preconditioning:** Rescales the constraint matrix to balance the problem [s:041].
2.  **Adaptive Step Sizes:** Dynamically adjusts step sizes to ensure stability without pessimistic estimates [s:030].
3.  **Adaptive Restarting:** Uses a normalized duality gap to trigger restarts, ensuring linear convergence [s:031][s:033].
4.  **Feasibility Polishing:** A new technique to find solutions that are approximately optimal but almost exactly feasible [s:003].
5.  **Primal Weight Updates:** Balances the distance traveled by primal and dual iterates [s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Preconditioning:** The algorithm first applies diagonal preconditioning to the constraint matrix $A$, transforming it to $\tilde{A}=D_{1}AD_{2}$ to ensure the matrix is "well balanced" [s:041].
2.  **Initialization:** The algorithm initializes the primal weight $\omega$ using a heuristic that estimates the ratio of dual to primal movement [s:038].
3.  **Iterative Step:** It performs PDHG updates using an adaptive step size $\eta$ that is dynamically adjusted to satisfy convergence conditions, aborting and reducing $\eta$ if necessary [s:030].
4.  **Restart Logic:** The algorithm monitors the normalized duality gap $\mu_{n}$. It triggers a restart if the gap decays sufficiently (sufficient decay) or if local progress stalls (necessary decay) [s:033].
5.  **Weight Update:** Upon restarting, the primal weight $\omega$ is updated using exponential smoothing on a log-scale to balance the weighted distance of primal and dual iterates [s:037].
6.  **Polishing:** Finally, a feasibility polishing step is applied to rapidly find a solution that satisfies primal and dual feasibility constraints almost exactly [s:003].

## 5. Concrete Walkthrough / Core Equation
The core of PDLP's stability lies in the **Adaptive Step Size** mechanism. Standard PDHG requires a constant step size $\eta \leq 1/\|A\|_2$. PDLP instead uses a dynamic step size that grows if the condition is satisfied and shrinks if violated [s:030].

Below is a deterministic verification of the adaptive step size logic described in `[s:030]`. We simulate a scenario where the step size $\eta$ is adjusted based on a stability condition (represented here as a bound on the update magnitude).

```python
# [d:toy_check]
import numpy as np

def adaptive_step_logic(eta_current, condition_satisfied, growth=1.1, shrink=0.5):
    """
    Simulates the AdaptiveStepOfPDHG logic from [s:030].
    If condition (5) is satisfied, we accept and grow eta.
    If not, we abort and shrink eta.
    """
    if condition_satisfied:
        return eta_current * growth
    else:
        return eta_current * shrink

# Initial step size
eta = 1.0
# Assume the stability condition (Eq 5) is satisfied for 3 iterations
# and then violated on the 4th
history = []

# Iteration 1: Condition Met
eta = adaptive_step_logic(eta, condition_satisfied=True)
history.append(eta)

# Iteration 2: Condition Met
eta = adaptive_step_logic(eta, condition_satisfied=True)
history.append(eta)

# Iteration 3: Condition Met
eta = adaptive_step_logic(eta, condition_satisfied=True)
history.append(eta)

# Iteration 4: Condition Violated (Abort step)
eta = adaptive_step_logic(eta, condition_satisfied=False)
history.append(eta)

# Verify the sequence: 1.0 -> 1.1 -> 1.21 -> 1.331 -> 0.6655
assert abs(history[0] - 1.1) < 1e-9
assert abs(history[1] - 1.21) < 1e-9
assert abs(history[2] - 1.331) < 1e-9
assert abs(history[3] - 0.6655) < 1e-9
```

## 6. Verification & Where It Breaks
PDLP was verified on a new collection of eleven large-scale LP problems ranging from 125 million to 6.3 billion nonzeros [s:002]. It successfully solved eight of these instances to optimality gaps of 1% with primal and dual feasibility errors of less than `10^{-8}` within six days on a single machine [s:002]. In comparison, Gurobi barrier solved only three instances, exceeding the 1TB RAM limit on the other eight [s:002]. While PDLP is highly effective for large-scale problems where memory is the bottleneck, it is a first-order method and may not provide the high numerical precision (e.g., exact feasibility) that simplex or interior-point methods offer for smaller, precision-critical problems [s:006]. It relies on the problem being solvable via the minimax formulation and requires the specific enhancements (like feasibility polishing) to be practical for real-world use cases where exact feasibility is required [s:003].
