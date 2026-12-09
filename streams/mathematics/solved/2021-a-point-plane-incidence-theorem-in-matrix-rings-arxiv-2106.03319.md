---
schema_version: '2.1'
id: ARXIV-2106.03319
kind: solved_problem
title: A point-plane incidence theorem in matrix rings
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 733b235aae1acbdf8e48d18011491a6546533c1146adc8dd5df7773e86e3a4ab
one_sentence_insight: The number of matrix sum-product solutions over a finite field
  concentrates around its random expectation, with error controlled by a spectral
  gap on a sum-product digraph.
the_trick: Encode the equation as a directed graph whose adjacency matrix is shown
  to be normal via a Kronecker–Capelli rank analysis of the linear system MX = Y,
  then decompose A_G A_G^t into rank-conditioned auxiliary adjacency matrices whose
  degrees are each bounded by q^{(d+1)n² − (d−1)n − 1}. Normality lets the second-largest
  eigenvalue be bounded through A_G A_G^t, and the expander mixing lemma converts
  that spectral bound into a tight incidence estimate.
counterfactual: Without proving normality of A_G, one cannot reduce bounding |λ₂|²
  to eigenvalues of A_G A_G^t, so the spectral method stalls entirely. Without the
  rank-conditioned decomposition, there is no way to bound the eigenvalues of A_G
  A_G^t by degree estimates on simpler graphs.
enabling_conditions:
- The field F_q has odd prime power order q, ensuring the Kronecker–Capelli rank analysis
  applies cleanly.
- The sum-product digraph G is regular (equal in-degree and out-degree q^{dn²}) and
  connected, which guarantees orthogonality of non-trivial eigenvectors to the all-ones
  vector.
- Normality of A_G holds, verified by showing N⁺ = N⁻ for all vertex pairs via rank-based
  case analysis on the system MX = Y.
problem_structure:
  objects: n×n matrices over a finite field F_q, organized as (d+1)-tuples (A₁,…,A_d,E)
    forming vertices of a directed graph; subsets A_i, B_i, E, F of M_n(F_q) define
    the incidence sets.
  unknown: The number N of solutions to A₁B₁ + ⋯ + A_dB_d = E + F with each variable
    in a prescribed subset, and a tight upper bound on |N − expected|.
  constraints: Variables range over arbitrary subsets of M_n(F_q); the field order
    q must be an odd prime power; the equation is multilinear in the A_i and B_i pairs.
  objective: Prove that N equals the random expectation |E||F|∏|A_i||B_i| / q^{n²}
    plus an error term bounded by λ√(|E||F|∏|A_i||B_i|), where λ ≪ q^{dn² − (d−1)n/2
    − 1/2}.
  regime: All dimensions d ≥ 1 and matrix sizes n ≥ 2 simultaneously, over finite
    fields of odd prime power order q, with subset sizes arbitrary (no density assumptions).
  invariants: The digraph G is regular with in-degree = out-degree = q^{dn²}; the
    total edge count is q^{(d+1)n²} · q^{dn²}; normality of A_G (A_G A_G^t = A_G^t
    A_G) is preserved across all parameter choices.
failed_attempts:
- approach: Direct spectral bounding without establishing normality of the adjacency
    matrix
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without proving that A_G is normal, one cannot express |λ₂|² as an
    eigenvalue of A_G A_G^t, making it impossible to decompose the product into rank-conditioned
    auxiliary graphs whose eigenvalues can be bounded by degree estimates.
  span: s:017
- approach: Prior results restricted to specific parameter regimes (d=1, n=2)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Earlier work handled only the special case d=1 and n=2, and the combinatorial
    complexity of the rank-based case analysis for the Kronecker–Capelli system MX
    = Y grew with both d and n, preventing a uniform generalization.
  span: s:003
