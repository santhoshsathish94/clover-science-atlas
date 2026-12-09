---
schema_version: '2.1'
id: W2842089854
kind: solved_problem
title: 'CasADi: a software framework for nonlinear optimization and optimal control'
year: 2018
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: d85b9c207ddffb4d4c8bfdd500f98e09266c7fb1f67eb74e8623c0d6af182ff4
one_sentence_insight: CasADi unifies symbolic expression-graph construction, algorithmic
  differentiation, and numerical optimization into a single framework that handles
  large-scale nonlinear and optimal control problems.
the_trick: All symbolic expressions are represented as directed acyclic graphs using
  a carefully chosen set of atomic operations—most notably matrix multiply-accumulate—so
  that both forward and reverse mode AD derivatives can be expressed with the same
  node types. Sparse compressed-column storage and in-place evaluation keep overhead
  minimal, while ODE integrators and root-finders are encapsulated as differentiable
  Function objects whose own AD rules are written in CasADi's MX constructs, enabling
  arbitrary-order differentiation through embedded solvers.
counterfactual: Without a unified DAG-based symbolic core with built-in AD, users
  would need to manually derive and code derivatives for each problem, or rely on
  higher-level algebraic modeling languages that cannot differentiate through embedded
  ODE/DAE solvers or support custom expression manipulation.
enabling_conditions:
- Everything-is-a-matrix design where scalars are 1×1 matrices, making linear algebra
  overhead negligible
- Atomic operation set chosen so forward and reverse AD rules share the same node
  types
- Compressed sparse column storage for all matrices, avoiding dense overhead on large
  sparse problems
- Plugin architecture for NLP, QP, conic, and linear solvers receiving structured
  derivative information from a unified AD engine
- Functional constructs (Switch for conditionals, Map for loops) that are themselves
  differentiable
- Hierarchical multi-resolution bitvector sparsity propagation for efficient Jacobian
  graph coloring
problem_structure:
  objects: Nonlinear optimization and optimal control problems defined by symbolic
    expression graphs, decision variables, cost functions, inequality/equality constraints,
    and ODE/DAE constraints with control bounds and state constraints.
  unknown: The optimal decision variables (and control trajectories) that minimize
    a cost function subject to nonlinear algebraic and differential equation constraints.
  constraints: Hard nonlinear inequality and equality constraints; ODE/DAE dynamics
    constraints requiring forward simulation and its sensitivities; control bounds;
    state constraints; sparsity structure of Jacobians must be exploited for efficiency.
  objective: Minimize a scalar or vector-valued nonlinear objective function, potentially
    involving integral terms from ODE-constrained trajectories, subject to all constraints.
  regime: Large-scale finite-dimensional NLPs arising from direct multiple shooting
    or collocation discretizations of optimal control problems, where embedded ODE/DAE
    solvers must themselves be differentiated to arbitrary order.
  invariants: The DAG structure of expression graphs is preserved under AD transformations;
    sparsity patterns of Jacobians are invariant under reparameterization; the chain-rule
    decomposition of atomic operations guarantees derivative correctness regardless
    of expression depth.
failed_attempts:
- approach: Algebraic modeling languages (AMPL, GAMS, JuMP, Pyomo)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These tools operate at a higher abstraction level that limits flexibility
    for problems requiring custom expression manipulation, embedded ODE/DAE solvers,
    or direct control over the computational graph, making them unable to differentiate
    through embedded solvers to arbitrary order.
  span: s:002
- approach: Dense symbolic storage (e.g., MATLAB Symbolic Math Toolbox)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Existing symbolic frameworks typically store expressions densely,
    creating unnecessary memory and computation overhead for the large sparse matrices
    that are ubiquitous in optimization problems.
  span: s:005
- approach: Manual derivation and coding of derivatives for each problem
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without automatic differentiation integrated into the modeling framework,
    users must hand-derive and implement derivatives for every problem, drastically
    increasing implementation effort and error risk, especially for problems with
    embedded ODE/DAE solvers.
  span: s:003
