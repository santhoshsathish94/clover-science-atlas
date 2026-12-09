---
schema_version: '2.1'
id: ARXIV-1406.4547
kind: solved_problem
title: Higher-order CIS codes
year: 2014
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 29efcfa656df384048bf88c81d03a9733d9bf337243b24759f49a6c9c716d72e
raw_observation:
  what_was_getting_in_the_way: Prior masking schemes for side-channel resistance only handled t=2 shares
    (one mask), and no general algorithm existed to test whether a binary linear code admits even a single
    pair of complementary information sets, let alone t pairwise disjoint ones [s:005].
  what_changed: The authors generalized CIS codes from order 2 to arbitrary order t, defining t-CIS codes
    as binary linear codes of length tk and dimension k possessing t pairwise disjoint information sets,
    and connected this to the existence of Correlation Immune Pairs of permutations that maximize the
    attack order d [s:002][s:040].
  what_moved: With t=2 shares, a [16,8,5] code raised the attack order d from 2 to 4; with t=3 shares,
    a [24,8,8] code raised d from 3 to 7, meaning the number of observations needed to recover the key
    increases proportionally to σ^{2d} [s:010][s:011].
one_sentence_insight: The existence of t disjoint information sets in a [tk,k] code is equivalent to the
  existence of t bijections forming a Correlation Immune Pair, which directly controls the side-channel
  attack order.
the_trick: 'Map the masking problem onto coding theory: find a [tk,k] code with minimum distance ≥ d+1
  that is t-CIS, then extract the bijections F_i from the systematic generator matrix via transposed inverses
  of the parity submatrices [s:030][s:032]. This reduces an exponential combinatorial search over all
  possible bijections to a polynomial-time matroid-theoretic CISness test using Edmonds'' basis packing
  algorithm [s:005].'
counterfactual: Without the t-CIS framework, each new t would require ad-hoc constructions with no systematic
  search procedure, and the connection to Walsh-Hadamard spectral conditions for correlation immunity
  would remain unexploited [s:005][s:040].
enabling_conditions:
- Additive Boolean masking splits sensitive variable Z into t shares whose XOR reconstructs Z, with any
  subset of fewer than t shares revealing nothing.
- The attacker's optimal combination strategy is the product of individual leakage functions, making the
  attack order additive across shares.
- A systematic generator matrix (I_k | L_1 | ... | L_{t-1}) with full-rank parity submatrices allows direct
  extraction of bijections via transposed inverses.
- Edmonds' basis packing algorithm from matroid theory provides a polynomial-time test for whether a code
  has t disjoint information sets.
problem_structure:
  objects: Binary linear codes of length tk and dimension k, systematic generator matrices, bijections
    F_i on F_2^k, Walsh-Hadamard spectra of Boolean functions, and information sets (column subsets of
    full rank).
  unknown: The maximum attack order d achievable by a masking scheme with t shares, equivalently the minimum
    distance of a t-CIS code, and the explicit bijections F_i realizing that bound.
  constraints: The code must be t-CIS (possess t pairwise disjoint information sets of size k each), the
    bijections must be true permutations on F_2^k, and the Walsh-Hadamard spectral conditions must vanish
    for all weight combinations up to d.
  objective: Maximize the attack order d (equivalently, find a t-CIS code with minimum distance ≥ d+1)
    so that an adversary needs σ^{2d} observations to succeed.
  regime: Finite-field regime over F_2^k for small k (e.g., k=8 for AES bytes), with t ranging from 2
    to 3+ shares; asymptotic existence results for arbitrarily long 3-CIS codes satisfying the Gilbert-Varshamov
    bound.
  invariants: The dimension k and number of shares t are fixed; the minimum distance of the code and the
    number of disjoint information sets are the structural invariants that determine security.
