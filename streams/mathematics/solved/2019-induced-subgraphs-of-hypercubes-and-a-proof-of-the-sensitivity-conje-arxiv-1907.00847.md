---
schema_version: '2.1'
id: ARXIV-1907.00847
kind: solved_problem
title: Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture
year: 2019
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: caac3da89360857af1f829196de1931fc44a7a98e77fac71b26951d961a181ee
one_sentence_insight: A recursively built symmetric matrix with eigenvalues ±√n forces
  any large enough principal submatrix to inherit a large eigenvalue, proving every
  induced subgraph of the hypercube above half its vertices has a vertex of.
the_trick: 'Construct a sequence of 2^n × 2^n symmetric matrices A_n with entries
  in {-1, 0, 1} satisfying A_n² = nI, so their eigenvalues are exactly ±√n with equal
  multiplicity 2^{n-1}. Then apply Cauchy''s Interlace Theorem: any principal submatrix
  of size 2^{n-1}+1 must have its largest eigenvalue at least √n, and a simple eigenvector
  argument bounds that eigenvalue by the maximum degree of the corresponding graph.'
counterfactual: Without the spectral matrix construction, no algebraic tool existed
  to extract eigenvalue information from principal submatrices tied to the hypercube's
  adjacency structure, leaving the best known lower bound on Δ(H) at only logarithmic
  in n. The thirty-year gap between logarithmic and √n would have persisted.
enabling_conditions:
- Existence of a recursively constructible symmetric matrix A_n with A_n² = nI and
  entries in {-1, 0, 1}
- Cauchy's Interlace Theorem linking eigenvalues of principal submatrices to the full
  matrix
- Gotsman–Linial equivalence translating the Sensitivity Conjecture into a pure graph-theoretic
  statement about induced subgraphs of hypercubes
- Eigenvector argument bounding λ₁(A) by Δ(H) for any symmetric matrix supported on
  H's edges
problem_structure:
  objects: Induced subgraphs H of the n-dimensional hypercube Q^n, symmetric matrices
    A_n with entries in {-1, 0, 1}, principal submatrices, and Boolean functions f
    with associated complexity measures (sensitivity, block sensitivity, degree).
  unknown: The tightest lower bound h(n) on the maximum degree Δ(H) of any induced
    subgraph H of Q^n with |V(H)| > 2^{n-1}, equivalently the tightest polynomial
    relation s(f) ≥ h(deg(f)).
  constraints: H must be an induced subgraph of Q^n (edges inherited from the hypercube).
    The matrix A_n must be symmetric with entries in {-1, 0, 1} and satisfy A_n² =
    nI. The submatrix size must exceed 2^{n-1} to force interlacing past the √n eigenvalue.
  objective: Prove that Δ(H) ≥ √n for all induced subgraphs H of Q^n with at least
    2^{n-1}+1 vertices, establishing s(f) ≥ √deg(f) and resolving the Sensitivity
    Conjecture.
  regime: Asymptotic in dimension n of the hypercube; the bound √n is tight when n
    is a perfect square. The problem is non-asymptotic in the sense that it must hold
    for every finite n ≥ 1.
  invariants: A_n² = nI is preserved under the recursive construction. Trace(A_n)
    = 0 forces equal eigenvalue multiplicities. The interlacing property of principal
    submatrix eigenvalues is invariant under matrix size. The hypercube Q^n has exactly
    2^n vertices and is vertex-transitive.
failed_attempts:
- approach: Direct combinatorial lower bound on Δ(H) via counting and extremal graph
    arguments (Chung, Füredi, Graham, Seymour 1988)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Purely combinatorial techniques could only achieve a logarithmic
    lower bound on Δ(H) for induced subgraphs just above 2^{n-1} vertices, leaving
    a massive gap to the √n truth because no algebraic or spectral information about
    the hypercube's adjacency structure was exploited.
  span: s:002
- approach: Exponential upper bound on block sensitivity in terms of sensitivity (Kenyon
    and Kutin)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The best known upper bound on bs(f) in terms of s(f) was exponential,
    bs(f) = O(e^{s(f)}√s(f)), which is far too loose to establish any polynomial relationship
    between sensitivity and block sensitivity.
  span: s:006
- approach: Quadratic separation constructions (Rubinstein, Virza, Ambainis–Sun)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Known constructions only achieved quadratic separations like bs(f)
    = ½s(f)², which demonstrated a gap but did not close it, leaving the polynomial
    relationship between sensitivity and block sensitivity unresolved.
  span: s:006
