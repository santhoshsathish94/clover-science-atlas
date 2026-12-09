---
schema_version: '2.1'
id: ARXIV-1711.05324
kind: solved_problem
title: Unified Approach to Convex Robust Distributed Control given Arbitrary Information
  Structures
year: 2017
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 0b1c25b30c24b03b709a1d4d8aefda51ea07f23b16395671f56082d958d8e106
one_sentence_insight: A sparsity pattern on distributed controllers preserves convexity
  exactly when it is quadratically invariant under the closed-loop map, testable via
  finitely many binary matrix products.
the_trick: Encode any arbitrary information structure—delays, time-varying sensing,
  forgetting—as a single stacked binary matrix S, then reparametrize the output-feedback
  controller into disturbance-feedback coordinates so that cost and constraints become
  convex in the new variables. The remaining bottleneck is whether the sparsity set
  is closed under the nonlinear closed-loop map, and this reduces to a finite combinatorial
  QI test on binary matrix products rather than an infinite-dimensional operator condition.
counterfactual: Without the unified binary-matrix QI test, each new information structure
  would demand a bespoke convexity proof, and no single framework could handle polytopic
  state/input constraints alongside arbitrary sparsity patterns. The problem would
  fragment into isolated special cases with no tractable path forward.
enabling_conditions:
- Finite-horizon linear system dynamics expressible as block-stacked matrices
- Information structure encodable as a binary sparsity matrix S
- Cost function convex in disturbance-free trajectories
- Constraint sets are polytopes (states, inputs, terminal)
- Closed-loop map h(S, CB) admits finite-dimensional QI characterization
problem_structure:
  objects: Block-structured system matrices (A, B, C, E_D, H) over a finite horizon;
    binary sparsity matrix S encoding which controller entries may access which past
    outputs; disturbance-feedback operator Q and affine offset v obtained via reparametrization
    of the output-feedback gain L and offset g.
  unknown: The optimal disturbance-feedback policy (Q, v) subject to the sparsity
    constraint Q ∈ Sparse(S), or equivalently the optimal output-feedback gain L ∈
    Sparse(S) and offset g.
  constraints: Each controller entry u_k^a may only use a specified subset of past
    outputs y_j^b, encoded by binary matrix S. States and inputs must remain inside
    polytopic safety sets despite unknown bounded disturbances. The sparsity pattern
    must be preserved under closed-loop reparametrization.
  objective: Determine whether the resulting constrained optimization problem is convex
    (and hence tractable) for a given information structure, and if so, compute the
    optimal distributed control policy.
  regime: Finite-horizon discrete-time linear systems with arbitrary (possibly time-varying)
    information structures and polytopic constraints; no asymptotic or large-sample
    regime.
  invariants: 'The sparsity pattern S is invariant under the QI condition: for all
    L, L'' ∈ Sparse(S), the product LCBL'' remains in Sparse(S). The causal structure
    of CB (strict lower-triangularity) is preserved. The disturbance set W need not
    be convex; constraint tightening via row-wise maximization preserves convexity
    of the feasible set in (Q, v).'
failed_attempts:
- approach: Poset-causal dynamic programming for partially ordered information structures
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Dynamic programming was tailored to poset-causal systems and could
    not be extended to handle hard polytopic constraints on states and inputs alongside
    sparsity, nor to arbitrary time-varying information structures.
  span: s:009
- approach: Funnel causality for spatially invariant systems
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Funnel causality addressed only spatially invariant systems under
    a specific causality structure and did not generalize to arbitrary time-varying
    sensing topologies or combined polytopic constraints.
  span: s:006
- approach: Fixed-delay communication network analysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work on time-invariant communication networks with fixed delays
    treated only one specific delay structure and could not accommodate time-varying
    delays, forgetting mechanisms, or polytopic state/input constraints simultaneously.
  span: s:008
- approach: Infinite-dimensional QI characterization over Banach space operators
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The original QI condition was formulated over infinite-dimensional
    operators in Banach spaces, making it difficult to apply to finite-horizon problems
    with arbitrary time-varying information structures where a concrete finite combinatorial
    test was needed.
  span: s:041
- approach: Closed-loop prediction via nonlinear map h(L, CB) without QI characterization
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The nonlinear map h(L, CB) from output-feedback to disturbance-feedback
    controllers produces a non-convex constraint set in general, and characterizing
    when this set equals S for arbitrary S remained an open problem without the QI
    equivalence.
  span: s:038
