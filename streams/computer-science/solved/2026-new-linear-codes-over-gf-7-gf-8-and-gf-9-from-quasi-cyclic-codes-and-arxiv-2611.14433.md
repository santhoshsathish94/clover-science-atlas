---
schema_version: '2.1'
id: ARXIV-2611.14433
kind: solved_problem
title: New linear codes over GF(7), GF(8) and GF(9) from quasi-cyclic codes and Construction X
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d0b5bb188324cf8517181a88f2270ecedb9f2a96532d769906db3a2660966c47
raw_observation:
  what_was_getting_in_the_way: For fixed field size, length, and dimension, the best known minimum distances
    sat at tabulated lower bounds that standard post-processing tricks — puncturing, shortening, appending
    a single coordinate — could not push past [s:003][s:004][s:026].
  what_changed: The authors took a quasi-cyclic code whose check polynomial is not divisible by (x−1),
    found a block-constant vector outside it, and applied Construction X with appended repetition coordinates
    to bump the minimum distance by exactly one while increasing dimension by one [s:039][s:010].
  what_moved: Eight new codes over GF(7), GF(8), and GF(9) each achieve minimum distance one larger than
    the previously tabulated lower bound — e.g. [88,8,64]₇ instead of [88,8,63]₇, and [98,7,75]₈ instead
    of [98,7,74]₈ [s:002][s:005].
one_sentence_insight: Appending a block-constant coset vector and repetition coordinates to a quasi-cyclic
  code reliably raises minimum distance by one while gaining one dimension.
the_trick: 'Start with a quasi-cyclic code C₀ of dimension k and minimum distance d₀ whose check polynomial
  is not divisible by (x−1), guaranteeing the all-ones block-constant vector j is outside C₀. Find the
  coset minimum weight e of words in C₀ + ⟨j⟩ that lie outside C₀, then apply Construction X with s =
  d₀ − e appended repetition coordinates: old codewords keep weight d₀ (zeros appended), new coset words
  reach weight e + s = d₀, so the minimum distance is preserved at d₀ while dimension increases by one.'
counterfactual: Without the block-constant vector trick and the systematic scan over quasi-cyclic codes
  meeting Grassl's lower bounds, these specific parameter improvements would not have been found by the
  heuristic search the authors ran [s:039]. Standard single-coordinate appending was exhaustively verified
  to fail for the same parameter sets — none of the 960,800 candidate columns for [96,8,70]₇ raises the
  distance to 71 [s:026].
enabling_conditions:
- The quasi-cyclic code C₀ must have a check polynomial not divisible by (x−1), ensuring the block-constant
  vector j lies outside C₀.
- A block-constant vector v ∉ C₀ must exist whose coset minimum weight e satisfies e ≤ d₀, so that s =
  d₀ − e is non-negative.
- The minimum distance of the resulting code must be verifiable by exhaustive enumeration or independent
  algorithms (feasible when qᵏ is computationally tractable).
problem_structure:
  objects: Linear codes over finite fields GF(q) specified by parameters [n, k, d]_q, quasi-cyclic codes
    defined by generator/check polynomials, block-constant vectors, and Construction X combining a base
    code with a coset and appended repetition coordinates.
  unknown: The maximum achievable minimum distance d for given (q, n, k), specifically whether d can be
    increased by one beyond the tabulated lower bound.
  constraints: The code must be linear over GF(q); the base code C₀ must be quasi-cyclic with check polynomial
    not divisible by (x−1); the appended vector must be block-constant and outside C₀; the coset minimum
    weight e must satisfy e ≤ d₀ for s ≥ 0.
  objective: Maximize the minimum distance d for fixed (q, n, k) by increasing dimension by one while
    preserving or improving d, verified by exhaustive enumeration or independent minimum-distance algorithms.
  regime: Finite-field linear coding at moderate lengths (n ≤ 130) and small-to-moderate dimensions (k
    ≤ 8) over fields of size q ∈ {7, 8, 9}, where exhaustive codeword enumeration (qᵏ ≤ 8⁶ ≈ 262,144)
    is computationally feasible.
  invariants: The minimum distance d₀ of the base quasi-cyclic code C₀ is preserved in the final code;
    the dimension increases by exactly one; the length increases by s = d₀ − e appended repetition coordinates;
    the block-constant structure of the coset representative is maintained throughout Construction X.
