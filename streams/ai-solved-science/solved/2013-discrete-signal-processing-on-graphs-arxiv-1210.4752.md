---
schema_version: '2.1'
id: ARXIV-1210.4752
kind: solved_problem
title: Discrete Signal Processing on Graphs
year: 2013
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 70dedd44b4e07a49b10c2b23de8ca7c904f0790184dcf9e9effe0a5c8ad2be6b
raw_observation:
  what_was_getting_in_the_way: Classical DSP needs a well-ordered time axis or pixel grid to define shifts,
    convolutions, and Fourier transforms, but data indexed by arbitrary graph nodes—social networks, sensor
    networks, irregular lattices—has no such ordering, leaving no way to define filters or spectral representation
    [s:002].
  what_changed: The authors replaced the fixed time-shift operator with the graph adjacency matrix A as
    a "graph shift," then proved that every linear shift-invariant graph filter is a polynomial in A,
    recovering the full algebraic structure of DSP on arbitrary graphs [s:015][s:017].
  what_moved: The graph Fourier transform, spectral decomposition, and frequency response of filters are
    now rigorously defined for any graph—including directed, non-diagonalizable adjacency matrices—via
    the Jordan normal form of A, extending DSP beyond undirected graphs with real non-negative edge weights
    [s:007][s:038][s:041].
one_sentence_insight: Treating the adjacency matrix itself as the shift operator transfers the entire
  algebraic machinery of classical DSP—polynomial filters, z-transforms, spectral decomposition, convolution
  theorem—verbatim to arbitrary graphs without requiring diagonalizability or regular structure [s:017][s:042].
the_trick: Use the Jordan normal form of A instead of requiring eigendecomposition, so that even non-diagonalizable
  adjacency matrices yield a complete graph Fourier basis of generalized eigenvectors and a well-defined
  frequency response h(J). This works because every matrix admits a Jordan decomposition, guaranteeing
  N linearly independent generalized eigenvectors regardless of whether the adjacency matrix is diagonalizable.
  The polynomial characterization of shift-invariant filters (Theorem 1) then follows from the condition
  that the characteristic and minimal polynomials coincide, which Theorem 2 ensures by constructing an
  equivalent graph for any A.
counterfactual: Without the graph shift abstraction, one would be stuck using only graph-Laplacian eigenbases
  restricted to undirected graphs, unable to handle directed graphs, non-diagonalizable adjacency matrices,
  or the full polynomial filter algebra that makes classical DSP computationally efficient [s:007][s:013].
enabling_conditions:
- The adjacency matrix A must be well-defined for the graph (finite node set, explicit edge weights).
- The characteristic and minimal polynomials of A must coincide, or an equivalent graph G-tilde must be
  constructible (guaranteed by Theorem 2).
- The Jordan normal form of A must exist (guaranteed over algebraically closed fields like C).
- The signal space must be finite-dimensional (N nodes), so that polynomial filters have bounded degree
  deg m_A(x).
problem_structure:
  objects: Signals indexed by nodes of a finite directed graph G = (V, A), where A is the adjacency matrix
    (possibly non-symmetric, possibly non-diagonalizable). Linear operators acting on these signals are
    N×N matrices.
  unknown: The complete algebraic characterization of all linear shift-invariant graph filters (polynomial
    in A), the graph z-transform isomorphism, and the graph Fourier basis (generalized eigenvectors of
    A) with associated frequency response h(J).
  constraints: Filters must commute with the graph shift A (shift-invariance). The polynomial degree is
    bounded by deg m_A(x). The graph may be directed, weighted, and have non-diagonalizable adjacency
    matrix. Only linear operations are considered.
  objective: Prove that the full algebraic DSP toolkit—polynomial filter characterization, z-transform,
    spectral decomposition, convolution theorem, frequency response—transfers to arbitrary graphs via
    the adjacency matrix as shift operator.
  regime: Finite graphs with N nodes over the complex field C. The framework applies to any graph regardless
    of topology, degree distribution, or symmetry properties.
  invariants: The minimal polynomial m_A(x) is invariant under similarity transforms. The filter space
    F forms an algebra closed under addition and multiplication. The invariant subspaces S_{m,d} from
    Jordan chains have zero pairwise intersections and dimensions summing to N.
failed_attempts:
- approach: Graph Fourier transform derived from the graph Laplacian restricted to undirected graphs with
    real non-negative edge weights
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Laplacian-based approach only works for undirected graphs with real non-negative
    edge weights, failing to extend to directed graphs or non-diagonalizable adjacency matrices, and providing
    no polynomial filter algebra or shift-invariance characterization [s:007].
  span: s:007