failed_attempts:
- approach: Prior CIS code constructions restricted to t=2 (single mask)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The prior work on CIS codes handled only t=2 (one mask), and there was no analogue of
    self-dual codes for t>2 to guide constructions, leaving no framework for multi-share masking beyond
    two shares [s:005].
  span: s:005
- approach: Naive exponential-time search for complementary information sets
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: No general algorithm existed to test whether a given code admits even a pair of complementary
    information sets—the naive approach runs in exponential time, making systematic search over code families
    infeasible [s:005].
  span: s:005
- approach: Direct combinatorial search over Walsh-Hadamard spectra of all possible bijections
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The security gain from leakage squeezing depends on finding permutations F_1, F_2 whose
    Walsh-Hadamard spectra satisfy vanishing conditions for all a≠0 and weight combinations up to d, which
    is a combinatorial search over all possible bijections with no polynomial-time shortcut [s:040][s:042].
  span: s:040
- approach: Asymptotic analysis via self-dual code theory for t≥3
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The asymptotic behavior of long t-CIS codes for t≥3 could not be deduced from known results
    on self-dual codes, which only applied to t=2, leaving the large-t regime without theoretical guidance
    [s:007].
  span: s:007
operator_interface:
  requires:
  - A binary linear code of length tk and dimension k given via a systematic generator matrix (I_k | L_1
    | ... | L_{t-1})
  - A target attack order d such that a [tk, k] code with minimum distance >= d+1 exists and is t-CIS
  - The masking architecture must be glitch-free (no unintended intermediate interactions between shares)
  produces:
  - '{''A set of t bijections F_i'': ''F_2^k -> F_2^k whose Walsh-Hadamard spectra satisfy vanishing conditions
    up to order d''}'
  - A provable lower bound d on the side-channel attack order, scaling observation cost as sigma^{2d}
  - A polynomial-time certificate of CISness via matroid basis partition
  conflicts_with:
  - When no [tk, k] code with sufficient minimum distance is t-CIS, the operator cannot produce any bijection
    set and falls back to suboptimal constructions
  - When physical implementation introduces glitches (unintended share interactions), the spectral vanishing
    conditions no longer hold in practice
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the masking design problem (find bijections decorrelating t leakages up
    to attack order d) to the coding-theory problem (find a [tk,k] binary linear code that is t-CIS with
    minimum distance >= d+1)
  abstract_form: 'Reduce a combinatorial search over function pairs satisfying spectral vanishing conditions
    to a structured search over algebraic codes with disjoint information sets, then extract the desired
    functions via transposed-inverse mapping from the code''s systematic generator matrix.

    '
  before_state: 'A masking problem requiring t bijections on F_2^k such that the convolution of their
    Walsh-Hadamard spectra vanishes for all weight combinations up to degree d, with no known efficient
    algorithm to verify or construct such tuples for t > 2.

    '
  obstacle: 'The space of candidate bijection tuples is exponential in k, and no polynomial-time algorithm
    existed to test whether even a single pair of complementary information sets exists in a given code,
    making systematic search infeasible for t >= 2.

    '
  transformation: '(1) Map the masking problem to finding a [tk, k] binary linear code with t pairwise
    disjoint information sets (t-CIS) and minimum distance >= d+1. (2) Test CISness in polynomial time
    via Edmonds'' matroid basis partition algorithm. (3) Extract bijections F_i from the systematic generator
    matrix blocks via transposed inverses: F_i(M) = (L_i^T)^{-1} M. (4) Construct codes via cyclic/quasi-cyclic
    structures, building-up methods, and Z_4-code Gray-map images for nonlinear improvements.

    '
  invariant_exploited: 'The equivalence between Walsh-Hadamard spectral vanishing (correlation immunity
    of order d) and the minimum distance condition d_min >= d+1 on a t-CIS code, rooted in the MacWilliams
    identity and the structure of information sets in matroid theory.

    '
  cost_paid: 'Code length scales linearly as tk (t-fold share expansion); glitch-free implementation requires
    t^3 hardware overhead rather than t^2; for t > 3 no self-dual code analogue exists to guide construction,
    increasing search complexity; nonlinear Z_4-code route adds Gray-map computation overhead.

    '
  preconditions:
  - The secret variable lives in F_2^k and can be additively split into t Boolean shares
  - A [tk, k] binary linear code with minimum distance >= d+1 that is t-CIS must exist for the target
    parameters
  - The physical implementation must be glitch-free (no unintended intermediate value interactions between
    shares)
  failure_modes:
  - No [tk, k] code with sufficient minimum distance is t-CIS for the desired parameters, forcing fallback
    to lower-security constructions
  - Physical glitches in hardware violate the spectral independence assumption, breaking the security
    guarantee regardless of code quality
  - For t > 3, the absence of a self-dual code analogue means no structural guide exists for construction,
    making the search space combinatorially harder to navigate
