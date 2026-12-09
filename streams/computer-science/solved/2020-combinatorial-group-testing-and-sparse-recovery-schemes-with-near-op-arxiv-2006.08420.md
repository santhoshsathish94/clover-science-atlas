---
schema_version: '2.1'
id: ARXIV-2006.08420
kind: solved_problem
title: Combinatorial Group Testing and Sparse Recovery Schemes with Near-Optimal Decoding Time
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4ebe1ced567a414ffe4cf738166abb10abaa537f0e6efedbf7d15b79db3d7010
raw_observation:
  what_was_getting_in_the_way: Prior constructions of efficiently decodable disjunct and list-disjunct
    matrices relied on list-recoverable codes and the list-decoding view of pseudorandom objects such
    as expanders and extractors, which brought relatively large constants and many parameters to fine-tune,
    and yielded decoding time either quadratic in k or linear in the universe size n [s:005][s:024].
  what_changed: 'The authors introduced a clean, novel construction based on a single unifying theorem
    (Theorem 3.1): there exists a row-optimal (k, 5k log(n/k))-list-disjunct matrix whose decoding procedure
    is extremely efficient, avoiding list-recoverable codes entirely [s:024].'
  what_moved: Decoding time for list-disjunct matrices dropped from k² · poly(log n) to O(k log²(n/k))
    while simultaneously achieving the optimal O(k log(n/k)) number of rows, matching the information-theoretic
    lower bound Ω(k log(n/k)) [s:019][s:042][s:034].
one_sentence_insight: A vertical stack of hash-based submatrices, each placing every column into exactly
  one row, enables optimal measurement count and near-linear decoding without any coding-theoretic machinery.
the_trick: Each submatrix M^(ℓ) maps n columns to Ck rows via a hash function with exactly one non-zero
  entry per column, so the decoder only needs to examine O(k log(n/k)) candidate rows per submatrix rather
  than scanning all n columns. A column is flagged as a candidate defective only if its assigned row is
  positive in every submatrix, which prunes the search space from n down to O(k log(n/k)) candidates.
  This replaces all prior expander/extractor/list-recoverable-code machinery with elementary probabilistic
  arguments based on first principles [s:040][s:005][s:025].
counterfactual: Without this identification-matrix decomposition, one would remain stuck with list-recoverable
  code constructions whose decoding time scales quadratically in k, leaving a persistent gap between measurement-optimal
  and time-optimal group testing [s:003][s:024]. The naive decoder would still need to scan all n columns
  at cost O(n · max_i |supp(M^i)|), which is exponentially slower than the number of measurements m [s:035][s:036].
enabling_conditions:
- Each submatrix has exactly one non-zero entry per column, enabling O(1) row lookup per column per submatrix
- The number of submatrices is log(n/k), giving total column weight O(log(n/k)) and total rows O(k log(n/k))
- Hash functions map columns to rows with sufficient randomness so that the list-disjunct property holds
  with high probability via first-principles probabilistic arguments
- The sparsity regime k ≤ γn holds for a constant γ, so that k log(n/k) ≪ n and sublinear decoding is
  meaningful
problem_structure:
  objects: A binary incidence matrix M ∈ {0,1}^{m×n} encoding which items appear in which group tests,
    and a binary measurement vector y = M ⊙ x where x is the indicator vector of up to k defective items
    among n.
  unknown: The set of up to k defective items (or a small superset containing them) must be identified
    from the measurement outcome y using as few tests m and as little decoding time as possible.
  constraints: Tests are non-adaptive (all designed before any outcome is seen). The matrix must satisfy
    either k-disjunct (exact identification) or (k,ℓ)-list-disjunct (output a list of size ≤ k+ℓ containing
    all defectives). The sparsity regime requires k ≤ γn for a constant γ.
  objective: Minimize the number of rows m (measurements) while achieving decoding time near-linear in
    m, i.e., O(m) or O(m · polylog) rather than O(n) or O(k² polylog n).
  regime: Sparse regime where k ≪ n, specifically k = O(n^δ) for some δ < 1, with m = Θ(k log(n/k)) measurements
    and decoding time O(k log²(n/k)).
  invariants: Each column of each submatrix has exactly one non-zero entry (one-hot structure per submatrix).
    The total number of non-zeros per column across all submatrices is O(log(n/k)). The list-disjunct
    property guarantees the output list always contains all true defectives with high probability.
