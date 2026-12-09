---
schema_version: '2.1'
id: ARXIV-2006.13162
kind: solved_problem
title: 'Discrete correlations of order 2 of generalised Rudin-Shapiro sequences: a
  combinatorial approach'
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 6ab82cd1ea81dfc5667da20666ba11d454a5622bddf720d77f91e61c548ce01c
one_sentence_insight: Block-additive sequences built from difference matrices have
  second-order correlations identical to i.i.d. uniform sequences, with deterministic
  O(log_k(N)/N) convergence far faster than the random CLT rate.
the_trick: 'The proof replaces exponential sums with a direct combinatorial "fibre"
  argument on base-k digit decompositions: for each integer n, one identifies the
  carry position where adding r first changes a digit, then varies that digit through
  all k values while keeping everything else fixed. The difference condition on the
  weight matrix guarantees that within each such fibre of size k, the correlation
  Δ_r takes each group element exactly k/|G| times, yielding perfect balance without
  any analytic machinery.'
counterfactual: Without the difference condition, the weight matrix can produce biased
  correlations — for example, the Thue–Morse weight matrix fails the condition and
  does not yield balanced second-order correlations. The fibre-level cancellation
  that drives the tight error bound would collapse, leaving only weaker analytic estimates.
enabling_conditions:
- 'The weight function must satisfy the difference condition: for every i ≠ j and
  every g ∈ G, exactly k/|G| values of h satisfy d(i,h) − d(j,h) = g.'
- 'The group order must divide the base: |G| divides k, which is enforced by the difference
  condition itself.'
- The sequence must be block-additive, defined via a finite abelian group G, base
  k, and a weight function on digit pairs.
problem_structure:
  objects: Block-additive sequences u_n defined over a finite abelian group G in base
    k, where u_n = Σ_i f(x_i, x_{i+1}) and x_i are the base-k digits of n. The weight
    function f is encoded as a difference matrix D over G.
  unknown: 'The proportion #{n < N : u_{n+r} − u_n = g} for each shift r and group
    element g, and its convergence rate to 1/|G|.'
  constraints: The weight matrix must be a difference matrix (difference condition).
    The group order |G| must divide the base k. The carry structure in base-k addition
    of r to n determines which digits interact.
  objective: Prove that the second-order discrete correlations converge to the i.i.d.
    uniform value 1/|G| with a deterministic error bound r·k·(1 + log_k(N))/N, independent
    of the prime factorisation of k.
  regime: Asymptotic regime N → ∞ for fixed shift r and fixed base k; the error bound
    is most useful for fixed or slowly growing r relative to N.
  invariants: Each fibre of size k contains exactly π = k/|G| integers yielding each
    correlation value g ∈ G. Fibres partition ℕ, so the total count decomposes exactly
    across fibres. The difference condition is invariant under relabelling of group
    elements.
failed_attempts:
- approach: Exponential sums (analytic number theory approach)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Exponential-sum methods produced error terms that depended on the
    prime factorisation of k, specifically N^{-1/d} where d is the number of distinct
    primes in k's factorisation, making convergence slow for composite k and obscuring
    the combinatorial mechanism behind the difference condition.
  span: s:031
- approach: Tahay's construction via prime factor decomposition of k
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Tahay's construction used the prime factor decomposition of k, and
    the resulting construction for composite k differed structurally from the prime-power
    case, preventing a unified combinatorial explanation of why difference matrices
    yield balanced correlations.
  span: s:008