operator_interface:
  requires:
  - Problem expressions expressible as a directed acyclic graph over a finite set
    of atomic operations (constant, unary, binary, inner-product, transpose, multiply-accumulate,
    reshape, projection, submatrix, linear-solve, concatenation, split, function-call)
  - Sparse storage format (compressed sparse column) for matrix-valued expressions
    to avoid dense overhead
  - Embedded solvers (ODE integrators, root-finders, linear solvers) encapsulated
    as differentiable Function objects with known AD rules
  produces:
  - Forward and reverse mode algorithmic derivatives of arbitrary order through the
    full expression graph including embedded solvers
  - Structured derivative information (Jacobians, Hessians) with hierarchical sparsity
    patterns delivered to downstream NLP/QP/conic solvers via a unified plugin interface
  - Differentiable control-flow constructs (Switch for conditionals, Map for repeated
    evaluation) that propagate derivatives through branching and looping
  conflicts_with:
  - Expression graphs with randomly scattered nonzeros where hierarchical sparsity
    propagation degrades to dense cost
  - Problems requiring higher-level declarative algebraic modeling (AMPL/GAMS-style)
    where manual DAG construction overhead outweighs flexibility benefits
  - Reverse-mode AD on very large expression graphs without function encapsulation,
    where memory overhead from stored intermediates becomes prohibitive
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A unified symbolic-computational framework that reduces heterogeneous
    nonlinear optimization and optimal control problems—regardless of whether they
    involve embedded differential-equation solvers, custom algorithmic structures,
    or mixed continuous-discrete constraints—to a single directed acyclic graph representation
    over a minimal set of atomic operations, from which both forward and reverse algorithmic
    derivatives are automatically derived and delivered to a plugin-based solver ecosystem.

    '
  before_state: 'A heterogeneous collection of nonlinear optimization and optimal
    control problems, each requiring bespoke derivative computation, custom solver
    integration, and separate handling of embedded differential-equation constraints,
    with no shared representation or derivative pipeline.

    '
  obstacle: 'High-level algebraic modeling languages abstract away the computational
    graph, preventing differentiation through embedded solvers and custom algorithmic
    structures; existing AD tools store expressions densely, incurring prohibitive
    overhead on the large sparse matrices typical of optimization; and control-flow
    constructs (conditionals, loops) break naive chain-rule decomposition.

    '
  transformation: 'Map every problem into a DAG whose nodes are drawn from a carefully
    chosen atomic operation set (including matrix multiply-accumulate) designed so
    that forward and reverse AD rules reuse the same node types; encapsulate embedded
    solvers as differentiable Function objects with AD rules expressed in the same
    atomic language; propagate Jacobian sparsity via a multi-resolution bitvector
    algorithm; and expose a unified plugin interface through which NLP, QP, conic,
    linear, and integrator solvers receive structured derivative information.

    '
  invariant_exploited: 'The chain rule decomposes exactly over the chosen atomic operation
    set: for matrix-matrix multiplication Y = X₁X₂, forward mode gives Ŷ = X̂₁X₂ +
    X₁X̂₂ and reverse mode gives X̄₁ = ȲX₂ᵀ, X̄₂ = X₁ᵀȲ—so a single node type serves
    both AD directions without loss of algebraic structure.

    '
  cost_paid: 'Users must manually construct expression graphs (higher modeling effort
    than declarative languages); reverse-mode AD requires memory proportional to the
    number of DAG nodes for intermediate storage; hierarchical sparsity propagation
    is inefficient when nonzeros are randomly distributed rather than structured.

    '
  preconditions:
  - Problem expressions must be representable as a finite DAG over the atomic operation
    set
  - Embedded solvers must have known AD rules expressible in the same atomic language
    (e.g., sensitivity-augmented ODE integration, implicit-function-theorem-based
    root-finding)
  - Sparse matrix structures should exhibit exploitable patterns (block, tridiagonal,
    banded) for efficient Jacobian evaluation via graph coloring
  failure_modes:
  - Randomly scattered nonzeros in Jacobians defeat hierarchical sparsity propagation,
    forcing dense evaluation
  - Very deep expression graphs without function encapsulation cause reverse-mode
    memory blowup from stored intermediates
  - Problems requiring declarative, high-level algebraic modeling (e.g., large combinatorial
    formulations) where manual DAG construction is impractical
sources:
- id: W2842089854
  title: 'CasADi: a software framework for nonlinear optimization and optimal control'
  url: https://doi.org/10.1007/s12532-018-0139-4