failed_attempts:
- approach: Naive column-scanning decoder for any disjunct or list-disjunct matrix
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The naive decoder must check all n columns, costing O(n · max_i |supp(M^i)|) time, which
    is linear in the universe size n and thus exponentially slower than the number of measurements m [s:035][s:036].
  span: s:035
- approach: Bit-masking augmentation of disjunct matrices with additional rows for sublinear recovery
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: A simple bit-masking trick can augment any disjunct matrix with additional rows to enable
    sublinear recovery, but this blows up the row count by a logarithmic factor in n [s:012].
  span: s:012
- approach: List-recoverable codes combined with list-decoding view of expanders and extractors
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: These approaches achieved either k² · poly(log n) decoding time with O(k log n · log
    log_k n) rows, or O(k log²(n/k)) rows but with decoding time polynomial in k via Parvaresh-Vardy codes;
    in both cases a fundamental gap persisted between measurement-optimal and time-optimal group testing
    [s:042].
  span: s:005
- approach: Parvaresh-Vardy codes for list-disjunct matrix construction
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Parvaresh-Vardy codes achieved O(k log²(n/k)) rows but with decoding time polynomial
    in k, and the list-recoverable code machinery inherently introduced large constants and complex parameter
    tuning that inflated decoding complexity [s:024][s:042].
  span: s:024
operator_interface:
  requires:
  - A universe of n items with at most k ≤ γn active elements (γ a constant < 1)
  - Ability to evaluate a hash function mapping each item to one of Ck rows per submatrix in O(1) time
  - Binary measurement oracle returning positive iff a row's subset contains at least one active element
  produces:
  - A candidate list of size O(k log(n/k)) guaranteed to contain all active elements, decodable in O(k
    log²(n/k)) time
  - A row-optimal measurement matrix with m = O(k log(n/k)) rows matching the information-theoretic lower
    bound
  conflicts_with:
  - Regime where k is comparable to n (k > γn), where storing the identity matrix is already optimal
  - Applications requiring exact (not list) identification without stacking additional k-disjunct layers
    at O(k²) row cost
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The n-column identification matrix is partitioned into log(n/k) submatrices,
    each with Ck rows and exactly one non-zero per column, creating a logarithmic hierarchy of coarse-grained
    row-level filters that progressively narrow the candidate set.

    '
  abstract_form: 'Decompose a large sparse incidence matrix into a vertical stack of logarithmically many
    submatrices, each mapping elements to a small number of bins via a hash function with exactly one
    non-zero per column, enabling row-level filtering that replaces element-by-element scanning with bin-level
    voting.

    '
  before_state: 'A binary measurement system with m measurements over n items, where at most k items are
    active, and the only available decoder scans all n columns at cost O(n · max_i |supp(M^i)|), making
    decoding time linear in the universe size rather than in the number of measurements.

    '
  obstacle: 'Prior sublinear-time decoders for list-disjunct matrices relied on list-recoverable codes
    and pseudorandom expanders/extractors, which introduced large constants, complex parameter tuning,
    and decoding time either quadratic in k or polynomial in k, leaving a persistent gap between measurement-optimal
    and time-optimal recovery.

    '
  transformation: 'Construct the measurement matrix as a vertical concatenation of log(n/k) submatrices,
    each submatrix M^(ℓ) mapping n columns to Ck rows via a hash function h_ℓ with exactly one non-zero
    entry per column. Decode by, for each submatrix, examining only Ck rows; flag a column as candidate-active
    if its row is positive in every submatrix; then verify each flagged candidate against the full measurement
    vector.

    '
  invariant_exploited: 'The one-non-zero-per-column structural invariant: because each column maps to
    exactly one row per submatrix, a column can be excluded from the candidate set as soon as any single
    submatrix row is negative, enabling O(1) per-column filtering per submatrix without scanning all n
    columns.

    '
  cost_paid: 'The list-disjunct guarantee outputs a candidate list of size O(k log(n/k)) rather than exact
    identification; exact recovery requires stacking additional layers to achieve k-disjunct at O(k² min{log
    n, (log_k n)²}) rows. The construction is Monte-Carlo (randomized), so correctness holds only with
    high probability.

    '
  preconditions:
  - Sparsity bound k ≤ γn for a constant γ < 1 (otherwise identity matrix is optimal)
  - Hash functions h_ℓ must distribute n items into Ck bins with sufficient uniformity for the probabilistic
    list-disjunct guarantee
  - Measurement oracle must be noise-free (or error-tolerant variants must be invoked with explicit e₀,
    e₁ budgets)
  failure_modes:
  - When k approaches n, the log(n/k) factor collapses and the construction degenerates to trivial identity
    storage
  - When exact (not list) identification is required, the base construction is insufficient and must be
    augmented with additional disjunct layers, incurring O(k²) row overhead
  - Hash collisions across submatrices can inflate the candidate list beyond the O(k log(n/k)) bound if
    the number of submatrices is too small relative to n/k
