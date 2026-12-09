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
one_sentence_insight: Most tensor eigenvalue, rank, and spectral norm problems are
  NP-hard, even for symmetric tensors, unlike their tractable matrix counterparts.
the_trick: Reduce the NP-complete graph 3-colorability problem to the tensor eigenvalue
  problem by encoding proper 3-colorings as nonzero real solutions to a square system
  of quadratic polynomials. Each vertex variable is forced to equal one of the three
  cube roots of unity, and edge constraints force adjacent vertices to take different
  roots, so a valid coloring exists if and only if zero is a tensor eigenvalue.
counterfactual: Without this algebraic encoding of combinatorial colorings into polynomial
  systems, there is no known bridge between NP-complete graph problems and tensor
  eigenvalue problems, leaving open the possibility that efficient tensor algorithms
  analogous to matrix SVD might exist.
enabling_conditions:
- A precise computational model (Turing machine with bit operations on rational inputs)
  is specified so NP-hardness is well-defined.
- Graph 3-colorability is known NP-complete via the Cook-Levin theorem, providing
  a starting point for reduction.
- Cube roots of unity provide a clean algebraic encoding of three discrete states
  (colors) into polynomial equations.
- The polynomial system can be embedded into a tensor eigenvalue problem so that solvability
  equivalence holds.
problem_structure:
  objects: Rational tensors of order three or higher, symmetric and nonsymmetric,
    along with their eigenvalues, singular values, spectral norms, and rank decompositions.
  unknown: Whether a given rational number is an eigenvalue (or singular value, or
    spectral norm bound) of a given rational tensor, and whether a tensor has a given
    rank or admits a best rank-1 approximation.
  constraints: Inputs are rational tensors specified by finite bit strings; computations
    run on a Turing machine with bit-operation time complexity; the field is rational
    or real with careful model specification.
  objective: Establish NP-hardness (or completeness) of decision versions of tensor
    eigenvalue, singular value, spectral norm, rank, and definiteness problems.
  regime: Tensors of order three and above; order-two tensors (matrices) remain tractable,
    marking a sharp complexity boundary.
  invariants: The number of tensor eigenvalues grows exponentially in tensor dimension;
    the reduction preserves rationality and finite bit-length of all relevant quantities.
failed_attempts:
- approach: Direct application of real algebraic geometry procedures (e.g., Gröbner
    bases, Macaulay matrices) to compute all tensor eigenpairs
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These methods are computable in principle but produce exponentially
    many eigenvalues in the tensor dimension, making even listing the output prohibitive
    as dimension grows.
  span: s:020
- approach: Using existing frameworks for real computation complexity (Blum-Shub-Smale
    model or similar) to connect tensor problems with classical NP-complete problems
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior frameworks for real computation complexity were either unwieldy
    or not well-suited to connecting tensor problems with classical NP-complete combinatorial
    problems over rational inputs.
  span: s:012
operator_interface:
  requires:
  - A decision problem whose input can be encoded as rational (finite-bit) numbers
  - A known NP-complete combinatorial problem to reduce from
  - A polynomial system whose nonzero solutions bijectively encode valid combinatorial
    assignments
  produces:
  - NP-hardness classification for a target problem family via polynomial-time reduction
  - A polynomial-time reduction certificate (explicit encoding map from NP-complete
    problem to target)
  conflicts_with:
  - Problems where witness/certificate size is super-polynomial in input size (blocks
    NP-completeness, only NP-hardness established)
  - Real-arithmetic (BSS) computational models where bit-complexity reductions do
    not directly apply
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Encode a known NP-complete discrete constraint-satisfaction problem
    as a square polynomial system whose nonzero solutions correspond bijectively to
    valid assignments, then embed that system into a target algebraic decision problem,
    establishing NP-hardness of the target via polynomial-time reduction.

    '
  before_state: 'A target computational problem (e.g., eigenvalue determination, rank
    computation, spectral norm) on higher-order multilinear objects, for which efficient
    algorithms are conjectured but unproven, and for which no complexity lower bound
    is known.

    '
  obstacle: 'The target problem''s algebraic structure (multilinear, nonlinear) resists
    direct comparison with classical combinatorial complexity classes; the number
    of solutions grows exponentially with dimension, and no polynomial-time verifiable
    certificate is apparent, making it unclear whether the problem is fundamentally
    hard or merely unstudied.

    '
  transformation: 'Construct a polynomial-time computable map from a canonical NP-complete
    problem (graph 3-colorability) into the target problem by (1) encoding discrete
    variable assignments as solutions to a constrained polynomial system using roots
    of unity, (2) enforcing pairwise inequality constraints via additional polynomials,
    and (3) embedding the resulting square system into the target problem''s decision
    formulation so that solvability of the system is equivalent to the target decision
    predicate holding.

    '
  invariant_exploited: 'The algebraic identity that the set of n-th roots of unity
    forms a finite multiplicative group of order n under multiplication, allowing
    discrete color assignments to be faithfully represented as polynomial constraints;
    combined with the Cook–Levin theorem guaranteeing that any NP-complete problem
    reduces to 3-colorability in polynomial time.

    '
  cost_paid: 'The reduction is polynomial-time in the encoding size, but the resulting
    NP-hardness classification does not yield an efficient algorithm—it only rules
    one out (unless P = NP). Additionally, establishing full NP-completeness (membership
    in NP) requires bounding the bit-length of witnesses, which remains out of reach
    for these tensor problems.

    '
  preconditions:
  - A source problem known to be NP-complete with a polynomial-time verifiable certificate
    structure
  - The target problem must accept rational (finite-bit) inputs so that the Turing
    machine bit-complexity model applies
  - The algebraic encoding must use a finite set of constraint values (e.g., roots
    of unity) whose cardinality matches the number of discrete states in the source
    problem
  - The embedding from polynomial system to target problem must be computable in polynomial
    time
  failure_modes:
  - If the witness (e.g., eigenvector) for the target problem has super-polynomial
    bit-length, NP-completeness cannot be established even though NP-hardness holds
  - The reduction does not extend to problems over continuous domains without discrete
    constraint encoding (e.g., real-valued optimization without integrality)
  - The bit-complexity model assumption fails if inputs are real numbers of infinite
    precision (BSS model gives different complexity landscape)
  - The encoding breaks if the source problem's constraint cardinality does not correspond
    to a finite algebraic group structure (e.g., k-colorability for k not admitting
    a clean polynomial encoding)