operator_interface:
  requires:
  - A finite-horizon linear system with block-stacked dynamics matrices (A, B, C,
    E_D, H)
  - An information structure expressible as a binary sparsity pattern matrix S over
    input-output time-indexed entries
  - A known closed-loop interconnection matrix CB with identifiable sparsity structure
  - Convex cost function J and polytopic constraint sets on states/inputs
  produces:
  - A convex feasibility/optimization problem in (Q, v) whenever S is QI w.r.t. CB
  - A finite combinatorial QI test (Boolean matrix products) certifying tractability
    or intractability
  - Robust constraint-tightened polytopic feasible sets valid for arbitrary (possibly
    non-convex) disturbance sets
  conflicts_with:
  - Information structures where S is not QI w.r.t. CB (h(S,CB) is strictly larger
    and non-convex)
  - Non-polytopic constraint sets on states/inputs
  - Non-convex cost functions in the disturbance-free trajectory
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'An arbitrary information structure encoded as a binary sparsity
    pattern is tested for algebraic quadratic invariance under a known interconnection
    operator, reducing the question of whether a constrained distributed optimization
    is convex to a finite Boolean matrix-product check.

    '
  before_state: 'A constrained optimization problem over distributed decision variables,
    where each variable''s admissible information set is encoded by an arbitrary sparsity
    pattern S, and the closed-loop map from one parametrization to another is a nonlinear
    function h(S, CB) whose convexity is unknown.

    '
  obstacle: 'The set h(S, CB) produced by the nonlinear reparametrization map is non-convex
    in general, making the optimization intractable; prior work required bespoke convexity
    proofs for each specific information structure, and the QI condition was formulated
    over infinite-dimensional operators, preventing direct application to finite-horizon
    time-varying structures.

    '
  transformation: '(1) Stack all finite-horizon dynamics and controller parameters
    into block matrices. (2) Reparametrize from output-feedback (L, g) to disturbance-feedback
    (Q, v) so cost is convex in v and constraints are affine in (Q, v). (3) Prove
    that h(S, CB) is convex iff h(S, CB) = S, which holds iff S is QI w.r.t. CB (i.e.,
    LCB L'' ∈ S for all L, L'' ∈ S). (4) Reduce the QI test to finitely many Boolean-semiring
    matrix products on the binary pattern S and the known sparsity of CB.

    '
  invariant_exploited: 'The Boolean semiring structure of binary sparsity patterns:
    entrywise support containment (product ≤ S) is closed under Boolean matrix multiplication,
    so the QI condition—which a priori quantifies over all real-valued matrices in
    Sparse(S)—reduces to checking support patterns alone, exploiting the fact that
    the support of a Boolean product depends only on the supports of the factors,
    not their values.

    '
  cost_paid: 'The QI test requires enumerating Boolean products LCB L'' over all binary
    matrices L, L'' supported on S; for dense S this is exponential in the number
    of ones in S, though for sparse structures (the typical case) it remains tractable.
    Additionally, the framework requires the interconnection matrix CB to have known
    sparsity and the constraint sets to be polytopes.

    '
  preconditions:
  - Finite-horizon linear dynamics with block-stacked representation
  - Information structure fully specified as a binary sparsity matrix S
  - Closed-loop interconnection matrix CB with known sparsity pattern
  - Convex cost function and polytopic constraint sets on states and inputs
  failure_modes:
  - When S is not QI w.r.t. CB, the reparametrized constraint set is strictly larger
    and non-convex, leaving the problem intractable with no known convex relaxation
  - Non-polytopic constraint sets break the affine-constraint structure needed for
    tractability after reparametrization
  - Exponential blowup of the Boolean QI test when S has many nonzero entries (dense
    information structures)
sources:
- id: ARXIV-1711.05324
  title: Unified Approach to Convex Robust Distributed Control given Arbitrary Information
    Structures
  url: https://arxiv.org/abs/1711.05324
solves:
- P-unified-approach-to-convex-robust-distributed-control-gi
uses:
- closed-loop-reparametrization-to-decouple-constraints
- algebraic-invariance-test-via-binary-semiring
- finite-combinatorial-reduction-of-infinite-dimensional-condition
breaks_obstacle:
- non-convexity-of-constrained-information-structure-set
- bespoke-convexity-proof-per-information-structure
depends_on: []
combines_with:
- ARXIV-2211.07412
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 55.61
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The set of closed-loop disturbance-feedback controllers that respects a given sparsity pattern $\mathbfcal{S}$ is convex if and only if $\mathbfcal{S}$ is quadratically invariant (QI) with respect to $\mathbf{CB}$, i.e., $\mathbf{LCBL'} \in \mathbfcal{S}$ for all $\mathbf{L}, \mathbf{L'} \in \mathbfcal{S}$ [s:040][s:042].
- **The Trick:** Encode any arbitrary information structure—time-varying networks, delays, forgetting—as a single stacked binary matrix $\mathbf{S}$, then test QI via finitely many binary matrix products rather than infinite-dimensional operator conditions [s:004][s:012].
- **Counterfactual:** Without this unified binary-matrix QI test, each new information structure (varying delays, time-varying sensing, combined networks) would require a bespoke convexity proof, and no single framework could handle polytopic state/input constraints alongside sparsity [s:010][s:012].

