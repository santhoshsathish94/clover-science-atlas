---
schema_version: '2.1'
id: ARXIV-0910.2370
kind: solved_problem
title: On the hardness of the noncommutative determinant
year: 2009
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 40ba1326008412970f3668521b9e87bd1d621eec7e616afdf3f2e26edfe19c1a
one_sentence_insight: If the noncommutative determinant has small arithmetic circuits,
  then so does the permanent, which is widely believed impossible.
the_trick: Build an explicit small algebraic branching program (ABP) that acts as
  a filter, selecting exactly the n! interleaved permutations of uniform sign from
  the 2n×2n Cayley determinant. Then apply a Hadamard-product reduction that converts
  a black-box evaluator for the Cayley determinant over matrix algebras into a permanent
  evaluator, because the filtered determinant equals ±the permanent.
counterfactual: Without the Hadamard-product-to-matrix-evaluation bridge, a polynomial-time
  algorithm for the noncommutative determinant over matrix algebras would not obviously
  yield a permanent algorithm, leaving Barvinok-style approximation approaches unchallenged.
  The entire circuit-hardness reduction collapses because there is no mechanism to
  extract permanent structure from the determinant.
enabling_conditions:
- The interleaving map rho from S_n to S_{2n} guarantees all selected permutations
  share the same sign, enabling a clean Hadamard-product filter.
- An explicit ABP of size O(n^2) and width n exists that isolates exactly the n! same-sign
  monomials from the degree-2n Cayley determinant.
- The Hadamard-product theorem converts an ABP for a degree-d polynomial into matrix
  substitutions, bridging black-box determinant evaluation to permanent extraction.
problem_structure:
  objects: Noncommutative determinant and permanent polynomials over matrix algebras,
    arithmetic circuits, algebraic branching programs (ABPs), and the interleaving
    map rho from S_n to S_{2n}.
  unknown: Whether the noncommutative determinant polynomial admits polynomial-size
    noncommutative arithmetic circuits.
  constraints: Nisan's rank argument gives exponential ABP lower bounds, but circuits
    are strictly more powerful than ABPs. The interleaving map must produce uniform-sign
    permutations. The ABP filter must be explicitly constructible in polynomial size.
  objective: Prove that small circuits for the noncommutative determinant imply small
    circuits for the permanent (and hence for the commutative permanent), establishing
    circuit-level hardness.
  regime: Asymptotic regime in n for polynomial-dimensional matrix algebras; does
    not apply to constant-dimensional algebras where Barvinok's algorithm remains
    polynomial-time.
  invariants: The sign of interleaved permutations sgn(rho(pi)) is constant across
    all pi in S_n, factoring as sgn(rho(1_n)) * sgn(pi_2) with sgn(pi_2) = 1. The
    Hadamard product of the filtered Cayley determinant with the ABP filter yields
    exactly ±the permanent.
failed_attempts:
- approach: Nisan's rank argument for algebraic branching programs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Nisan's rank argument gave exponential lower bounds for noncommutative
    ABPs computing the determinant or permanent, but circuits are strictly more powerful
    than ABPs, and no explicit lower bounds were known for general noncommutative
    circuits, leaving open the possibility of polynomial-sized circuits.
  span: s:002
- approach: Chien-Sinclair extension to specific noncommutative algebras (2×2 matrix
    algebras, quaternion algebras)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Chien and Sinclair extended Nisan's ABP lower bounds to specific
    noncommutative algebras, but these results still applied only to the ABP model
    and did not rule out efficient circuit algorithms for the noncommutative determinant.
  span: s:003
- approach: Barvinok's symmetrized determinant for permanent approximation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Barvinok's symmetrized determinant was computable in polynomial time
    over constant-dimensional algebras, yet ABPs for it still required exponential
    size, demonstrating that ABP lower bounds alone could not rule out efficient circuit
    algorithms.
  span: s:009
