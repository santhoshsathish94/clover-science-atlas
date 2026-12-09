---
schema_version: '2.1'
id: ARXIV-2510.18414
kind: solved_problem
title: 'Upper Bounds for Digitwise Generating Functions of Powers of Two: A Problem
  and a Matrix Representation'
year: 2025
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 95d7172f8b63a1aa29bf5ed6edb7652d2b86e98e3525351a30c81824f883e28e
one_sentence_insight: The weighted digit-sum over all last-n-digit patterns of powers
  of two equals a product of sparse transition matrices, reducing an asymptotic combinatorial
  problem to linear-algebraic norm bounds.
the_trick: 'A recursion peels off one digit at a time: the weighted residue-count
  vector v^{m} satisfies v^{m} = v^{m-1} M_m, where M_m encodes the modular map t
  ≡ 10i + j (mod 2^m) weighted by h(j). A boundary vector b captures the four valid
  last-digit choices {2,4,6,8} via the compatibility congruence 10r + δ ≡ 0 (mod 2^n),
  and the full generating function collapses to a single matrix product M_1 M_2 ⋯
  M_{n-1} b.'
counterfactual: Without the matrix decomposition, one must reason directly about the
  combinatorial structure of Ω_n—a set of size 4·5^{n-1} constrained by a modular
  congruence—and no clean norm-based upper bound on the generating function Ψ_n(h)
  is accessible. The only available bound remains the weaker 1-norm bound log(max{E,O}/5),
  which is strictly suboptimal whenever E ≠ O.
enabling_conditions:
- 2 is a primitive root modulo 5^n, giving |Ω_n| = 4·5^{n-1} and a clean modular structure.
- Each column of M_m sums to E (even columns) or O (odd columns), enabling submultiplicativity-based
  norm bounds.
- The compatibility congruence 10r + δ ≡ 0 (mod 2^{m+1}) has exactly four solutions,
  yielding a well-defined boundary vector.
problem_structure:
  objects: 'Ω_n: the set of all n-digit decimal sequences that appear as the last
    n digits of some power of two, with cardinality 4·5^{n-1}. Sparse transition matrices
    M_m ∈ ℂ^{2^{m-1}×2^m} encoding digit-to-residue-class maps mod 2^m. Boundary vectors
    b^{m,[h]} capturing valid last-digit choices.'
  unknown: The tightest asymptotic upper bound on the normalized log generating function
    Ψ_n(h) = (1/n) log((1/|Ω_n|) Σ_{ω∈Ω_n} ∏ h(ω_j)) as n → ∞, for arbitrary nonnegative
    weight function h.
  constraints: Elements of Ω_n satisfy D_n(ω) ≡ 0 (mod 2^n) and are coprime to 5.
    The first digit ω_1 must be in {2,4,6,8}. Column sums of M_m are constrained to
    E (even-indexed columns) or O (odd-indexed columns).
  objective: Prove or disprove that limsup_{n→∞} Ψ_n(h) ≤ log((1/10) Σ_{j=0}^{9} h(j))
    for every nonnegative h, i.e., the uniform-digit average is the tightest envelope.
  regime: Asymptotic regime n → ∞, where digit patterns of powers of two modulo 10^n
    are studied. The problem is number-theoretic with a combinatorial flavor, operating
    at the interface of modular arithmetic and large-deviation-type statistics.
  invariants: '|Ω_n| = 4·5^{n-1} for all n ≥ 1. Each column of M_m sums to E or O
    depending on column parity. When E = O, the vector v^m is uniform with all entries
    5^m, making Ψ_n(h) = log(E/5) exactly.'
failed_attempts:
- approach: Harmonic-analytic and exponential-sum methods (Stolarsky, Stewart, Mauduit–Rivat,
    Lagarias)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These analytic tools study statistical properties of digits but do
    not provide a clean algebraic framework for bounding weighted generating functions
    over Ω_n, and they do not naturally decompose the problem digit-by-digit in a
    way that exposes a recursive structure amenable to norm-based bounds.
  span: s:002
- approach: Direct combinatorial enumeration of Ω_n
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Ω_n is defined by a modular constraint combined with a coprimality-to-5
    condition, making direct combinatorial enumeration intractable for asymptotic
    analysis of the generating function.
  span: s:003
