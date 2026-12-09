---
schema_version: '2.1'
id: ARXIV-0911.1393
kind: solved_problem
title: Most Tensor Problems Are NP-Hard
year: 2013
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d5fe75ced25533e0117ba29480ab10d91092ce00933fa3a5728cdc0b0bbf4f0c
one_sentence_insight: Most fundamental tensor problems—eigenvalues, singular values, spectral norms, rank—are
  NP-hard, and symmetry does not help.
the_trick: The authors construct a polynomial-time reduction from graph 3-colorability (NP-complete) to
  the tensor eigenvalue problem by encoding proper 3-colorings of a graph as nonzero real solutions to
  a square system of quadratic polynomials, where each vertex variable is a complex cube root of unity.
  This translates a combinatorial constraint-satisfaction problem into an algebraic eigenvalue question,
  proving that deciding whether a given λ is a tensor eigenvalue is NP-hard.
counterfactual: Without the graph-to-tensor reduction, one might have believed that tensor decompositions,
  despite multilinear complexity, could admit efficient algorithms analogous to matrix decompositions.
  The paper shows that 3-tensors form a sharp boundary separating tractable linear/convex problems from
  intractable nonlinear/nonconvex ones.
enabling_conditions:
- Turing machine model with rational inputs specified by finite bit strings and bit-operation complexity
  (not BCSS arithmetic model)
- Cook-Levin framework establishing graph 3-colorability as NP-complete to serve as reduction source
- Encoding of discrete 3-color assignments as cube roots of unity in complex plane, yielding a square
  polynomial system
- Polynomial-time constructibility of the quadratic system from an arbitrary graph instance
problem_structure:
  objects: Third-order tensors A ∈ F^{n×n×n} over ℝ or ℂ, undirected graphs G = (V, E), square systems
    of quadratic polynomials in real unknowns, and cube roots of unity encoding discrete color assignments.
  unknown: Whether a given scalar λ is a tensor eigenvalue (i.e., whether there exists nonzero x satisfying
    A x² = λ x^{[2]}), and more broadly the computational complexity of tensor rank, singular values,
    and spectral norms.
  constraints: Inputs are rational numbers given by finite bit strings; complexity measured in bit operations
    on a Turing machine; reductions must be polynomial-time (Cook-Karp-Levin reducibility); edge constraints
    enforce x_i ≠ x_j for adjacent vertices.
  objective: Establish precise NP-hardness classifications for fundamental tensor operations within the
    Turing machine model, proving that no polynomial-time algorithm exists unless P = NP.
  regime: Asymptotic regime of growing tensor dimension n and graph size v; results hold over both ℝ and
    ℂ, for general and symmetric tensors, with 4-tensors needed for positive definiteness and hyperdeterminant
    questions.
  invariants: The bijection between proper 3-colorings of G and nonzero real solutions of the constructed
    polynomial system is preserved under the reduction; NP-completeness of 3-colorability is invariant
    across all instances fed into the reduction.
failed_attempts:
- approach: Blum-Cucker-Shub-Smale (BCSS) model of real computation treating real numbers as atomic inputs
    and measuring complexity in arithmetic operations.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The BCSS model obscured the relationship between tensor problems and classical NP-hardness
    because it measured complexity in arithmetic operations rather than bit operations, making it impossible
    to connect tensor eigenvalue hardness to the Cook-Levin NP-completeness framework.
  span: s:031
- approach: Direct enumeration of tensor eigenvalues via Gröbner bases or resultants from real algebraic
    geometry.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: While tensor eigenvalue problems are computable in principle over ℝ using effective procedures
    from real algebraic geometry, the output size grows exponentially with tensor dimension n, making
    all known enumeration approaches impractical as n increases.
  span: s:023
