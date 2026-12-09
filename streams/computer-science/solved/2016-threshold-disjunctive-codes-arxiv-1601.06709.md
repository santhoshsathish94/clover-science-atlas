---
schema_version: '2.1'
id: ARXIV-1601.06709
kind: solved_problem
title: Threshold Disjunctive Codes
year: 2016
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: c8c2dd28b374517aa0554c8e695c233efc8303956fdae29a2601d5126eb1c734
raw_observation:
  what_was_getting_in_the_way: Classical non-adaptive group testing demands full identification of the
    defective set, which forces the decoder to depend on the code structure and its size [s:006]. Prior
    weaker models only bounded the response weight for small subsets and imposed no condition forcing
    larger subsets above the threshold, so they cannot separate the two regimes [s:010], [s:023].
  what_changed: The authors added a single threshold parameter T and decided only whether the defective
    set has size at most s or exceeds s by comparing the count of positive responses p against T [s:002].
    They proved existence via random coding over a constant-weight ensemble instead of constructing codes
    explicitly [s:016].
  what_moved: The optimal rate of threshold disjunctive codes now has lower-bound asymptotics log₂(e)/(4s³)(1+o(1))
    as s→∞, versus 16·log₂(s)/s⁴(1+o(1)) for the Kautz–Singleton family [s:015].
one_sentence_insight: A binary code is a threshold disjunctive s^T-code exactly when every ≤s-subset of
  codewords has disjunctive-sum weight ≤T and every ≥(s+1)-subset has weight ≥T+1.
the_trick: The authors relaxed the full identification requirement down to a single yes/no threshold decision,
  which reduces the design constraint to a clean weight-separation property at a single boundary T. They
  then proved existence non-constructively by drawing codewords i.i.d. from a constant-weight ensemble
  E(N,t,Q), classifying subsets as "bad" when their disjunctive-sum weight crosses T in the wrong direction,
  and showing that if the expected number of bad codewords yields P₀≤1/2 then a valid code of size at
  least t/2 must exist. Optimizing the ensemble parameters Q and τ over the admissible region produces
  the asymptotic rate bound.
counterfactual: Without the threshold relaxation, one must still decode the exact defective set, paying
  the full identification complexity tied to code size t [s:006]. Without the random-coding existence
  argument, no explicit construction achieving the improved rate is known, leaving the achievable rate
  uncharacterized [s:024].
enabling_conditions:
- The decision problem is relaxed from full set identification to a single threshold comparison on the
  count of positive responses.
- Codewords are drawn i.i.d. from a constant-weight ensemble E(N,t,Q), enabling probabilistic bad-event
  analysis.
- The admissible region for (Q,τ) is pinned by conditions P₁=0 when τ>sQ and P₂=0 in the complementary
  regime [s:019].
- The logarithmic asymptotics of the bad-subset probability via the function A(s,Q,q) are available to
  optimize the rate bound [s:019].
problem_structure:
  objects: A binary (N×t) test matrix X whose columns are codewords (elements) and rows are group tests;
    subsets S of codewords; the disjunctive-sum (logical OR) weight |x(S)| of each subset's response vector.
  unknown: The optimal achievable rate R_Thr(s) of threshold disjunctive s^T-codes as s→∞, and the existence
    of codes meeting it.
  constraints: Every ≤s-subset must have disjunctive-sum weight ≤T; every ≥(s+1)-subset must have weight
    ≥T+1 [s:008]. Codewords are constant-weight words of weight ⌊QN⌋ drawn from the ensemble E(N,t,Q)
    [s:016].
  objective: Prove a lower bound on R_Thr(s) by showing that a valid threshold disjunctive code exists
    with rate approaching log₂(e)/(4s³)(1+o(1)) as s→∞.
  regime: Asymptotic regime s→∞ with N tests, t codewords, and ensemble parameters Q and τ optimized over
    the admissible region; the rate is measured as (log₂ t)/N.
  invariants: The weight-separation property at threshold T is the invariant that must hold for all subsets
    regardless of which specific codewords are drawn; the constant-weight structure of the ensemble is
    preserved throughout the probabilistic analysis.
failed_attempts:
- approach: Classical disjunctive s-codes requiring full identification of the defective set
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A disjunctive s-code guarantees that the disjunctive sum of any s codewords covers those
    and only those codewords in the sum, which enables identification of S but is far stronger than counting
    [s:004], [s:006]. This over-constrains the code, making it harder to achieve high rates for the simpler
    threshold decision task.
  span: s:004
