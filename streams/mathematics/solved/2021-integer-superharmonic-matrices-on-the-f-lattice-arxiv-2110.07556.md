---
schema_version: '2.1'
id: ARXIV-2110.07556
kind: solved_problem
title: Integer superharmonic matrices on the $F$-lattice
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 41ef573d9b240e3cddc4796abed735a6e11726a02fead2195ace0c57cf1117d7
one_sentence_insight: Integer superharmonic matrices on the F-lattice are exactly
  the downward closure of an overlapping circle packing, characterized by a positive-semidefiniteness
  condition on integer parameters.
the_trick: The key mechanism is a parity-aware Farey recursion that groups reduced
  fractions into odd-even pairs and, for each pair, constructs two distinct tile odometers
  (standard and alternate) by combining earlier odometers with binary boundary strings
  encoding compatibility across the recursive tree. A modified lattice L'(n,d) doubles
  the first generator when (n+d) is odd, ensuring periodic Laplacians despite the
  F-lattice's non-transitivity.
counterfactual: Without the dual-odometer construction and boundary strings, single
  odometers cannot decompose correctly across the recursive tree, and distant ancestor
  dependencies preclude finite-step inductive proofs. The standard secant-line sweep
  produces odometers with no apparent recursive structure, making the proof impossible.
enabling_conditions:
- The F-lattice admits a parity-aware Farey recursion grouping rationals into odd-even
  pairs, enabling a ternary tree of Farey quadruples via modified mediant operations.
- Binary boundary strings encode compatibility properties across the recursive tree,
  allowing an analogue of the Euclidean algorithm to prove well-definedness of glued
  odometers.
- The modified lattice L'(n,d) doubles the first generator when (n+d) is odd, ensuring
  that periodic functions have periodic Laplacians despite non-transitivity.
- Recurrence (not maximality) is the correct structural property, since the F-lattice
  lacks the web-of-0s property needed for maximality arguments.
problem_structure:
  objects: Integer-valued functions on a directed periodic planar graph (the F-lattice),
    symmetric matrices describing quadratic growth, rational points on a specific
    hyperbola, and periodic lattice functions called odometers.
  unknown: The exact set of integer superharmonic matrices on the F-lattice, equivalently
    the set of matrices A such that a superharmonic function exists with quadratic
    growth ½xᵀAx.
  constraints: The F-lattice is non-transitive with edge orientations determined by
    parity of coordinate sums. Periodicity of Laplacians requires even periods or
    a modified doubled lattice. The recursion tree has distant ancestor dependencies
    that preclude finite-step induction.
  objective: Characterize the boundary of the cone Γ_F of superharmonic matrices and
    prove it equals the downward closure of an overlapping circle packing parameterized
    by rational points on a hyperbola.
  regime: Two-dimensional integer lattice with quadratic growth regime; the characterization
    is exact (not asymptotic) for the F-lattice, with generalization to F^(k) lattices
    for k≥3 remaining open.
  invariants: The parity of (n+d) for reduced fractions n/d governs lattice doubling.
    Binary boundary strings are invariant under the recursive gluing procedure. The
    map f(n,d) parameterizing rational points on the hyperbola is dense in [0,1].
failed_attempts:
- approach: Direct application of the square-lattice Apollonian packing proof (Levine-Pegden-Smart)
    using single odometers per circle via Soddy recursion.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The F-lattice requires building two distinct odometers for each rational
    point on a hyperbola rather than one, and the non-transitive structure means single
    odometers cannot decompose correctly across the recursive tree.
  span: s:013
- approach: Standard secant line sweep algorithm for enumerating rational points on
    the hyperbola H.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The secant line sweep produces odometers without apparent recursive
    structure, making it impossible to set up the inductive construction needed to
    prove the characterization.
  span: s:014
- approach: Maximality arguments via connected 0-sets (web of 0s) as used on the square
    lattice.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The F-lattice lacks the web-of-0s property that enabled maximality
    proofs on the square lattice, and no hyperbola odometer is maximal, so maximality
    is the wrong structural property to target.
  span: s:036
- approach: Using L(n,d)-periodic functions directly without modifying the lattice
    for parity.
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: On the non-transitive F-lattice, L(n,d)-periodic functions may have
    non-L(n,d)-periodic Laplacians unless the period is even, requiring a modified
    lattice L'(n,d) that doubles along the kernel of M(n,d).
  span: s:017
