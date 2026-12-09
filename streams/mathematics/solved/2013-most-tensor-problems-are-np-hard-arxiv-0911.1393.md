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
one_sentence_insight: Most fundamental tensor problems—eigenvalue, rank, spectral norm—are NP-hard, and
  requiring symmetry does not make them tractable.
the_trick: Reduce the NP-complete graph 3-colorability problem to the tensor 0-eigenvalue problem by encoding
  each vertex variable as a complex number forced to equal one of the three cube roots of unity, so that
  proper 3-colorings correspond exactly to nonzero real solutions of a constructed square system of quadratic
  polynomials. Adjacent vertices are forced to receive distinct colors via additional polynomial constraints,
  making the existence of a nonzero eigenvector with eigenvalue zero equivalent to the graph being 3-colorable.
counterfactual: Without this polynomial encoding from graph coloring, tensor eigenvalue problems might
  have remained candidates for efficient algorithms via Gröbner bases or resultants on practical instances.
  The NP-hardness reduction proves that no polynomial-time algorithm exists unless P equals NP, closing
  that possibility entirely.
enabling_conditions:
- Existence of a clean NP-complete problem (graph 3-colorability) whose combinatorial structure maps naturally
  onto algebraic constraints over cube roots of unity.
- Ability to encode discrete color assignments as continuous polynomial equations forcing variables onto
  exactly three values (cube roots of unity).
- Turing machine complexity framework with rational (finite-bit) inputs, enabling formal reduction arguments.
- Cook–Levin theorem providing the general machinery to convert any NP-complete problem into a decision-problem
  hardness proof.
problem_structure:
  objects: Third-order tensors A in F^{n×n×n} over reals or complexes, with rational entries specified
    by finite bit strings; simple undirected graphs G = (V, E); systems of quadratic polynomials in real
    unknowns.
  unknown: Whether a given scalar λ is an eigenvalue (or singular value, or spectral norm, or rank bound)
    of a given tensor A; equivalently, whether a nonzero solution vector x exists satisfying A x² = λ
    x^{[2]}.
  constraints: Entries must be rational (finite bit strings); the tensor may or may not be symmetric;
    dimension n is part of the input; eigenvalue λ is a fixed rational target; solutions must be nonzero
    vectors over F = R or C.
  objective: Prove computational hardness (NP-hardness) of deciding tensor eigenvalue, singular value,
    spectral norm, rank, and best rank-1 approximation, including for symmetric tensors.
  regime: Asymptotic regime in tensor dimension n with rational inputs of polynomial bit-length; complexity
    measured in bit operations on a Turing machine.
  invariants: The number of proper 3-colorings of a graph is preserved as the number of nonzero real solutions
    to the constructed polynomial system; cube-root-of-unity constraint x³ = 1 is invariant across all
    valid vertex assignments.
failed_attempts:
- approach: Gröbner basis computation for solving tensor eigenvalue systems symbolically
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Gröbner basis methods are computable in principle for real tensor eigenvalue problems
    but scale exponentially in the number of variables, making them impractical as n grows; simply listing
    all solutions is already prohibitive.
  span: s:022
- approach: Macaulay matrix / resultant-based symbolic algebra for deciding tensor eigenvalue membership
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Prior work established computability through symbolic algebra but provided no efficient
    algorithm to decide whether a given rational λ is an eigenvalue of a rational tensor; all known methods
    scale exponentially with no polynomial-time bound in sight.
  span: s:023
- approach: Direct complexity bounds on tensor eigenvalue decision problems
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Rudimentary complexity bounds for the type of tensor problems considered were completely
    out of reach with existing techniques; the relationship between coefficient size and input size for
    eigenvector certificates was subtle and beyond current proof methods, preventing even NP-completeness
    classification.
  span: s:037