- approach: Attempting to bound solution counts without decomposing A_G A_G^t into
    rank-conditioned components
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without the decomposition into F_{m,k}, H_{m,k}, E_{m,k} adjacency
    matrices, the second-largest eigenvalue of A_G A_G^t cannot be bounded, because
    the raw product matrix has no exploitable structure and its spectral norm scales
    with the full degree q^{dn²} rather than the much smaller q^{(d+1)n² − (d−1)n
    − 1}.
  span: s:010
operator_interface:
  requires:
  - A directed graph whose adjacency matrix is normal (A_G A_G^t = A_G^t A_G)
  - Regularity of the digraph (uniform in-degree and out-degree)
  - A rank-conditioned decomposition of A_G A_G^t into regular auxiliary components
    with bounded degree
  - A connectivity guarantee ensuring orthogonality of non-trivial eigenvectors to
    the all-ones vector
  produces:
  - A spectral gap bound |λ₂| ≤ C·q^{dn² - (d-1)n/2 - 1/2} yielding tight incidence/solution-count
    concentration around the expected value
  - An expander-mixing-lemma-applicable bound |e(B,C) - d|B||C|/N| ≤ λ√(|B||C|) for
    arbitrary subsets
  conflicts_with:
  - Structures where the adjacency matrix is non-normal (preventing reduction of |λ₂|²
    to eigenvalues of A_G A_G^t)
  - Cases where rank-conditioned auxiliary graphs fail to be regular (preventing eigenvalue
    bounding via degree estimates)
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'Encode a multi-variable algebraic constraint as a regular directed
    graph, prove its adjacency matrix is normal via rank-based case analysis, decompose
    A_G A_G^t into rank-conditioned regular components with bounded degree, and apply
    the expander mixing lemma to convert the spectral gap into a tight concentration
    bound on solution counts.

    '
  before_state: 'A combinatorial counting problem over a high-dimensional algebraic
    structure (product of finite algebraic objects) where the number of solutions
    to a multilinear constraint equation must be bounded, with no direct algebraic
    formula available and the solution space too large for brute-force enumeration.

    '
  obstacle: 'The second-largest eigenvalue of the constraint digraph cannot be bounded
    without normality of the adjacency matrix, and verifying normality requires resolving
    a case analysis on the rank of a parameterized linear system—without which the
    spectral method stalls entirely.

    '
  transformation: '(1) Define a regular digraph G whose edges encode the constraint
    equation. (2) Prove normality by showing N⁺ = N⁻ for all vertex pairs via Kronecker–Capelli
    rank analysis of the induced linear system MX = Y, with case splits on rank(M)
    vs rank(Y). (3) Decompose A_G A_G^t into rank-conditioned adjacency matrices F_{m,k},
    H_{m,k}, E_{m,k}, each shown regular with degree ≪ q^{(d+1)n² - (d-1)n - 1}. (4)
    Apply the expander mixing lemma to convert the spectral gap into a subset-incidence
    bound.

    '
  invariant_exploited: 'Normality of A_G (equivalently, N⁺ = N⁻ for all vertex pairs),
    which allows |λ₂|² to be read as an eigenvalue of A_G A_G^t; combined with the
    orthogonality J·v₂ = 0 for non-trivial eigenvectors (guaranteed by regularity
    + connectivity), this collapses the spectral bound to a degree estimate on rank-conditioned
    auxiliary graphs.

    '
  cost_paid: 'A detailed case analysis over all rank pairs (m, k) of the parameterized
    linear system, yielding O(n²) cases; the degree bound on each auxiliary graph
    incurs a loss factor of q^{-(d-1)n/2 - 1/2} relative to the trivial bound, which
    is the irreducible spectral gap.

    '
  preconditions:
  - The underlying algebraic structure must support a well-defined rank function and
    a Kronecker–Capelli-type solvability criterion for the induced linear system.
  - The constraint digraph must be regular (uniform in-degree and out-degree) and
    connected.
  - The field/order parameter must satisfy whatever parity or size condition the rank-counting
    lemma requires (here q odd prime power).
  failure_modes:
  - If the adjacency matrix is non-normal, |λ₂|² cannot be extracted from A_G A_G^t
    and the spectral method fails.
  - If any rank-conditioned auxiliary graph is irregular, its eigenvalues cannot be
    bounded by its degree, breaking the spectral gap estimate.
  - If the digraph is disconnected, the orthogonality J·v₂ = 0 fails for some eigenvectors,
    invalidating the eigenvalue extraction step.