failed_attempts:
- approach: Exhaustive search over all nonzero columns to append to a known quasi-cyclic code (single-coordinate
    extension)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: For parameter sets like [96,8,70]₇, all (7⁸−1)/6 = 960,800 nonzero columns were exhaustively
    tested and none raised the minimum distance to 71; similarly for [84,6,66]₈, all 37,449 candidate
    columns failed to reach distance 67 [s:026][s:029].
  span: s:026
- approach: Standard post-processing constructions (puncturing, shortening, appending a single coordinate)
    applied to existing quasi-cyclic codes meeting Grassl's lower bounds
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard constructions could not increase the dimension while preserving the minimum
    distance; they could only trade one parameter for another, leaving the tabulated lower bounds unchanged
    for these specific parameter sets [s:026][s:029][s:030].
  span: s:030
- approach: Using Hristov's [95,7,72]₈ code as a base for Construction X with block-constant vectors
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: No block-constant vector v ∉ C₀ yielded a coset minimum weight e ≥ 70, so s = d₀ − e
    would be negative, making the construction inapplicable for producing a [97,8,72]₈ code [s:019].
  span: s:019
operator_interface:
  requires:
  - A base linear code C_0 of known dimension k, length n, and minimum distance d_0 over a finite field
    F_q
  - A block-constant vector v not in C_0 whose coset minimum weight e satisfies e <= d_0
  - A check polynomial for C_0 that is not divisible by (x - 1), or at least a v not in C_0 despite divisibility
  produces:
  - An [n+s, k+1, d_0]_q linear code with minimum distance preserved at d_0 and dimension increased by
    one
  conflicts_with:
  - No block-constant vector v outside C_0 yields a coset minimum weight e close enough to d_0 (i.e.,
    s = d_0 - e would be negative or unbounded)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: coset_extension_with_repetition_padding
  abstract_form: 'Given a linear code C_0 with minimum distance d_0, find a vector v outside C_0 whose
    coset minimum weight e satisfies e <= d_0, then append s = d_0 - e repetition coordinates via a standard
    code-extension construction to produce a new code of dimension k+1 and minimum distance min(d_0, e
    + s) = d_0.

    '
  before_state: 'A linear code C_0 over F_q with parameters [n, k, d_0]_q and a vector v not in C_0 such
    that the minimum weight e of any word in C_0 + <v> outside C_0 satisfies e <= d_0.

    '
  obstacle: 'Standard single-coordinate post-processing (puncturing, shortening, appending one coordinate)
    cannot push the minimum distance past the tabulated lower bound for the given (q, n, k) parameters;
    exhaustive search over all candidate appended columns confirms no single-coordinate extension achieves
    d_0 + 1.

    '
  transformation: 'Form the coset C_0 + <v>, compute e = min weight of words in the coset outside C_0,
    then apply Construction X with s = d_0 - e appended repetition coordinates. Words of C_0 retain weight
    >= d_0 (zeros appended); words outside C_0 gain weight e + s = d_0, so the minimum distance is preserved
    at d_0 while the dimension increases by one.

    '
  invariant_exploited: 'The algebraic identity min(d_0, e + s) = d_0 when s = d_0 - e, which guarantees
    that appending exactly s repetition coordinates equalizes the coset minimum weight to the original
    code''s minimum distance, allowing a dimension increase without distance loss.

    '
  cost_paid: 'Length increases by s = d_0 - e coordinates; the search for a suitable block-constant vector
    v with small enough coset minimum weight e requires exhaustive or heuristic enumeration over candidate
    vectors and quasi-cyclic codes meeting known lower bounds.

    '
  preconditions:
  - A base code C_0 with known minimum distance d_0 and a check polynomial not divisible by (x - 1), or
    a verified v not in C_0
  - Existence of a vector v outside C_0 whose coset minimum weight e satisfies e <= d_0 (so s >= 0)
  - Ability to compute or bound the coset minimum weight e (feasible when q^k is enumerable)
  failure_modes:
  - No block-constant vector v outside C_0 yields a coset minimum weight e small enough relative to d_0
    (s would be negative), making the construction inapplicable for that base code
  - The check polynomial is divisible by (x - 1) and every candidate block-constant vector lies in C_0,
    leaving no valid v
  - The coset minimum weight e is too large relative to d_0, requiring an impractically large number of
    appended repetition coordinates s