sources:
- id: ARXIV-1406.4547
  title: Higher-order CIS codes
  url: https://arxiv.org/abs/1406.4547
solves:
- P-higher-order-cis-codes
uses:
- matroid-basis-partition-for-disjointness
- systematic-generator-to-bijection-extraction
breaks_obstacle:
- no-polynomial-time-test-for-disjoint-information-sets
- ad-hoc-constructions-block-generalization-beyond-order-two
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 55943dac58ba
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 56.9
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
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior masking schemes for side-channel resistance only handled $t=2$ shares (one mask), and no general algorithm existed to test whether a binary linear code admits even a single pair of complementary information sets, let alone $t$ pairwise disjoint ones [s:005].
- **What Changed:** The authors generalized CIS codes from order 2 to arbitrary order $t$, defining $t$-CIS codes as binary linear codes of length $tk$ and dimension $k$ possessing $t$ pairwise disjoint information sets, and connected this to the existence of Correlation Immune Pairs of permutations that maximize the attack order $d$ [s:002][s:040].
- **What Moved:** The attack order $d$ that an adversary must reach before succeeding: with $t=2$ shares, a $[16,8,5]$ code raised $d$ from 2 to 4; with $t=3$ shares, a $[24,8,8]$ code raised $d$ from 3 to 7, meaning the number of observations needed to recover the key increases proportionally to $\sigma^{2d}$ [s:010][s:011].
- **One-Sentence Insight:** The existence of $t$ disjoint information sets in a $[tk,k]$ code is equivalent to the existence of $t$ bijections forming a Correlation Immune Pair, which directly controls the side-channel attack order [s:006][s:029].
- **The Trick:** Map the masking problem onto coding theory: find a $[tk,k]$ code with minimum distance $\geq d+1$ that is $t$-CIS, then extract the bijections $F_i$ from the systematic generator matrix via transposed inverses of the parity submatrices [s:030][s:032].
- **Counterfactual:** Without the $t$-CIS framework, each new $t$ would require ad-hoc constructions with no systematic search procedure, and the connection to Walsh-Hadamard spectral conditions for correlation immunity would remain unexploited [s:005][s:040].

## 1. What Was the Problem?