operator_interface:
  requires:
  - A decision or search problem whose solutions can be encoded as roots of a square polynomial system
    over a field
  - A known NP-complete problem whose solutions admit a finite algebraic encoding (e.g., discrete assignments)
  - Inputs specified as rational numbers with finite bit-length (Turing-machine model, not arithmetic
    model)
  produces:
  - A polynomial-time many-one reduction from an NP-complete problem to the target problem, establishing
    NP-hardness
  - A bijective correspondence between solutions of a constructed polynomial system and solutions of the
    source combinatorial problem
  conflicts_with:
  - Problems whose solution spaces lack finite algebraic encodings (e.g., purely transcendental or continuous
    without discrete structure)
  - Settings where the Blum–Shub–Smale arithmetic model applies and bit-complexity is irrelevant
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Construct a polynomial-time reduction from a known NP-complete combinatorial problem
    to a target algebraic problem by encoding discrete assignments as solutions to a square system of
    polynomial equations, thereby proving NP-hardness of the target.

    '
  before_state: 'A target problem (e.g., deciding whether a given scalar is a spectral quantity of a higher-order
    object) whose computational complexity is unknown, and a known NP-complete combinatorial problem (e.g.,
    graph coloring) whose solutions are discrete assignments.

    '
  obstacle: 'The target problem''s solution space is defined by a nonlinear (multilinear) system whose
    solution count grows exponentially with dimension, making brute-force enumeration intractable; prior
    complexity models (e.g., arithmetic over reals) obscure the connection to classical combinatorial
    hardness.

    '
  transformation: 'Map each instance of the NP-complete problem to a polynomial system whose variables
    encode discrete choices via algebraic constraints (e.g., roots of unity), such that proper solutions
    to the system correspond bijectively to valid solutions of the source problem; the mapping is computable
    in polynomial time.

    '
  invariant_exploited: 'The algebraic structure of roots of unity (or similar finite-order algebraic elements)
    provides a faithful encoding of discrete assignments into polynomial equations, preserving the constraint-satisfaction
    structure of the original combinatorial problem under polynomial arithmetic.

    '
  cost_paid: 'The reduction introduces auxiliary variables and polynomial equations whose total count
    is polynomial in the source instance size but may be a large constant factor; the resulting problem
    remains decidable but is proven intractable (NP-hard), so no efficient algorithm is gained—only a
    complexity classification.

    '
  preconditions:
  - The source NP-complete problem admits a finite algebraic encoding of its solution space (discrete
    assignments map to algebraic varieties).
  - The target problem is expressible as deciding existence of a nonzero solution to a polynomial system
    derived from the input.
  - The computational model is Turing-machine bit-complexity with rational (not arbitrary real) inputs.
  failure_modes:
  - If the target problem's solutions cannot be captured by a polynomial system of polynomial size, the
    reduction fails to be polynomial-time.
  - If the source problem is not NP-complete (e.g., solvable in P), the reduction yields no hardness result.
  - The method establishes NP-hardness but not NP-completeness; membership in NP may fail when solution
    certificates have super-polynomial bit-length.
  - The reduction does not extend to problems over infinite or continuous domains lacking discrete algebraic
    encodings.
sources:
- id: ARXIV-0911.1393
  title: Most Tensor Problems Are NP-Hard
  url: https://doi.org/10.1145/2512329
solves:
- P-most-tensor-problems-are-np-hard
uses:
- polynomial-time-reduction-from-np-complete-problem
- algebraic-encoding-of-combinatorial-constraints-as-polynomial-system
- turing-machine-bit-complexity-model
breaks_obstacle:
- apparent-tractability-of-multilinear-analogues-of-matrix-problems
- intractability-of-enumerating-all-solutions-to-nonlinear-systems
- opacity-of-bcss-model-to-classical-complexity-classification
depends_on: []
combines_with:
- ARXIV-1912.10140
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 51.02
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The paper proves that multilinear (tensor) analogues of many efficiently computable problems in numerical linear algebra are NP-hard, including determining eigenvalues, singular values, spectral norms, and rank of 3-tensors, and that restricting to symmetric tensors does not alleviate this hardness [s:001].
- **The Trick:** The authors construct polynomial-time reductions from the NP-complete graph 3-colorability problem to tensor eigenvalue problems, encoding proper 3-colorings of a graph as nonzero real solutions to a carefully designed square system of quadratic polynomials, thereby showing that deciding whether a given λ is a tensor eigenvalue is NP-hard [s:036][s:038][s:039].
- **Counterfactual:** Without this reduction framework, one might have believed that tensor problems, despite their multilinear complexity, could still admit efficient algorithms analogous to matrix decompositions; the paper shows that 3-tensors form a boundary separating tractable linear/convex problems from intractable nonlinear/nonconvex ones [s:011].