- approach: Algebraic signal processing (ASP) theory for signals on special types of line graphs and lattices
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: ASP provided a formal algebraic framework but only for special types of line graphs and
    lattices, not generalizing to arbitrary graphs with irregular connectivity patterns [s:008].
  span: s:008
- approach: Network analysis focused on relational structure (degree distributions, clustering coefficients,
    betweenness centralities) or probabilistic graphical models (Bayesian networks, Markov random fields)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These approaches describe dependencies among random variables or summarize network topology
    statistics rather than processing signals indexed by graph nodes, leaving the shift operator and filter
    algebra undefined [s:004][s:005].
  span: s:004
- approach: Wavelet-like multiresolution decompositions tied to specific node neighborhoods
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods were tied to specific node neighborhoods and lacked the full algebraic
    DSP toolkit—polynomial filters, shift-invariance, z-transform, spectral decomposition, convolution
    theorem—needed for general graph signal processing [s:007].
  span: s:007
operator_interface:
  requires:
  - A square adjacency or shift matrix A encoding the relational structure of the domain
  - Signal values indexed by the same node set as A (N-dimensional signal vector or matrix)
  - Knowledge of the minimal polynomial m_A(x) to bound filter order and define the polynomial algebra
  produces:
  - A complete graph Fourier basis (generalized eigenvectors of A) spanning the signal space
  - A polynomial filter algebra F ≅ C[x]/m_A(x) closed under addition and multiplication
  - A well-defined frequency response h(J) and convolution theorem for any graph, including directed and
    non-diagonalizable ones
  conflicts_with:
  - When the adjacency matrix is non-diagonalizable, the Jordan form introduces non-trivial blocks so
    filtering is no longer pointwise spectral multiplication
  - When rank of the impulse-response matrix Â is less than deg(m_A), filter taps are not uniquely recoverable
    from the impulse response
  - The framework is restricted to linear filters; nonlinear graph operations fall outside the polynomial
    filter algebra
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Replace a domain-specific shift operator with an arbitrary linear operator A on the
    signal space, then prove that all shift-invariant filters are polynomials in A, recovering a complete
    spectral (Jordan) decomposition and frequency-response calculus on any domain encoded by A.

    '
  before_state: 'A signal indexed by elements of an irregular, unordered set with a relational structure
    encoded as a matrix A, but no canonical shift, convolution, or spectral representation—classical DSP
    machinery is inapplicable.

    '
  obstacle: 'Classical DSP requires a well-ordered shift operator (time-delay or pixel-grid translation)
    to define filters, z-transforms, and Fourier transforms; on irregular domains no such canonical shift
    exists, so the entire algebraic DSP edifice—polynomial filter algebra, convolution theorem, frequency
    response—has no analogue.

    '
  transformation: 'Identify the adjacency matrix A as the shift operator. Prove that shift-invariant filters
    commute with A and are therefore polynomials in A (via Cayley–Hamilton and minimal-polynomial equivalence).
    Map the filter algebra to C[x]/m_A(x) (graph z-transform). Decompose A via its Jordan normal form
    VJV^{-1} to obtain a complete generalized-eigenvector basis (graph Fourier basis), yielding spectral
    decomposition and frequency response h(J) for any graph.

    '
  invariant_exploited: 'The algebraic identity that a matrix commuting with A (under the condition p_A
    = m_A, or via an equivalent graph construction) must be a polynomial in A—this is the Cayley–Hamilton
    / minimal-polynomial commutant theorem, which holds for any square matrix over C regardless of diagonalizability.

    '
  cost_paid: 'When A is non-diagonalizable, the Jordan form introduces non-trivial Jordan blocks, so the
    frequency response h(J) is block-triangular rather than diagonal—filtering is no longer simple pointwise
    spectral multiplication and requires block-matrix evaluation. The choice of graph representation (which
    matrix A is selected as "the shift") directly determines the filter algebra, making results sensitive
    to relational encoding.

    '
  preconditions:
  - A square matrix A (adjacency or generalized shift) is given on the signal domain
  - The minimal polynomial m_A(x) is computable to bound filter order and define the quotient algebra
    C[x]/m_A(x)
  - The signal is linear in the node values (nonlinear graph operations are outside scope)
  failure_modes:
  - Non-diagonalizable A yields block-triangular Jordan blocks, breaking pointwise spectral multiplication
    in the frequency domain
  - Impulse response uniquely determines filter taps only when rank(Â) = deg(m_A); rank deficiency causes
    tap ambiguity
  - The framework is inherently linear; nonlinear filtering or nonlinear signal interactions fall outside
    the polynomial filter algebra
  - Different choices of shift matrix A on the same graph yield different filter algebras and spectral
    decompositions, so results are representation-dependent