Embedded cryptographic hardware leaks information through side channels—power consumption, electromagnetic emissions—allowing attackers to recover secret keys by observing intermediate values during computation [s:015]. A sensitive variable $Z \in \mathbb{F}_2^k$ (e.g., a byte in AES) depends on both known data and a secret key, so each leakage observation narrows down the key [s:015]. High-order masking splits $Z$ into $t$ shares $S_i$ such that $Z = \bigoplus_{i=0}^{t-1} S_i$, and any subset of fewer than $t$ shares reveals nothing about $Z$ [s:016]. However, when an attacker collects all $t$ shares, they can combine the leakages via the optimal product $\prod_{i=0}^{t-1} L_i(S_i)$ to build a distinguisher [s:021][s:023]. The core problem is: given $t$ shares, find bijections $F_i: \mathbb{F}_2^k \to \mathbb{F}_2^k$ applied to the masks so that the convolution $\bigotimes_{i=0}^{t-1} L_i(z)$ becomes constant (attack fails) for as high an attack order $d$ as possible [s:024][s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The prior work on CIS codes [3] handled only $t=2$ (one mask), and there was no analogue of self-dual codes for $t > 2$ to guide constructions [s:005]. No general algorithm existed to test whether a given code admits even a pair of complementary information sets—the naive approach runs in exponential time [s:005]. The security gain from leakage squeezing depends on finding permutations $F_1, F_2$ whose Walsh-Hadamard spectra satisfy vanishing conditions for all $a \neq 0$ and weight combinations up to $d$, which is a combinatorial search over all possible bijections [s:040][s:042]. Without a polynomial-time CISness test, one cannot systematically search the space of $[tk,k]$ codes for those yielding high-order correlation immunity [s:005]. Furthermore, the asymptotic behavior of long $t$-CIS codes for $t \geq 3$ could not be deduced from known results on self-dual codes, which only applied to $t=2$ [s:007].

## 3. What Solution Worked

The authors introduced $t$-CIS codes: binary linear codes of length $tk$ and dimension $k$ with $t$ pairwise disjoint information sets [s:002]. They proved that a pair of permutations $(F_1, F_2)$ forms a Correlation Immune Pair of strength $d$ if and only if the associated $[3k, k]$ code is 3-CIS with minimum distance at least $d+1$ [s:029][s:030]. This reduces the masking design problem to a coding theory search: find a $[tk, k]$ code that is $t$-CIS with large minimum distance [s:031]. They developed a polynomial-time algorithm based on Edmonds' basis packing algorithm from matroid theory to test CISness, replacing the exponential-time naive search [s:005]. They also constructed nonlinear codes better than linear ones by taking binary images of $\mathbb{Z}_4$-codes, applied a quasi-cyclic construction, and proved that arbitrarily long 3-CIS codes exist satisfying the Gilbert-Varshamov bound [s:007][s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the masking setup:** Split sensitive variable $Z$ into $t$ shares via additive Boolean masking; apply bijections $F_i$ to the $t-1$ masks to decorrelate leakages [s:008][s:019].
2. **Prove optimal attack combination:** The attacker's best strategy is the product $\prod_{i=0}^{t-1} L_i(S_i)$; higher-degree terms only add noise, so the attack order is $d = \sum_i p_i$ where $p_i$ are the degrees of the attacker's power functions [s:021][s:023].
3. **Connect to coding theory:** For $t=3$, the condition that $(F_1, F_2)$ forms a CIP of strength $d$ is equivalent to the $[3k, k]$ code with generator matrix $(I_k | G_1 | G_2)$ being 3-CIS with minimum distance $\geq d+1$ [s:029][s:030].
4. **Extract bijections from code:** Given a systematic generator matrix $(I_k | L_1 | L_2)$, compute $F_1(M) = (L_1^{\mathsf{T}})^{-1} \cdot M$ and $F_2(M) = (L_2^{\mathsf{T}})^{-1} \cdot M$ [s:032].
5. **Test CISness efficiently:** Apply Edmonds' base partition algorithm from matroid theory in polynomial time to check whether a given $[tk, k]$ code has $t$ disjoint information sets [s:005].
6. **Construct good codes:** Use cyclic/quasi-cyclic structures, building-up constructions, and $\mathbb{Z}_4$-code binary images (e.g., the $(24, 4^6, 18)$ $\mathbb{Z}_4$-code yields nonlinear permutations beating best known linear codes) [s:007][s:002].
7. **Verify security gain:** The best known $[24, 8, 8]$ code is 3-CIS, so masking with $t=3$ shares resists attacks of order 3 through 7; the first successful attack requires order 8 [s:031].

## 5. Concrete Walkthrough / Core Equation

Consider the smallest nontrivial case: $k=2$, $t=3$, so we need a $[6,2]$ binary linear code that is 3-CIS with minimum distance $\geq 3$. The systematic generator matrix is $(I_2 | L_1 | L_2)$ where $L_1, L_2$ are $2 \times 2$ matrices of rank 2. We pick $L_1 = \begin{pmatrix}1 & 0 \\ 0 & 1\end{pmatrix}$ and $L_2 = \begin{pmatrix}0 & 1 \\ 1 & 1\end{pmatrix}$, giving codewords $(u_1, u_2, u_1, u_2, u_2, u_1+u_2)$ for $u \in \mathbb{F}_2^2$. The minimum weight is 3 (from $u=(0,1)$ giving weight 3 in positions 4,5,6). The bijections are $F_1(M) = (L_1^T)^{-1} M = M$ and $F_2(M) = (L_2^T)^{-1} M$. We verify that the code has three disjoint information sets at positions $\{0,1\}$, $\{2,3\}$, $\{4,5\}$ by checking that each pair of columns forms a rank-2 submatrix. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] Generator matrix for [6,2] code: (I_2 | L1 | L2)
L1 = np.array([[1,0],[0,1]], dtype=int)
L2 = np.array([[0,1],[1,1]], dtype=int)
G = np.hstack([np.eye(2, dtype=int), L1, L2])  # shape (2,6)