sources:
- id: ARXIV-0911.1393
  title: Most Tensor Problems Are NP-Hard
  url: https://doi.org/10.1145/2512329
solves:
- P-most-tensor-problems-are-np-hard
uses:
- polynomial-time-reduction-from-np-complete
- algebraic-encoding-of-discrete-constraints-as-polynomial-system
- turing-machine-bit-complexity-model
breaks_obstacle:
- apparent-tractability-of-multilinear-analogues-of-linear-algebra
- exponential-eigenvalue-count-in-higher-order-tensors
- lack-of-complexity-lower-bound-for-tensor-problems
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 53.48
  clarity_editor:
    role: eng-08
    exec_on: eng-11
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
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Multilinear (tensor) analogues of many efficiently computable problems in numerical linear algebra—eigenvalue determination, singular value computation, spectral norm, rank, best rank-1 approximation—are all NP-hard, even when restricted to symmetric tensors [s:001].
- **The Trick:** Reduce the NP-complete graph 3-colorability problem to the tensor eigenvalue problem by encoding proper 3-colorings as nonzero real solutions to a specific square system of quadratic polynomials, where each vertex variable is forced to take one of three cube roots of unity [s:038][s:040].
- **Counterfactual:** Without this reduction, one might have hoped that tensor problems, despite their nonlinearity, could still admit efficient algorithms analogous to the polynomial-time matrix routines (SVD, eigendecomposition) that serve as workhorses for real-world computation [s:005].