solves:
- P-casadi-a-software-framework-for-nonlinear-optimization-a
uses:
- symbolic-dag-expression-graph
- atomic-operation-ad
- hierarchical-sparsity-propagation
- differentiable-function-encapsulation
- solver-plugin-architecture
breaks_obstacle:
- opaque-high-level-modeling-language
- manual-derivation-for-embedded-solvers
- dense-storage-overhead-for-sparse-structures
depends_on: []
combines_with:
- ARXIV-2001.06231
- ARXIV-2310.17832
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.74
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** CasADi unifies symbolic expression-graph construction, algorithmic differentiation, and numerical optimization into a single open-source C++ framework with Python/MATLAB interfaces, enabling flexible modeling of large-scale nonlinear optimization and optimal control problems constrained by differential equations [s:001].
- **The Trick:** The framework represents all symbolic expressions as directed acyclic graphs (DAGs) with a carefully chosen set of atomic operations—most notably matrix multiply-accumulate (`mac`)—so that both forward and reverse mode AD derivatives can be efficiently expressed using the same node types, while sparse storage and in-place evaluation keep overhead minimal [s:005][s:006].
- **Counterfactual:** Without a unified DAG-based symbolic core with built-in AD, users would need to manually derive and code derivatives for each problem, or rely on algebraic modeling languages like AMPL, GAMS, JuMP, or Pyomo that offer less flexibility—particularly for problems constrained by differential equations where embedded ODE/DAE solvers must themselves be differentiated [s:002][s:014].