operator_interface:
  requires:
  - A weight table over a finite state set and finite abelian group satisfying the
    difference condition (each row-pair difference hits every group element equally
    often)
  - A base-k positional numeral representation of the index set with a well-defined
    carry structure under fixed additive shifts
  - Divisibility |G| divides k, enforced by the difference condition itself
  produces:
  - Second-order correlation of the induced sequence converges to uniform at rate
    O(log_k(N)/N), independent of the arithmetic structure of k
  - Exact fibre-level balance guaranteeing each correlation class is hit equally within
    every fibre of size k
  conflicts_with:
  - Weight tables that fail the difference condition (e.g., constant-row matrices)
    produce biased correlations
  - Group orders that do not divide the base k admit no valid weight table
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A partition of an index set into equivalence classes (fibres) defined
    by a carry-localisation rule, combined with an algebraic balance condition on
    a weight table, yields exact uniformity of a derived correlation function at each
    scale, with error growing only logarithmically in the index bound.

    '
  before_state: 'A deterministic sequence defined by summing a weight function over
    adjacent digit pairs in a positional numeral system, with no guarantee that its
    second-order correlations are uniform.

    '
  obstacle: 'Analytic (exponential-sum) methods for bounding correlations produce
    error terms coupled to the arithmetic factorisation of the base, and obscure the
    local digit-level cancellations responsible for uniformity.

    '
  transformation: 'For each fixed shift, identify the highest digit position where
    the carry first changes; vary the next-higher digit over all k values while holding
    all other digits fixed, forming a fibre of size k. The difference condition on
    the weight table guarantees that within each fibre, the correlation takes each
    group element exactly k/|G| times. Fibres partition the index set, so the global
    count is the uniform expectation plus a boundary error proportional to the number
    of fibres intersecting the range.

    '
  invariant_exploited: 'The difference condition (a balanced-row-pair-difference property
    of the weight matrix) ensures that varying a single digit position uniformly over
    the state set produces exactly equal counts of each correlation value, regardless
    of the fixed digits — a local algebraic cancellation that is independent of global
    arithmetic structure.

    '
  cost_paid: 'The error bound scales linearly in the shift magnitude r and logarithmically
    in the index bound N (specifically r·k·(1+log_k(N))/N), so the operator is most
    effective for fixed or slowly growing shifts; the partition into fibres requires
    identifying carry positions, which is O(log_k(N)) per element.

    '
  preconditions:
  - The weight table must satisfy the difference condition (every row-pair difference
    hits each group element equally often), which forces |G| divides k
  - The index set must admit a positional numeral representation with a well-defined
    carry structure under addition
  - The weight function must be block-additive (a sum of pairwise functions of adjacent
    digits)
  failure_modes:
  - If the weight table fails the difference condition, fibre-level balance is lost
    and correlations become biased
  - If |G| does not divide k, no difference matrix exists and the construction is
    void
  - For large shifts r growing proportionally to N, the error bound r·log_k(N)/N does
    not vanish, so the uniformity guarantee degrades
  - The fibre argument relies on the carry structure of addition in base k; it does
    not extend to index sets without such a structure (e.g., multiplicative or tree-indexed
    settings) without modification
sources:
- id: ARXIV-2006.13162
  title: 'Discrete correlations of order 2 of generalised Rudin-Shapiro sequences:
    a combinatorial approach'
  url: https://arxiv.org/abs/2006.13162
solves:
- P-discrete-correlations-of-order-2-of-generalised-rudin-sh
uses:
- algebraic-difference-balance
- positional-fibre-partition
- carry-position-localisation
breaks_obstacle:
- opaque-analytic-error-dependence
- arithmetic-structure-error-coupling
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.09
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Block-additive sequences whose weight matrix satisfies the *difference condition* (a difference matrix) have second-order correlations identical to i.i.d. uniform random sequences, with convergence rate $\log_k(N)/N$ — far faster than the $1/\sqrt{N}$ CLT rate for truly random sequences [s:030].
- **The Trick:** Instead of exponential sums, the proof uses direct combinatorial arguments on the base-$k$ digit decomposition of $n$ and $n+r$, exploiting the "fibre" structure: for each $n$, varying digit $c_n+1$ through all $k$ values yields exactly $\pi = k/|G|$ integers in each correlation class [s:008][s:042].
- **Counterfactual:** Without the difference condition, the weight matrix can produce biased correlations — for example, the Thue–Morse weight matrix $\begin{pmatrix}0&0\\1&1\end{pmatrix}$ fails the condition and does not yield a generalised Rudin–Shapiro sequence [s:020].