## 1. What Was the Problem?
The central question is whether multilinear (tensor) generalizations of fundamental linear algebra problems—such as determining eigenvalues, singular values, spectral norms, tensor rank, and best rank-1 approximations—are computationally tractable [s:001]. For matrices, these problems are solved efficiently by routines like singular value decomposition, which underpin applications from image segmentation to data analysis [s:005]. Tensor methods have found wide application across approximation algorithms, computational biology, computer vision, neuroimaging, quantum computing, and signal processing [s:006]. The specific decision problem studied is: given a tensor $\mathcal{A} \in \mathbb{Q}^{n \times n \times n}$ and a fixed rational $\lambda$, decide whether $\lambda$ is an eigenvalue of $\mathcal{A}$ [s:023]. The authors prove that this problem—and many others in Table I including symmetric eigenvalue, singular value, spectral norm, rank, and nonnegative definiteness—is NP-hard [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Tensor eigenvalue problems are computable: over $\mathbb{R}$, effective procedures from real algebraic geometry can output finite presentations of all real eigenpairs, and over $\mathbb{C}$, Gröbner bases or Macaulay matrices can solve the polynomial system directly [s:022]. However, all known methods quickly become impractical as the tensor dimension $n$ grows, because simply listing the output is already prohibitive—the number of eigenvalues is exponential in $n$ [s:020][s:023]. The bottleneck was not computability but complexity: no one had established whether these problems were fundamentally hard in the sense of NP-hardness. The subtlety lies in working over fields like $\mathbb{R}$ where algorithmic complexity requires careful specification of the computational model (Turing machine with bit operations vs. Blum–Shub–Smale real arithmetic) [s:027][s:028][s:031]. Prior frameworks for real computation complexity were either unwieldy or not well-suited to connecting tensor problems with classical NP-complete combinatorial problems [s:012][s:025].

## 3. What Solution Worked
The authors construct polynomial-time reductions from the NP-complete problem of graph 3-colorability to tensor eigenvalue problems [s:036][s:038]. Given a simple undirected graph $G = (V, E)$, they build a square system of quadratic polynomials in real unknowns whose nonzero real solutions encode proper 3-colorings of $G$ [s:039]. Each vertex variable $x_k = a_k + \mathrm{i}b_k$ is constrained to equal one of the three cube roots of unity $\{1, \alpha, \alpha^2\}$, and edge constraints force adjacent vertices to take different roots [s:040][s:041]. This polynomial system is then embedded into a tensor eigenvalue problem: the existence of a nonzero real solution to the system is equivalent to $\lambda = 0$ being a tensor eigenvalue [s:036]. By the Cook–Levin Theorem, since 3-colorability reduces to tensor eigenvalue, all NP-complete problems reduce to it, establishing NP-hardness [s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the computational model precisely:** Inputs are rational numbers specified by finite bit strings; computations run on a Turing machine with bit-operation time complexity; reducibility follows the Cook–Karp–Levin framework [s:027][s:029][s:032].
2. **Start from a known NP-complete problem:** Graph 3-colorability—determining whether vertices of $G$ can be assigned one of three colors so adjacent vertices differ—is NP-complete [s:038].
3. **Encode 3-colorings algebraically:** For a graph on $v$ vertices, construct quadratic polynomials in variables $a_i, b_i$ (real and imaginary parts of $x_i = a_i + \mathrm{i}b_i$) that force each $x_i$ to be a cube root of unity, i.e., $x_i^3 = 1$ [s:039][s:040].
4. **Add edge constraints:** For each edge $\{i, j\} \in E$, add a polynomial forcing $x_i \neq x_j$, ensuring adjacent vertices get different colors [s:041].
5. **Embed into a tensor eigenvalue problem:** The resulting square polynomial system is encoded so that $\lambda = 0$ is a tensor eigenvalue if and only if the system has a nonzero real solution, which happens if and only if $G$ is 3-colorable [s:036][s:041].
6. **Extend to symmetric tensors and other problems:** The same reduction technique extends to symmetric tensor eigenvalue, singular value, spectral norm, rank, and best rank-1 approximation problems, proving NP-hardness for all of them [s:001][s:009].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny graph $G$ with 3 vertices and 2 edges: $\{1,2\}$ and $\{2,3\}$ [d:toy_check]. We encode each vertex variable $x_k$ as a cube root of unity. The constraint $x_k^3 = 1$ splits into real and imaginary parts: $a_k^3 - 3a_k b_k^2 = 1$ and $3a_k^2 b_k - b_k^3 = 0$. Edge constraints enforce $x_i \neq x_j$. The three valid colorings assign distinct roots to adjacent vertices. We verify that the cube-root-of-unity identity $x^3 = 1$ holds for $\alpha = e^{2\pi i/3}$:

```python
# [d:toy_check]
import numpy as np

# Cube roots of unity
alpha = np.exp(2j * np.pi / 3)  # -1/2 + i*sqrt(3)/2

# Verify alpha^3 = 1 (the core algebraic constraint for 3-coloring)
assert np.isclose(alpha**3, 1.0), "alpha^3 should equal 1"

# Verify the three cube roots are distinct
roots = [1.0, alpha, alpha**2]
for i in range(3):
    for j in range(i+1, 3):
        assert not np.isclose(roots[i], roots[j]), "Roots must be distinct"

# Verify edge constraint: adjacent vertices must differ
# Assign vertex 1 -> root 0, vertex 2 -> root 1, vertex 3 -> root 2
assignment = [roots[0], roots[1], roots[2]]
edges = [(0,1), (1,2)]
for (i, j) in edges:
    assert not np.isclose(assignment[i], assignment[j]), "Adjacent vertices must differ"

# Verify that a bad assignment (same color on edge) is caught
bad_assignment = [roots[0], roots[0], roots[2]]
assert np.isclose(bad_assignment[0], bad_assignment[1]), "Bad coloring detected"
```

The cube root of unity $\alpha = -\frac{1}{2} + \mathrm{i}\frac{\sqrt{3}}{2}$ satisfies $\alpha^3 = 1$, which is the algebraic backbone of the reduction [s:040].

## 6. Verification & Where It Breaks
The NP-hardness results are verified through explicit polynomial-time reductions from 3-colorability, a canonical NP-complete problem, confirmed by the Cook–Levin Theorem [s:035]. The reductions are carefully constructed so that all relevant quantities (eigenvalues, eigenvectors) remain rational or finite-bit-length, fitting the Turing machine model with rational inputs [s:033]. However, a key open question remains: whether deciding tensor eigenvalue is NP-complete (not just NP-hard), which requires a polynomial-time verifiable certificate—the eigenvector itself, whose coordinate representation size is subtle and beyond current reach [s:037]. Rudimentary bounds on coefficient sizes for tensor problems are, as far as known, completely out of reach [s:037]. The results also break down at the boundary of tractability: tensors of order 0, 1, and 2 (scalars, vectors, matrices) remain tractable, but as soon as one moves to bilinear or trilinear functions involving 3-tensors, NP-hardness is encountered [s:011]. Additionally, deciding positive definiteness of a symmetric 4-tensor and computing the combinatorial hyperdeterminant of a 4-tensor are also hard (NP-hard and #P/VNP-hard respectively) [s:001][s:009].