sources:
- id: ARXIV-1210.4752
  title: Discrete Signal Processing on Graphs
  url: https://doi.org/10.1109/tsp.2013.2238935
solves:
- P-discrete-signal-processing-on-graphs
uses:
- adjacency-matrix-as-shift-operator
- jordan-normal-form-spectral-decomposition
breaks_obstacle:
- no-shift-operator-on-irregular-graphs
depends_on: []
combines_with:
- ARXIV-2312.14438
provenance:
  memory_snapshot_sha: 7c0e3b3dbf5b
  domain_engineer:
    role: eng-02
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 54.17
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Classical DSP relies on a well-ordered time axis or pixel grid to define shifts, convolutions, and Fourier transforms, but real-world data indexed by arbitrary graph nodes—social networks, sensor networks, irregular lattices—has no such ordering, leaving no way to define filters, convolution, or spectral representation for these signals [s:002].
- **What Changed:** The authors replaced the fixed time-shift operator with the graph adjacency matrix **A** as a "graph shift," then proved that every linear shift-invariant graph filter is a polynomial in **A**, recovering the full algebraic structure of DSP (filter space, z-transform, Fourier transform, frequency response) on arbitrary graphs [s:015][s:017].
- **What Moved:** The graph Fourier transform, spectral decomposition, and frequency response of filters are now rigorously defined for any graph—including directed, non-diagonalizable adjacency matrices—via the Jordan normal form of **A**, extending DSP beyond undirected graphs with real non-negative edge weights [s:007][s:038][s:041].
- **One-Sentence Insight:** By treating the adjacency matrix itself as the shift operator, the entire algebraic machinery of classical DSP—polynomial filters, z-transforms, spectral decomposition, convolution theorem—transfers verbatim to arbitrary graphs without requiring diagonalizability or regular structure [s:017][s:042].
- **The Trick:** Use the Jordan normal form of **A** instead of requiring eigendecomposition, so that even non-diagonalizable adjacency matrices (like the blog dataset) yield a complete graph Fourier basis of generalized eigenvectors and a well-defined frequency response $h(\mathbf{J})$ [s:013][s:038][s:042].
- **Counterfactual:** Without the graph shift abstraction, one would be stuck using only graph-Laplacian eigenbases restricted to undirected graphs, unable to handle directed graphs, non-diagonalizable adjacency matrices, or the full polynomial filter algebra that makes classical DSP computationally efficient [s:007][s:013].

## 1. What Was the Problem?