operator_interface:
  requires:
  - A known NP-complete combinatorial problem whose solutions can be encoded as roots of a polynomial
    system
  - A target problem whose decision version accepts rational or algebraic inputs of polynomial bit-size
  - A polynomial-time many-one (Cook–Karp–Levin) reduction framework
  produces:
  - A proof that the target problem is NP-hard (no polynomial-time algorithm unless P = NP)
  - An explicit polynomial-size encoding mapping instances of the source problem to instances of the target
    problem
  conflicts_with:
  - Target problems where solution certificates have super-polynomial bit-size (NP-completeness remains
    open)
  - Source problems not known to be NP-complete (reduction yields no hardness conclusion)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a known NP-complete discrete problem to a continuous algebraic decision problem
    by encoding discrete assignments as roots of a structured polynomial system, thereby proving the algebraic
    problem is NP-hard.

    '
  before_state: 'A decision problem over a continuous algebraic structure (e.g., eigenvalue existence
    for a multilinear map) whose computational complexity is unknown, with no known polynomial-time algorithm
    or hardness proof.

    '
  obstacle: 'The algebraic problem appears potentially tractable because symbolic methods (Gröbner bases,
    resultants) can solve it, but these scale exponentially; without a hardness proof, practitioners cannot
    rule out future efficient algorithms, leaving the tractability boundary unclear.

    '
  transformation: 'Construct a polynomial-time computable map from instances of a known NP-complete combinatorial
    problem to instances of the algebraic problem, such that solutions to the algebraic problem (nonzero
    roots of a constructed polynomial system) bijectively correspond to valid solutions of the combinatorial
    problem (e.g., proper colorings encoded via roots of unity with adjacency constraints).

    '
  invariant_exploited: 'The algebraic closure of roots of unity provides a finite, equinumerous encoding
    of discrete labels (3 colors ↔ 3 cube roots of unity), and polynomial constraints can enforce discrete
    inequality conditions (distinct colors) via algebraic identities, preserving the solution-count bijection
    between the two problem domains.

    '
  cost_paid: 'The reduction is polynomial in instance size, but the resulting hardness proof only establishes
    NP-hardness, not NP-completeness; a polynomial-size verifiable certificate for the target problem
    remains unknown, and the encoding requires careful construction of auxiliary variables and constraints
    whose count grows with the source instance.

    '
  preconditions:
  - A source problem with a known NP-complete classification and a finite discrete solution space encodable
    in algebraic form
  - A target problem whose decision version accepts inputs of polynomial bit-size over a field supporting
    the required algebraic structure (e.g., roots of unity)
  - A polynomial-time many-one reducibility framework (Cook–Karp–Levin)
  failure_modes:
  - If the target problem's solution certificates have super-polynomial bit-size, the reduction proves
    NP-hardness but not NP-completeness
  - If the discrete solution space cannot be faithfully encoded as polynomial roots (e.g., no finite group
    structure of the right cardinality), the bijection breaks
  - The reduction does not extend to problems where the algebraic structure lacks the necessary closure
    properties (e.g., no primitive roots of the required order in the target field)
sources:
- id: ARXIV-0911.1393
  title: Most Tensor Problems Are NP-Hard
  url: https://doi.org/10.1145/2512329
solves:
- P-most-tensor-problems-are-np-hard
uses:
- polynomial-reduction-from-np-complete
- algebraic-encoding-of-discrete-constraints
breaks_obstacle:
- apparent-tractability-of-tensor-eigenvalue-problems
- unclear-computational-boundary-linear-vs-nonlinear
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 53.4
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Most naturally occurring problems for 3-tensors—eigenvalue, singular value, spectral norm, rank, best rank-1 approximation—are NP-hard, and restricting to symmetric tensors does not alleviate this hardness [s:001].
- **The Trick:** Reduce the NP-complete graph 3-colorability problem to the tensor 0-eigenvalue problem by encoding proper 3-colorings as nonzero real solutions to a specific square system of quadratic polynomials, where each vertex variable $x_k$ is forced to equal one of the three cube roots of unity $\{1, \alpha, \alpha^2\}$ [s:036][s:040].
- **Counterfactual:** Without this polynomial encoding, tensor eigenvalue problems might have been tractable via Gröbner bases or resultants for all practical instances, but the NP-hardness reduction proves that no polynomial-time algorithm exists unless P = NP [s:022][s:035].

## 1. What Was the Problem?
Multilinear (tensor) analogues of many efficiently computable problems in numerical linear algebra are NP-hard, including determining feasibility of bilinear systems, deciding whether a 3-tensor possesses a given eigenvalue/singular value/spectral norm, approximating eigenvalues/eigenvectors, and determining rank or best rank-1 approximation [s:001]. These problems arise naturally across computer vision, computational biology, neuroimaging, quantum computing, and signal processing [s:006]. The basic tensor eigenvalue problem asks: given $\mathcal{A} \in \mathbb{F}^{n \times n \times n}$, find $(\lambda, \mathbf{x}) \in \mathbb{F} \times \mathbb{F}^n$ with $\mathbf{x} \neq \mathbf{0}$ satisfying $\mathcal{A}\mathbf{x}^2 = \lambda \mathbf{x}^{[2]}$ [s:018][s:021]. While solutions are computable via Gröbner bases or resultants, all known methods quickly become impractical as $n$ grows because simply listing the output is already prohibitive [s:022][s:023].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Even though tensor eigenvalue problems are computable for $\mathbb{F} = \mathbb{R}$, there is no efficient algorithm to decide whether a given $\lambda$ is an eigenvalue of a tensor $\mathcal{A} \in \mathbb{Q}^{n \times n \times n}$ [s:023]. Prior work established computability through symbolic algebra (Gröbner bases, Macaulay matrices) but these methods scale exponentially [s:022]. A basic open question was whether deciding tensor eigenvalue is NP-complete—whether a polynomial-time verifiable certificate exists—but rudimentary bounds for the type of tensor problems considered are completely out of reach [s:037]. The relationship between coefficient size and input size for eigenvector certificates is subtle and beyond current techniques [s:037]. Without proving NP-hardness, practitioners could not rule out future polynomial-time algorithms, leaving the computational boundary between linear/convex tractability and nonlinear/nonconvex intractability unclear [s:011].