sources:
- id: ARXIV-2106.03319
  title: A point-plane incidence theorem in matrix rings
  url: https://arxiv.org/abs/2106.03319
solves:
- P-a-point-plane-incidence-theorem-in-matrix-rings
uses:
- expander-mixing-lemma
- kronecker-capelli-rank-analysis
- spectral-gap-eigenvalue-bound
- rank-conditioned-adjacency-decomposition
breaks_obstacle:
- non-normal-adjacency-blocks-spectral-method
- uncontrolled-second-eigenvalue-in-high-dimensional-combinatorial-structure
depends_on: []
combines_with:
- ARXIV-2111.12533
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 61.72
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
- **One-Sentence Insight:** The number of solutions $N$ to the matrix sum-product equation $A_1B_1 + \cdots + A_dB_d = E + F$ over $\mathbb{F}_q$ is tightly concentrated around its expected value $|\mathcal{E}||\mathcal{F}|\prod_{i=1}^d |\mathcal{A}_i||\mathcal{B}_i| / q^{n^2}$, with error bounded via spectral expansion of a sum-product digraph on $M_n(\mathbb{F}_q)^{d+1}$ [s:004][s:009].
- **The Trick:** Encode the equation as a regular directed graph whose second-largest eigenvalue is controlled by decomposing $A_G A_G^t$ into rank-conditioned adjacency matrices $F_{m,k}, H_{m,k}, E_{m,k}$, each shown to be regular with degree bounded by $q^{(d+1)n^2 - (d-1)n - 1}$, yielding a spectral gap large enough for the expander mixing lemma to give a tight incidence bound [s:010][s:024][s:026].
- **Counterfactual:** Without the normality of $A_G$ (proved via Kronecker–Capelli rank analysis of the system $MX = Y$), one could not reduce bounding $|\lambda_2|$ to bounding eigenvalues of $A_G A_G^t$, and the spectral method would stall [s:017][s:023].

## 1. What Was the Problem?