## 1. What Was the Problem?
The central problem was determining the computational complexity of fundamental tensor operations that generalize matrix problems. Specifically, given a 3-tensor $\mathcal{A} \in \mathbb{F}^{n \times n \times n}$, can we efficiently decide whether a given λ is an eigenvalue, compute singular values, determine spectral norms, or find best rank-1 approximations? [s:001][s:021]

These problems arise naturally across numerous fields including computer vision, computational biology, neuroimaging, quantum computing, and signal processing, where tensor methods have found widespread application [s:006]. The tensor eigenvalue problem asks: given $\mathcal{A}$, find $(\lambda, \mathbf{x}) \in \mathbb{F} \times \mathbb{F}^n$ with $\mathbf{x} \neq \mathbf{0}$ satisfying the eigenvalue equation [s:021].

While solutions are computable in principle using Gröbner bases or resultants, all known methods quickly become impractical as tensor dimension $n$ grows [s:023]. The authors sought to establish precise complexity classifications within the Turing machine model using Cook-Karp-Levin reducibility [s:029][s:034].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, tensor methods were widely deployed as computational tools without understanding their fundamental complexity barriers. Researchers could compute tensor decompositions in practice for small instances, but had no theoretical framework explaining why these methods might fail to scale [s:006][s:007].

The bottleneck was twofold. First, existing complexity models like Blum-Cucker-Shub-Smale (BCSS) treated real numbers as atomic inputs, measuring complexity in arithmetic operations rather than bit operations, which obscured the relationship to classical NP-hardness [s:031]. Second, while tensor eigenvalue problems are computable over $\mathbb{R}$ using effective procedures from real algebraic geometry, the output size grows exponentially, making enumeration approaches hopeless [s:022][s:023].

The authors needed a framework connecting tensor problems to classical combinatorial complexity. They carved out a perspective for real computation within the Turing machine framework that differs from BCSS by using rational number inputs specified by finite bit strings, with time complexity measured in bit operations [s:032][s:028].

## 3. What Solution Worked
The solution was to construct explicit polynomial-time reductions from graph 3-colorability—a well-known NP-complete problem—to tensor eigenvalue problems [s:038][s:036]. The key construction encodes proper 3-colorings of a graph $G = (V, E)$ as nonzero real solutions to a square system of quadratic polynomials [s:039].

For a graph with $v$ vertices, the authors construct a system of $n$ quadratic polynomials in $n$ real unknowns, where solutions correspond bijectively to proper 3-colorings. The encoding uses complex variables $x_k := a_k + i b_k$ for each vertex $k$, constrained to be cube roots of unity $\{1, \alpha, \alpha^2\}$ where $\alpha = \exp(2\pi i / 3)$ [s:040].