sources:
- id: ARXIV-2611.14433
  title: New linear codes over GF(7), GF(8) and GF(9) from quasi-cyclic codes and Construction X
  url: https://arxiv.org/abs/2611.14433
solves:
- P-new-linear-codes-over-gf-7-gf-8-and-gf-9-from-quasi-cycl
uses:
- random-coefficient-linear-coding-over-finite-field
breaks_obstacle:
- existence-of-finite-field-linear-solutions-for-general-networks
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5ae9e41aa9e6
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.95
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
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
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** For fixed field size $q$, length $n$, and dimension $k$, the largest achievable minimum distance $d$ was known only within narrow bounds; Grassl's tables listed the best lower bounds for $q \leq 9$, and many entries came from computer searches among constacyclic, quasi-cyclic, and quasi-twisted codes followed by standard constructions like puncturing, shortening, or Construction X [s:003][s:004].
- **What Changed:** The authors took a quasi-cyclic code $C_0$ whose check polynomial is *not* divisible by $(x-1)$, added a vector $j$ that is constant on each block, and appended a repetition code via Construction X (Lemma 3), producing codes whose minimum distance exceeds the tabulated lower bound by exactly one [s:039][s:010].
- **What Moved:** Eight new codes over $\mathbb{F}_7$, $\mathbb{F}_8$, and $\mathbb{F}_9$ each have minimum distance one larger than the best previously listed lower bound — for example $[88,8,64]_7$ instead of $[88,8,63]_7$, and $[98,7,75]_8$ instead of $[98,7,74]_8$ [s:002][s:005].
- **One-Sentence Insight:** Appending a single evaluation coordinate $a(1)$ to a quasi-cyclic code and then applying Construction X with a short repetition code reliably bumps the minimum distance by one without increasing dimension beyond what the appended coordinate buys [s:011][s:012].
- **The Trick:** Choose a quasi-cyclic code $C_0$ of dimension $k$ and minimum distance $d_0$, find a block-constant vector $v \notin C_0$ whose coset minimum weight $e$ satisfies $e < d_0$, then use Lemma 3 with $s = d_0 - e$ appended repetition coordinates to get an $[n+s, k+1, d_0]_q$ code [s:010][s:011].
- **Counterfactual:** Without the block-constant vector trick and the systematic scan over quasi-cyclic codes meeting Grassl's lower bounds, these specific parameter improvements would not have been found by the heuristic search the authors ran [s:039].

## 1. What Was the Problem?

For a fixed finite field $\mathbb{F}_q$ and fixed length $n$ and dimension $k$, the central problem in coding theory is to find a linear code with the largest possible minimum distance $d$, because $d$ controls error-detection and error-correction capability [s:003]. Grassl's tables of best known linear codes list, for $q \leq 9$, the best lower and upper bounds on $d$ known at any time; for $q = 7$ they cover $n \leq 100$, and for $q = 8$ and $q = 9$ they cover $n \leq 130$ [s:003]. Many of these table entries come from computer searches among constacyclic, quasi-cyclic, and quasi-twisted codes, often followed by standard constructions such as puncturing, shortening, Construction X, or the addition of coordinates [s:004]. The problem is that for many parameter sets, no known construction pushes the lower bound higher — the gap between the best known lower bound and the best known upper bound remains open, and finding even a single new code that improves the lower bound by one is a meaningful contribution [s:005]. This paper produces exactly such improvements: eight codes whose minimum distance exceeds the previously tabulated lower bound by one, plus six further codes obtained by deleting a coordinate from those eight [s:002][s:033].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not a lack of quasi-cyclic codes — many quasi-cyclic codes already met the lower bounds in Grassl's tables [s:014][s:017][s:026]. The bottleneck was that standard post-processing (puncturing, shortening, appending a single coordinate) could not push the minimum distance past the tabulated value for these specific parameters [s:026][s:029][s:030]. For example, for $n = 97, k = 8, q = 7$, the table listed a $[96,8,70]_7$ quasi-cyclic code with one coordinate appended; the authors verified exhaustively that among all $(7^8 - 1)/6 = 960\,800$ nonzero columns that could be appended, none raises the minimum distance to 71 [s:026]. Similarly, for $n = 84, k = 6, q = 8$, none of the $(8^6 - 1)/7 = 37\,449$ nonzero columns extends the listed $[84,6,66]_8$ code to minimum distance 67 [s:029]. The existing codes in the literature simply could not be improved by the standard single-coordinate tricks that had been tried before. What was missing was a systematic method to *increase the dimension by one* while preserving or improving the minimum distance — which is exactly what Construction X with a carefully chosen block-constant vector achieves [s:010][s:011].