- approach: Weaker model from reference [4] bounding only the response weight for |S|≤s
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The weaker model only bounded the response weight for |S|≤s and imposed no condition
    forcing (s+1)-subsets above T, so it cannot separate the two regimes [s:010], [s:023]. Without a lower
    bound on larger subsets, the threshold comparison is ambiguous.
  span: s:010
- approach: Explicit Kautz–Singleton construction from Reed–Solomon codes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The explicit Kautz–Singleton construction needs λ≥s(s+1)/2-type conditions and yields
    rate at most 16·log₂(s)/s⁴(1+o(1)) [s:013], [s:015], which is asymptotically worse than the random-coding
    bound of log₂(e)/(4s³)(1+o(1)).
  span: s:013
- approach: Known upper bounds from reference [4] applied to R_Thr(s)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The known upper bounds from [4] are inessential for R_Thr(s), leaving the achievable
    rate uncharacterized [s:024]. They do not provide a tight characterization of the threshold-disjunctive
    rate.
  span: s:024
operator_interface:
  requires:
  - A binary test matrix encoding elements into non-adaptive group tests
  - A known bound s on the maximum number of defective elements in the acceptable regime
  - A constant-weight ensemble parameterized by (N, t, Q) with Q in (0,1)
  produces:
  - A threshold decision rule comparing positive-response count p against T to decide |S| <= s vs |S|
    > s
  - An existence-certified code of length N and size >= t/2 achieving rate R_Thr(s) >= log2(e)/(4s^3)(1+o(1))
  conflicts_with:
  - When a tight upper bound on R_Thr(s) is needed (remains open)
  - When the admissible (Q, tau) region is empty because tau <= sQ or tau is above the complementary threshold
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Relax a full-identification requirement to a binary threshold decision by introducing
    a single scalar cutpoint T on a summary statistic, then prove existence of a code satisfying the two-sided
    separation property via random coding over a constant-weight ensemble with bad-event probability analysis.

    '
  before_state: 'A combinatorial identification problem requiring exact recovery of a subset S from non-adaptive
    binary responses, where the decoder must invert the code structure X and its cardinality t.

    '
  obstacle: 'Full identification demands a disjunctive-s-code property (stronger than counting), tying
    the achievable rate to the code''s structural complexity and yielding only O(log s / s^4) rate for
    explicit constructions.

    '
  transformation: '(1) Replace full identification with a threshold test: compare count of positive responses
    p against T. (2) Define the two-sided separation property: every s-subset has union weight <= T and
    every (s+1)-subset has weight >= T+1. (3) Sample codewords i.i.d. from the constant-weight ensemble
    E(N,t,Q). (4) Classify bad events for s-subsets and (s+1)-subsets, bound their expected counts via
    P_0, P_1, P_2, and show P_0 <= 1/2 certifies existence. (5) Optimize Q and tau to maximize the rate.

    '
  invariant_exploited: 'The inclusion-exclusion identity for constant-weight codes: the union weight of
    k codewords with pairwise dot product lambda satisfies |x(i) vee x(j)| = 2w - lambda, reducing the
    separation condition to a constraint on maximum pairwise overlap. The probabilistic method exploits
    linearity of expectation over the ensemble to bound the expected number of bad subsets without explicit
    construction.

    '
  cost_paid: 'Existence is non-constructive: the proof certifies a code of size >= t/2 but does not yield
    an efficient algorithm to find it. The rate bound is a lower bound only; tight upper bounds on R_Thr(s)
    remain open. The optimization over (Q, tau) requires the admissible region where P_1 = 0 and P_2 =
    0 to be non-empty, constraining the achievable parameters.

    '
  preconditions:
  - Tests are non-adaptive and binary (each test returns 1 if at least one defective is present)
  - The acceptable regime is parameterized by a known integer bound s on the number of defectives
  - Codewords are drawn from a constant-weight ensemble with weight parameter Q*N
  - The threshold T is chosen as ws for constant-weight codes of weight w
  failure_modes:
  - When s is unknown or unbounded, the threshold parameter T cannot be set and the two-sided separation
    property is undefined
  - When the admissible (Q, tau) region is empty (tau <= sQ or tau above complementary threshold), no
    valid code is certified
  - The function A(s,Q,q) equals zero at q = 1-(1-Q)^s, causing the rate bound to degenerate at that boundary
  - Non-constructive existence means no polynomial-time decoder is guaranteed; practical deployment requires
    explicit constructions with potentially worse rate