- approach: 1-norm bound via submultiplicativity alone
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The only proven upper bound available was limsup Ψ_n(h) ≤ log(max{E,O}/5),
    which is strictly weaker than the conjectured uniform bound log((1/10)Σ h(j))
    whenever E ≠ O, leaving a significant gap when h concentrates weight on even or
    odd digits.
  span: s:026
operator_interface:
  requires:
  - A target set defined by a modular congruence whose modulus grows with sequence
    length
  - A weight function on a finite alphabet that factors as a per-position product
  - A recursive residue-lifting relation connecting modulus 2^m to modulus 2^(m+1)
    via an affine map
  - A finite set of valid boundary conditions (first-digit constraints) computable
    in closed form
  produces:
  - An exact matrix-product representation of the weighted generating function over
    the constrained set
  - A submultiplicativity-based upper bound on the normalized log generating function
  - A closed-form evaluation when column-sum parity is uniform (E equals O)
  conflicts_with:
  - When the modular constraint does not admit a clean digit-by-digit peeling recursion
    (e.g., non-power-of-two modulus with irregular lifting)
  - When the weight function does not factor as a per-position product (e.g., pairwise
    or long-range interactions between digits)
  - When the boundary condition set is not finite or not computable in closed form
    from the residue structure
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A globally constrained weighted sum over a combinatorially large
    set is decomposed into a product of sparse transition matrices by peeling one
    coordinate at a time via a recursive residue-lifting relation, reducing asymptotic
    analysis to norm bounds on the matrix product.

    '
  before_state: 'A weighted generating function over a set of length-n sequences constrained
    by a growing-modulus congruence, where the set size grows exponentially and direct
    enumeration or harmonic-analytic methods do not expose a recursive structure amenable
    to norm-based bounds.

    '
  obstacle: 'The constrained set is defined by a global modular condition that couples
    all positions simultaneously, making it impossible to factor the weighted sum
    into independent per-position contributions or to apply standard large-deviation
    or exponential-sum techniques that require product structure.

    '
  transformation: 'Define a family of sparse transition matrices M_m indexed by modulus
    level m, where each entry encodes the weighted count of alphabet symbols mapping
    residue class i at level m-1 to residue class t at level m under an affine lifting
    map. Define a boundary vector capturing the finitely many valid initial conditions.
    Express the full weighted sum as a left-to-right matrix product M_1 M_2 ... M_{n-1}
    b, then apply submultiplicativity of the operator norm to obtain an upper bound,
    or exploit uniform column-sum structure to obtain an exact closed form.

    '
  invariant_exploited: 'The affine lifting relation t ≡ a·i + j (mod 2^m) is compatible
    with a digit-by-digit peeling recursion, and the column sums of each transition
    matrix depend only on the parity class of the target residue, yielding a uniform
    column-sum invariant that collapses the matrix product to a scalar power when
    the parity-class weights are equal.

    '
  cost_paid: 'Matrix dimension grows exponentially with recursion depth (2^(m-1) ×
    2^m at level m), so the representation is exact but not computationally efficient
    for large m; the submultiplicativity bound is tight only when the column-sum invariant
    is uniform, leaving a gap in the general case.

    '
  preconditions:
  - The modulus at level m must divide the modulus at level m+1 (nested modulus chain)
  - The lifting map from level m-1 to level m must be affine in the residue index
  - The alphabet of per-position symbols must be finite and fixed across all positions
  - The boundary condition set (valid first-symbol choices) must be finite and determined
    by a closed-form congruence
  failure_modes:
  - If the modulus chain is not nested (e.g., modulus alternates between incommensurate
    bases), the peeling recursion does not close and no matrix product representation
    exists
  - If the weight function introduces long-range correlations between positions, the
    per-position factorization of the product weight fails and the matrix entries
    no longer capture the full weight
  - When the column-sum invariant is non-uniform (E ≠ O), the submultiplicativity
    bound is strictly weaker than the conjectured tight bound, and no further reduction
    is available from this representation alone
sources:
- id: ARXIV-2510.18414
  title: 'Upper Bounds for Digitwise Generating Functions of Powers of Two: A Problem
    and a Matrix Representation'
  url: https://arxiv.org/abs/2510.18414