## 1. What Was the Problem?
Numerical optimization and optimal control problems—especially those constrained by differential equations—require flexible, efficient tools that can model complex expression structures and automatically compute accurate derivatives [s:002]. Existing algebraic modeling languages such as AMPL, GAMS, JuMP, and Pyomo provide high-level interfaces but lack the flexibility needed for problems involving embedded ODE/DAE solvers, custom algorithmic structures, or tight integration between symbolic modeling and numerical computation [s:001][s:002]. Optimal control problems in particular involve minimizing integral objectives subject to ODE constraints, control bounds, and state constraints, requiring both the forward simulation and its sensitivities with respect to parameters and initial conditions [s:002]. The challenge is to provide a general-purpose toolkit that drastically decreases implementation effort for a large set of numerical optimal control algorithms without sacrificing computational efficiency [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Conventional algebraic modeling languages operate at a higher abstraction level, which limits flexibility for problems requiring custom expression manipulation, embedded solvers, or direct control over the computational graph [s:002]. In optimal control via direct multiple shooting, the NLP contains embedded solvers for initial-value problems of ODEs/DAEs, and these embedded solvers must themselves be differentiable to arbitrary order—something algebraic modeling languages cannot provide [s:014]. Algorithmic differentiation of complex expression graphs demands careful handling of memory overhead in reverse mode, efficient sparsity pattern propagation for Jacobians, and support for control flow constructs like conditionals and loops that appear naturally in physical models [s:010][s:013]. Existing AD tools and symbolic frameworks typically store expressions densely (e.g., MATLAB's Symbolic Math Toolbox), creating unnecessary overhead for the large sparse matrices common in optimization [s:005].

## 3. What Solution Worked
CasADi provides a self-contained C++ framework with a symbolic core built on two expression types: `SX` for symbolic expressions and `MX` for matrix-valued expressions optimized for AD [s:004][s:006]. The `MX` type uses a carefully chosen set of atomic operations—including matrix multiply-accumulate—that allow both forward and reverse mode AD to be expressed efficiently using the same operations, with support for in-place evaluation [s:006]. The framework implements a plugin architecture for NLP solvers (IPOPT, BONMIN, KNITRO, SNOPT, etc.), conic solvers (qpOASES, Gurobi, etc.), linear solvers, integrators, and root-finders, all of which are automatically differentiable through CasADi's AD engine [s:019][s:020][s:015][s:016]. Control flow is handled via functional programming concepts: `Switch` for conditionals and `Map` for repeated evaluation, both differentiable [s:013][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Symbolic DAG construction:** Users build expressions using MATLAB-inspired "everything-is-a-matrix" syntax; all matrices are stored in compressed sparse column format, making scalar-as-1×1-matrix overhead negligible since linear algebra is called only once to construct the graph [s:004].
2. **Atomic operation design for AD:** The `MX` type's atomic operations (constant, unary, binary, inner product, transpose, multiply-accumulate, reshape, projection, submatrix access/assignment, linear solve, concatenation, split, function call) are chosen so that forward and reverse AD rules can be expressed using the same node set [s:006][s:007].
3. **Function objects as differentiable black boxes:** ODE integrators, root-finders, and NLP solvers are encapsulated as `Function` objects that are themselves differentiable—e.g., an integrator generates directional derivatives by augmenting the ODE/DAE with sensitivity equations [s:008][s:010].
4. **Hierarchical sparsity propagation for Jacobians:** CasADi computes Jacobian sparsity patterns via a multi-resolution bitvector propagation algorithm, starting from coarse block patterns and refining iteratively, enabling efficient graph coloring for complete Jacobian evaluation [s:011][s:012].
5. **Implicitly defined differentiable functions:** Linear solve and root-finding nodes implement AD rules (forward and reverse) using CasADi's own MX constructs, enabling arbitrary-order differentiation through embedded solvers [s:015][s:016].
6. **Solver plugin architecture:** NLP, QP, and conic solvers are integrated via plugins that receive structured derivative information from CasADi's AD engine, providing a unified interface across IPOPT, qpOASES, and others [s:018][s:019][s:020].

## 5. Concrete Walkthrough / Core Equation
Consider the Rosenbrock function from the paper: minimize $x^2 + 100(y - (1-x)^2)^2$ over $(x, y)$, whose unique minimum is at $(0, 1)$ [s:021]. We verify the gradient at a test point using `numpy` to confirm the forward-mode AD chain rule applied to this expression graph [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Rosenbrock function: f(x,y) = x^2 + 100*(y - (1-x)^2)^2
# Analytical gradient: df/dx = 2x + 100*2*(y-(1-x)^2)*2*(1-x)
#                     df/dy = 100*2*(y-(1-x)^2)

def f(x, y):
    return x**2 + 100*(y - (1-x)**2)**2

def grad_f(x, y):
    inner = y - (1 - x)**2
    dfdx = 2*x + 400*inner*(1 - x)
    dfdy = 200*inner
    return np.array([dfdx, dfdy])

# Test at point (2.5, 3.0) from the paper's example [s:021]
x0, y0 = 2.5, 3.0
g = grad_f(x0, y0)

# Numerical gradient via central differences (h=1e-7)
h = 1e-7
num_dfdx = (f(x0+h, y0) - f(x0-h, y0)) / (2*h)
num_dfdy = (f(x0, y0+h) - f(x0, y0-h)) / (2*h)

assert abs(g[0] - num_dfdx) < 1e-4, f"df/dx mismatch: {g[0]} vs {num_dfdx}"
assert abs(g[1] - num_dfdy) < 1e-4, f"df/dy mismatch: {g[1]} vs {num_dfdy}"

# Verify minimum at (0,1): gradient should be zero
g_at_min = grad_f(0.0, 1.0)
assert np.allclose(g_at_min, 0.0, atol=1e-12), "Gradient not zero at minimum"
```

The analytical gradient at $(2.5, 3.0)$ yields `df/dx = 2(2.5) + 400(3.0 - (1-2.5)^2)(1-2.5) = 5 + 400(0.75)(-1.5) = 5 - 450 = -445` and `df/dy = 200(0.75) = 150`, matching numerical differentiation to high precision [d:toy_check]. At the minimum $(0, 1)$, both partial derivatives vanish exactly, confirming the unique solution stated in the paper [s:021].

## 6. Verification & Where It Breaks
CasADi's approach is verified through its successful use in academic teaching and applications across process control, robotics, and aerospace since its inception in late 2009 [s:001]. The framework's correctness rests on the chain-rule decomposition of atomic operations: forward mode AD for matrix-matrix multiplication $Y = X_1 X_2$ gives $\hat{Y} = \hat{X}_1 X_2 + X_1 \hat{X}_2$, and reverse mode gives $\bar{X}_1 = \bar{Y} X_2^T$, $\bar{X}_2 = X_1^T \bar{Y}$ [s:009]. The hierarchical sparsity propagation algorithm works well when nonzero entries are structured (e.g., tridiagonal, block-structured from direct collocation) but is explicitly noted as inefficient when nonzeros are spread randomly [s:012][s:013]. Reverse mode AD carries memory overhead proportional to the number of nodes in the expression graph, since intermediate results must be stored and accessed in reverse order—the user is responsible for managing this via function encapsulation [s:010]. The framework's flexibility comes at the cost of requiring users to understand expression graphs and construct them manually, unlike higher-level algebraic modeling languages [s:002].