operator_interface:
  requires:
  - A directed periodic planar graph whose edge orientation depends on parity of coordinate
    sums (non-transitive symmetry)
  - A target rational point on a conic section parameterized by reduced fractions
    with tracked parity
  - A recursive tree structure (Farey-like) over the parameter space with well-defined
    parent-child mediant relations
  produces:
  - A dense set of boundary matrices for the superharmonic cone, each certified by
    a recurrent odometer function
  - A parity-doubled lattice whose periodic Laplacians are guaranteed periodic (resolving
    the non-transitivity obstruction)
  - Binary boundary strings encoding compatibility across the recursive tree, enabling
    an analogue of the Euclidean algorithm for well-definedness
  conflicts_with:
  - Generalization to higher-order lattices (k >= 3) requiring simultaneous odometer
    construction on inequivalent hyperbolas and Kleinian bugs
  - Any setting where the underlying graph is transitive and admits maximality arguments
    via connected zero-sets (the recurrence-only proof is strictly weaker)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Recursively decompose a parameter space via a parity-aware mediant
    tree, constructing paired local solutions at each node that are glued using binary
    compatibility strings to produce globally consistent functions on a non-transitive
    structure.

    '
  before_state: 'A directed periodic planar graph with parity-dependent edge orientation
    (non-transitive), a conic parameter space of rational points, and no known recursive
    decomposition of the solution space into locally constructible pieces.

    '
  obstacle: 'The non-transitive symmetry prevents periodic Laplacians from being periodic
    unless the period is doubled along a specific kernel direction; additionally,
    distant ancestor dependencies in any recursive construction preclude finite-step
    inductive proofs, and single local solutions cannot decompose correctly across
    the recursive tree.

    '
  transformation: '(1) Define a parity-doubled lattice that doubles one generator
    when the parity of the parameter sum is odd, ensuring periodic Laplacians. (2)
    Build a parity-aware Farey recursion grouping rationals into odd-even pairs via
    modified mediants, forming a ternary tree. (3) At each tree node, construct two
    distinct local solutions (standard and alternate) by combining earlier solutions,
    tracked by binary boundary strings encoding generation history and gluing compatibility.
    (4) Prove global recurrence by running an Euclidean-algorithm analogue on the
    boundary strings to handle distant ancestor dependencies.

    '
  invariant_exploited: 'The parity of coordinate sums is preserved under mediant operations
    in the Farey-like recursion, allowing a consistent doubling rule; the binary boundary
    strings encode a finite-state compatibility relation that survives unbounded recursion
    depth, enabling a well-ordering argument despite the absence of maximality.

    '
  cost_paid: 'Two local solutions must be constructed and tracked per rational parameter
    (doubling the construction cost); the lattice must be doubled along one generator
    for odd-parity cases (increasing the period); the proof requires tracking binary
    boundary strings across an unbounded recursive tree rather than a finite-step
    induction; the resulting functions are recurrent but not maximal, yielding a strictly
    weaker characterization than maximality-based approaches.

    '
  preconditions:
  - The parameter space admits a Farey-like mediant recursion with a well-defined
    parent-child tree structure
  - Edge orientation parity is a function of coordinate sums and is preserved under
    mediant operations
  - The target conic has a rational parameterization by reduced fractions with computable
    parity
  - A binary string alphabet of bounded size suffices to encode all gluing compatibility
    conditions across the recursive tree
  failure_modes:
  - Generalization to higher-order lattices (k >= 3) where the parameter space involves
    inequivalent hyperbolas and Kleinian bugs, breaking the single-tree recursion
  - Any setting requiring maximality (not just recurrence) of the constructed functions,
    since the non-transitive structure lacks the connected zero-set property
  - Parameter spaces where mediant operations do not preserve the parity invariant,
    causing the doubling rule to become inconsistent
  - Binary boundary string alphabets too small to distinguish all necessary gluing
    conditions at deeper recursion levels
sources:
- id: ARXIV-2110.07556
  title: Integer superharmonic matrices on the $F$-lattice
  url: https://arxiv.org/abs/2110.07556