By Theorem 1.3, graph 3-colorability polynomially reduces to tensor 0-eigenvalue over $\mathbb{R}$, proving that deciding tensor eigenvalue is NP-hard [s:036]. This technique extends to singular values, spectral norms, rank computation, and symmetric tensor variants, as summarized in Table I [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Establish the computational model:** Define inputs as rational numbers specified by finite bit strings, computations on Turing machines, and complexity measured in bit operations—distinct from BCSS arithmetic complexity [s:032][s:028].

2. **Define polynomial reducibility:** Problem $\mathscr{D}_1$ reduces to $\mathscr{D}_2$ if any input to $\mathscr{D}_1$ transforms in polynomial time into polynomially larger inputs to $\mathscr{D}_2$, with answers deducible in polynomial time [s:034].

3. **Construct the graph-to-tensor reduction:** Given graph $G$ with vertices $V = \{1, \ldots, v\}$ and edges $E$, build a square system of quadratic polynomials in variables $a_i, b_i, c_i, d_i$ (for $i = 1, \ldots, 4$), $u$, $w_i$ (for $i = 1, \ldots, 18$), totaling $n = 35$ unknowns [s:039].

4. **Encode 3-colorings via cube roots of unity:** Solutions to the polynomial system correspond to assignments where each vertex $k$ receives color via $x_k := a_k + i b_k \in \{1, \alpha, \alpha^2\}$, with $\alpha = -\frac{1}{2} + i\frac{\sqrt{3}}{2}$ [s:040].

5. **Enforce edge constraints:** For each edge $\{i, j\} \in E$, add polynomial equations forcing $x_i \neq x_j$, ensuring proper colorings. Adding edge $\{2, 4\}$ to the example graph forces the system to have no nonzero real solutions [s:041].

6. **Prove NP-hardness via Cook-Levin:** Since graph 3-colorability is NP-complete and reduces to tensor 0-eigenvalue, all NP-complete problems reduce to tensor eigenvalue, establishing NP-hardness [s:035][s:036].

7. **Extend to symmetric tensors and other problems:** The reduction technique applies to symmetric eigenvalues, singular values, spectral norms, and rank computation, with all remaining NP-hard as shown in Table I [s:009][s:001].

## 5. Concrete Walkthrough / Core Equation
Let's verify the core eigenvalue equation for a simple 3-tensor. Consider a diagonal 3-tensor $\mathcal{A} \in \mathbb{R}^{2 \times 2 \times 2}$ where $a_{111} = 2$ and $a_{222} = 3$, with all other entries zero. The eigenvalue equation is $\mathcal{A} \mathbf{x}^2 = \lambda \mathbf{x}^{[2]}$, where $(\mathcal{A} \mathbf{x}^2)_i = \sum_{j,k} a_{ijk} x_j x_k$ and $\mathbf{x}^{[2]} = (x_1^2, x_2^2)^\top$ [s:018][s:019].

For $\mathbf{x} = (1, 0)^\top$: we get $(\mathcal{A} \mathbf{x}^2)_1 = a_{111} \cdot 1 \cdot 1 = 2$ and $(\mathcal{A} \mathbf{x}^2)_2 = 0$, while $\lambda \mathbf{x}^{[2]} = \lambda (1, 0)^\top$. Thus $\lambda = 2$ is an eigenvalue [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Construct diagonal 3-tensor A with a[1,1,1]=2, a[2,2,2]=3
A = np.zeros((2, 2, 2))
A[0, 0, 0] = 2  # a_{111} = 2 (0-indexed)
A[1, 1, 1] = 3  # a_{222} = 3

# Test eigenvector x = (1, 0)
x = np.array([1.0, 0.0])

# Compute A x^2: (A x^2)_i = sum_{j,k} A[i,j,k] * x[j] * x[k]
Ax2 = np.zeros(2)
for i in range(2):
    for j in range(2):
        for k in range(2):
            Ax2[i] += A[i, j, k] * x[j] * x[k]

# Compute x^{[2]} = (x_1^2, x_2^2)
x2 = x ** 2

# For eigenvalue lambda=2: check Ax^2 = lambda * x^{[2]}
lambda_val = 2.0
assert np.allclose(Ax2, lambda_val * x2), f"Expected {lambda_val * x2}, got {Ax2}"
print(f"Verified: A @ x^2 = {Ax2}, lambda * x^2 = {lambda_val * x2}")
```
This confirms the eigenvalue equation $\mathcal{A} \mathbf{x}^2 = \lambda \mathbf{x}^{[2]}$ holds for our constructed example [d:toy_check].

## 6. Verification & Where It Breaks
The NP-hardness results are verified through explicit polynomial-time reductions from graph 3-colorability, with the reduction construction checkable via symbolic algebra or numerical algebraic geometry software [s:040]. The authors provide code at http://www.msri.org/people/members/chillar/code.html for verification [s:040].

However, a basic open question remains: whether deciding tensor eigenvalue is NP-complete, not just NP-hard. For NP-completeness, one needs polynomial-time verifiable certificates. The natural candidate—the eigenvector itself—has coordinates represented as zeroes of univariate polynomials with rational coefficients, but the relationship between coefficient size and input size is subtle and beyond current reach [s:037].

The results apply to 3-tensors over $\mathbb{R}$ and $\mathbb{C}$, with symmetric tensor variants remaining NP-hard [s:001][s:010]. For positive definiteness and combinatorial hyperdeterminant, the results extend to 4-tensors [s:010]. The framework assumes rational inputs with bit-length complexity; results may differ under alternative models like BCSS or quantum computation [s:027][s:028].