sources:
- id: ARXIV-2006.08420
  title: Combinatorial Group Testing and Sparse Recovery Schemes with Near-Optimal Decoding Time
  url: https://arxiv.org/abs/2006.08420
solves:
- P-combinatorial-group-testing-and-sparse-recovery-schemes-
uses:
- hash-based-one-nonzero-per-column-identification-matrix
- vertical-submatrix-concatenation-for-row-level-filtering
breaks_obstacle:
- list-recoverable-code-decoding-time-inflation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 55943dac58ba
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 60.86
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
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior constructions of efficiently decodable disjunct and list-disjunct matrices relied on list-recoverable codes and the list-decoding view of pseudorandom objects such as expanders and extractors, which brought relatively large constants and many parameters to fine-tune, and yielded decoding time either quadratic in $k$ or linear in the universe size $n$ [s:005][s:024].
- **What Changed:** The authors introduced a clean, novel construction based on a single unifying theorem (Theorem 3.1): there exists a row-optimal $(k, 5k\log(n/k))$-list-disjunct matrix whose decoding procedure is extremely efficient, avoiding list-recoverable codes entirely [s:024].
- **What Moved:** Decoding time for list-disjunct matrices dropped from $k^2 \cdot \mathrm{poly}(\log n)$ to $O(k\log^2(n/k))$ while simultaneously achieving the optimal $O(k\log(n/k))$ number of rows [s:019][s:042].
- **One-Sentence Insight:** A simple identification matrix built as a vertical concatenation of $\log(n/k)$ submatrices—each with exactly one non-zero per column—enables both optimal measurement count and near-linear decoding, bypassing all prior coding-theoretic machinery [s:040].
- **The Trick:** Each submatrix $M^{(\ell)}$ maps columns to one of $Ck$ rows via a hash function, so decoding only needs to examine $O(k\log(n/k))$ candidate rows per submatrix rather than scanning all $n$ columns [s:040].
- **Counterfactual:** Without this identification-matrix decomposition, one would remain stuck with list-recoverable code constructions whose decoding time scales quadratically in $k$, leaving a gap between measurement-optimal and time-optimal group testing [s:003][s:024].

## 1. What Was the Problem?

In combinatorial group testing, one must identify up to $k$ defective items among $n$ individuals using $m \ll n$ non-adaptive binary tests, where each test returns positive if and only if its subset contains at least one defective [s:006]. The test design is encoded as a binary incidence matrix $M \in \{0,1\}^{m \times n}$, and the measurement outcome is $y = M \odot x$ where $x$ is the indicator vector of defectives [s:026]. The fundamental combinatorial goal is to minimize $m$ while ensuring that the defectives can be uniquely identified from $y$ [s:006]. A $k$-disjunct matrix guarantees exact identification and requires $m = O(k^2 \min\{\log n, (\log_k n)^2\})$ rows [s:009]. A $(k,\ell)$-list-disjunct matrix relaxes the guarantee to output a small superset of size at most $k + \ell$ containing all defectives, allowing $m = O(k\log(n/k))$ rows—a factor of $k$ fewer measurements [s:011][s:030]. The critical secondary goal is decoding time: for large $n$, one needs algorithms running in time sublinear in $n$ and ideally near-linear in $m$, since the naive decoder scans all $n$ columns at cost $O(n \cdot \max_i |\mathrm{supp}(M^i)|)$ [s:010][s:035].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The naive decoder for any disjunct or list-disjunct matrix runs in $O(n \cdot \max_i |\mathrm{supp}(M^i)|)$ time, which is linear in the universe size $n$ and thus exponentially slower than the number of measurements $m$ [s:035][s:036]. A simple bit-masking trick can augment any disjunct matrix with additional rows to enable sublinear recovery, but this blows up the row count by a logarithmic factor in $n$ [s:012]. The most efficient prior sublinear-time schemes for list-disjunct matrices employed list-recoverable codes technology and the list-decoding view of pseudorandom objects such as expanders and extractors [s:005][s:024]. These approaches achieved either $k^2 \cdot \mathrm{poly}(\log n)$ decoding time with $O(k\log n \cdot \log\log_k n)$ rows, or $O(k\log^2(n/k))$ rows but with decoding time polynomial in $k$ via Parvaresh-Vardy codes [s:042]. In both cases, a fundamental gap persisted: no prior construction simultaneously achieved the optimal $O(k\log(n/k))$ measurement count AND near-linear decoding time in $m$. The bottleneck was that list-recoverable code machinery inherently introduced large constants and complex parameter tuning that inflated decoding complexity [s:024].