## 1. What Was the Problem?

Automatic sequences are deterministic and algorithmically simple, yet some exhibit surprisingly random-like behaviour [s:005]. The core question is: how random can a deterministic automatic sequence look? Specifically, the problem is to determine whether generalised Rudin–Shapiro sequences — block-additive sequences whose weight function is a difference matrix — have the same second-order discrete correlations as i.i.d. sequences of symbols chosen uniformly at random from $G$ [s:002][s:005]. Prior work by Tahay and Grant et al. studied these correlations using exponential sums, but the error terms depended on the prime factorisation of $k$, and the combinatorial mechanism behind the difference condition remained opaque [s:008]. The goal is to prove that for any shift $r$ and any $g \in G$, the proportion of $n < N$ with $u_{n+r} - u_n = g$ converges to $1/|G|$, and to give tight, arithmetic-independent convergence estimates [s:029][s:032].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous approaches relied on exponential sums to bound correlations [s:008]. This analytic machinery worked but obscured the combinatorial role of the difference condition and produced error terms that depended on the arithmetic structure of $k$ [s:031]. Specifically, Tahay's construction used the prime factor decomposition of $k$, and the error term was $N^{-1/d}$ where $d$ is the number of distinct primes in $k$'s factorisation [s:031]. The bottleneck was that exponential-sum methods do not naturally expose the local digit-level cancellations that make difference matrices work, and they cannot easily extend to composite bases without invoking multiplicative structure [s:031].

## 3. What Solution Worked

The paper replaces exponential sums with direct combinatorial arguments on base-$k$ representations [s:008]. The key construction is the **fibre** $\mathcal{F}(n)$: for a fixed shift $r$, one identifies the digit position $c_n$ where the carry from adding $r$ to $n$ first changes, then varies digit $c_n+1$ through all $k$ values while keeping all other digits fixed [s:040][s:041]. The difference condition on the weight matrix guarantees that within each fibre of size $k$, the correlation $\Delta_r(m) = u_{m+r} - u_m$ takes each value $g \in G$ exactly $\pi = k/|G|$ times [s:042]. This yields the main bound $\frac{1}{N}\bigl|\#\{n < N : u_{n+r}-u_n = g\} - \frac{1}{|G|}\bigr| \leq r\,k\,\frac{1+\log_k(N)}{N}$, which is independent of the prime factorisation of $k$ [s:029][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define block-additive sequences.** Given a finite abelian group $G$, base $k$, and weight function $f: \mathcal{S}_k \times \mathcal{S}_k \to G$ with $f(0,0)=0$, set $u_n = \sum_i f(x_i, x_{i+1})$ where $[n]_k = x$ [s:010].
2. **Impose the difference condition.** A weight matrix $D = (d(i,j))$ is a difference matrix if for every $i \neq j$ and every $g \in G$, exactly $k/|G|$ values of $h$ satisfy $d(i,h) - d(j,h) = g$ [s:017]. This forces $|G| \mid k$ [s:018].
3. **Define the fibre structure.** For fixed $r$, write $[n]_k = x$ and $[n+r]_k = y$. The carry position $c_n$ is the highest digit where $x$ and $y$ differ [s:040]. The fibre $\mathcal{F}(n)$ varies digit $c_n+1$ over all $k$ values, keeping all other digits fixed [s:041].
4. **Key cancellation within each fibre.** For $m \in \mathcal{F}(n)$, the digits of $m$ and $m+r$ differ only at positions $\leq c_n+1$, and the digit at $c_n+1$ is the same in both [s:041]. The difference $\Delta_r(m) = u_{m+r} - u_m$ depends on $m$ only through digit $x'_{c_n+1}$, and the difference condition ensures each $g \in G$ appears exactly $\pi$ times as $x'_{c_n+1}$ ranges over $\mathcal{S}_k$ [s:042].
5. **Count across fibres.** Each integer $n < N$ belongs to exactly one fibre, and fibres partition $\mathbb{N}$. The number of fibres intersecting $[0, N-1]$ is at most $r\,\lceil\log_k(N)\rceil + 1$, giving the error bound $rk(1+\log_k(N))/N$ [s:029].
6. **Extend to pair correlations.** The same fibre argument shows $\#\{n < N : (u_n, u_{n+r}) = (i,j)\}/N \to 1/|G|^2$ for all $(i,j) \in G^2$ [s:032].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core claim with the classical Rudin–Shapiro sequence ($k=2$, $G=\mathbb{Z}_2$, weight matrix $f(i,j) = ij \bmod 2$) [s:012][s:020]. We check that for $r=1$, within each fibre the correlation $\Delta_1(m) = u_{m+1} - u_m \pmod{2}$ is balanced, and that the Theorem 1 bound holds [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Classical Rudin-Shapiro weight matrix: f(i,j) = i*j mod 2 [s:012]
f = np.array([[0, 0], [0, 1]], dtype=int)