operator_interface:
  requires:
  - A recursively constructed symmetric matrix family whose square is a scalar multiple
    of the identity (A_n^2 = nI), yielding exactly two eigenvalue magnitudes with
    known multiplicities
  - A target subgraph whose vertex set exceeds half the total vertex count of the
    ambient structure, guaranteeing a principal submatrix large enough to inherit
    a large eigenvalue via interlacing
  - A support condition linking the matrix to the graph (non-zero entries only on
    edges or diagonal), so that the largest eigenvalue upper-bounds the maximum degree
  produces:
  - A tight lower bound on the maximum degree (or largest eigenvalue) of any sufficiently
    large induced subgraph, expressed as the square root of the ambient dimension
    parameter
  - A polynomial relationship between two previously unrelated complexity or structural
    measures connected through the degree bound
  conflicts_with:
  - Structures where no symmetric matrix with a clean spectral decomposition (e.g.,
    A^2 = cI) can be recursively constructed to match the adjacency support of the
    target graph family
  - Regimes where the required subgraph size is strictly below the half-plus-one threshold,
    causing interlacing to fail to force a large eigenvalue
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'Construct a recursively defined symmetric matrix with a known two-valued
    spectrum, extract a principal submatrix of critical size via interlacing to inherit
    a large eigenvalue, then translate that eigenvalue into a structural lower bound
    on the target object.

    '
  before_state: 'A family of discrete structures parameterized by a dimension n, where
    a combinatorial quantity (e.g., maximum degree of a large induced subgraph) is
    conjectured to grow at least as a function of n, but only weak (e.g., logarithmic)
    lower bounds are known.

    '
  obstacle: 'No direct combinatorial or probabilistic argument can reach the tight
    algebraic lower bound; the gap between the best known bound and the conjectured
    bound is exponential, and no existing algebraic object connects the structure''s
    adjacency pattern to a matrix with a controlled spectrum.

    '
  transformation: '(1) Define a recursive block-symmetric matrix sequence A_n via
    A_n = [[A_{n-1}, I], [I, -A_{n-1}]] with base case A_1, ensuring A_n^2 = nI so
    eigenvalues are exactly ±√n with equal multiplicity. (2) Apply Cauchy''s interlacing
    theorem: any principal submatrix of size m > half the dimension inherits a largest
    eigenvalue ≥ √n. (3) Apply an eigenvector argument: for any symmetric matrix supported
    on a graph''s edges, the largest eigenvalue is at most the maximum degree, converting
    the spectral bound into a combinatorial bound.

    '
  invariant_exploited: 'The algebraic identity A_n^2 = nI (a consequence of the recursive
    anti-commuting block structure) forces the spectrum to be exactly two-valued with
    known multiplicities, making interlacing tight and eliminating spectral spread
    as a source of loss.

    '
  cost_paid: 'The construction is specific to structures whose adjacency or adjacency-like
    pattern can be embedded as a support of the recursively built matrix; the bound
    obtained (√n) is tight only at specific parameter values (perfect squares), and
    the method does not generalize to arbitrary graph families lacking such a recursive
    spectral matrix.

    '
  preconditions:
  - A recursive matrix construction exists whose square is a scalar multiple of the
    identity, yielding a two-valued spectrum with known multiplicities tied to the
    dimension parameter
  - The target subgraph or substructure has size strictly exceeding half the ambient
    vertex count, ensuring the principal submatrix is large enough for interlacing
    to force a large eigenvalue
  - A support condition holds: the matrix has zero entries at positions corresponding
      to non-edges, so the eigenvalue-to-degree inequality applies
  failure_modes:
  - If no recursive matrix with A^2 = cI can be constructed for the given structure
    family, the spectral machinery has no entry point
  - If the target substructure size is exactly at or below the half-threshold, interlacing
    does not guarantee inheritance of the large eigenvalue, and the bound collapses
  - The method yields a bound only at the specific eigenvalue magnitude √n; refining
    to other thresholds requires different matrix families or additional constructions
    not provided by this operator
sources:
- id: ARXIV-1907.00847
  title: Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture
  url: https://arxiv.org/abs/1907.00847
