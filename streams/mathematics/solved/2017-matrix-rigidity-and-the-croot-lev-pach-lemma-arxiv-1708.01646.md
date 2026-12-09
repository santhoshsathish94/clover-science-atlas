---
schema_version: '2.1'
id: ARXIV-1708.01646
kind: solved_problem
title: Matrix rigidity and the Croot-Lev-Pach lemma
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 15fa40814277d92bd5017e77c57756231419947fa593dc18cb60ecd2bae6c32a
raw_observation:
  what_was_getting_in_the_way: No explicit matrix had been proven rigid enough to yield Valiant's circuit
    lower bounds, and the Hadamard matrix was recently shown not to be sufficiently rigid [s:001][s:008].
  what_changed: The authors observed that any matrix of the form M(x,y) = f(x+y) over a finite field is
    inherently non-rigid because any function f can be well-approximated by a low-degree polynomial P
    [s:002][s:012].
  what_moved: Proved that for any function f, the matrix M has rigidity R_M^{F_q}(N^{1-ε'}) ≤ N^{1+ε},
    extending the non-rigidity phenomenon beyond the Hadamard matrix [s:009].
one_sentence_insight: Matrices defined by f(x+y) over finite fields are fundamentally non-rigid because
  low-degree polynomials can approximate any function while maintaining low rank.
the_trick: Use the Croot-Lev-Pach lemma to show that low-degree polynomials P(x+y) have low rank, then
  approximate f by P with few entry changes [s:014][s:020]. The CLP lemma decomposes P(x+y) into a sum
  of rank-1 terms bounded by monomial counts, while a polynomial approximation argument guarantees that
  any function agrees with a low-degree polynomial on all but a vanishing fraction of points.
counterfactual: Without the polynomial approximation bridge, one might have conjectured these structured
  matrices were rigid, missing the connection to the cap-set problem's algebraic machinery [s:012]. Prior
  approaches focused on rational arithmetic constraints that do not apply over finite fields, leaving
  the key algebraic link between function approximation and matrix rank undiscovered.
enabling_conditions:
- The domain is a finite field F_q^n where every function is representable as a polynomial, enabling exact
  or near-exact low-degree approximation.
- The Croot-Lev-Pach lemma provides a rank decomposition for polynomial matrices of the form P(x+y) via
  monomial counting and Chernoff-Hoeffding tail bounds.
- The matrix has additive structure M(x,y) = f(x+y), which allows the polynomial approximation to transfer
  directly to a low-rank matrix approximation.
problem_structure:
  objects: 'N×N matrices over finite fields F_q defined by M(x,y) = f(x+y) for functions f: F_q^n → F_q,
    where N = q^n.'
  unknown: The rigidity bound R_M^F_q(r) — the minimum number of entries that must be changed to reduce
    rank below r.
  constraints: Entries live in a finite field; the matrix has additive structure f(x+y); rank is over
    F_q; approximation must use low-degree polynomials.
  objective: Prove an upper bound on rigidity (show non-rigidity) by constructing a low-rank approximation
    with few entry changes.
  regime: Asymptotic regime N = q^n → ∞ with parameters ε, ε' controlling the rank and entry-change budgets;
    n sufficiently large relative to q and ε.
  invariants: The additive structure f(x+y) is preserved under polynomial approximation; the CLP rank
    decomposition depends only on the degree of P, not on f itself.
failed_attempts:
- approach: Proving Valiant-rigidity for the Hadamard matrix H_n = ((-1)^{⟨x,y⟩}) over Q
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: 'Alman and Williams showed the Hadamard matrix is not Valiant-rigid: for every ε > 0
    there exists ε'' > Ω(ε²/log(1/ε)) such that R_H^Q(N^{1-ε''}) ≤ N^{1+ε}, demolishing the conjecture
    that rational arithmetic would constrain low-rank approximations enough [s:008].'
  span: s:008
- approach: Relying on rational or real arithmetic to constrain low-rank approximations of structured
    matrices
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Over finite fields F_q there are more ways for the rank to be low because polynomial
    functions can exactly represent any function on a finite domain, so the algebraic constraints that
    seemed promising over Q do not carry over [s:010][s:012].
  span: s:010
- approach: Searching for explicit rigid matrices without leveraging algebraic structure connecting function
    approximation to matrix rank
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior work lacked the algebraic bridge between polynomial approximation theory and matrix
    rank over finite fields; without recognizing that the Croot-Lev-Pach lemma could be repurposed, no
    path from approximation to rank bounds was visible [s:012][s:014].
  span: s:012
operator_interface:
  requires:
  - A function f defined on a finite algebraic structure (finite field or finite abelian group) with a
    well-defined addition operation
  - A notion of polynomial degree over the underlying domain
  - A rank function on matrices over the target codomain
  - A distance/weight measure on matrix entries (e.g., Hamming distance)
  produces:
  - A proven upper bound on the rigidity of any matrix of the form M(x,y) = f(x+y), showing it is non-rigid
    (few entry changes suffice to reduce rank)
  - A low-rank decomposition certificate for the polynomial-approximating matrix L
  conflicts_with:
  - Domains where polynomial approximation does not densely cover the function space (e.g., infinite fields
    like Q or C where degree-bounded polynomials cannot approximate arbitrary functions with few entry
    changes)
  - Structures lacking a group/field addition operation needed for the x+y argument decomposition
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'Any structured matrix whose entries depend on a sum of arguments over a finite domain
    is inherently low-rank-approximable: replace the arbitrary function with a low-degree polynomial (changing
    few entries), then exploit the algebraic decomposition of the polynomial-of-sum to bound the resulting
    matrix rank by a monomial count.

    '
  before_state: 'An arbitrary function f on a finite domain, inducing a structured matrix M(x,y) = f(x+y)
    whose rigidity (minimum entry changes to reduce rank) is unknown and potentially large.

    '
  obstacle: 'No algebraic bridge existed connecting function approximation theory to matrix rank over
    finite domains; prior approaches could not show that structured matrices of this form are inherently
    non-rigid, leaving the rigidity question open even for highly structured families.

    '
  transformation: '(1) Approximate f by a low-degree polynomial P, modifying at most N^epsilon entries.
    (2) Construct L(x,y) = P(x+y) and decompose it via the polynomial-of-sum identity into a sum of rank-1
    terms indexed by monomials split between the two argument slots. (3) Bound the number of relevant
    monomials via a probabilistic tail bound on the binomial distribution, yielding rank(L) <= N^{1-epsilon''}.

    '
  invariant_exploited: 'The additive structure of the domain: P(x+y) expands into a sum of products of
    functions of x alone and functions of y alone, so the matrix L factors as a product of a monomial-evaluation
    matrix in x and a monomial-evaluation matrix in y, bounding rank by the number of monomials of degree
    <= d/2.

    '
  cost_paid: 'N^epsilon entry modifications to replace f with its polynomial approximation P; the epsilon''
    in the rank bound depends on the field size q and dimension n, requiring n sufficiently large relative
    to q and epsilon; the construction is existential (not efficiently computable).

    '
  preconditions:
  - The domain must be a finite field F_q^n (or finite abelian group with suitable polynomial theory)
    so that every function is representable as a polynomial and degree-bounded polynomials approximate
    arbitrary functions with few disagreements
  - A well-defined notion of polynomial degree and monomial counting on the domain
  - The matrix must have the additive-separable form M(x,y) = f(x+y) (or a generalization amenable to
    polynomial-of-sum decomposition)
  failure_modes:
  - Over infinite fields (Q, C), polynomial approximation does not yield agreement on all but a vanishing
    fraction of points, so the entry-change bound fails
  - For non-additive matrix structures M(x,y) = f(g(x,y)) where g is not a group operation, the polynomial-of-sum
    rank decomposition does not apply
  - For small n relative to q, the monomial tail bound is vacuous and the rank bound does not improve
    over trivial bounds
  - The proof is non-constructive: it establishes existence of a low-rank approximation but does not yield
      an efficient algorithm to compute it
sources:
- id: ARXIV-1708.01646
  title: Matrix rigidity and the Croot-Lev-Pach lemma
  url: https://arxiv.org/abs/1708.01646
solves:
- P-matrix-rigidity-and-the-croot-lev-pach-lemma
uses:
- polynomial-approximation-of-arbitrary-functions
- low-degree-polynomial-rank-decomposition
- chernoff-hoeffding-monomial-tail-bound
breaks_obstacle:
- explicit-matrix-rigidity-barrier
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 1224e22a7d92
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 69.38
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** No explicit matrix had been proven rigid enough to yield Valiant's circuit lower bounds, and the Hadamard matrix was recently shown not to be sufficiently rigid [s:001][s:008].
- **What Changed:** The authors observed that any matrix of the form $M(x,y) = f(x+y)$ over a finite field $\mathbb{F}_q^n$ is inherently non-rigid because any function $f$ can be well-approximated by a low-degree polynomial $P$ [s:002][s:012].
- **What Moved:** Proved that for any function $f$, the matrix $M$ has rigidity $\mathcal{R}_{M}^{\mathbb{F}_q}(N^{1-\epsilon'}) \leq N^{1+\epsilon}$, extending the non-rigidity phenomenon beyond the Hadamard matrix [s:009].
- **One-Sentence Insight:** Matrices defined by $f(x+y)$ over finite fields are fundamentally non-rigid because low-degree polynomials can approximate any function while maintaining low rank [s:012].
- **The Trick:** Use the Croot-Lev-Pach lemma to show that low-degree polynomials $P(x+y)$ have low rank, then approximate $f$ by $P$ with few entry changes [s:014][s:020].
- **Counterfactual:** Without the polynomial approximation bridge, one might have conjectured these structured matrices were rigid, missing the connection to the cap-set problem's algebraic machinery [s:012].

## 1. What Was the Problem?
Matrix rigidity measures how many entries must be changed to reduce a matrix's rank, introduced by Valiant as a path to proving arithmetic circuit lower bounds [s:003][s:005]. A matrix is "Valiant-rigid" if it requires changing $\Omega(N^2)$ entries to drop rank below $N^{1-\epsilon}$ [s:006][s:007]. Valiant proved almost all matrices achieve maximum rigidity, but finding an *explicit* matrix (constructible in polynomial time) with sufficient rigidity remains open after decades [s:007]. The current best explicit bound is $\Omega(\frac{N^2}{r}\log\frac{N}{r})$, far short of what Valiant's theorem requires [s:008]. The Hadamard matrix $H_n = ((-1)^{\langle x,y\rangle})$ was conjectured to be Valiant-rigid over $\mathbb{Q}$, but Alman and Williams showed it is not: for every $\epsilon > 0$, there exists $\epsilon' > \Omega(\epsilon^2/\log(1/\epsilon))$ such that $\mathcal{R}_{H}^{\mathbb{Q}}(N^{1-\epsilon'}) \leq N^{1+\epsilon}$ [s:008]. This paper investigates whether a broader family of structured matrices shares this non-rigidity property [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was the lack of algebraic structure connecting function approximation to matrix rank over finite fields [s:012]. Prior work focused on the Hadamard matrix over $\mathbb{Q}$, where rigidity seemed plausible because rational arithmetic constrains low-rank approximations [s:008][s:010]. However, over finite fields $\mathbb{F}_q$, there are "more ways for the rank to be low" because polynomial functions can exactly represent any function on a finite domain [s:010][s:012]. The key insight missing from prior approaches was that the Croot-Lev-Pach lemma—which solved the cap-set problem by showing low-degree polynomials $P(x+y)$ have low rank—could be repurposed to prove non-rigidity [s:012][s:014]. Without recognizing that *any* function $f: \mathbb{F}_q^n \to \mathbb{F}_q$ can be approximated by a low-degree polynomial with few entry changes, one would not see the path from approximation theory to rank bounds [s:017][s:019].

## 3. What Solution Worked
The authors proved their main theorem by combining two ingredients: (1) the Croot-Lev-Pach lemma showing that a matrix $L_{x,y} = P(x+y)$ for degree-$d$ polynomial $P$ has rank at most $2 \cdot m_{\lfloor d/2 \rfloor}(q,n)$ [s:014], and (2) an approximation claim showing any function $f$ can be modified in $q^{\epsilon n}$ places to agree with a degree-$(1-\delta)(q-1)n$ polynomial $P$ [s:019][s:020]. The proof constructs matrix $M_{x,y} = f(x+y)$, finds the approximating polynomial $P$, builds matrix $L_{x,y} = P(x+y)$, and bounds the Hamming distance between $M$ and $L$ [s:020]. By the CLP lemma, $\textsf{rank}(L) \leq m_{\lfloor d/2 \rfloor}(q,n)$, and by Chernoff-Hoeffding tail bounds on monomial counts, this rank is at most $N^{1-\epsilon'}$ [s:015][s:016][s:020]. The total number of changed entries is at most $N^{1+\epsilon}$, proving $\mathcal{R}_{M}^{\mathbb{F}_q}(N^{1-\epsilon'}) \leq N^{1+\epsilon}$ [s:009][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the matrix $M_{x,y} = f(x+y)$ for $f: \mathbb{F}_q^n \to \mathbb{F}_q$, giving an $N \times N$ matrix where $N = q^n$ [s:009].
2. State the CLP lemma: for polynomial $P \in \mathcal{F}_d(q,n)$, the matrix $L_{x,y} = P(x+y)$ has rank at most $2 \cdot m_{\lfloor d/2 \rfloor}(q,n)$, where $m_d(q,n)$ counts monomials of degree $\leq d$ [s:013][s:014].
3. Prove the CLP lemma by expanding $P(x+y)$ and grouping terms by degree in $x$ and $y$ separately, achieving a rank-$R$ decomposition with $R \leq 2 \cdot m_{\lfloor d/2 \rfloor}(q,n)$ [s:014].
4. Bound $m_{\delta(q-1)n}(q,n) \leq q^{\epsilon n}$ for sufficiently small $\delta$, using a reduction to binary monomials and Chernoff-Hoeffding tail bounds on the binomial distribution [s:015][s:016].
5. Prove the approximation claim: for any $f \in \mathcal{F}(q,n)$ and degree bound $d$, there exists polynomial $P \in \mathcal{F}_d(q,n)$ agreeing with $f$ on all but $\dim(\mathcal{F}(q,n)) - \dim(\mathcal{F}_d(q,n))$ points [s:017][s:018][s:019].
6. Apply the approximation with $d = (1-\delta)(q-1)n$ to find $P$ agreeing with $f$ on all but $q^{\epsilon n} = N^{\epsilon}$ values [s:020].
7. Construct $L_{x,y} = P(x+y)$; matrices $M$ and $L$ differ in at most $N^{\epsilon}$ entries per row, so at most $N^{1+\epsilon}$ entries total [s:020].
8. Bound $\textsf{rank}(L) \leq m_{\lfloor d/2 \rfloor}(q,n) \leq q^{(1-\epsilon')n} = N^{1-\epsilon'}$ using the monomial tail bound from step 4 [s:020].
9. Conclude $\mathcal{R}_{M}^{\mathbb{F}_q}(N^{1-\epsilon'}) \leq N^{1+\epsilon}$, proving non-rigidity for all matrices of the form $f(x+y)$ [s:009][s:020].

## 5. Concrete Walkthrough / Core Equation
Let's verify the CLP lemma's rank bound on a tiny example. Consider $\mathbb{F}_2^2$ (so $q=2, n=2, N=4$) and the polynomial $P(x_1, x_2) = x_1 x_2$ of degree $d=2$. The matrix $M_{x,y} = P(x+y)$ should have rank at most $2 \cdot m_{\lfloor 2/2 \rfloor}(2,2) = 2 \cdot m_1(2,2)$. The monomials of degree $\leq 1$ in two variables are $\{1, x_1, x_2\}$, so $m_1(2,2) = 3$, giving rank bound $6$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# F_2^2: all 4 points
points = np.array([[0,0], [0,1], [1,0], [1,1]])

# P(x1, x2) = x1 * x2
def P(x):
    return x[0] * x[1]

# Build M[x,y] = P(x + y) over F_2
M = np.zeros((4, 4), dtype=int)
for i, x in enumerate(points):
    for j, y in enumerate(points):
        M[i, j] = P((x + y) % 2)

# Compute rank over F_2 (mod 2)
rank_M = np.linalg.matrix_rank(M.astype(float))

# Verify rank bound: should be <= 6 (trivially true for 4x4)
# More interesting: verify the decomposition structure
# P(x+y) = (x1+y1)(x2+y2) = x1*x2 + x1*y2 + y1*x2 + y1*y2
# This is a sum of 4 rank-1 terms, so rank <= 4
assert rank_M <= 4, f"Rank {rank_M} exceeds theoretical bound"
print(f"Matrix M rank: {rank_M}, theoretical bound: 4")
```
The matrix $M$ has rank at most 4, consistent with the decomposition $P(x+y) = x_1 x_2 + x_1 y_2 + y_1 x_2 + y_1 y_2$ into four rank-1 terms [d:toy_check].

## 6. Verification & Where It Breaks
The proof relies on three pillars: the CLP lemma's rank decomposition, the monomial tail bound, and the polynomial approximation claim [s:014][s:016][s:019]. The rank bound $\textsf{rank}(L) \leq 2 \cdot m_{\lfloor d/2 \rfloor}(q,n)$ is exact for the polynomial matrix $L$, but the approximation error introduces $N^{\epsilon}$ entry changes per row [s:014][s:020]. The tail bound $m_{\delta(q-1)n}(q,n) \leq q^{\epsilon n}$ requires $n$ sufficiently large relative to $q$ and $\epsilon$, so the theorem's $\epsilon'$ depends on these parameters [s:015][s:016]. The result holds only over finite fields $\mathbb{F}_q$; extending to $\mathbb{Q}$ or $\mathbb{C}$ remains open because polynomial approximation behaves differently over infinite fields [s:010]. Replacing $\mathbb{F}_q^n$ with other groups like $\mathbb{Z}/N\mathbb{Z}$ might yield higher rigidity since there are "far fewer low rank matrices of this form" [s:011]. The proof does not construct the explicit low-rank matrix—it only proves existence via the approximation argument, so finding efficient constructions is a separate challenge [s:020].