operator_interface:
  requires:
  - A polynomial whose target monomials are identifiable by a uniform-sign or uniform-structure
    property under an explicit combinatorial map
  - An explicit ABP (or small circuit) for the filter polynomial that selects exactly
    the target monomials
  - A black-box evaluator for a higher-dimensional polynomial over a matrix algebra
    of polynomial dimension
  produces:
  - A polynomial-time reduction from evaluating a hard polynomial (permanent) to evaluating
    a structured polynomial (determinant) over matrix algebras
  - A circuit-complexity implication chain linking hardness of one polynomial to hardness
    of another
  conflicts_with:
  - Target monomials do not share a uniform sign under any explicit combinatorial
    interleaving (e.g., Moore determinant)
  - The algebra dimension is constant rather than polynomial, where Barvinok-style
    approximation already applies
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A hard polynomial is reduced to an easier polynomial over a matrix
    algebra by constructing an explicit small ABP that filters out exactly the target
    monomials (those with uniform structural sign) from the easier polynomial''s expansion,
    then applying a Hadamard-product-to-matrix-evaluation bridge to convert a black-box
    evaluator of the easier polynomial into an evaluator of the harder one.

    '
  before_state: 'A polynomial P_hard whose circuit complexity is unknown, and a polynomial
    P_easy for which a black-box evaluator over matrix algebras is available (or whose
    hardness is better understood), with P_hard''s monomials embedded as a structured
    subset of P_easy''s monomials.

    '
  obstacle: 'No direct complexity relationship is known between P_hard and P_easy;
    lower bounds for P_easy in one computational model (ABPs) do not transfer to a
    strictly more powerful model (circuits), and no algebraic bridge connects evaluations
    of P_easy to evaluations of P_hard.

    '
  transformation: '(1) Define an explicit combinatorial interleaving map from the
    symmetric group indexing P_hard into the symmetric group indexing P_easy, proving
    all image permutations share a uniform sign. (2) Construct an explicit ABP of
    polynomial size that accepts exactly the image monomials and rejects all others.
    (3) Apply the Hadamard-product reduction: convert the ABP into matrix substitutions
    so that evaluating P_easy over a matrix algebra at those substitutions and reading
    a single entry yields P_hard (up to global sign).

    '
  invariant_exploited: 'The interleaving map factors as a fixed permutation composed
    with a block-diagonal permutation of even cycle structure, guaranteeing that the
    sign of every image permutation equals the sign of the fixed permutation—thus
    the Hadamard product of P_easy with the filter collapses all sign variation into
    a single global constant, leaving exactly the unsigned sum that defines P_hard.

    '
  cost_paid: 'The reduction doubles the matrix dimension (n → 2n) and requires entries
    to be O(n²)×O(n²) matrices, so the total algebra dimension is polynomial in n
    but not constant; the ABP filter has size O(n²) and width n, which is efficient
    but not negligible.

    '
  preconditions:
  - The target monomials of P_hard must be identifiable as a subset of P_easy's monomials
    via an explicit combinatorial map with uniform structural property (e.g., sign)
  - An explicit ABP of polynomial size must exist for the filter polynomial selecting
    exactly those monomials
  - A black-box evaluator for P_easy over matrix algebras of polynomial (not constant)
    dimension must be available or hypothesized
  failure_modes:
  - The combinatorial map does not yield uniform sign across all target monomials
    (e.g., Moore determinant's cyclic ordering breaks the interleaving decomposition)
  - No small ABP exists for the required filter, making the Hadamard-product bridge
    infeasible
  - The algebra dimension is constant rather than polynomial, where existing approximation
    algorithms (Barvinok-style) already apply and the reduction is unnecessary
  - The target polynomial's monomials are not a structured subset of the source polynomial's
    monomials under any known combinatorial embedding
sources:
- id: ARXIV-0910.2370
  title: On the hardness of the noncommutative determinant
  url: https://arxiv.org/abs/0910.2370
solves:
- P-on-the-hardness-of-the-noncommutative-determinant
uses:
- hadamard_product_filtering
- interleaving_sign_uniformity
- abp_to_matrix_evaluation_bridge
breaks_obstacle:
- gap_between_abp_lower_bounds_and_circuit_upper_bounds
- determinant_to_permanent_complexity_separation
depends_on: []
combines_with:
- ARXIV-2603.02594
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 57.15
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
    exec_on: eng-17
    box: BoxE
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** If the noncommutative determinant has small arithmetic circuits, then so does the noncommutative permanent, and therefore the commutative permanent also has small commutative arithmetic circuits [s:006].
- **The Trick:** Build a small algebraic branching program that filters out exactly the $n!$ signed monomials of the $2n\times 2n$ Cayley determinant whose sign is constant, then use the Hadamard-product reduction to convert a black-box determinant evaluator over matrix algebras into a permanent evaluator [s:033][s:029].
- **Counterfactual:** Without this Hadamard-product-to-matrix-evaluation bridge, a polynomial-time algorithm for the noncommutative determinant over matrix algebras would not obviously yield a permanent algorithm, leaving Barvinok-style approximation approaches unchallenged [s:008][s:009].

## 1. What Was the Problem?
The central open question was whether the noncommutative determinant polynomial admits small noncommutative arithmetic circuits [s:004]. Nisan had already shown exponential lower bounds for noncommutative algebraic branching programs computing the determinant or permanent [s:002], and Chien–Sinclair extended these to specific noncommutative algebras like $2\times 2$ matrix algebras and quaternion algebras [s:003]. However, Nisan also showed an exponential separation between formulas and circuits, so it remained possible that the noncommutative determinant has polynomial-sized circuits [s:004]. A second motivation came from approximation algorithms: Barvinok's symmetrized determinant and the Clifford-algebra approach of Chien–Rasmussen–Sinclair both aimed at randomized approximation of the permanent via noncommutative determinants [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was the gap between lower bounds for branching programs and the circuit model [s:004]. Nisan's rank argument gave exponential ABP lower bounds, but circuits are strictly more powerful, and no explicit lower bounds were known for general noncommutative circuits [s:004]. For the permanent, a small noncommutative circuit would imply a small commutative circuit, which is widely believed impossible [s:006]. For the determinant, no such implication was established—meaning a polynomial-time algorithm for the noncommutative determinant over matrix algebras could still exist even if ABPs are exponentially large [s:009]. Barvinok's symmetrized determinant was computable in polynomial time over constant-dimensional algebras, yet ABPs for it still required exponential size [s:009], showing that ABP lower bounds alone could not rule out efficient algorithms.

## 3. What Solution Worked
The authors proved two key results [s:006][s:007]. First, they showed a circuit-complexity reduction: if the noncommutative determinant has small circuits, then so does the noncommutative permanent, and hence the commutative permanent has small commutative circuits [s:006]. Second, they showed an algorithmic reduction: computing the $n\times n$ permanent over a field $\field$ reduces in polynomial time to computing the $2n\times 2n$ Cayley determinant whose entries are $O(n^2)\times O(n^2)$ matrices over $\field$ [s:001]. The engine behind both reductions is a Hadamard-product theorem: given a black-box evaluator for a polynomial $f$ over $S\times S$ matrices and an explicit ABP for a degree-$d$ polynomial $g$, one can compute $f\circ g$ at scalar points in polynomial time [s:029]. The ABP filter $F$ selects exactly the $n!$ interleaved permutations of uniform sign from the $2n$-variable Cayley determinant, turning it into the permanent via Hadamard product [s:040][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the interleaving map.** For each $\pi\in S_n$, construct $\rho(\pi)\in S_{2n}$ by interleaving $\pi(i)$ and $n+\pi(i)$ at odd and even positions [s:035].
2. **Prove uniform sign.** Show $\sgn(\rho(\pi))=\sgn(\rho(1_n))$ for all $\pi$, by factoring $\rho(\pi)=\rho(1_n)\pi_2$ where $\sgn(\pi_2)=1$ [s:037].
3. **Build the ABP filter.** Construct an ABP $P$ of size $O(n^2)$ and width $n$ that outputs $1$ on monomials $m_{\rho(\pi)}$ and $0$ on all other degree-$2n$ monomials [s:040]. The ABP is a finite automaton with $2n+1$ layers: single nodes at even levels, $n$ nodes at odd levels, with edges labeled by variables $x_{i,j}$ or $x_{i,n+j}$ [s:042].
4. **Apply the Hadamard-product reduction.** Use Theorem~\ref{thm_gen_redn}: convert the ABP $P$ into matrices $A_1,\ldots,A_{2n}\in M_S(\field)$ such that evaluating the Cayley determinant at $(A_1x_1,\ldots,A_{2n}x_{2n})$ and reading entry $(1,S)$ yields $\cdet_{2n}\circ F$ [s:025][s:026].
5. **Extract the permanent.** Since $F$ filters exactly the $n!$ same-sign monomials, $\cdet_{2n}\circ F$ equals $\pm\cperm_n$ (up to a global sign), giving a polynomial-time permanent algorithm from a determinant evaluator [s:033][s:036].

## 5. Concrete Walkthrough / Core Equation
Let $n=2$. We verify the interleaving map and the ABP filter on a $4\times 4$ Cayley determinant. For $n=2$, $S_2=\{(1,2),(2,1)\}$. The interleaving $\rho$ maps $\pi=(1,2)$ to $(1,3,2,4)$ and $\pi=(2,1)$ to $(3,1,4,2)$. Both should have the same sign. The ABP filter $F$ should accept exactly monomials $x_{1,1}x_{2,3}x_{3,2}x_{4,4}$ and $x_{1,3}x_{2,1}x_{3,4}x_{4,2}$, and the Hadamard product of $\cdet_4$ with $F$ should yield $\pm\cperm_2$ embedded in the $4\times 4$ setting. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
from itertools import permutations

def sign_of(perm):
    """Compute sign of a permutation given as a tuple."""
    n = len(perm)
    visited = [False]*n
    s = 1
    for i in range(n):
        if not visited[i]:
            cycle_len = 0
            j = i
            while not visited[j]:
                visited[j] = True
                j = perm[j]
                cycle_len += 1
            if cycle_len % 2 == 0:
                s *= -1
    return s

def interleave(pi, n):
    """Interleaving map rho(pi) from S_n to S_{2n}."""
    # pi is 0-indexed tuple of length n
    result = []
    for i in range(2*n):
        if i % 2 == 0:  # odd position (1-indexed)
            result.append(pi[(i)//2])
        else:  # even position (1-indexed)
            result.append(n + pi[(i)//2])
    return tuple(result)

n = 2
# Check that all interleaved permutations have the same sign
signs = set()
for pi in permutations(range(n)):
    rho_pi = interleave(pi, n)
    signs.add(sign_of(rho_pi))
assert len(signs) == 1, f"Signs not uniform: {signs}"

# Verify the Hadamard product of cdet_4 with the filter yields ±cperm_2
# cdet_4: sum over sigma in S_4 of sgn(sigma) * x_{1,sigma(1)}...x_{4,sigma(4)}
# Filter F accepts monomials m_{rho(pi)} for pi in S_2
# So cdet_4 o F = sum_{pi in S_2} sgn(rho(pi)) * m_{rho(pi)}
# = sgn(rho(id)) * sum_{pi in S_2} m_{rho(pi)}
# The sum of monomials is exactly cperm_2 embedded in 4 variables

# Build cdet_4 coefficient dict
cdet_coeffs = {}
for sigma in permutations(range(4)):
    mono = tuple(sigma)
    cdet_coeffs[mono] = sign_of(sigma)

# Build filter: accepted monomials are rho(pi) for pi in S_2
accepted = set()
for pi in permutations(range(n)):
    accepted.add(interleave(pi, n))

# Hadamard product
hadamard = {m: c for m, c in cdet_coeffs.items() if m in accepted}

# Expected: sgn(rho(id)) * sum of monomials for each rho(pi)
sgn_rho_id = sign_of(interleave((0,1), n))
expected = {}
for pi in permutations(range(n)):
    mono = interleave(pi, n)
    expected[mono] = sgn_rho_id  # all same sign

assert hadamard == expected, f"Mismatch: {hadamard} vs {expected}"
print("All checks passed.")
```

## 6. Verification & Where It Breaks
The reduction critically depends on the ABP filter $F$ being **explicit and efficiently constructible** [s:040]. If no small ABP existed to isolate the $n!$ same-sign monomials, the Hadamard-product bridge would fail. The construction works because the interleaving map $\rho$ guarantees uniform sign via the factorization $\rho(\pi)=\rho(1_n)\pi_2$ with $\sgn(\pi_2)=1$ [s:037]. The reduction breaks down if one tries to apply it to the Moore determinant instead of the Cayley determinant, because the Moore determinant's monomial ordering follows cyclic permutation structure [s:014], which does not admit the same clean interleaving decomposition. Furthermore, the result shows hardness only for determinant evaluation over **polynomial-dimensional** matrix algebras; Barvinok's polynomial-time algorithm for constant-dimensional algebras remains unaffected [s:009][s:016]. The reduction also does not rule out polynomial-time algorithms for the noncommutative determinant over fixed small algebras, since a circuit lower bound would not imply algorithmic hardness in that regime [s:009].