solves:
- P-induced-subgraphs-of-hypercubes-and-a-proof-of-the-sensi
uses:
- recursive-tensor-product-matrix-construction
- cauchy-interlacing-eigenvalue-transfer
- eigenvector-support-degree-bound
breaks_obstacle:
- logarithmic-only-lower-bound-on-max-degree
- exponential-gap-between-sensitivity-and-block-sensitivity
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 74.96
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
- **One-Sentence Insight:** Every induced subgraph of the $n$-dimensional hypercube $Q^n$ on $2^{n-1}+1$ vertices must contain a vertex of degree at least $\sqrt{n}$, a sharp bound that immediately resolves the Sensitivity Conjecture by proving $s(f) \ge \sqrt{\deg(f)}$ for every Boolean function $f$ [s:002][s:009].
- **The Trick:** Construct a specific sequence of symmetric matrices $A_n$ whose entries lie in $\{-1, 0, 1\}$ and whose eigenvalues are exactly $\pm\sqrt{n}$, then use Cauchy's Interlace Theorem to force any principal submatrix of size $2^{n-1}+1$ to inherit a large eigenvalue, which in turn lower-bounds the maximum degree via a simple eigenvector argument [s:012][s:011][s:013].
- **Counterfactual:** Without this spectral construction, the best known lower bound on $\Delta(H)$ for such subgraphs was only logarithmic in $n$, due to Chung, F\"uredi, Graham, and Seymour (1988), leaving a massive gap to the $\sqrt{n}$ truth [s:002].