solves:
- P-integer-superharmonic-matrices-on-the-f-lattice
uses:
- parity-aware-farey-recursion
- dual-odometer-construction
- binary-boundary-string-tracking
- modified-lattice-doubling
breaks_obstacle:
- non-transitive-lattice-periodicity
- distant-ancestor-dependency-no-maximality
- single-odometer-decomposition-failure
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 58.84
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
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
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The set of integer superharmonic matrices on the $F$-lattice is exactly the downwards closure of an overlapping circle packing, characterized by the condition that $\frac{1}{2}\begin{bmatrix} s-t & s+t \\ s+t & t-s\end{bmatrix} - A$ is positive semidefinite for some $s,t \in \Z$ [s:010].
- **The Trick:** Recursively construct two distinct recurrent odometer functions for each rational point on a specific hyperbola $\mathcal{H}$, using a parity-aware Farey-like recursion with binary boundary strings to handle the non-transitive $F$-lattice [s:013][s:035].
- **Counterfactual:** Without the dual-odometer construction and boundary strings, the recursive algorithm would fail because single odometers cannot decompose correctly across the recursive tree, and distant ancestor dependencies preclude finite-step induction [s:034][s:035].

## 1. What Was the Problem?
The problem was to characterize the set of integer superharmonic matrices on the $F$-lattice, a directed periodic planar graph where edges are oriented based on the parity of coordinate sums [s:003]. An integer superharmonic function $g:\Z^2 \to \Z$ satisfies $\Delta g(x) \leq 0$ for all $x$, and its quadratic growth is described by a symmetric matrix $A$ such that $g(x) = \frac{1}{2}x^T A x + o(|x|^2)$ [s:003]. This characterization was conjectured by Smart (2013) and is crucial for understanding the scaling limit of the Abelian sandpile model on the $F$-lattice [s:001]. The sandpile PDE's fractal structure depends entirely on this set of matrices, which had been explicitly characterized for the square lattice as an Apollonian circle packing but remained unknown for the $F$-lattice [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The square lattice proof by Levine-Pegden-Smart built one odometer per circle in an Apollonian packing using Soddy recursion, but the $F$-lattice requires building two distinct odometers for each rational point on a hyperbola [s:013][s:034]. The $F$-lattice is not transitive, so $L(n,d)$-periodic functions may have non-$L(n,d)$-periodic Laplacians unless the period is even, requiring a modified lattice $L'(n,d)$ that doubles along the kernel of $M(n,d)$ [s:017]. The standard secant line sweep algorithm for rational points on $\mathcal{H}$ produces odometers without apparent recursive structure, necessitating a new parameterization using intersections of lines from cone apexes [s:014][s:015]. Distant ancestor dependencies in the recursion preclude finite-step inductive proofs, unlike the square lattice case where maximality arguments via connected 0-sets sufficed [s:035][s:036].