## 3. What Solution Worked
The authors prove NP-hardness by polynomially reducing graph 3-colorability (a well-known NP-complete problem) to tensor 0-eigenvalue over $\mathbb{R}$ [s:036][s:038]. Given a simple undirected graph $G = (V, E)$ with vertices $V = \{1, \dots, v\}$ and edges $E$, they construct a square system of quadratic polynomials in real unknowns where proper 3-colorings correspond exactly to nonzero real solutions [s:039]. Each vertex $i$ gets variables $a_i, b_i, c_i, d_i$ encoding $x_k := a_k + \mathrm{i}b_k \in \mathbb{C}$, which by construction must equal one of the three cube roots of unity $\{1, \alpha, \alpha^2\}$ where $\alpha = \exp(2\pi\mathrm{i}/3)$ [s:040]. Adjacent vertices are forced to receive different colors via additional polynomial constraints [s:041]. This reduction shows that if one could efficiently decide tensor eigenvalue, one could efficiently solve 3-colorability, proving NP-hardness [s:035][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the computational model:** Use Turing machine framework with rational inputs specified by finite bit strings, time complexity measured in bit operations, and Cook–Karp–Levin reducibility [s:027][s:028][s:029][s:032].
2. **Encode 3-coloring as polynomial system:** For graph $G$ with $v$ vertices, construct $n = 35$ quadratic polynomials in $35$ real unknowns $a_i, b_i, c_i, d_i$ ($i = 1, \dots, 4$), $u$, $w_i$ ($i = 1, \dots, 18$) for the example graph [s:039].
3. **Force cube roots of unity:** Design polynomials so that solutions satisfy $x_k := a_k + \mathrm{i}b_k \in \{1, \alpha, \alpha^2\}$ where $\alpha = -\frac{1}{2} + \mathrm{i}\frac{\sqrt{3}}{2}$ [s:040].
4. **Enforce proper coloring:** Add polynomial constraints for each edge $\{i, j\} \in E$ forcing $x_i \neq x_j$; for the example, adding edge $\{2, 4\}$ forces the system to have no nonzero real solutions [s:041].
5. **Reduce to eigenvalue:** Show that nonzero real solutions to the polynomial system correspond to eigenvectors with eigenvalue $\lambda = 0$ of a constructed 3-tensor [s:036][s:042].
6. **Establish NP-hardness:** Since 3-colorability is NP-complete and reduces to tensor 0-eigenvalue, the latter is NP-hard by the Cook–Levin Theorem [s:035][s:036].
7. **Extend to symmetric tensors:** Prove that restricting to symmetric tensors does not alleviate NP-hardness for eigenvalue, singular value, spectral norm, and best rank-1 approximation [s:001][s:009].

## 5. Concrete Walkthrough / Core Equation
Consider the 4-vertex path graph with edges $\{1,2\}, \{2,3\}, \{3,4\}$. A proper 3-coloring assigns colors from $\{1, \alpha, \alpha^2\}$ to vertices such that adjacent vertices differ [s:038][s:040]. For vertex 1 colored with $x_1 = 1$, vertex 2 must use $x_2 \in \{\alpha, \alpha^2\}$, vertex 3 must differ from $x_2$, and vertex 4 must differ from $x_3$ [d:toy_check]. The polynomial encoding forces $x_k^3 = 1$ for each vertex, and edge constraints enforce $x_i \neq x_j$ for adjacent pairs [s:040][s:041].

```python
# [d:toy_check]
import numpy as np

# Three cube roots of unity
alpha = np.exp(2j * np.pi / 3)
cube_roots = [1, alpha, alpha**2]

# Example: path graph 1-2-3-4 with proper 3-coloring
# Vertex 1: color 1, Vertex 2: color alpha, Vertex 3: color alpha^2, Vertex 4: color 1
coloring = [1, alpha, alpha**2, 1]

# Verify proper coloring: adjacent vertices have different colors
edges = [(0, 1), (1, 2), (2, 3)]  # 0-indexed vertices
for i, j in edges:
    assert coloring[i] != coloring[j], f"Vertices {i} and {j} have same color"

# Verify all colors are cube roots of unity
for c in coloring:
    assert abs(c**3 - 1) < 1e-10, "Color is not a cube root of unity"

print("Proper 3-coloring verified: adjacent vertices have distinct cube root colors")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The NP-hardness results are verified through explicit polynomial reductions from NP-complete problems (graph 3-colorability) to tensor problems, with symbolic algebra software confirming solution counts match coloring counts [s:040][s:041]. The framework applies over $\mathbb{F} = \mathbb{R}$ or $\mathbb{C}$ with rational inputs, using standard Turing machine complexity [s:032]. However, whether tensor eigenvalue is NP-complete (not just NP-hard) remains open—no polynomial-time verifiable certificate is known [s:037]. The results break down for positive definiteness of symmetric 4-tensors (which is NP-hard but distinct from 3-tensor problems) and the combinatorial hyperdeterminant of 4-tensors (which is NP-, #P-, and VNP-hard) [s:001][s:010]. Bivariate matrix functions over $\mathbb{R}, \mathbb{C}$ are undecidable, showing the boundary extends beyond NP-hardness [s:009].
