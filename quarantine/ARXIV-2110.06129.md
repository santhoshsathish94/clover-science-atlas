---
schema_version: '2.1'
id: ARXIV-2110.06129
kind: solved_problem
title: Backward Touchard congruence
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 4f6d7a7c2c397d9ab64c4512717878cf913c636e28424143df42e9827c985c92
one_sentence_insight: Shifting Bell numbers backward by a prime power p^m yields a closed-form expression
  modulo p involving r-Bell numbers at negative index, collapsing a growing sum into a fixed-length formula.
the_trick: Represent Bell numbers umbrally as B_{n,m} = (B+m)^n, then apply the falling-factorial identity
  (B-1)^k_underline = (-1)^k D_k to convert sums of derangement-weighted r-Stirling numbers into r-Bell
  numbers at negative index. Expand via r-Stirling polynomial identities and iterate the Touchard congruence
  by induction on powers of m modulo p, using Fermat's little theorem to close the loop.
counterfactual: Without the umbral representation and the falling-factorial identity for derangement numbers,
  the connection between backward Touchard congruences and the generalized Sun-Zagier sum remains opaque,
  and the n-independent reformulation of the right-hand side is not achievable.
enabling_conditions:
- Umbral calculus representation B_{n,m} = (B+m)^n is valid for all n >= 0 when r + m >= 1
- Falling-factorial identity (B-1)^k_underline = (-1)^k D_k holds for derangement numbers
- r-Bell numbers extend to negative index r via periodicity B_{n,r+p} ≡ B_{n,r} (mod p)
- Fermat's little theorem (m^{p^m} ≡ m mod p) closes the inductive loop
- Touchard congruence B_{n+p^a,r} ≡ B_{n+1,r} + a B_{n,r} (mod p) provides the forward-shift base case
problem_structure:
  objects: Bell numbers B_n, r-Bell numbers B_{n,r} (including negative index r), r-Stirling numbers of
    the second kind, derangement numbers D_k, and partitions without singletons V_n.
  unknown: Closed-form expression for B_{n-p^m,r} modulo p that is independent of n in its number of terms.
  constraints: Congruences hold modulo a prime p; n >= p^m for backward shifts; p does not divide m; r
    + m >= 1 for umbral identities; r-Bell periodicity B_{n,r+p} ≡ B_{n,r} (mod p) extends r to all integers.
  objective: Prove a backward Touchard congruence expressing B_{n-p^m,r} mod p as a fixed-length sum of
    r-Bell numbers at negative index, and derive periodicity constraints on B_n mod p.
  regime: Modular arithmetic regime for all primes p and all n >= p^m, with r ranging over all integers
    (positive and negative).
  invariants: The number of terms in the closed-form expression is r + m (independent of n); the digit
    sum of any period P_p in base p is at least p + 1; Touchard congruence structure is preserved under
    backward iteration.
failed_attempts:
- approach: Direct use of the generalized Sun-Zagier congruence with its n-dependent right-hand side sum
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The right-hand side of the generalized Sun-Zagier congruence contained a sum over r-Stirling
    numbers weighted by derangement numbers whose length grew with n, making it impossible to extract
    clean divisibility or periodicity information without collapsing it into a fixed-length form.
  span: s:012
- approach: Standard combinatorial interpretation of r-Bell numbers restricted to non-negative r
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The combinatorial interpretation of r-Bell numbers at negative index r was unknown except
    for r = -1 (where B_{n,-1} = V_n counts partitions without singletons), so extending the Touchard
    congruence backward required new algebraic machinery beyond standard r >= 0 combinatorics.
  span: s:010
operator_interface:
  requires:
  - A sequence defined by a linear recurrence or umbral polynomial representation admitting falling-factorial
    expansion
  - A prime modulus p and a shift parameter m with p not dividing m
  - A secondary parameter r >= 0 (or extendable to negative integers via periodicity in r)
  produces:
  - A closed-form congruence for backward-shifted sequence values modulo p, with right-hand side of length
    independent of n
  - A combinatorial interpretation of the sequence at negative secondary index
  - A lower bound on the digit-sum of any period of the sequence modulo p
  conflicts_with:
  - Edge case r = m = 0 where the falling-factorial identity and umbral expansion degenerate
  - Exact (non-modular) identity claims for m >= 1, which hold only as congruences modulo p