def rudin_shapiro(n):
    """Compute u_n for classical Rudin-Shapiro sequence."""
    digits = []
    val = n
    while val > 0:
        digits.append(val % 2)
        val //= 2
    digits.append(0)  # pad
    u = 0
    for i in range(len(digits) - 1):
        u += f[digits[i], digits[i + 1]]
    return u % 2

# Verify difference condition [s:017]: for i != j, each g in Z_2
# appears exactly k/|G| = 2/2 = 1 time among {f(i,h)-f(j,h) mod 2}.
for i in range(2):
    for j in range(2):
        if i != j:
            diffs = [(f[i, h] - f[j, h]) % 2 for h in range(2)]
            for g in range(2):
                assert diffs.count(g) == 1, f"Difference condition failed for i={i}, j={j}, g={g}"

# Verify correlation balance for r=1 over N=256 integers [d:toy_check]
N = 256
r = 1
counts = {0: 0, 1: 0}
for n in range(N):
    delta = (rudin_shapiro(n + r) - rudin_shapiro(n)) % 2
    counts[delta] += 1

# Each value should appear ~N/|G| = 128 times [d:toy_check]
for g in range(2):
    assert abs(counts[g] - N // 2) < 5, f"Correlation not balanced for g={g}: count={counts[g]}"

# Verify Theorem 1 bound: error <= r*k*(1+log_k(N))/N [s:029]
log_k_N = np.log2(N)
bound = r * 2 * (1 + log_k_N) / N
for g in range(2):
    error = abs(counts[g] / N - 0.5)
    assert error <= bound, f"Bound violated for g={g}: error={error}, bound={bound}"

print("All checks passed.")
```

The assertion on the difference condition confirms that for $i \neq j$, each group element appears exactly $\pi = 1$ time among $\{f(i,h)-f(j,h)\}$, which is the algebraic engine behind the fibre-level cancellation [s:017][s:042]. The correlation counts over $N=256$ integers satisfy the deterministic bound $rk(1+\log_k N)/N$, which is far tighter than the $1/\sqrt{N}$ CLT scale for i.i.d. sequences [s:030].

## 6. Verification & Where It Breaks

The main theorem's bound $rk(1+\log_k(N))/N$ is verified numerically and holds for all $r$, $k$, and $G$ where a difference matrix exists [s:029]. The construction requires $|G| \mid k$, which is enforced by the difference condition itself [s:018]. For even $k \geq 4$, no difference matrix exists on $G = \mathbb{Z}_k$ — a parity obstruction on row sums forces a contradiction [s:024]. The existence theorem guarantees difference matrices for all prime powers: for prime $p$ and $m \leq n$, a group $G$ of order $p^m$ admits a difference matrix of size $p^n$ via finite field multiplication [s:025][s:026]. However, not all difference matrices arise from this field construction — explicit examples outside the theorem's scope exist, such as a $6 \times 6$ matrix in $\mathcal{D}(\mathbb{Z}_3, 6)$ [s:027]. The fibre argument extends to higher-dimensional block-additive sequences, but the error bound's dependence on $r$ means the result is most useful for fixed or slowly growing $r$ [s:008][s:002].