solves:
- P-upper-bounds-for-digitwise-generating-functions-of-power
uses:
- modular-residue-class-decomposition
- digit-peeling-recursion
- sparse-matrix-product-factoring
- submultiplicativity-norm-bound
breaks_obstacle:
- combinatorial-enumeration-intractability
- non-decomposable-global-constraint
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 59.27
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The weighted sum over all digit sequences in $\Omega_n$ (the set of last-$n$-digit patterns of powers of two) can be expressed exactly as a product of sparse matrices $M_1^{[h]} M_2^{[h]} \cdots M_{n-1}^{[h]} b^{n-1,[h]}$, reducing an asymptotic digit-distribution problem to linear-algebraic norm bounds [s:020].
- **The Trick:** The key construction is a recursion that peels off one digit at a time: the weighted residue-count vector $v^{m,[h]}$ satisfies $v^{m,[h]} = v^{m-1,[h]} M_m^{[h]}$, where $M_m^{[h]}$ encodes the modular relation $D_m(x) \equiv 10\,D_{m-1}(x') + j \pmod{2^m}$, and the boundary vector $b^{n-1,[h]}$ captures the four valid last-digit choices $\{2,4,6,8\}$ via the compatibility congruence $10r_i + \delta_i \equiv 0 \pmod{2^n}$ [s:018][s:013].
- **Counterfactual:** Without this matrix decomposition, one would have to reason directly about the combinatorial structure of $\Omega_n$—a set of size $4\cdot 5^{n-1}$ whose elements are constrained by a modular congruence—and no clean norm-based upper bound on the generating function $\Psi_n(h)$ would be accessible [s:003][s:004].

## 1. What Was the Problem?

The problem asks for the best possible asymptotic upper bound on the normalized log generating function $\Psi_n(h)$, defined as $\frac{1}{n}\log\bigl(\frac{1}{|\Omega_n|}\sum_{\omega\in\Omega_n}\prod_{j=1}^n h(\omega_j)\bigr)$, where $\Omega_n$ is the set of all $n$-digit sequences that appear as the last $n$ decimal digits of some power of two, and $h:\{0,1,\dots,9\}\to[0,\infty)$ is a nonnegative weight function not identically zero [s:003]. The set $\Omega_n$ has exactly $4\cdot 5^{n-1}$ elements, since the multiplicative order of $2$ modulo $5^n$ equals $4\cdot 5^{n-1}$ [s:007]. The quantity $\Psi_n(h)$ has a structure similar to large deviations theory and measures weighted statistics of digits of $2^n$ [s:003]. The central open question—Problem 1—is whether $\limsup_{n\to\infty}\Psi_n(h) \le \log\bigl(\frac{1}{10}\sum_{j=0}^{9}h(j)\bigr)$ holds for every nonnegative $h$, which would mean the uniform-digit average is the tightest possible envelope [s:032].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on digit structures of powers of two has used harmonic-analytic methods, exponential sums, and digit-distribution techniques (Stolarsky, Stewart, Mauduit–Rivat, Lagarias) [s:002]. These approaches study statistical properties of digits but do not provide a clean algebraic framework for bounding weighted generating functions over $\Omega_n$. The difficulty is that $\Omega_n$ is defined by a modular constraint ($D_n(\omega) \equiv 0 \pmod{2^n}$) combined with a coprimality-to-5 condition, making direct combinatorial enumeration intractable for asymptotic analysis [s:003]. The existing analytic tools do not naturally decompose the problem digit-by-digit in a way that exposes a recursive structure amenable to norm-based bounds. Without such a decomposition, the only proven upper bound available was the 1-norm bound $\limsup \Psi_n(h) \le \log(\max\{E,O\}/5)$, which is strictly weaker than the conjectured uniform bound whenever $E \neq O$ [s:026][s:032].

## 3. What Solution Worked

The solution introduces a sparse matrix representation $M_m^{[h]} \in \mathbb{C}^{2^{m-1}\times 2^m}$ whose entries encode the transition from residue class $i \pmod{2^{m-1}}$ to residue class $t \pmod{2^m}$ under the map $t \equiv 10i + j \pmod{2^m}$, weighted by $h(j)$ [s:007]. A boundary vector $b^{m,[h]}$ captures the four solutions to the compatibility congruence $10r + \delta \equiv 0 \pmod{2^{m+1}}$ with $\delta \in \{2,4,6,8\}$ [s:013][s:015]. The main proposition shows that $\sum_{\omega\in\Omega_n}\prod_{j=1}^n h_j(\omega_j) = M_1^{[h_n]} M_2^{[h_{n-1}]} \cdots M_{n-1}^{[h_2]} b^{n-1,[h_1]}$, giving an exact matrix-product formula [s:020]. This representation immediately yields the 1-norm upper bound via submultiplicativity, and gives an exact closed form when $E = O$ [s:026][s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the digit set and its size.** $\Omega_n$ consists of $n$-digit sequences $\omega$ with $D_n(\omega) \equiv 2^k \pmod{10^n}$ for some $k \ge n$. Since $2$ is a primitive root mod $5^n$, $|\Omega_n| = 4\cdot 5^{n-1}$ [s:007].

2. **Establish the parity structure of column sums.** Each column $t$ of $M_m^{[h]}$ sums to $E = \sum h(2k)$ if $t$ is even, or $O = \sum h(2k+1)$ if $t$ is odd, because exactly five digits of matching parity contribute to each column [s:010][s:011].

3. **Identify the four boundary solutions.** For each $m \ge 2$, the congruence $10r + \delta \equiv 0 \pmod{2^{m+1}}$ has exactly four solutions $(r_i^{(m)}, \delta_i^{(m)})$ with $\delta_i \in \{2,4,6,8\}$, determined by $r_i^{(m)} = \lfloor i\cdot 2^m / 5 \rfloor$ and $\delta_i^{(m)} = 2(i\cdot 2^m \bmod 5)$ [s:012][s:013].

4. **Build the recursion.** The weighted residue-count vector satisfies $v^{m,[h]} = v^{m-1,[h]} M_m^{[h]}$, because appending a leading digit $j$ maps residue $t \pmod{2^{m-1}}$ to $10t + j \pmod{2^m}$ [s:018][s:019].

5. **Assemble the matrix product formula.** The main identity $\sum_{\omega\in\Omega_n}\prod h_j(\omega_j) = M_1^{[h_n]}\cdots M_{n-1}^{[h_2]} b^{n-1,[h_1]}$ follows by combining the recursion with the boundary vector, using the fact that every $\omega \in \Omega_n$ has $\omega_1 \in \{2,4,6,8\}$ and the compatibility congruence is satisfied uniquely [s:020][s:021][s:022][s:023].

6. **Derive the upper bound.** Since $\|M_m\|_1 = \max\{E,O\} = S$ for all $m$, submultiplicativity gives $\|v^{n-1}\|_1 \le S^{n-1}$, and $\|b^{n-1}\|_1 = h(2)+h(4)+h(6)+h(8)$, yielding $\limsup \Psi_n(h) \le \log(S/5)$ [s:026][s:027].

## 5. Concrete Walkthrough / Core Equation

Let us verify the matrix recursion for $m=3$ with a concrete weight function. We set $h(j) = 1$ for all $j \in \{0,\dots,9\}$, so $E = 5$ and $O = 5$. We construct $M_3^{[h]}$ (a $4\times 8$ matrix) and $M_2^{[h]}$ (a $2\times 4$ matrix) from the definition, then check that $v^{3,[h]} = v^{2,[h]} M_3^{[h]}$ where $v^{2,[h]} = v^{1,[h]} M_2^{[h]}$ and $v^{1,[h]} = M_1^{[h]} = [E, O] = [5, 5]$ [d:toy_check].

The matrix $M_1^{[h]}$ is $1\times 2$: entry $(0,0) = h(0)+h(8) = 2$ and entry $(0,1) = h(1)+h(9) = 2$—but wait, with $h(j)=1$ for all $j$, we get $E = 5$, $O = 5$, and $M_1^{[h]}$ has entries based on $t \equiv j \pmod{2}$, so column $t=0$ gets $h(0)+h(2)+h(4)+h(6)+h(8)=5$ and column $t=1$ gets $h(1)+h(3)+h(5)+h(7)+h(9)=5$. We verify the recursion numerically [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Weight function: h(j) = 1 for all j
h = np.ones(10)

# Build M_m for m=1,2,3 from the definition:
# (M_m)_{i,t} = h(j) if exists j in {0..9} with t ≡ 10*i + j (mod 2^m)
def build_M(m, h):
    rows = 2**(m-1)
    cols = 2**m
    M = np.zeros((rows, cols))
    for i in range(rows):
        for t in range(cols):
            for j in range(10):
                if (10*i + j) % (2**m) == t:
                    M[i, t] += h[j]
    return M

M1 = build_M(1, h)  # 1x2
M2 = build_M(2, h)  # 2x4
M3 = build_M(3, h)  # 4x8

# v^1 = M1
v1 = M1.copy()
# v^2 = v^1 @ M2
v2 = v1 @ M2
# v^3 = v^2 @ M3
v3 = v2 @ M3

# With h=1 everywhere, E=O=5, so v^m should be uniform with all entries = 5^m
assert np.allclose(v1, [[5, 5]]), f"v1 = {v1}"
assert np.allclose(v2, 25), f"v2 = {v2}"
assert np.allclose(v3, 125), f"v3 = {v3}"

# Verify column-sum parity structure: even columns sum to E=5, odd to O=5
for m, M in [(1, M1), (2, M2), (3, M3)]:
    for t in range(M.shape[1]):
        col_sum = M[:, t].sum()
        expected = 5  # E=O=5 since h is uniform
        assert abs(col_sum - expected) < 1e-12, f"M{m} col {t}: sum={col_sum}"

# Verify the boundary vector b^{2,[h]} for m=2
# r_i = floor(i*4/5), delta_i = 2*(i*4 mod 5) for i=1,2,3,4
# i=1: r=0, delta=8; i=2: r=1, delta=6; i=3: r=2, delta=4; i=4: r=3, delta=2
b2 = np.zeros(4)
for i in range(1, 5):
    r_i = (i * 4) // 5
    delta_i = 2 * ((i * 4) % 5)
    b2[r_i] = h[delta_i]
# b2 should be [1,1,1,1] since h=1 everywhere
assert np.allclose(b2, [1, 1, 1, 1]), f"b2 = {b2}"

# Verify main formula for n=3: sum = M1 @ M2 @ M3 @ b2 (but with reversed h indices)
# For uniform h, the product v^2 @ b2 should give the total weighted sum
# v^{2,[h]} @ b^{2,[h]} = sum over omega in Omega_3 of prod h(omega_j)
# |Omega_3| = 4*5^2 = 100, and with h=1, sum = 100
total = v2 @ b2
assert abs(total - 100) < 1e-12, f"total = {total}, expected 100"
```

The verification confirms three key facts: (1) with uniform weights $h \equiv 1$, the vector $v^m$ is uniform with all entries $5^m$, consistent with $E=O=5$ [s:028]; (2) the column-sum parity lemma holds exactly [s:010]; and (3) the main formula gives $\sum_{\omega\in\Omega_3} 1 = |\Omega_3| = 4\cdot 5^2 = 100$ [s:007][d:toy_check].

## 6. Verification & Where It Breaks

The proven upper bound $\limsup \Psi_n(h) \le \log(\max\{E,O\}/5)$ is tight when $E = O$, in which case $\Psi_n(h) = \log(E/5)$ exactly for all $n \ge 2$ [s:028][s:029]. This is because the uniform column-sum property forces $v^m$ to be constant, collapsing the matrix product to a simple power [s:029]. However, when $E \neq O$, the proven bound $\log(\max\{E,O\}/5)$ is strictly larger than the conjectured bound $\log(\frac{1}{10}\sum h(j))$, and the gap can be significant—for instance, if $h$ concentrates weight on even digits, $E \gg O$ and the proven bound is far from tight [s:026][s:032]. The central open problem is whether the conjectured uniform bound holds universally [s:032]. A conditional consequence is recorded in Appendix A: if the conjectured bound holds for $h(0)=x\ge 1$, $h(k)=1$ otherwise, then a Chernoff-type argument yields that the number of zero digits $N_0(\omega)$ in any $\omega\in\Omega_n$ is bounded by $cn$ for some constant $c$, implying linear growth of the digit sum $s(2^n)$ [s:036][s:038]. The validity of this assumption remains open [s:005][s:034].