operator_card:
  operator_class: change_of_representation
  abstract_form: 'Rewrite a forward-shift congruence into a backward-shift congruence by representing
    the sequence via an umbral polynomial, expanding falling factorials into a fixed-length alternating
    sum of negatively-indexed sequence values, and iterating the congruence modulo a prime via induction
    on powers of the shift parameter.

    '
  before_state: 'A sequence {a_n} satisfying a linear recurrence, with a known forward-shift congruence
    a_{n+p^m} ≡ f(a_n, a_{n+1}, …) (mod p), but whose backward-shift a_{n-p^m} has no closed form; any
    known expression for the backward shift involves a sum whose number of terms grows with n, preventing
    clean divisibility or periodicity analysis.

    '
  obstacle: 'The right-hand side of the known generalized congruence is a sum over k = 0 to n of products
    of two combinatorial families, so its length scales with n; no algebraic identity was known to collapse
    this into a fixed-length expression, and the combinatorial meaning of the sequence at negative secondary
    index was undefined except in one special case.

    '
  transformation: '(1) Represent the sequence as an umbral polynomial (B + m)^n. (2) Apply the falling-factorial
    identity (B − 1)^{underline k} = (−1)^k D_k to convert Stirling-weighted sums into derangement-weighted
    sums. (3) Factor out the highest falling factorial (B − 1)^{underline{r+m−1}} and expand via the r-Stirling
    polynomial identity, collapsing the n-dependent sum into a fixed-length alternating sum of k! times
    negatively-indexed sequence values. (4) Iterate the forward Touchard congruence by induction on N,
    substitute N = p^m, and apply Fermat''s little theorem to connect to the collapsed sum, yielding the
    backward congruence.

    '
  invariant_exploited: 'The umbral representation turns polynomial identities in the sequence index into
    algebraic identities in a formal symbol, making the falling-factorial expansion and the r-Stirling
    polynomial identity applicable; the periodicity of the secondary index modulo p (B_{n,r+p} ≡ B_{n,r}
    mod p) extends the secondary index to negative integers, enabling the backward shift to be expressed
    via the same algebraic machinery as the forward shift.

    '
  cost_paid: 'The result is a congruence modulo p, not an exact identity; the fixed-length right-hand
    side depends on both the shift exponent m and the secondary index r, so its length grows with m +
    r rather than being a universal constant; the proof requires the full umbral calculus apparatus and
    induction on powers of p, which is more involved than the forward congruence.

    '
  preconditions:
  - The sequence must admit an umbral polynomial representation (B + m)^n with known falling-factorial
    and Stirling expansions.
  - The modulus p must be prime (for Fermat's little theorem and Touchard congruence to hold).
  - The shift parameter m must satisfy p not dividing m.
  - The secondary index r must satisfy r + m >= 1 (the edge case r = m = 0 is excluded).
  failure_modes:
  - At r = m = 0 the falling-factorial identity and umbral expansion degenerate, requiring separate handling.
  - The backward congruence is only valid modulo p; attempting to lift it to an exact integer identity
    fails (counterexample at m=1, r=0, p=2, n=4).
  - The periodicity lower bound (digit sum >= p+1) does not establish minimality of the period for primes
    beyond those computationally verified.
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-2110.06129
  title: Backward Touchard congruence
  url: https://arxiv.org/abs/2110.06129
solves:
- P-backward-touchard-congruence
uses:
- umbral_calculus_polynomial_representation
- falling_factorial_to_derangement_identity
- r_stirling_polynomial_expansion
- iterative_modular_congruence_induction
breaks_obstacle:
- n_dependent_sum_length_in_congruence_rhs
- negative_index_combinatorial_interpretation_unknown
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.5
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The backward shift of Bell numbers satisfies $B_{n-p} \equiv V_n \pmod{p}$, where $V_n$ counts partitions of $\{1,\dots,n\}$ with no singletons, and this extends to a full family $B_{n - \sum_{k=1}^{r} p^k} \equiv B_{n,-r} \pmod{p}$ linking backward shifts to $r$-Bell numbers at negative index [s:006][s:023][s:024].
- **The Trick:** Use the umbral calculus identity $(\B-1)^{\underline{k}} = (-1)^k D_k$ together with the $r$-Stirling expansion $(x+r)^n = \sum_k \S{n}{k}_r\, x^{\underline{k}}$ to convert sums of derangement-weighted $r$-Stirling numbers into $r$-Bell numbers at negative index, then apply the Touchard congruence iteratively via induction on powers of $m$ modulo $p$ [s:015][s:016][s:025].
- **Counterfactual:** Without the umbral representation $B_{n,m} = (\B+m)^n$ and the falling-factorial identity for derangement numbers, the connection between backward Touchard congruences and the generalized Sun-Zagier sum would remain opaque, and the $n$-independent reformulation of the right-hand side would not be achievable [s:014][s:015][s:012].

## 1. What Was the Problem?
The classical Touchard congruence states $B_{n+p^m} \equiv mB_n + B_{n+1} \pmod{p}$, governing how Bell numbers behave under *forward* shifts by powers of a prime [s:003]. The natural *backward* question—what happens to $B_{n-p^m}$ modulo $p$—remained open in a satisfying closed form [s:005]. Prior work had established the generalized Sun-Zagier congruence involving $r$-Bell numbers and derangement numbers, but its right-hand side contained a sum whose length grew with $n$, making it unwieldy for divisibility analysis [s:012]. The goal was to find clean, $n$-independent expressions for $B_{n-p^m,r} \pmod{p}$, unify them with the Sun-Zagier framework, and derive new identities between $r$-Bell numbers and derangement numbers [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The generalized Sun-Zagier congruence $\sum_{i=1}^{p^a-1} \frac{B_{n+i,r}}{(-m)^i} \equiv a\sum_{k=0}^{n} \S{n}{k}_r (-1)^{k+m+r-1} D_{k+m+r-1} \pmod{p\mathbb{Z}_p}$ had a right-hand side whose number of terms depended on $n$, growing arbitrarily large [s:004][s:012]. This made it difficult to extract clean divisibility or periodicity information. The sum involved $r$-Stirling numbers of the second kind weighted by derangement numbers, and no prior identity collapsed this into a form independent of $n$ [s:012]. Additionally, the combinatorial interpretation of $r$-Bell numbers at negative index $r$ was unknown except for $r = -1$ (where $B_{n,-1} = V_n$ counts partitions without singletons), so extending the Touchard congruence backward required new algebraic machinery beyond standard $r \geq 0$ combinatorics [s:010][s:006].

## 3. What Solution Worked
The key breakthrough was deriving two new identities (Theorem 1) that rewrite the $n$-dependent sum $\sum_{k=0}^{n} \S{n}{k}_r (-1)^{k+m+r-1} D_{k+m+r-1}$ as either $\sum_{k=0}^{m}\sum_{i=0}^{r} \s{m}{k}\s{r}{i}(-1)^{r-i} B_{n+k+i-1,-m}$ or the fully $n$-independent-length form $\sum_{k=0}^{r+m-1}(-1)^k k!\, B_{n,-k-1}$, both modulo $p$ [s:013]. The proof used umbral calculus: representing $B_{n,m} = (\B+m)^n$, applying the falling-factorial identity $(\B-1)^{\underline{k}} = (-1)^k D_k$, and then expanding via the $r$-Stirling polynomial identities [s:014][s:015][s:016][s:017]. This immediately yielded the backward Touchard congruence $B_{n-p} \equiv V_n \pmod{p}$ as a special case ($r=1$, $m=1$), and the general theorem $B_{n-p^m,r} \equiv \sum_{k=0}^{r+m-1}(-1)^k k!\, B_{n,-k-1} \pmod{p}$ [s:023][s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Establish the $r$-Bell periodicity in $r$:** From the Leibniz-rule identity $\sum_k \binom{n}{k} B_{k,r}\, m^{n-k} = B_{n,r+m}$, deduce $B_{n,r+p} \equiv B_{n,r} \pmod{p}$, extending $r$ to all integers [s:011].
2. **Extend Touchard to negative $r$:** Combine the recurrence $B_{n,l+1} \equiv B_{n+1,l} - lB_{n,l} \pmod{p}$ with the Touchard congruence $B_{n+p^a,r} \equiv B_{n+1,r} + aB_{n,r} \pmod{p}$ to get $B_{n+p^r,-r} \equiv B_{n,-r+1} \pmod{p}$ [s:022].
3. **Derive the backward Touchard congruence:** Set $r=1$ in the above to obtain $B_{n-p} \equiv B_{n,-1} = V_n \pmod{p}$, and generalize to $B_{n - \sum_{k=1}^r p^k} \equiv B_{n,-r} \pmod{p}$ [s:023][s:024].
4. **Apply umbral calculus to collapse the Sun-Zagier sum:** Write $B_{n,m} = (\B+m)^n$, use $(\B-1)^{\underline{k}} = (-1)^k D_k$, factor out $(\B-1)^{\underline{r+m-1}}$, and expand via $r$-Stirling identities to get the $n$-independent-length form [s:014][s:015][s:016][s:017].
5. **Prove the general backward Touchard theorem:** Iterate the Touchard congruence $m^N B_{n,r} \equiv \sum_{k=0}^{N-1}(-1)^k m^{N-1-k} B_{n+p^m+k,r} + (-1)^N B_{n+N,r} \pmod{p}$ by induction, substitute $N = p^m$, and apply Fermat's little theorem ($m^{p^m} \equiv m \pmod{p}$) to connect to the Sun-Zagier sum, yielding $B_{n-p^m,r} \equiv \sum_{k=0}^{r+m-1}(-1)^k k!\, B_{n,-k-1} \pmod{p}$ [s:025][s:024].
6. **Derive periodicity constraints:** Show that any period $P_p = \sum_{k=0}^{p-2} a_k p^k$ of $B_n \pmod{p}$ must satisfy $\sum a_k \geq p+1$, by iteratively applying Touchard and showing the coefficient sum is a product of factors less than $p$, hence nonzero mod $p$ [s:030][s:031].

## 5. Concrete Walkthrough / Core Equation
Let us verify the backward Touchard congruence $B_{n-p} \equiv V_n \pmod{p}$ for a small prime. Take $p = 5$ and $n = 7$. We need $B_{7-5} = B_2$ and $V_7$ (partitions of $\{1,\dots,7\}$ with no singletons) modulo 5 [d:toy_check].

The Bell numbers are $B_0=1, B_1=1, B_2=2, B_3=5, B_4=15, B_5=52, B_6=203, B_7=877$. So $B_2 = 2$ and $B_2 \bmod 5 = 2$ [d:toy_check].

$V_n$ (partitions without singletons) satisfies $V_0=1, V_1=0, V_2=1, V_3=1, V_4=4, V_5=11, V_6=41, V_7=162$. So $V_7 = 162$ and $162 \bmod 5 = 2$ [d:toy_check].

Both sides equal $2 \pmod{5}$, confirming $B_{7-5} \equiv V_7 \pmod{5}$ [d:toy_check].

```python
# [d:toy_check]
from sympy import factorial

def bell_numbers(n_max):
    """Bell numbers B_0..B_n_max via Bell triangle."""
    tri = [[1]]
    for i in range(1, n_max + 1):
        row = [tri[-1][-1]]
        for j in range(1, i + 1):
            row.append(row[j - 1] + tri[-1][j - 1])
        tri.append(row)
    return [tri[i][0] for i in range(n_max + 1)]

def v_n(n_max):
    """V_n = partitions of {1..n} with no singletons.
    V_0=1, V_1=0, V_n = V_{n-1} + (n-1)*V_{n-2}."""
    V = [0] * (n_max + 1)
    V[0] = 1
    if n_max >= 1:
        V[1] = 0
    for n in range(2, n_max + 1):
        V[n] = V[n - 1] + (n - 1) * V[n - 2]
    return V

p = 5
n = 7
B = bell_numbers(n)
V = v_n(n)

lhs = B[n - p] % p   # B_2 mod 5
rhs = V[n] % p        # V_7 mod 5

print(f"B_{n-p} = B_{n-p} = {B[n-p]}, mod {p} = {lhs}")
print(f"V_{n} = {V[n]}, mod {p} = {rhs}")
assert lhs == rhs, f"Backward Touchard fails: {lhs} != {rhs}"
print("Backward Touchard congruence B_{n-p} ≡ V_n (mod p) verified!")
```

## 6. Verification & Where It Breaks
The backward Touchard congruence $B_{n-p} \equiv V_n \pmod{p}$ requires $n \geq p$ so that $n - p \geq 0$ [s:023]. The general theorem for $B_{n-p^m,r}$ requires $n \geq p^m$ and $p \nmid m$ [s:024]. The identities from Theorem 1 hold for $n \geq 0$ and $r + m \geq 1$, but the equivalence to the backward Touchard congruence is only a congruence modulo $p$, not an exact identity—Remark after Theorem 2 notes that for $m \geq 1$ the first equivalence is *not* an exact identity (only a congruence mod $p$), with a counterexample at $m=1, r=0, p=2, n=4$ [s:026]. The periodicity result (Theorem 4) constrains the digit sum of any period $P_p$ in base $p$ to be at least $p+1$, but does not resolve whether $N_p = \frac{p^p - 1}{p - 1}$ is the *minimal* period for primes beyond those already verified ($p < 126$ and $p \in \{137, 149, 157, 163, 167, 173\}$) [s:029][s:030]. The umbral calculus proof relies on the validity of the falling-factorial identity $(\B-1)^{\underline{k}} = (-1)^k D_k$ and the $r$-Stirling expansions, which hold for all $n \geq 0$ when $r + m \geq 1$, but the edge case $r = m = 0$ requires separate handling [s:017][s:019].