## 1. What Was the Problem?

The problem is computing optimal linear control policies for finite-horizon linear systems where states and inputs must remain inside safety sets despite unknown disturbances, and where each controller can only access partial information about the history of outputs [s:003][s:019]. The control policy is distributed: each scalar input $u_k^a$ at time $k$ may only use a specified subset of past outputs $y_j^b$, encoded by binary matrices $S_{k,j}$ [s:021][s:022]. The information structure can be arbitrarily complex—time-invariant sensing, fixed communication delays, time-varying delays, or forgetting mechanisms [s:023][s:024]. The goal is to find conditions under which the resulting optimization problem is convex (tractable) for any such information structure, while also enforcing polytopic constraints on states and inputs [s:004][s:010]. Prior work treated these features—sparsity, delays, constraints, time-varying topologies—as separate challenges requiring different mathematical tools [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior approaches addressed different instances of distributed control in isolation: poset-causal systems via dynamic programming [s:009], spatially invariant systems under funnel causality [s:006], time-invariant communication networks with fixed delays [s:008], and time-varying delays [s:012]. None of these works addressed the case where hard polytopic constraints on states and inputs must be enforced alongside sparsity [s:010]. The quadratic invariance (QI) condition from Rotkowitz and others unified convexity for unconstrained problems [s:007], but the QI test itself was formulated over infinite-dimensional operators in Banach spaces, making it difficult to apply to finite-horizon problems with arbitrary time-varying information structures [s:041]. Furthermore, the closed-loop prediction approach—which maps output-feedback controllers to disturbance-feedback controllers via the nonlinear map $h(\mathbf{L}, \mathbf{CB})$—produces a non-convex constraint set $h(\mathbfcal{S}, \mathbf{CB})$ in general, and characterizing when this set equals $\mathbfcal{S}$ for arbitrary $\mathbf{S}$ was an open problem [s:038][s:039].

## 3. What Solution Worked

The solution is a unified framework that encodes any information structure as a single stacked binary matrix $\mathbf{S}$, then establishes that the closed-loop map set $h(\mathbfcal{S}, \mathbf{CB})$ is convex if and only if it equals $\mathbfcal{S}$, which holds if and only if $\mathbfcal{S}$ is QI with respect to $\mathbf{CB}$ [s:040][s:042]. The key result is that QI in this finite-horizon setting can be tested via finitely many binary matrix products $\mathbf{LCBL'}$, reducing an infinite-dimensional condition to a combinatorial check on binary matrices [s:004][s:012]. The disturbance-feedback parametrization $\mathbf{u} = \mathbf{QPw} + \mathbf{v}$ converts the problem into one where the cost is convex in $\mathbf{v}$ and constraints are affine in $(\mathbf{Q}, \mathbf{v})$, so convexity reduces entirely to whether the QI constraint on $\mathbf{Q}$ is tractable [s:033][s:037][s:038]. Polytopic state/input constraints are handled naturally via robust constraint tightening without affecting convexity [s:004][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Stack the system:** Express the finite-horizon dynamics as $\mathbf{x} = \mathbf{A}x_0 + \mathbf{Bu} + \mathbf{E}_D\mathbf{w}$ and $\mathbf{y} = \mathbf{Cx} + \mathbf{Hw}$ using block-structured matrices [s:030][s:031].
2. **Stack the controller:** Write the affine output-feedback policy as $\mathbf{u} = \mathbf{Ly} + \mathbf{g}$, where $\mathbf{L} \in \text{Sparse}(\mathbf{S})$ enforces the information structure [s:032].
3. **Reparametrize to disturbance-feedback:** Map $(\mathbf{L}, \mathbf{g})$ to $(\mathbf{Q}, \mathbf{v})$ via $\mathbf{L} = \mathbf{Q}(\mathbf{CBQ} + I)^{-1}$, making the cost convex in $\mathbf{v}$ and constraints affine in $(\mathbf{Q}, \mathbf{v})$ [s:033][s:035][s:037].
4. **Identify the bottleneck:** The constraint $\mathbf{Q} \in -h(\mathbfcal{S}, \mathbf{CB})$ is non-convex in general; convexity of Problem 2 reduces to convexity of this set [s:038][s:039].
5. **Apply Lemma 2:** The set $h(\mathbfcal{S}, \mathbf{CB})$ is convex if and only if $h(\mathbfcal{S}, \mathbf{CB}) = \mathbfcal{S}$ [s:040].
6. **Apply QI condition:** $h(\mathbfcal{S}, \mathbf{CB}) = \mathbfcal{S}$ if and only if $\mathbf{LCBL'} \in \mathbfcal{S}$ for all $\mathbf{L}, \mathbf{L'} \in \mathbfcal{S}$ [s:042].
7. **Binary test:** Since $\mathbfcal{S} = \text{Sparse}(\mathbf{S})$ and $\mathbf{CB}$ has a known sparsity structure, the QI condition reduces to checking finitely many binary matrix products using the Boolean semiring operations defined in [s:017][s:018].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with $N=2$ time steps, $m=2$ inputs, $p=2$ outputs, and a simple system where $\mathbf{CB}$ is a $4 \times 4$ lower-triangular binary matrix (causality). We define a sparsity pattern $\mathbf{S}$ that enforces: input 0 at time 1 can only see output 0 at time 0, and input 1 at time 1 can only see output 1 at time 0 (a decoupled sensing topology). We verify that this $\mathbf{S}$ is QI with respect to $\mathbf{CB}$ by checking that all products $\mathbf{LCBL'}$ with $\mathbf{L}, \mathbf{L'} \in \text{Sparse}(\mathbf{S})$ remain in $\text{Sparse}(\mathbf{S})$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from itertools import product as iterproduct

# ---- Setup: N=2, m=2, p=2 => L is 4x4 ----
# Row index = (input_idx, time_idx), Col index = (output_idx, time_idx)
# Row 0: (in0, t0), Row 1: (in1, t0), Row 2: (in0, t1), Row 3: (in1, t1)
# Col 0: (out0, t0), Col 1: (out1, t0), Col 2: (out0, t1), Col 3: (out1, t1)

# Causal CB: strictly lower-triangular (input at time k sees output at time < k)
CB = np.array([
    [0, 0, 0, 0],  # (in0,t0) <- (out*,t0): no strict past
    [0, 0, 0, 0],  # (in1,t0) <- (out*,t0): no strict past
    [1, 1, 0, 0],  # (in0,t1) <- (out0,t0),(out1,t0)
    [1, 1, 0, 0],  # (in1,t1) <- (out0,t0),(out1,t0)
], dtype=int)

# Sparsity S: in0@t1 sees only out0@t0; in1@t1 sees only out1@t0
# (decoupled sensing: each input only sees its own channel's output)
S = np.array([
    [0, 0, 0, 0],  # (in0,t0): no past outputs
    [0, 0, 0, 0],  # (in1,t0): no past outputs
    [1, 0, 0, 0],  # (in0,t1): sees out0@t0 only
    [0, 1, 0, 0],  # (in1,t1): sees out1@t0 only
], dtype=int)

def bool_matmul(A, B):
    """Boolean (OR-AND) matrix multiplication."""
    return ((A @ B) > 0).astype(int)

# ---- Exhaustive QI check over all binary L, L' with support in S ----
# S has exactly 2 ones, so there are 2^2 = 4 choices for L and 4 for L'
ones_positions = list(zip(*np.where(S == 1)))  # [(2,0), (3,1)]

qi_holds = True
for bits_L in iterproduct([0, 1], repeat=len(ones_positions)):
    L = np.zeros((4, 4), dtype=int)
    for bit, pos in zip(bits_L, ones_positions):
        L[pos] = bit
    for bits_Lp in iterproduct([0, 1], repeat=len(ones_positions)):
        Lp = np.zeros((4, 4), dtype=int)
        for bit, pos in zip(bits_Lp, ones_positions):
            Lp[pos] = bit
        # Compute L * CB * L' in Boolean semiring
        product = bool_matmul(bool_matmul(L, CB), Lp)
        # Check product <= S (entrywise)
        if not np.all(product <= S):
            qi_holds = False

assert qi_holds == True, "QI should hold for this decoupled structure"
print("QI test passed: Sparse(S) is quadratically invariant w.r.t. CB")
```

## 6. Verification & Where It Breaks

The QI condition is verified by checking that $\mathbf{LCBL'} \in \mathbfcal{S}$ for all $\mathbf{L}, \mathbf{L'} \in \mathbfcal{S}$, which is a finite combinatorial test on binary matrices [s:042]. The equivalence $h(\mathbfcal{S}, \mathbf{CB}) = \mathbfcal{S} \Leftrightarrow$ QI is established via Lemma 1, adapting the proof technique from the original QI characterization to finite-dimensional operators [s:041][s:042]. The framework breaks when the information structure is such that $\mathbfcal{S}$ is not QI with respect to $\mathbf{CB}$—in that case, $h(\mathbfcal{S}, \mathbf{CB})$ is a strictly larger non-convex set, and Problem 2 remains intractable [s:038][s:039]. The approach also requires that the cost $J(\cdot)$ is convex in the disturbance-free trajectories and that constraint sets $\Gamma, \mathcal{X}_f$ are polytopes [s:026]. The disturbance set $\mathcal{W}$ need not be convex, as the constraint tightening via row-wise maximization preserves convexity of the feasible set in $(\mathbf{Q}, \mathbf{v})$ [s:037].