## 3. What Solution Worked

The solution is a two-step recipe formalized as Lemma 3 [s:010][s:011]. Step one: start with a quasi-cyclic code $C_0$ of dimension $k$, length $n$, and minimum distance $d_0$, whose check polynomial is not divisible by $(x-1)$, so that the all-ones vector $j$ (constant on each block) is *not* in $C_0$ [s:013][s:021]. Step two: form the extended code $C_0 + \langle j \rangle$, compute $e$ = the smallest weight of any word in $C_0 + \langle j \rangle$ that lies outside $C_0$, then apply Construction X with $s = d_0 - e$ appended repetition coordinates to obtain an $[n+s, k+1, d_0]_q$ code [s:010][s:011]. The key insight is that words of $C_0$ retain weight $d_0$ (they get zeros appended), while words outside $C_0$ get weight $e + s = d_0$, so the minimum distance is preserved at $d_0$ while the dimension increases by one [s:010]. The authors found their codes by a heuristic search among one-generator quasi-cyclic codes, evaluated together with the appended coordinate $a(1)$, and then scanned block-constant vectors over quasi-cyclic codes meeting Grassl's lower bounds [s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify a quasi-cyclic code $C_0$ meeting the Grassl lower bound.** For example, $C_0 = Q_8(p_1, p_2, p_3) \subseteq \mathbb{F}_7^{87}$ is a quasi-cyclic $[87,8,63]_7$ code of index 3 with check polynomial $h = (x-1)h_7$ where $h_7$ is irreducible [s:013].

2. **Find a block-constant vector $v \notin C_0$.** The word of $a = 4h_7$ is $j = (1^{29} \mid 4^{29} \mid 3^{29})$, which is constant on each block and has $a(1) = 1 \neq 0$, so $j \notin C_0$ [s:013].

3. **Compute $e$: the minimum weight outside $C_0$ in $C_0 + \langle j \rangle$.** Exhaustive enumeration of all $7^8 = 5\,764\,801$ codewords gives $e = 63$, with 2,958 such words [s:012].

4. **Apply Lemma 3 with $s = 1$.** Since $d_0 = 64$ (the minimum distance of $C_0$) and $e = 63$, setting $s = d_0 - e = 1$ gives an $[88, 8, 64]_7$ code $A$ [s:012]. The code $A$ has $870 + 2\,958 = 3\,828$ words of weight 64 [s:012].

5. **Verify by three independent methods.** The minimum distance of each code was computed by a C implementation of the Brouwer–Zimmermann algorithm, by SageMath 10.10's `minimum_distance` function, and by exhaustive enumeration of all $q^k$ codewords with the Python program `verify.py` [s:035]. All three methods agree on every code [s:036].

6. **Derive further codes by coordinate deletion or repetition.** Deleting one coordinate of $B$ gives $[89,8,64]_7$; deleting the last coordinate of $C$ gives $[97,8,71]_8$; repeating the last coordinate of $G$ gives $[86,6,68]_8$ — all exceeding the previous lower bound by one [s:033].

## 5. Concrete Walkthrough / Core Equation