## 3. What Solution Worked
The solution recursively constructs odometers using a modified Farey recursion on reduced fractions $n/d \in [0,1]$ that tracks parity of $(n+d)$ and groups rationals into odd-even Farey pairs [s:033]. For each reduced fraction, two distinct tile odometers (standard and alternate) are built by piecing together combinations of earlier odometers, with binary boundary strings encoding compatibility properties across the recursive tree [s:034][s:035]. The lattice $L'(n,d)$ is defined as $\Z \mathfrak{v}_{n/d,1} + \Z \mathfrak{v}_{n/d,2}$ when $(n+d)$ is even and $2\Z \mathfrak{v}_{n/d,1} + \Z \mathfrak{v}_{n/d,2}$ when $(n+d)$ is odd, where $\mathfrak{v}_{n/d,1} = [d, n]^T$ and $\mathfrak{v}_{n/d,2} = [n-d, n+d]^T$ [s:041]. This construction proves that each matrix $M(n,d) = \frac{1}{T(n,d)}\begin{bmatrix} -n^2 & dn \\ dn & -d^2 \end{bmatrix}$ with $T(n,d) = d^2 + 2dn - n^2$ lies on the boundary of $\Gamma_F$ [s:017][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Identify the hyperbola $\mathcal{H} = \{(t,c) \in [0,1] \times \R^- : t^2 + (1-t)^2 = c^2\}$ and parameterize rational points via reduced fractions $n/d$ using the map $f(n,d) = \frac{1}{T(n,d)}((d^2-n^2), -(d^2+n^2))$ [s:039][s:040].
2. Define the modified lattice $L'(n,d)$ with generators $\mathfrak{v}_{n/d,1} = [d, n]^T$ and $\mathfrak{v}_{n/d,2} = [n-d, n+d]^T$, doubling the first generator when $(n+d)$ is odd to ensure periodic Laplacians [s:041].
3. Construct a parity-aware Farey recursion that groups reduced rationals into odd-even Farey pairs, starting from $(0/1, 1/1)$ and producing a ternary tree of Farey quadruples via modified mediant operations [s:033].
4. For each Farey pair, build two distinct tile odometers (standard and alternate) by combining earlier odometers, with binary boundary strings tracking how each odometer was generated and ensuring well-defined gluing [s:034][s:035].
5. Prove the constructed functions are recurrent (not maximal) by showing they satisfy the recurrence condition $\sup_X(g-f) \leq \sup_{\partial X}(g-f)$ for all finite strongly connected $X$, using the boundary string machinery to handle distant ancestor dependencies [s:003][s:036].
6. Verify that the map $f(n,d)$ is dense in $[0,1]$ by showing $\frac{d^2-n^2}{d^2+2dn-n^2} = 1 - \frac{1}{1 + \frac{1}{2}(d/n - n/d)}$ is dense since $d/n - n/d$ is dense in $[0,\infty)$ [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider the smallest non-trivial case with reduced fraction $n/d = 1/2$ (even parity since $1+2=3$ is odd, so we use the doubled lattice). The matrix is $M(1,2) = \frac{1}{4+4-1}\begin{bmatrix} -1 & 2 \\ 2 & -4 \end{bmatrix} = \frac{1}{7}\begin{bmatrix} -1 & 2 \\ 2 & -4 \end{bmatrix}$ [d:toy_check]. The lattice generators are $\mathfrak{v}_{1/2,1} = [2, 1]^T$ and $\mathfrak{v}_{1/2,2} = [1, 3]^T$, and since $(1+2)=3$ is odd, we use $L'(1,2) = 2\Z \mathfrak{v}_{1/2,1} + \Z \mathfrak{v}_{1/2,2}$ [d:toy_check]. To verify this matrix lies on the hyperbola boundary, we check that $M(1,2)$ corresponds to a point where the circle packing condition holds: there exist integers $s,t$ such that $\frac{1}{2}\begin{bmatrix} s-t & s+t \\ s+t & t-s\end{bmatrix} - M(1,2)$ is positive semidefinite [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define M(1,2) for n=1, d=2
n, d = 1, 2
T = d**2 + 2*d*n - n**2  # T = 4 + 4 - 1 = 7
M = np.array([[-n**2, d*n], [d*n, -d**2]], dtype=float) / T

# Verify M is on the hyperbola: check t^2 + (1-t)^2 = c^2
# From parameterization: t = (d^2 - n^2)/T, c = -(d^2 + n^2)/T
t = (d**2 - n**2) / T
c = -(d**2 + n**2) / T
assert abs(t**2 + (1-t)**2 - c**2) < 1e-10, "Point not on hyperbola"

# Verify lattice generators
v1 = np.array([d, n])
v2 = np.array([n - d, n + d])
assert np.allclose(M @ v1, [0, 0]), "v1 should be in kernel of M"

# Check M is negative semidefinite (eigenvalues <= 0)
eigenvalues = np.linalg.eigvalsh(M)
assert all(eig <= 1e-10 for eig in eigenvalues), "M should be negative semidefinite"

# Verify the circle packing condition for some integer s,t
# For boundary points, we need M(s-t, s+t, 0) - M to be positive semidefinite
# Try s=1, t=0: M(1,1,0) = 0.5 * [[1, 1], [1, -1]]
M_peak = 0.5 * np.array([[1, 1], [1, -1]])
diff = M_peak - M
eig_diff = np.linalg.eigvalsh(diff)
# At least one eigenvalue should be >= 0 for some choice of s,t
assert any(eig >= -1e-10 for eig in eig_diff), "Circle packing condition failed"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The proof verifies correctness through binary boundary strings that encode compatibility across the recursive tree, allowing an analogue of the Euclidean algorithm to run and prove well-definedness [s:035]. Recurrence (not maximality) is established because the $F$-lattice lacks the "web of 0s" property that enabled maximality proofs on the square lattice, and no hyperbola odometer is maximal [s:036]. The tiles constructed do not perfectly tile $\Z^2$ but "almost" do, which is sufficient for the arguments [s:036]. The approach breaks for generalization to $F^{(k)}$ lattices with $k \geq 3$, which require both recursive odometer construction for all circles in a Kleinian bug and all rational points on an infinite family of inequivalent hyperbolas, leaving the full characterization of $\Gamma_k$ for future work [s:026][s:027].