The problem is to bound the number of solutions $N$ to the matrix sum-product equation $A_1B_1 + A_2B_2 + \cdots + A_dB_d = E + F$ where each variable ranges over a subset of $M_n(\mathbb{F}_q)$, the ring of $n \times n$ matrices over a finite field of odd prime power order $q$ [s:002][s:004]. The goal is to show that $N$ is close to the "random" expectation $|\mathcal{E}||\mathcal{F}|\prod_{i=1}^d |\mathcal{A}_i||\mathcal{B}_i| / q^{n^2}$, with an error term that is small relative to the main term [s:004]. This generalizes point-line and point-hyperplane incidence problems in matrix rings: a hyperplane in $M_n(\mathbb{F}_q)^{d+1}$ is defined as the set of $(X_1,\dots,X_d,Y)$ satisfying $A_1X_1 + \cdots + A_dX_d + B = Y$ [s:002]. Prior work had treated only specific cases (e.g., $d=1, n=2$), and the challenge was to handle all $d \geq 1$ and $n \geq 2$ uniformly [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous results covered only restricted parameter regimes—specifically $d=1$ and $n=2$—and could not extend to general $d \geq 1, n \geq 2$ [s:002][s:003]. The core difficulty is that bounding solution counts for matrix equations over $\mathbb{F}_q$ requires controlling the second-largest eigenvalue of a digraph on $q^{(d+1)n^2}$ vertices, a task that becomes intractable without structural control on the adjacency matrix [s:010][s:016]. For the spectral method to work, one needs the digraph to be normal (so that $|\lambda_2|^2$ is an eigenvalue of $A_G A_G^t$), but verifying normality requires a detailed case analysis of when the linear system $MX = Y$ has solutions, depending on $\mathrm{rank}(M)$ and $\mathrm{rank}(Y)$ [s:017][s:018][s:019][s:020]. Without the Kronecker–Capelli theorem applied to this matrix system, one cannot determine which pairs of vertices share common neighbors, and hence cannot decompose $A_G A_G^t$ into manageable rank-conditioned components [s:021][s:022][s:023].

## 3. What Solution Worked

The authors define a sum-product digraph $G$ on vertex set $V = M_n(\mathbb{F}_q)^{d+1}$ with a directed edge from $(A_1,\dots,A_d,E)$ to $(B_1,\dots,B_d,F)$ whenever $A_1B_1 + \cdots + A_dB_d = E + F$ [s:009]. They prove $G$ is a regular digraph of in-degree and out-degree $q^{dn^2}$, and crucially, that $G$ is normal [s:016][s:023]. Normality is established by showing $N^+ = N^-$ for all vertex pairs, which reduces to counting solutions of the matrix equation $MX = Y$ where $M = (A_1 - A'_1, \dots, A_d - A'_d)$ and $Y = E - E'$, using the Kronecker–Capelli theorem and rank-based case analysis [s:018][s:019][s:020][s:021][s:022][s:023]. With normality secured, they decompose $A_G A_G^t$ into a sum of rank-conditioned adjacency matrices $F_{m,k}, H_{m,k}, E_{m,k}$, each shown to be regular with degree $\ll q^{(d+1)n^2 - (d-1)n - 1}$ [s:024][s:025][s:026][s:027]. The expander mixing lemma (Vu's version for directed graphs) then converts the spectral bound into the incidence bound [s:008][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the sum-product digraph.** Set $V = M_n(\mathbb{F}_q)^{d+1}$ with edge $(A_1,\dots,A_d,E) \to (B_1,\dots,B_d,F)$ iff $A_1B_1 + \cdots + A_dB_d = E + F$ [s:009].
2. **Verify regularity.** For any vertex, choosing $(B_1,\dots,B_d)$ freely determines $F$ uniquely, giving out-degree $= q^{dn^2}$; by symmetry, in-degree equals out-degree [s:016].
3. **Prove normality.** For two distinct vertices, count common out-neighbors via the system $MX = Y$ where $M = (A_1 - A'_1, \dots, A_d - A'_d)$, $Y = E - E'$ [s:018]. Case analysis on $\mathrm{rank}(M) = m$ and $\mathrm{rank}(Y) = k$: if $m < k$, no solution; if $\mathrm{rank}(\overline{M}) > m$, no solution; if $\mathrm{rank}(\overline{M}) = m$, solutions exist and number $q^{n(dn-m)}$ [s:019][s:020][s:021][s:022][s:023]. The same count holds for $N^-$, so $A_G$ is normal [s:023].
4. **Decompose $A_G A_G^t$.** Write $A_G A_G^t = (q^{dn^2}-1)I + J - \sum F_{m,k} - \sum H_{m,k} + (q^{n(n-m)}-1)\sum E_{m,k}$, where each $F_{m,k}, H_{m,k}, E_{m,k}$ is a rank-conditioned adjacency matrix [s:024][s:025].
5. **Bound degrees of auxiliary graphs.** Using Lemma (rank counting) and Lemma (system $MZ=C$), show each auxiliary graph is regular with degree $\ll q^{(d+1)n^2 - (d-1)n - 1}$ [s:026][s:027].
6. **Apply spectral bound.** Since $G$ is regular and connected, $J \cdot \vec{v}_2 = 0$ for eigenvectors orthogonal to $(1,\dots,1)$, giving $|\lambda_2|^2 \ll q^{(d+1)n^2 - (d-1)n - 1}$, hence $\lambda \ll q^{dn^2 - (d-1)n/2 - 1/2}$ [s:028].
7. **Invoke expander mixing lemma.** Apply Vu's lemma to bound $|e(B,C) - d|B||C|/n| \leq \lambda\sqrt{|B||C|}$, yielding the main theorem [s:008][s:004].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core relation for a tiny case: $d=1, n=1, q=5$ (so $\mathbb{F}_5$). Here $M_1(\mathbb{F}_5) = \mathbb{Z}/5\mathbb{Z}$, and the equation becomes $A_1 B_1 = E + F$ with all variables in $\{0,1,2,3,4\}$ [d:toy_check]. The digraph has $q^{(d+1)n^2} = 5^2 = 25$ vertices, each with out-degree $q^{dn^2} = 5$. We construct the adjacency matrix and verify regularity and the normality condition $N^+ = N^-$ for all vertex pairs [d:toy_check].

```python
# [d:toy_check]
import numpy as np

q = 5
d, n = 1, 1
# Vertices are pairs (A, E) in F_q x F_q, indexed as A*q + E
V_size = q**(d+1)*n**2  # = 25
deg = q**(d*n**2)       # = 5

# Build adjacency matrix
A_G = np.zeros((V_size, V_size), dtype=int)
for A in range(q):
    for E in range(q):
        u = A * q + E
        for B in range(q):
            # F = A*B - E mod q
            F = (A * B - E) % q
            v = B * q + F
            A_G[u, v] = 1

# Check regularity: every row and column sums to deg
assert np.all(A_G.sum(axis=1) == deg), "Out-degree check failed"
assert np.all(A_G.sum(axis=0) == deg), "In-degree check failed"

# Check normality: A_G @ A_G.T should equal A_G.T @ A_G
assert np.all(A_G @ A_G.T == A_G.T @ A_G), "Normality check failed"

# Verify N^+ = N^- for all pairs (common out-neighbors = common in-neighbors)
N_plus = A_G @ A_G.T
N_minus = A_G.T @ A_G
assert np.array_equal(N_plus, N_minus), "N+ != N- check failed"

# Verify total edge count = V_size * deg
assert A_G.sum() == V_size * deg, "Total edge count mismatch"

print("All checks passed for d=1, n=1, q=5.")
```

The assertion `A_G @ A_G.T == A_G.T @ A_G` confirms normality, which is the structural property enabling the spectral decomposition [s:017][s:023]. The regularity (all row/column sums equal $q^{dn^2}$) confirms the digraph is $(q^{(d+1)n^2}, q^{dn^2}, \lambda)$-regular as required by the expander mixing lemma [s:016][s:008].

## 6. Verification & Where It Breaks

The proof relies on three pillars: (1) normality of $A_G$, established via the Kronecker–Capelli case analysis on $\mathrm{rank}(M)$ vs $\mathrm{rank}(Y)$ [s:018][s:019][s:020][s:021][s:022][s:023]; (2) the degree bound on each rank-conditioned auxiliary graph $F_{m,k}, H_{m,k}, E_{m,k}$, which uses Lemma (rank counting) giving $\ll q^{nk + k(t-k)}$ for rank-$k$ matrices in $M_{n \times t}$ [s:011][s:012][s:026][s:027]; and (3) the orthogonality $J \cdot \vec{v}_2 = 0$ for non-trivial eigenvectors, which holds because $G$ is connected and regular [s:028]. The argument requires $q$ to be an odd prime power [s:002]. The bound on $\lambda$ is $Cq^{dn^2 - (d-1)n/2 - 1/2}$, and the final error term in the main theorem scales as $q^{dn^2 - (d-1)n/2 - 1/2}\sqrt{|\mathcal{E}||\mathcal{F}|\prod|\mathcal{A}_i||\mathcal{B}_i|}$ [s:004]. The method breaks down if the digraph is not normal (which would prevent reducing to $A_G A_G^t$) or if the rank-conditioned graphs fail to be regular (which would prevent eigenvalue bounding via degree estimates) [s:017][s:026].