sources:
- id: ARXIV-1601.06709
  title: Threshold Disjunctive Codes
  url: https://arxiv.org/abs/1601.06709
solves:
- P-threshold-disjunctive-codes
uses:
- constant-weight-random-coding-existence
- threshold-decision-relaxation
breaks_obstacle:
- full-identification-complexity-in-group-testing
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f7f77bc1dede
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 61.22
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Classical non-adaptive group testing demands full identification of the defective set $\mathcal{S}$, which forces the decoder to depend on the code structure $X$ and its size $t$ [s:006].
- **What Changed:** The authors added a single threshold parameter $T$ and decided only whether $|\mathcal{S}|\le s$ or $|\mathcal{S}|>s$ by comparing the count of positive responses $p$ against $T$ [s:002].
- **What Moved:** The optimal rate $R_{\text{Thr}}(s)$ of threshold disjunctive codes now has lower-bound asymptotics $\frac{\log_{2}e}{4s^{3}}(1+o(1))$ as $s\to\infty$, versus $\frac{16\log_{2}s}{s^{4}}(1+o(1))$ for the Kautz–Singleton family [s:015].
- **One-Sentence Insight:** A binary code is a threshold disjunctive $s^{T}$-code exactly when every $\le s$-subset of codewords has disjunctive-sum weight $\le T$ and every $\ge s+1$-subset has weight $\ge T+1$ [s:008].
- **The Trick:** Prove existence by random coding over the constant-weight ensemble $E(N,t,Q)$ instead of constructing codes explicitly [s:016].
- **Counterfactual:** Without the threshold relaxation, one must still decode the exact defective set, paying the full identification complexity tied to code size $t$ [s:006].