# [d:toy_check] Check minimum distance: all nonzero codeword weights
codewords = []
for u in [(0,1),(1,0),(1,1)]:
    cw = (np.array(u) @ G) % 2
    codewords.append(cw)
min_dist = min(np.sum(cw) for cw in codewords)
assert min_dist == 3, f"Expected min distance 3, got {min_dist}"

# [d:toy_check] Check 3 disjoint information sets at positions {0,1},{2,3},{4,5}
for start in [0, 2, 4]:
    sub = G[:, start:start+2]
    assert np.linalg.matrix_rank(sub.astype(float)) == 2, "Not rank 2"

# [d:toy_check] Compute F2 = (L2^T)^{-1} over GF(2)
L2T = L2.T % 2
# Inverse of [[0,1],[1,1]] mod 2 is [[1,1],[1,0]]
L2T_inv = np.array([[1,1],[1,0]], dtype=int)
assert np.all((L2T @ L2T_inv) % 2 == np.eye(2, dtype=int)), "Inverse check failed"

# [d:toy_check] Verify F1 = identity (since L1 = I)
F1 = np.eye(2, dtype=int)
assert np.all((L1.T @ F1) % 2 == np.eye(2, dtype=int))
```

## 6. Verification & Where It Breaks

The authors verified their constructions through multiple channels: a complete classification of 3-CIS codes of length $\leq 12$ was provided, confirming the existence and parameters of small instances [s:002]. The Edmonds' basis packing algorithm provides a polynomial-time certificate of CISness, making exhaustive search over code families feasible [s:005]. The connection to Walsh-Hadamard spectra gives an independent spectral verification: a pair $(F_1, F_2)$ is a CIP of strength $d$ if and only if for every $a \neq 0$, the Fourier transforms $\widehat{b \cdot F_1}(a)$ and $\widehat{c \cdot F_2}(a)$ cannot both be nonzero for $w_H(a) + w_H(b) + w_H(c) \leq d$ [s:040][s:042]. The framework breaks down when: (1) no $[tk,k]$ code with sufficient minimum distance is $t$-CIS, forcing fallback to suboptimal codes [s:031]; (2) the attacker exploits glitches (unintended interactions between shares), requiring glitch-free masking implementations with $t^3$ cost overhead rather than $t^2$ [s:009]; (3) for $t > 3$, no self-dual code analogue exists to guide constructions, making the search space harder to navigate [s:005]. The nonlinear $\mathbb{Z}_4$-code route extends beyond linear limitations but requires computing binary images through the Gray map, adding construction complexity [s:039][s:007].