## 1. What Was the Problem?
The Sensitivity Conjecture, posed by Nisan and Szegedy, asked whether the sensitivity $s(f)$ and block sensitivity $bs(f)$ of any Boolean function $f$ are polynomially related [s:006]. Nisan gave bounds for computing Boolean functions in the CREW-PRAM model expressed in terms of these two complexity measures [s:003]. Block sensitivity was already known to be polynomially related to decision tree complexity, certificate complexity, quantum and randomized query complexity, the degree of the Boolean function as a real polynomial, and approximate degree [s:004]. If sensitivity were also polynomially related to these measures, it would join the family of equivalent complexity measures, implying that low-sensitivity functions are efficiently computable in simple models like the deterministic decision tree model [s:005]. Gotsman and Linial showed the conjecture is equivalent to a purely combinatorial statement about induced subgraphs of hypercubes: for any induced subgraph $H$ of $Q^n$ with $|V(H)|\neq 2^{n-1}$, the maximum degree $\Gamma(H)$ must be at least some function $h(n)$, and $s(f) \ge h(\deg(f))$ [s:008]. The problem thus reduced to finding the tightest possible bound on $\Delta(H)$ [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
For nearly thirty years, the Sensitivity Conjecture remained wide open, and the best upper bound of $bs(f)$ in terms of $s(f)$ was exponential: Kenyon and Kutin showed $bs(f) = O(e^{s(f)}\sqrt{s(f)})$ [s:006]. On the lower-bound side, constructions by Rubinstein, Virza, and Ambainis–Sun only achieved quadratic separations like $bs(f) = \frac{1}{2}s(f)^2$, leaving a wide gap [s:006]. The combinatorial reformulation via Gotsman–Linial equivalence meant one needed a sharp lower bound on $\Delta(H)$ for induced subgraphs of $Q^n$ just above $2^{n-1}$ vertices [s:008]. The best prior result, from Chung, F\"uredi, Graham, and Seymour in 1988, gave only a logarithmic lower bound [s:002]. Huang's key insight was to construct a recursive sequence of symmetric matrices $A_n$ with entries in $\{-1,0,1\}$ and eigenvalues $\pm\sqrt{n}$, then apply Cauchy's Interlace Theorem and an eigenvector-degree lemma to bridge the spectral gap to the combinatorial bound [s:011][s:012][s:013].

## 3. What Solution Worked
Huang proved that any $(2^{n-1}+1)$-vertex induced subgraph $H$ of $Q^n$ satisfies $\Delta(H) \ge \sqrt{n}$, and this bound is tight when $n$ is a perfect square [s:003]. The proof proceeds through three lemmas. First, Cauchy's Interlace Theorem guarantees that eigenvalues of a principal submatrix interlace with those of the full matrix [s:011]. Second, a recursively constructed $2^n \times 2^n$ symmetric matrix $A_n$ with entries in $\{-1,0,1\}$ has eigenvalues $\pm\sqrt{n}$, each with multiplicity $2^{n-1}$ [s:012]. Third, for any graph $H$ whose adjacency pattern is "supported" by a symmetric matrix $A$ (i.e., $A_{u,v}=0$ whenever $u,v$ are non-adjacent), the largest eigenvalue $\lambda_1(A)$ is at most $\Delta(H)$ [s:013]. Combining these: take a principal submatrix of $A_n$ of size $2^{n-1}+1$, apply interlacing to get $\lambda_1 \ge \sqrt{n}$, then apply the eigenvector bound to conclude $\Delta(H) \ge \sqrt{n}$ [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the matrix sequence.** Set $A_1 = \begin{bmatrix}0&1\\1&0\end{bmatrix}$ and $A_n = \begin{bmatrix}A_{n-1}&I\\I&-A_{n-1}\end{bmatrix}$ [s:012]. By induction, $A_n^2 = nI$, so eigenvalues are $\pm\sqrt{n}$, and $\text{Tr}(A_n)=0$ forces equal multiplicities $2^{n-1}$ [s:012].
2. **Apply Cauchy interlacing.** Any principal submatrix $B$ of size $m$ from $A_n$ satisfies $\mu_i \le \lambda_i$ for all $i$, where $\lambda_i$ are eigenvalues of $A_n$ [s:011]. Since $A_n$ has $2^{n-1}$ eigenvalues equal to $\sqrt{n}$, any principal submatrix of size $2^{n-1}+1$ must have $\mu_1 \ge \sqrt{n}$ [s:011][s:012].
3. **Link eigenvalue to degree.** For a graph $H$ and symmetric matrix $A$ supported on $H$'s edges, the eigenvector $\vec{v}$ for $\lambda_1$ satisfies $|\lambda_1 v_1| \le \Delta(H)|v_1|$ by bounding the sum over neighbors [s:013]. Hence $\Delta(H) \ge \lambda_1(A) \ge \sqrt{n}$ [s:013].
4. **Connect to sensitivity.** Since one of $H$ or $Q^n - H$ has at least $2^{n-1}+1$ vertices, $\Gamma(H) \ge \sqrt{n}$, and by Gotsman–Linial equivalence, $s(f) \ge \sqrt{\deg(f)}$ [s:009].
5. **Conclude Sensitivity Conjecture.** Since $bs(f) \le \deg(f)^2$ (Tal's bound), combining gives $bs(f) \le s(f)^4$ [s:009][s:010].

## 5. Concrete Walkthrough / Core Equation
Let us verify the core construction for $n=2$: the matrix $A_2$ should be $4\times 4$ with eigenvalues $\pm\sqrt{2}$, each with multiplicity 2 [d:toy_check]. We build $A_2$ from $A_1$ using the recursive formula, then check that $A_2^2 = 2I$ and that any $3\times 3$ principal submatrix has largest eigenvalue $\ge \sqrt{2}$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Build A_1
A1 = np.array([[0, 1], [1, 0]], dtype=float)

# Build A_2 from recursive formula: [[A1, I], [I, -A1]]
I2 = np.eye(2)
A2 = np.block([[A1, I2], [I2, -A1]])

# Verify A2^2 = 2I
assert np.allclose(A2 @ A2, 2 * np.eye(4)), "A2^2 should equal 2I"

# Verify eigenvalues are ±sqrt(2), each with multiplicity 2
eigs = np.sort(np.linalg.eigvalsh(A2))
assert np.allclose(eigs, [-np.sqrt(2), -np.sqrt(2), np.sqrt(2), np.sqrt(2)]), \
    f"Eigenvalues mismatch: {eigs}"

# Take a 3x3 principal submatrix (rows/cols 0,1,2)
idx = [0, 1, 2]
B = A2[np.ix_(idx, idx)]
eigs_B = np.sort(np.linalg.eigvalsh(B))
assert eigs_B[-1] >= np.sqrt(2) - 1e-10, \
    f"Largest eigenvalue of submatrix {eigs_B[-1]} should be >= sqrt(2)"

print("All checks passed. A2^2=2I, eigenvalues ±√2, submatrix λ₁ ≥ √2.")
```

The $3\times 3$ principal submatrix of $A_2$ (taking indices $\{0,1,2\}$) has largest eigenvalue $\ge \sqrt{2}$, confirming that any induced subgraph on $2^{2-1}+1=3$ vertices of $Q^2$ must have maximum degree at least $\sqrt{2}$, i.e., at least 2 (since degree is integer) [d:toy_check].

## 6. Verification & Where It Breaks
The bound $\Delta(H) \ge \sqrt{n}$ is tight when $n$ is a perfect square, as shown by the construction in the paper [s:003]. The remark after the main theorem strengthens the result to $\lambda_1(H) \ge \sqrt{n}$, which is best possible for all $n$: taking all even vertices plus one odd vertex of $Q^n$ yields a star $K_{1,n}$ with isolated vertices, whose largest eigenvalue is exactly $\sqrt{n}$ [s:014]. The paper poses an open question about which other highly symmetric graphs $G$ admit tight bounds via this method, asking what $f(G)$—the minimum maximum degree of an induced subgraph on $\alpha(G)+1$ vertices—can be [s:016]. The quartic bound $bs(f) \le s(f)^4$ leaves a gap to the best known quadratic lower-bound construction $bs(f) = \frac{2}{3}s(f)^2 - \frac{1}{3}s(f)$, which remains open [s:018]. The function $g(n,k)$—the minimum number of vertices forcing $\Delta \ge k$—is only determined for $k=\sqrt{n}$; other values of $k$ remain unresolved [s:017].