## 1. What Was the Problem?
A circuit of size $t$ is $s$-active if at most $s$ of its elements are defective, and must be replaced otherwise [s:002]. One runs $N$ non-adaptive group tests encoded as a binary $(N\times t)$ matrix $X$, where column $\textbf{x}(j)$ is element $j$ and row $\textbf{x}_{i}$ is test $i$ [s:006]. A test returns $1$ if its group contains at least one defective element, so the response vector is exactly $\textbf{x}(\mathcal{S})$ [s:006]. The goal is to decide the *number* of defectives without knowing $X$, using only a comparison of a fixed threshold $T$ with the number of positive responses $p$ [s:002]. This requires a code in which the weight $|\textbf{x}(\mathcal{S})|$ of the response vector is separated at $T$ between the $\le s$ and $\ge s+1$ regimes [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
A disjunctive $s$-code guarantees that the disjunctive sum of any $s$ codewords covers those and only those codewords in the sum, which enables identification of $\mathcal{S}$ but is far stronger than counting [s:004], [s:006]. The weaker model of [4] only bounded the response weight for $|\mathcal{S}|\le s$ and imposed no condition forcing $(s+1)$-subsets above $T$, so it cannot separate the two regimes [s:010], [s:023]. The explicit Kautz–Singleton construction from Reed–Solomon codes needs $\lambda\ge s(s+1)/2$-type conditions and yields rate at most $\frac{16\log_{2}s}{s^{4}}(1+o(1))$ [s:013], [s:015]. The known upper bounds from [4] are inessential for $R_{\text{Thr}}(s)$, leaving the achievable rate uncharacterized [s:024].

## 3. What Solution Worked
The authors defined threshold disjunctive $s^{T}$-codes and proved existence via the ensemble $E(N,t,Q)$ of binary codes of length $N$ and size $t$ whose codewords are chosen independently and equiprobably from all $\binom{N}{\lfloor QN\rfloor}$ words of weight $\lfloor QN\rfloor$ [s:016]. An $s$-subset is called bad if its disjunctive sum has weight greater than $\lfloor\tau N\rfloor$, and an $(s+1)$-subset is bad if its sum has weight not greater than $\lfloor\tau N\rfloor$ [s:016], [s:017]. If the expected number of bad codewords gives $P_{0}\le 1/2$, a valid $s^{\tau}$-code of length $N$ and size at least $t/2$ exists [s:018]. Optimizing over $Q$ and $\tau$ gives the rate bound with asymptotics $\frac{\log_{2}e}{4s^{3}}(1+o(1))$ [s:015], [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the threshold property: for every $\mathcal{S}\subset[t]$, $|\textbf{x}(\mathcal{S})|\le T$ when $|\mathcal{S}|\le s$ and $|\textbf{x}(\mathcal{S})|\ge T+1$ when $|\mathcal{S}|\ge s+1$ [s:008].
2. Note that for a constant-weight code of weight $w$ with maximal dot product $\lambda$, any $s$-subset sum has weight at most $T\triangleq ws$, and any $(s+1)$-subset sum is lower bounded accordingly [s:012].
3. Fix the ensemble $E(N,t,Q)$ with codewords drawn equiprobably from the $\binom{N}{\lfloor QN\rfloor}$ constant-weight words [s:016].
4. Classify bad events: $s$-subsets bad when weight exceeds $\lfloor\tau N\rfloor$, $(s+1)$-subsets bad when weight does not exceed $\lfloor\tau N\rfloor$ [s:016], [s:017].
5. Use $P_{0}(N,t,Q,s,\tau)$, $P_{1}(N,Q,s,\tau)$, $P_{2}(N,Q,s,\tau)$; if $P_{0}\le 1/2$ a good code of size at least $t/2$ exists [s:018].
6. Note $P_{1}=0$ when $\tau>sQ$ and $P_{2}=0$ when $\tau$ is below the complementary threshold, which pins the admissible region [s:019].
7. Apply the logarithmic asymptotics of $P\{W_{s,k}\}$ via the function $\mathcal{A}(s,Q,q)$ to obtain the lower bound on the rate [s:019].
8. Optimize with $Q\triangleq d/s^{2}$, $c<d<c+2$, and $d=c+1$ to reach the $\frac{\log_{2}e}{4s^{3}}(1+o(1))$ asymptotic [s:022], [s:015].

## 5. Concrete Walkthrough / Core Equation
Take $N=7$, $t=3$, $s=1$, $w=2$, so the threshold is $T=ws=2$ [s:012]. Every single codeword has weight $w=2\le T$, satisfying the $s$-subset condition [s:008]. For $s+1=2$, the union weight is $|\textbf{x}(i)\bigvee\textbf{x}(j)|=2w-\lambda=4-\lambda$, which must be $\ge T+1=3$, forcing $\lambda\le 1$ [s:012]. The three columns below are pairwise dot-product $1$, so the code is a valid threshold disjunctive $1^{2}$-code [s:008].

```python
# [d:toy_check]
import numpy as np

# N=7 tests, t=3 elements, constant weight w=2, s=1, threshold T=w*s=2
X = np.array([
    [1, 1, 1],  # test 1
    [1, 0, 0],  # test 2
    [0, 1, 0],  # test 3
    [0, 0, 1],  # test 4
    [0, 0, 0],  # test 5
    [0, 0, 0],  # test 6
    [0, 0, 0],  # test 7
], dtype=int).T          # shape (t, N) = (3, 7)

w, s, T = 2, 1, 2 * 1    # threshold T = w*s from the constant-weight bound

# (a) every codeword has weight w = 2 <= T  (s-subset condition)
assert np.all(X.sum(axis=1) == w)
assert np.all(X.sum(axis=1) <= T)

# (b) every pair (s+1 = 2 subset) has union weight >= T+1 = 3
for i in range(X.shape[0]):
    for j in range(i + 1, X.shape[0]):
        union = np.logical_or(X[i], X[j])
        assert union.sum() >= T + 1

# (c) identity: |x(i) vee x(j)| = 2w - lambda, with lambda = 1 here
lam = int(np.dot(X[0], X[1]))
assert lam == 1
assert int(np.logical_or(X[0], X[1]).sum()) == 2 * w - lam == 3
```
[d:toy_check]

## 6. Verification & Where It Breaks
Existence is certified only when the bad-codeword probability satisfies $P_{0}\le 1/2$, which guarantees a code of length $N$ and size at least $t/2$ [s:018]. The bound requires $P_{1}(N,Q,s,\tau)=0$ when $\tau>sQ$ and $P_{2}(N,Q,s,\tau)=0$ in the complementary regime, so $\tau$ and $Q$ must lie inside the region where the maximum is searched [s:019], [s:021]. The function $\mathcal{A}(s,Q,q)$ decreases on $q\in[Q,1-(1-Q)^{s}]$, increases on $q\in[1-(1-Q)^{s},\min\{1,sQ\}]$, and equals $0$ at $q=1-(1-Q)^{s}$, which is where the bound degenerates [s:020]. The optimal asymptotic uses $Q\triangleq d/s^{2}$ with $c<d<c+2$ and $d=c+1$, and the constant $\frac{1}{2}$ is attained as $c\to\infty$ [s:022], [s:023]. Nontrivial upper bounds on $R_{\text{Thr}}(s)$ remain an open problem [s:025].
