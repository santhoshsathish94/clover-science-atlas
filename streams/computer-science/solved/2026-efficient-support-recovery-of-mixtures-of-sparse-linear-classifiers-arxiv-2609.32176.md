---
schema_version: '2.1'
id: ARXIV-2609.32176
kind: solved_problem
title: Efficient Support Recovery of Mixtures of Sparse Linear Classifiers with Fewer
  Measurements
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: ece14219f461f4f31b38183fe3e2331e78aa03bafbaa256830194e651c234aa2
one_sentence_insight: A mixture of l unknown k-sparse vectors can be fully recovered
  from O(k²l⁴log²n) one-bit queries by splitting into union-support recovery and frequency-based
  individual-support identification.
the_trick: Repeat each measurement vector and its negation enough times so that every
  candidate is sampled at least once (the "All Covered" event), then aggregate all
  signs into a single binary group test that feeds a standard compressed-sensing decoder
  to recover the union support. After the union support is known, construct a singletons-and-pairs
  measurement matrix over the union support and use coordinate and coordinate-pair
  frequency statistics across repeated queries to disentangle which coordinates belong
  to which individual candidate.
counterfactual: Without the repetition-and-aggregation trick, each one-bit measurement
  samples a random candidate, so a single measurement gives no guarantee of hitting
  any particular vector and individual sign outcomes are uninformative. Without the
  frequency-based second stage, even knowing the full union support leaves the combinatorial
  assignment of coordinates to individual candidates unresolved.
enabling_conditions:
- 'Assumption 1 holds: each candidate has at least one coordinate that uniquely identifies
  it (a singleton coordinate appearing in exactly one candidate).'
- The EDOCS-AE matrix universally recovers any kl-sparse signal's support, providing
  a reliable union-support decoder.