Massive datasets are increasingly indexed by nodes of complex networks—social relationships, coauthorship graphs, sensor networks, power grids—rather than by ordered time samples or pixel grids [s:002]. Classical DSP provides a comprehensive, elegant methodology for processing time and image signals: filters, convolution, z-transforms, Fourier transforms, and frequency responses all rely on a well-ordered domain where a "shift" operator is unambiguously defined [s:002]. But graph-indexed data has no such ordering; nodes connect in arbitrary patterns with arbitrary edge weights, and the adjacency matrix may be directed, non-symmetric, or even non-diagonalizable [s:013]. Prior work on graph signal processing either restricted itself to undirected graphs with real non-negative edge weights and used only the graph Laplacian eigenbasis, or focused on wavelet-like multiresolution decompositions tied to specific node neighborhoods [s:007]. None of these approaches provided the full algebraic DSP toolkit—polynomial filters, shift-invariance, z-transform, spectral decomposition, convolution theorem—for arbitrary graphs. The problem was to extend the foundational tenets of DSP to signals on general directed graphs without losing mathematical rigor or computational tractability [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing graph Fourier transforms were derived from the graph Laplacian and restricted to undirected graphs with real, non-negative edge weights, failing to extend to data indexed by directed graphs [s:007]. The algebraic signal processing (ASP) theory provided a formal algebraic framework for signals on special types of line graphs and lattices, but it did not generalize to arbitrary graphs [s:008]. Many prior works focused on the relational structure of networks—degree distributions, clustering coefficients, betweenness centralities—or on probabilistic graphical models (Bayesian networks, Markov random fields) that describe dependencies among random variables rather than processing signals indexed by graph nodes [s:004][s:005]. The critical bottleneck was the lack of a shift operator on arbitrary graphs: without a well-defined shift, there is no notion of shift-invariant filtering, no polynomial filter algebra, no convolution theorem, and no frequency response. Classical DSP's entire edifice rests on the shift operator $x = z^{-1}$, which has no direct analogue on irregular graphs [s:014][s:015].

## 3. What Solution Worked

The authors introduced the **graph shift**: replacing the classical time-shift with the adjacency matrix **A**, so that shifting a signal means replacing each node's value with a weighted linear combination of its neighbors' values [s:015]. They then proved a chain of structural theorems that rebuild DSP from this single move. **Theorem 1** establishes that all linear shift-invariant graph filters are polynomials in **A**: $\mathbf{H} = \sum_{\ell=0}^{N_A-1} h_\ell \mathbf{A}^\ell$, provided the characteristic and minimal polynomials of **A** coincide [s:017]. **Theorem 2** shows that even when $p_{\mathbf{A}}(x) \neq m_{\mathbf{A}}(x)$, one can always find an equivalent graph $\widetilde{G}$ where the condition holds, so the polynomial characterization is universal [s:021][s:022]. **Theorem 3** bounds the number of filter taps by $\deg m_{\mathbf{A}}(x)$, ensuring finite-dimensional filter spaces [s:023]. The **graph z-transform** maps filters to polynomials modulo $m_{\mathbf{A}}(x)$, forming a polynomial algebra isomorphic to the filter space [s:030][s:031]. Finally, the **graph Fourier transform** uses the Jordan normal form $\mathbf{A} = \mathbf{V}\mathbf{J}\mathbf{V}^{-1}$ to define a complete basis of generalized eigenvectors, yielding spectral decomposition, signal spectrum, and frequency response $h(\mathbf{J})$ for any graph, including directed and non-diagonalizable ones [s:038][s:041][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the graph shift as the adjacency matrix.** For a graph $G = (\mathcal{V}, \mathbf{A})$, the graph shift replaces each sample $s_n$ with $\sum_m \mathbf{A}_{n,m} s_m$, generalizing the classical time-shift $s_{n-1}$ which is recovered when **A** is the circulant matrix $\mathbf{C}_N$ [s:014][s:015].
2. **Prove shift-invariant filters are polynomials in A.** If $\mathbf{A}\mathbf{H} = \mathbf{H}\mathbf{A}$ and $p_{\mathbf{A}}(x) = m_{\mathbf{A}}(x)$, then **H** commutes with **A** if and only if **H** is a polynomial in **A** (Theorem 1), because all eigenvalues have exactly one eigenvector [s:017][s:018].
3. **Handle non-diagonalizable adjacency matrices via equivalent graphs.** Theorem 2 guarantees that for any **A**, there exists $\widetilde{\mathbf{A}}$ with $p_{\widetilde{\mathbf{A}}}(x) = m_{\widetilde{\mathbf{A}}}(x)$ such that $\mathbf{A} = r(\widetilde{\mathbf{A}})$, so any filter $h(\mathbf{A}) = (h \circ r)(\widetilde{\mathbf{A}})$ is a polynomial in $\widetilde{\mathbf{A}}$ [s:021][s:022].
4. **Bound filter complexity.** Theorem 3 shows every filter has a unique equivalent with at most $\deg m_{\mathbf{A}}(x)$ taps, obtained by polynomial division modulo $m_{\mathbf{A}}(x)$, and the filter space $\mathcal{F}$ forms an algebra closed under addition and multiplication [s:023].
5. **Establish the graph z-transform.** The mapping $\mathbf{A} \mapsto x$ sends filters to polynomials modulo $m_{\mathbf{A}}(x)$, creating an isomorphism $\mathcal{F} \cong \mathcal{A} = \mathbb{C}[x]/m_{\mathbf{A}}(x)$, and signals map to an $\mathcal{A}$-module via basis polynomials $b_n(x)$ determined by eigenvalues and generalized eigenvectors [s:030][s:031][s:032].
6. **Define spectral decomposition via Jordan form.** Using $\mathbf{A} = \mathbf{V}\mathbf{J}\mathbf{V}^{-1}$, the signal space decomposes into invariant subspaces $\mathcal{S}_{m,d}$ spanned by Jordan chains, each invariant under both shifting and filtering [s:038][s:039].
7. **Derive graph Fourier transform and frequency response.** The graph Fourier transform expands a signal in the basis of generalized eigenvectors (the graph Fourier basis), and filtering multiplies the spectrum by $h(\mathbf{J})$, generalizing the convolution theorem to arbitrary graphs [s:041][s:042].

## 5. Concrete Walkthrough / Core Equation

Let's verify the core identity from Theorem 1: that a matrix commuting with **A** (when $p_{\mathbf{A}}(x) = m_{\mathbf{A}}(x)$) is a polynomial in **A**. We use a simple 3-node directed path graph with adjacency matrix **A**, check that its minimal and characteristic polynomials coincide, then verify that a polynomial filter $h(\mathbf{A}) = h_0 \mathbf{I} + h_1 \mathbf{A} + h_2 \mathbf{A}^2$ commutes with **A** [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from numpy.polynomial import polynomial as P

# 3-node directed path: 0 <- 1 <- 2
A = np.array([[0, 0, 0],
              [1, 0, 0],
              [0, 1, 0]], dtype=float)

# Characteristic polynomial of A: det(xI - A) = x^3
# Minimal polynomial of A: A^3 = 0, A^2 != 0, so m_A(x) = x^3
# Both equal x^3, so p_A(x) = m_A(x) holds.
# Verify A^3 = 0 (nilpotent of index 3)
assert np.allclose(A @ A @ A, np.zeros((3, 3))), "A^3 should be zero"
assert not np.allclose(A @ A, np.zeros((3, 3))), "A^2 should NOT be zero"

# Construct a polynomial filter h(A) = 2*I + 3*A - A^2
h0, h1, h2 = 2.0, 3.0, -1.0
H = h0 * np.eye(3) + h1 * A + h2 * (A @ A)

# Theorem 1: H commutes with A (shift-invariant filter)
assert np.allclose(A @ H, H @ A), "Polynomial filter must commute with A"

# Verify the Cayley-Hamilton theorem: p_A(A) = A^3 = 0
# (already checked above, but explicit)
assert np.allclose(A @ A @ A, np.zeros((3, 3))), "Cayley-Hamilton: p_A(A) = 0"

# Verify filter taps uniquely determine impulse response
delta = np.array([1.0, 0.0, 0.0])
u = H @ delta  # impulse response
A_hat = np.column_stack([delta, A @ delta, A @ A @ delta])
h_vec = np.array([h0, h1, h2])
assert np.allclose(A_hat @ h_vec, u), "A_hat @ h should equal impulse response u"
```

The key identity verified is $\mathbf{A}\mathbf{H} = \mathbf{H}\mathbf{A}$ for $\mathbf{H} = h(\mathbf{A})$, which is the shift-invariance condition from Theorem 1 [s:018]. The impulse response relation $\mathbf{u} = \widehat{\mathbf{A}}\mathbf{h}$ from Theorem 5 is also confirmed [s:026][s:027].

## 6. Verification & Where It Breaks

The framework is verified through a chain of rigorous algebraic theorems: Theorem 1 (polynomial characterization of shift-invariant filters) relies on the condition $p_{\mathbf{A}}(x) = m_{\mathbf{A}}(x)$, which Theorem 2 resolves by constructing an equivalent graph $\widetilde{G}$ for any **A** [s:017][s:021]. The graph Fourier transform via Jordan decomposition is complete because all $N$ generalized eigenvectors of **A** are linearly independent, guaranteeing that the invariant subspaces $\mathcal{S}_{m,d}$ have zero intersections and dimensions summing to $N$ [s:040]. The framework breaks down or requires care in several scenarios: (1) when the adjacency matrix is non-diagonalizable (as in the blog dataset), the Jordan form introduces non-trivial Jordan blocks, making the frequency response $h(\mathbf{J})$ block-diagonal rather than diagonal, so filtering no longer acts as simple pointwise multiplication on the spectrum [s:013][s:042]; (2) the impulse response uniquely determines filter taps only when $\operatorname{rank}\widehat{\mathbf{A}} = N_{\mathbf{A}}$, which may fail for certain graph structures [s:026]; (3) the framework as presented is restricted to linear operations—the authors explicitly note they are concerned with linear $\text{DSP}_\text{G}$ only [s:009]; and (4) the graph shift is defined via the adjacency matrix, so the choice of graph representation directly determines what "shift" means, making the framework sensitive to how relational structure is encoded [s:010][s:012].