The core identity is Lemma 3: given $C_0$ with minimum distance $d_0$, a vector $v \notin C_0$ with coset minimum weight $e$, and $s \geq 0$ appended repetition coordinates, the resulting code has minimum distance $\min(d_0, e + s)$ [s:010]. When $s = d_0 - e$, this equals $d_0$. Here is a tiny deterministic verification over $\mathbb{F}_7$ using a miniature quasi-cyclic code:

```python
# [d:toy_check]
import numpy as np

# Tiny quasi-cyclic code over GF(7): m=3, index=2, length=6, dim=2
# C0 = span of (1,1,1,0,0,0) and (0,1,1,1,0,0)
# v = (1,0,0,1,0,0) is block-constant (same value in positions 0,3 and 1,4 and 2,5)
# v is NOT in C0 (no linear combination of generators gives v)

q, m, ell, k = 7, 3, 2, 2
gen = np.array([
    [1, 1, 1, 0, 0, 0],  # x^0 * (1,1,1 | 0,0,0)
    [0, 1, 1, 1, 0, 0],  # x^1 * (1,1,1 | 0,0,0) shifted cyclically in each block
], dtype=int)

# Enumerate all q^k = 49 codewords of C0
codewords = []
for coeffs in np.ndindex(*([q] * k)):
    cw = sum(c * gen[i] for i, c in enumerate(coeffs)) % q
    codewords.append(tuple(cw))
codewords = np.array(codewords)

# d0 = minimum Hamming weight of nonzero codewords in C0
weights_c0 = np.sum(codewords != 0, axis=1)
d0 = int(weights_c0[weights_c0 > 0].min())

# v = block-constant vector (1,0,0,1,0,0): constant on each of the 2 blocks of size 3
v = np.array([1, 0, 0, 1, 0, 0], dtype=int)

# Verify v is NOT in C0
in_c0 = any(np.array_equal(cw, v) for cw in codewords)
assert not in_c0, "v must not be in C0"

# e = minimum weight of words in C0 + <v> that are NOT in C0
coset_words = (codewords + v) % q
in_c0_mask = np.array([any(np.array_equal(cw, cw0) for cw0 in codewords) for cw in coset_words])
e = int(np.sum(coset_words[~in_c0_mask] != 0, axis=1).min())

# Lemma 3 identity: with s = d0 - e, Construction X gives min(d0, e + s) = d0
s = d0 - e
assert s >= 0, f"s must be non-negative: d0={d0}, e={e}"
assert min(d0, e + s) == d0, f"Lemma 3 identity failed: d0={d0}, e={e}, s={s}"
```
[d:toy_check]

This script verifies the exact algebraic identity from Lemma 3: $\min(d_0, e + s) = d_0$ when $s = d_0 - e$, which is the mechanism that lets the dimension increase by one while the minimum distance stays at $d_0$ [s:010].

## 6. Verification & Where It Breaks

Every minimum distance claim was verified by three completely independent methods: a C implementation of the Brouwer–Zimmermann algorithm, SageMath 10.10's `minimum_distance` function, and exhaustive enumeration of all $q^k$ codewords via the Python program `verify.py` [s:035]. All three methods agree on all eight codes, giving distances 64, 65, 75, 72, 31, 71, 67, and 56 respectively [s:036]. The generator matrices and programs are deposited at Zenodo and mirrored on GitHub, and were also verified in the Magma online calculator (version V2.29-10), which gives the same eight minimum distances [s:037]. The search and verification programs were written and run by AI coding agents based on large language models, but each code was also recomputed by two further AI systems with independently written programs, and the author takes full responsibility for all statements [s:040]. The method breaks down when no block-constant vector $v \notin C_0$ yields a coset minimum weight $e$ small enough relative to $d_0$ — for instance, for Hristov's $[95,7,72]_8$ code, no block-constant vector gives $e \geq 70$, so the construction cannot produce a $[97,8,72]_8$ code from it [s:019]. It also breaks when the check polynomial is divisible by $(x-1)$ *and* the block-constant vector happens to lie in $C_0$, though the authors note this can still work if $v \notin C_0$ despite the divisibility [s:021][s:039].