## 3. What Solution Worked

The authors' central construction (Theorem 3.1) builds a Monte-Carlo $(k, C_{\mathsf{L}} k\log(n/k))$-list-disjunct matrix $M \in \{0,1\}^{m \times n}$ with $m = C \cdot k\log(n/k)$ rows, decomposed as a vertical concatenation of $\log(n/k)$ submatrices $M^{(\log k)}, \ldots, M^{(\log n)}$ [s:040]. Each submatrix $M^{(\ell)}$ has exactly $Ck$ rows and exactly one non-zero entry per column, and can tolerate up to $C_{\mathsf{FP}} \cdot k$ false positives [s:040]. The matrix is stored in $O(k\log(n/k))$ space, and for any batch of $B = O(k\log(n/k))$ columns, one can locate their non-zero rows within each submatrix in time proportional to $B$ [s:040]. This identification-matrix structure enables decoding in $O(k\log(n/k))$ time for the list-disjunct case [s:040]. For exact $k$-disjunct matrices, the authors achieve $m = O(k^2 \min\{\log n, (\log_k n)^2\})$ rows with $O(m + k\log^2(n/k))$ decoding time, and can use any off-the-shelf disjunct matrix construction as a black box to inherit its row count while gaining near-optimal decoding [s:020][s:042]. Error-tolerant variants tolerate $e_0$ false positives and $e_1$ false negatives with decoding faster by almost a factor $k$ compared to prior schemes at the same row count [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the bottleneck in naive decoding:** The naive decoder must check all $n$ columns, costing $O(n \cdot \max_i |\mathrm{supp}(M^i)|)$ time, which is far worse than $O(m)$ [s:035].
2. **Construct the identification matrix:** Build $M$ as a vertical stack of $\log(n/k)$ submatrices, each mapping $n$ columns into $Ck$ rows via hash functions, with exactly one non-zero per column per submatrix [s:040].
3. **Exploit the one-non-zero-per-column structure:** Because each submatrix $M^{(\ell)}$ places each column $i$ in exactly one row, the decoder can immediately identify which row "votes" for each column without scanning all $n$ columns [s:040].
4. **Decode via row-level filtering:** For each submatrix, examine only the $Ck$ rows; a column is flagged as a candidate defective if its row in every submatrix shows a positive measurement outcome, restricting attention to $O(k\log(n/k))$ candidate rows total [s:040][s:041].
5. **Verify candidates against measurement outcomes:** For each flagged candidate, check whether its full column support is contained in $\mathrm{supp}(y)$, which takes $O(\log(n/k))$ per candidate since each column has $O(\log(n/k))$ non-zeros across all submatrices [s:041].
6. **Achieve list-disjunct guarantee:** The $(k, C_{\mathsf{L}} k\log(n/k))$-list-disjunct property ensures the output list has size at most $k + C_{\mathsf{L}} k\log(n/k)$, containing all true defectives [s:040][s:031].
7. **Boost to $k$-disjunct for exact recovery:** Stack additional layers or apply error-correcting amplification to upgrade from list-disjunct to $k$-disjunct, achieving $m = O(k^2 \min\{\log n, (\log_k n)^2\})$ rows with $O(m + k\log^2(n/k))$ decoding [s:042].
8. **Avoid list-recoverable codes entirely:** The hash-based identification matrix replaces all prior expanders/extractors machinery, requiring only elementary probabilistic arguments based on first principles [s:005][s:025].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny group testing instance with $n = 8$ items, $k = 2$ defectives, and $\log(n/k) = 2$ submatrices. Each submatrix has $Ck = 4$ rows (taking $C=2$) and exactly one non-zero per column via a hash function $h_\ell: [8] \to [4]$ [s:040]. Suppose $h_1 = (0,1,2,3,0,1,2,3)$ and $h_2 = (0,0,1,1,2,2,3,3)$ map each item to its row in submatrices 1 and 2 respectively. Items $\{3, 5\}$ are defective. The measurement vector $y$ has $y_r = 1$ iff row $r$ in any submatrix contains a defective item. In submatrix 1, item 3 maps to row 3 and item 5 maps to row 1, so rows 1 and 3 are positive. In submatrix 2, item 3 maps to row 1 and item 5 maps to row 2, so rows 1 and 2 are positive. The decoder checks: for each item, is its row positive in ALL submatrices? Item 0: row 0 in sub 1 (negative) → excluded. Item 3: row 3 in sub 1 (positive), row 1 in sub 2 (positive) → flagged. Item 5: row 1 in sub 1 (positive), row 2 in sub 2 (positive) → flagged. The decoder outputs $\{3, 5\}$ as the candidate list [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# n=8 items, k=2 defectives, 2 submatrices, Ck=4 rows each
n, k, num_sub, rows_per_sub = 8, 2, 2, 4
defectives = {3, 5}

# Hash functions mapping items to rows per submatrix
h = [
    np.array([0, 1, 2, 3, 0, 1, 2, 3]),  # submatrix 1
    np.array([0, 0, 1, 1, 2, 2, 3, 3]),  # submatrix 2
]

# Build measurement vector y: y[r]=1 if any defective maps to row r in sub s
y = np.zeros((num_sub, rows_per_sub), dtype=int)
for s in range(num_sub):
    for i in defectives:
        y[s, h[s][i]] = 1

# Decode: flag item i if its row is positive in ALL submatrices
candidates = []
for i in range(n):
    if all(y[s, h[s][i]] == 1 for s in range(num_sub)):
        candidates.append(i)

# Verify: candidates should contain all defectives (list-disjunct guarantee)
assert set(defectives).issubset(set(candidates)), "List-disjunct property violated"
assert len(candidates) <= k + k * np.log2(n / k), "List size bound violated"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The construction's correctness rests on the probabilistic guarantee that the hash-based identification matrix satisfies the $(k, C_{\mathsf{L}} k\log(n/k))$-list-disjunct property with high probability, which the authors prove via elementary first-principles arguments rather than coding-theoretic machinery [s:025][s:040]. The measurement bound $m = O(k\log(n/k))$ matches the information-theoretic lower bound $\Omega(k\log(n/k))$ for list-disjunct matrices, making it optimal in the measurement dimension [s:019][s:034]. The decoding time $O(k\log^2(n/k))$ is near-linear in $m$ since $m = \Theta(k\log(n/k))$, closing the gap left by prior work that required $k^2 \cdot \mathrm{poly}(\log n)$ time [s:019][s:042]. For $k$-disjunct matrices, the row count $O(k^2 \min\{\log n, (\log_k n)^2\})$ matches the best-known explicit construction via Kautz-Singleton and Porat-Rothschild codes [s:009][s:038], while decoding improves to $O(m + k\log^2(n/k))$ [s:042]. The construction is Monte-Carlo (randomized), so correctness holds with high probability rather than deterministically; the authors note that Price and Scarlett [PS20] achieve limited-independence variants using only pairwise-independent hash functions [s:025]. The approach breaks down when $k$ is close to $n$ (the authors assume $k \leq \gamma n$ for a constant $\gamma$, otherwise storing the identity matrix is optimal) [s:039]. Additionally, the list-disjunct guarantee outputs a list of size $O(k\log(n/k))$ rather than exact identification, so applications requiring exact recovery must use the $k$-disjunct variant with $O(k^2)$ rows [s:011][s:030].