- The repetition count R is chosen large enough (R = ceil(l log(2m'lλ))) that the
  All-Covered event holds with high probability for every row.
- Hoeffding concentration applies to frequency estimates over at most 2|β|² pairs,
  enabling reliable singleton and pair identification with R' repetitions.
problem_structure:
  objects: l unknown k-sparse vectors β₁,…,βₗ ∈ ℝⁿ, a one-bit sign oracle that samples
    a random candidate per query, an EDOCS-AE measurement matrix A ∈ ℝ^{m'×n}, and
    a singletons-and-pairs indicator matrix M_{n,β}.
  unknown: The full support of each individual candidate vector βᵢ — i.e., exactly
    which coordinates are nonzero in each βᵢ — plus the union support β = ∪ᵢ supp(βᵢ).
  constraints: Each measurement independently samples one of l candidates uniformly
    at random and returns only the sign of the inner product. No direct access to
    any single candidate's measurements. Assumption 1 guarantees each candidate has
    at least one uniquely identifying coordinate.
  objective: Minimize the total number of one-bit queries m while achieving exact
    support recovery of all l candidates with failure probability at most 2/λ.
  regime: High-dimensional sparse regime where n ≫ k, l, and the query complexity
    scales as m = O(k²l⁴log²(n)log(klλlog n)), which is sublinear in n for fixed k
    and l.
  invariants: 'The union support β is invariant across all candidates and can be recovered
    independently of individual assignments. Coordinate frequency Freq(c) = |{i :
    c ∈ supp(βᵢ)}|/l and pair frequency Freq(c₁,c₂) are invariant structural properties
    that uniquely determine individual supports under Assumption 1.'
failed_attempts:
- approach: Standard one-bit compressed sensing applied directly to each candidate
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Standard one-bit compressed sensing assumes measurements come from
    a single fixed sparse vector, so each sign measurement directly constrains that
    vector's support. In the mixture setting, each measurement independently samples
    one of l candidates, meaning a single measurement tells you almost nothing about
    any specific βᵢ because you do not even know which candidate was queried.
  span: s:003
- approach: Naive repetition without sign aggregation
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: A naive approach would need O(l) repetitions per measurement just
    to have a chance of hitting each candidate, but without aggregation, individual
    sign outcomes are noisy and uninformative, making it impossible to extract reliable
    support information from the repeated measurements.
  span: s:005
- approach: Union-support recovery alone without individual assignment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Even if you recover the union support β = ∪ᵢ supp(βᵢ), you still
    face the combinatorial problem of assigning each coordinate in β to the correct
    candidate vector(s), which requires additional structural information beyond what
    the union support provides.
  span: s:012
operator_interface:
  requires:
  - l unknown k-sparse vectors in R^n with at most k nonzero entries each
  - Access to a one-bit sign oracle that samples one of l candidates uniformly per
    query
  - Each candidate has at least one coordinate unique to it (Assumption 1)
  - Known upper bounds on l, k, n, and target failure probability lambda
  produces:
  - Exact union support of all l candidate vectors
  - Exact individual support assignment for each candidate vector
  - Total query complexity O(k^2 l^4 log^2(n) log(kl*lambda*log(n)))
  - Decoding complexity O(km)
  conflicts_with:
  - Two or more candidates sharing identical supports (no frequency-based disambiguation
    possible)
  - Candidates whose sparsity k is unbounded relative to n (decoder assumptions violated)
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Recover the union and individual supports of l unknown k-sparse
    vectors from a one-bit sign oracle that samples one of l candidates per query,
    by repeating each measurement enough times to guarantee coverage of every candidate
    (concentration via coupon-collector bound), aggregating signs into a binary group
    test decoded by a sparse-support algorithm, then resolving individual assignments
    via coordinate and coordinate-pair frequency estimation (concentration via Hoeffding
    bound).

    '
  before_state: 'l unknown k-sparse vectors in R^n, accessible only through a one-bit
    oracle that returns the sign of an inner product with a randomly sampled candidate;
    no measurement is guaranteed to target any specific candidate.

    '
  obstacle: 'Each measurement independently samples one of l candidates, so a single
    sign outcome is uninformative about any particular candidate; recovering the union
    support requires ensuring every candidate is hit, and recovering individual supports
    requires disentangling which coordinates belong to which candidate beyond the
    union.

    '
  transformation: 'Stage 1 — Repeat each measurement row and its negation R = ceil(l
    * log(2*m''*l*lambda)) times so that by a coupon-collector / union-bound argument
    every candidate is sampled at least once (the "All Covered" event, probability
    >= 1 - 1/lambda); aggregate the 2R signs into a single binary group test (all-positive
    = disjoint from union support, any-negative = intersects); feed aggregated outputs
    into a sparse-support decoder to recover the union support. Stage 2 — Construct
    a singletons-and-pairs indicator matrix over the recovered union support, repeat
    R'' = ceil(2*l^2 * log(4*k^2*l^2*lambda)) times, estimate coordinate and pair
    frequencies via Hoeffding concentration, identify singleton coordinates (frequency
    ~ 1/l), merge them into candidate groups via pair frequencies, and assign remaining
    coordinates.

    '
  invariant_exploited: 'The coupon-collector property guarantees that R repetitions
    suffice to cover all l candidates with high probability; the sign-aggregation
    step exploits the fact that a measurement vector disjoint from the union support
    yields all-positive signs regardless of which candidate is sampled, while any
    intersection yields at least one negative sign with high probability; frequency
    estimation exploits Hoeffding concentration to distinguish 1/l from higher frequencies
    with O(l^2 log) samples.

    '
  cost_paid: 'O(k^2 l^4 log^2(n) log(kl*lambda*log(n))) total one-bit queries (quartic
    in l, quadratic in k); O(km) decoding time; failure probability 2/lambda; requires
    known bounds on l, k, n, and lambda; requires Assumption 1 (each candidate has
    at least one unique coordinate).

    '
  preconditions:
  - Each of the l candidate vectors has at most k nonzero entries in R^n
  - Each candidate has at least one coordinate appearing in no other candidate (unique-coordinate
    / Assumption 1)
  - Upper bounds on l, k, n, and target failure probability are known a priori
  - A universal sparse-support decoder exists for kl-sparse signals from m' = O(k^2
    l^2 log^2 n) measurements
  failure_modes:
  - Two or more candidates share identical supports, making frequency-based disambiguation
    impossible
  - Sparsity k is too large relative to n, violating the decoder's universal recovery
    guarantee
  - lambda is set too small (insufficient repetitions), causing the All-Covered event
    or Hoeffding concentration to fail
  - Accidental zeros (measurement intersects union support but has zero inner product
    with every sampled candidate) degrade frequency estimates, though the R' repetition
    bound absorbs this in practice
sources:
- id: ARXIV-2609.32176
  title: Efficient Support Recovery of Mixtures of Sparse Linear Classifiers with
    Fewer Measurements
  url: https://arxiv.org/abs/2609.32176
solves:
- P-efficient-support-recovery-of-mixtures-of-sparse-linear-
uses:
- repetition_negation_pair_coverage
- sign_aggregation_to_group_test
- sparse_support_decoder
- frequency_based_coordinate_assignment
breaks_obstacle:
- unknown_candidate_per_measurement
- union_support_to_individual_support_assignment
depends_on: []
combines_with:
- PMC-4015143
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.72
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A mixture of $l$ unknown $k$-sparse vectors in $\mathbb{R}^n$ can be fully recovered—both the union support and each individual support—using only $m = O(k^2 l^4 \log^2(n) \log(kl\lambda \log n))$ one-bit queries by splitting the task into a union-support recovery stage and a frequency-based individual-support identification stage [s:024].
- **The Trick:** Repeat each measurement vector and its negation enough times so that every candidate vector is sampled at least once (the "All Covered" event), then aggregate signs into a binary group test that feeds a standard compressed-sensing decoder to recover the union support; afterwards, exploit coordinate and coordinate-pair frequencies across candidates to disentangle individual supports [s:003][s:005][s:012].
- **Counterfactual:** Without the repetition-and-aggregation trick, each one-bit measurement samples a random candidate, so a single measurement gives no guarantee of hitting any particular vector; without the frequency-based second stage, even knowing the union support leaves the assignment of coordinates to individual candidates unresolved [s:003][s:012].

## 1. What Was the Problem?

We are given $l$ unknown $k$-sparse vectors $\beta_1, \ldots, \beta_l \in \mathbb{R}^n$ (each with at most $k$ nonzero entries), and we can query a one-bit oracle: each query picks a measurement vector, then independently samples one of the $l$ candidates uniformly at random, and returns only the sign of the inner product [s:001][s:003]. The goal is to recover the full support of every candidate vector—that is, exactly which coordinates are nonzero in each $\beta_i$—using as few measurements as possible [s:024]. This is harder than standard one-bit compressed sensing because measurements are never taken against a single fixed sparse vector; instead, each measurement independently samples one of $l$ candidates, so repeated measurements of the same vector may correspond to different candidates [s:003]. The problem is formalized under Assumption 1, which guarantees that certain coordinates uniquely identify each candidate vector [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Standard one-bit compressed sensing assumes measurements come from a single fixed sparse vector, so each sign measurement directly constrains that vector's support [s:003]. In the mixture setting, each measurement independently samples one of $l$ candidates uniformly at random, meaning a single measurement of a given row $A^j$ tells you almost nothing about any specific $\beta_i$—you don't even know which candidate was queried [s:003]. A naive approach would need $O(l)$ repetitions per measurement just to have a chance of hitting each candidate, but without aggregation, individual sign outcomes are noisy and uninformative [s:005]. Furthermore, even if you recover the union support $\beta = \bigcup_{i=1}^l \supp(\beta_i)$, you still face the combinatorial problem of assigning each coordinate in $\beta$ to the correct candidate vector(s), which requires additional structural information beyond what the union support provides [s:012].

## 3. What Solution Worked

The solution is a two-stage adaptive scheme [s:001][s:025]. **Stage 1** recovers the union support $\beta$ by repeating each measurement vector $A^j$ and its negation $-A^j$ exactly $R = \lceil l \log(2m'l\lambda) \rceil$ times, where $m' = O(k^2 l^2 \log^2 n)$ is the EDOCS-AE matrix size [s:002][s:007]. After aggregation, each measurement becomes a binary group test: all $+1$ signs mean the measurement is disjoint from $\beta$, while any $-1$ means intersection [s:005]. The aggregated result vector $y^0$ is fed into the EDOCS-AE decoder to recover $\beta$ [s:009]. **Stage 2** recovers individual supports by constructing a singletons-and-pairs measurement matrix $M_{n,\beta}$, repeating it $R' = \lceil 2l^2 \log(4k^2 l^2 \lambda) \rceil$ times, and using frequency statistics to identify which coordinates are singletons (appearing in exactly one candidate) and how they group together [s:017][s:020][s:023]. The total query complexity is $m = O(k^2 l^4 \log^2(n) \log(kl\lambda \log n))$ with decoding complexity $O(km)$ [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Construct the EDOCS-AE matrix** $A \in \mathbb{R}^{m' \times n}$ with $m' = O(k^2 l^2 \log^2 n)$, which universally recovers any $kl$-sparse signal's support [s:002].
2. **Repeat each row** $A^j$ and $-A^j$ exactly $R = \lceil l \log(2m'l\lambda) \rceil$ times to ensure the global AC event: every candidate $\beta_i$ is sampled at least once for every row, with probability $\geq 1 - 1/\lambda$ [s:007][s:028][s:029].
3. **Aggregate signs** into $y^0_i = 0$ if all $2R$ signs are $+1$, else $y^0_i = 1$, converting noisy random-candidate measurements into a clean group test on the union support [s:009].
4. **Decode** $y^0$ via the EDOCS-AE decoder to recover the union support $\beta$, which is correct even in the presence of accidental zeros [s:009][s:011][s:034].
5. **Build the singletons-and-pairs matrix** $M_{n,\beta}$: rows are indicator vectors for each coordinate in $\beta$ (singletons) and each pair of coordinates in $\beta$ (pairs) [s:017][s:019].
6. **Repeat** $M_{n,\beta}$ and $-M_{n,\beta}$ each $R' = \lceil 2l^2 \log(4k^2 l^2 \lambda) \rceil$ times, then use Hoeffding's inequality to estimate frequencies with failure probability $< 1/\lambda$ [s:020][s:023][s:039].
7. **Identify singletons** as coordinates whose frequency is approximately $1/l$ (fewer than $1.5R'/l$ negative signs), then **merge** singletons into groups by checking pair frequencies, and finally **assign** remaining non-singleton coordinates via singleton–non-singleton pair queries [s:013][s:027].

## 5. Concrete Walkthrough / Core Equation

Let us walk through a tiny deterministic example using the setup from the paper's own example [s:014]. We have $l=3$ candidates, $n=10$ coordinates, and:

$$\beta_1 = [0,1,0,0,0,0,1,1,0,0],\quad \beta_2 = [0,0,1,0,0,0,0,1,1,0],\quad \beta_3 = [1,0,0,1,1,0,1,1,1,0]$$

The union support is $\beta = \{1,2,3,4,5,7,8,9\}$ [s:014]. Coordinates 2, 3, and 1 are singletons (each appears in exactly one candidate). Coordinates 4 and 5 also appear only in $\beta_3$, so $\{1,4,5\}$ form a singleton group for candidate 3. Coordinate 7 appears in $\beta_1$ and $\beta_3$, coordinate 8 in all three, and coordinate 9 in $\beta_2$ and $\beta_3$ [s:014][s:015].

The frequency of a coordinate $c$ across the $l=3$ candidates is $\text{Freq}(c) = |\{i : c \in \supp(\beta_i)\}| / l$. For a singleton, this equals $1/3$. For coordinate 8, it equals $3/3 = 1$. The pair frequency $\text{Freq}((c_1, c_2))$ counts how many candidates contain both coordinates, divided by $l$ [s:017][s:021].

```python
# [d:toy_check]
import numpy as np

# Three sparse vectors from the paper's example [s:014]
beta1 = np.array([0,1,0,0,0,0,1,1,0,0])
beta2 = np.array([0,0,1,0,0,0,0,1,1,0])
beta3 = np.array([1,0,0,1,1,0,1,1,1,0])
B = np.array([beta1, beta2, beta3])
l, n = 3, 10

# Union support (0-indexed)
union_support = set(np.where(B.any(axis=0))[0])
assert union_support == {0,1,2,3,4,6,7,8}, "Union support mismatch"

# Coordinate frequencies (0-indexed)
freq = B.sum(axis=0) / l

# Singletons: coordinates appearing in exactly 1 candidate
singletons = set(np.where(freq == 1/l)[0])
assert singletons == {0,1,2,3,4}, "Singleton set mismatch"

# Pair frequency for (0,3): only beta3 has both coords 0 and 3 -> 1/3
pair_03 = np.sum((B[:,0] == 1) & (B[:,3] == 1)) / l
assert pair_03 == 1/l, f"Pair freq (0,3) should be 1/3, got {pair_03}"

# Pair frequency for (0,6): only beta3 has both coords 0 and 6 -> 1/3
# (beta1 has coord 6 but NOT coord 0; beta3 has BOTH)
pair_06 = np.sum((B[:,0] == 1) & (B[:,6] == 1)) / l
assert pair_06 == 1/l, f"Pair freq (0,6) should be 1/3, got {pair_06}"

# Pair frequency for (6,7): beta1 and beta3 have both coords 6 and 7, but beta2 does NOT
# beta1 has 6,7; beta2 has 7 but NOT 6; beta3 has 6,7 -> 2/3
pair_67 = np.sum((B[:,6] == 1) & (B[:,7] == 1)) / l
assert abs(pair_67 - 2/3) < 1e-9, f"Pair freq (6,7) should be 2/3, got {pair_67}"

# Verify repetition bound: R = ceil(l * log(2*m'*l*lambda))
import math
m_prime, lam = 100, 10
R = math.ceil(l * math.log(2 * m_prime * l * lam))
assert R == math.ceil(3 * math.log(6000)), f"R mismatch: got {R}"

print(f"All checks passed. R={R}, singletons={singletons}")
```

## 6. Verification & Where It Breaks

**Correctness guarantees.** The first stage succeeds with probability $\geq 1 - 1/\lambda$ by the global AC event lemma [s:007][s:028][s:029]. Accidental zeros—where a measurement vector intersects $\beta$ but has zero inner product with every candidate—are handled by the EDOCS-AE decoder's structural properties: true elements of $\beta$ are retained because they have at least $d''/2$ unique support entries in $A''$, while false positives are removed because they have fewer than $d''/2$ [s:036][s:037][s:038]. The second stage succeeds with probability $\geq 1 - 1/\lambda$ by Hoeffding's inequality applied to at most $2|\beta|^2$ frequency estimates, requiring $R' \geq 2l^2 \log(4k^2 l^2 \lambda)$ repetitions [s:023][s:039][s:042].

**Where it breaks.** The scheme relies on Assumption 1, which guarantees that each candidate has at least one coordinate that uniquely identifies it (a "singleton" in the paper's sense) [s:012]. If two candidates share identical supports, no frequency-based method can distinguish them. The accidental zero issue, while handled for union support recovery, could in principle cause false negatives in frequency estimation if a measurement vector intersects $\beta$ but returns all $+1$ signs—but the $R'$ repetition and Hoeffding bound absorb this [s:010][s:039]. The total failure probability is $2/\lambda$, combining both stages [s:024][s:041].
