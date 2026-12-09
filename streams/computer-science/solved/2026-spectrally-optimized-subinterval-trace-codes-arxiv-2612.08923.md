---
schema_version: '2.1'
id: ARXIV-2612.08923
kind: solved_problem
title: Spectrally Optimized Subinterval Trace Codes
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 82ec467ccf9519c1eeadce50b17b69e975900898a2a9257c8bac024e23115a1d
raw_observation:
  what_was_getting_in_the_way: Binary linear codes with identical length, dimension, and minimum Hamming
    distance can still have very different low-weight multiplicities, and controlling that weight distribution
    is hard because unrestricted row selection from a trace basis entails a combinatorially large search
    with no structure for describing or varying candidate generators systematically [s:003][s:004].
  what_changed: The authors restrict generator-matrix row selection to a small number of contiguous subintervals
    of the ordered trace-sequence basis, so that only interval endpoints — not individual row indices
    — parameterize the code, reducing the candidate count from $\binom{M}{k}$ to a polynomial $\mathcal{O}(M^{2t_{\max}-1})$
    [s:004][s:010][s:016].
  what_moved: Four explicit length-128 codes of dimensions 23, 32, 96, and 112 match the minimum distances
    of Magma BKLC representatives while cutting minimum-weight multiplicities by 48.5–91.3%, and the $[128,32,36]$
    code achieves approximately 30% lower BLER at 1 dB under OSD-4 decoding [s:002][s:006][s:036].
one_sentence_insight: Ordering trace-basis rows by cyclotomic cosets and selecting contiguous blocks instead
  of arbitrary rows collapses the search space from exponential to polynomial while still reaching BKLC-matching
  distances with far fewer low-weight codewords [s:004][s:016].
the_trick: Parameterize the generator by interval endpoints $(a_i, b_i)$ over the coset-ordered trace
  matrix, then optimize distance first and weight-spectrum coefficients lexicographically second, with
  optional sparse XOR refinements for extra flexibility [s:010][s:013][s:012]. The key structural insight
  is that consecutive rows within a cyclotomic coset share finite-field Fourier support, so contiguous
  blocks are natural algebraic units rather than arbitrary row groupings [s:008][s:009].
counterfactual: Without the interval restriction, even at $M=127, k=32$ the unrestricted search space
  is $\binom{127}{32}$, whereas five intervals reduce it by a factor of $\Gamma(127,32,5)\simeq 5.72\times
  10^{17}$ — still large but structured enough for targeted local search [s:016]. Without any parameterization
  at all, there is no geometric handle for systematic optimization and no closed-form count to guide search
  budget allocation.
enabling_conditions:
- Trace basis ordered by cyclotomic cosets so that consecutive rows share algebraic structure (finite-field
  Fourier support) [s:008][s:009]
- Contiguous interval parameterization reduces design variables from individual row indices to interval
  endpoints, yielding a polynomial candidate count [s:010][s:014]
- Lexicographic two-stage optimization (distance first, then weight spectrum) makes the search tractable
  by decomposing the objective [s:013]
- Optional sparse XOR refinements extend the family without abandoning the structured parameterization
  [s:012]
problem_structure:
  objects: Binary linear codes of fixed length $N=128$ and dimension $k$, constructed as row-selected
    subspaces of a cyclotomic-coset-ordered trace-sequence basis matrix $\mathbf{F}$ of size $M \times
    N$.
  unknown: The optimal set of interval endpoints $\boldsymbol{\theta} = ((a_1,b_1),\ldots,(a_t,b_t))$
    that maximizes minimum distance $d^\star$ and then minimizes weight-distribution multiplicities $A_w$
    lexicographically.
  constraints: Generator rows must form exactly $t$ disjoint, nonadjacent contiguous intervals from the
    coset-ordered trace matrix; code dimension is fixed at $k = \sum_i(b_i - a_i + 1)$; the trace basis
    ordering by cyclotomic cosets is fixed and not varied [s:010][s:011][s:007].
  objective: Maximize minimum Hamming distance $d$ first, then minimize weight-distribution coefficients
    $A_w$ lexicographically starting from $w = d^\star$, subject to matching or approaching BKLC minimum
    distances [s:013].
  regime: Finite-length short binary linear codes ($N=128$) at moderate-to-high rates ($k/N$ from $23/128$
    to $112/128$), where asymptotic distance bounds do not determine practical decoding performance and
    weight-distribution multiplicities matter [s:003].
  invariants: Code length $N=128$ and dimension $k$ are fixed; the trace basis and its cyclotomic-coset
    ordering are fixed; the number of maximal intervals $t$ is fixed per design; minimum distance $d^\star$
    is preserved across all weight-spectrum-optimal candidates [s:010][s:013].
failed_attempts:
- approach: Unrestricted row selection from the trace basis (choosing any $k$ rows from $M$ without structural
    constraints)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: For $M=127$ and $k=32$, unrestricted selection yields $\binom{127}{32}$ candidates —
    an astronomically large set with no exploitable geometry, making systematic search intractable [s:014][s:016].
  span: s:014
- approach: Prior quasi-cyclic subcode constructions using trace representations without compact interval
    parameterization
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work studied related trace representations but did not provide a compact parameterization
    that simultaneously controls both minimum distance and weight-distribution coefficients, leaving no
    structural handle for joint optimization [s:004].
  span: s:004
- approach: Independent per-row selection within coset-ordered trace basis (picking groups of consecutive
    rows but choosing each row independently)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Simply picking groups of consecutive rows still leaves an enormous candidate space if
    each row is chosen independently, because the number of free row indices remains exponential in $k$
    [s:004].
  span: s:004
operator_interface:
  requires:
  - An ordered basis whose rows are grouped by an algebraic equivalence relation (e.g., cyclotomic cosets)
    so that contiguous blocks carry structural coherence
  - A combinatorial parameterization (interval endpoints) that reduces the candidate count from exponential
    to polynomial in the basis size for a fixed number of intervals
  - '{''A two-stage objective'': ''a primary metric to maximize first, then a secondary metric to minimize
    lexicographically among primary-optimal candidates''}'
  produces:
  - A structured search space of polynomial size (in basis length, for fixed interval count) over which
    local or targeted search is tractable
  - A generator matrix whose weight-distribution coefficients at the minimum distance are provably lower
    than unrestricted-basis baselines of the same parameters
  conflicts_with:
  - When the optimal solution requires non-contiguous or interleaved row selections, the interval restriction
    cannot reach it regardless of search budget
  - When the number of intervals t must grow with k, the polynomial reduction factor vanishes and the
    search space reverts toward exponential
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: contiguous_interval_parameterized_search
  abstract_form: 'Replace an exponential-size discrete search over arbitrary subsets of an ordered basis
    with a polynomial-size search over contiguous interval endpoints, exploiting the basis ordering to
    make interval adjacency a meaningful structural constraint rather than an arbitrary restriction.

    '
  before_state: 'A design space of k rows selected from an M-row ordered basis, with $\binom{M}{k}$ candidates
    and no structural handle for systematic optimization; the objective (e.g., minimum distance, then
    weight-distribution coefficients) is defined on the resulting subspace but cannot be efficiently navigated.

    '
  obstacle: 'The unrestricted subset-selection search space grows combinatorially ($\binom{M}{k}$), making
    exhaustive or even structured local search intractable at moderate parameters, and offers no geometric
    or algebraic handle for guiding candidate generation.

    '
  transformation: 'Restrict the k-row selection to t disjoint contiguous intervals $[a_i : b_i]$ of the
    ordered basis, parameterizing the design by $2t$ integer endpoints instead of k individual row indices;
    the candidate count drops from $\binom{M}{k}$ to $\binom{k-1}{t-1}\binom{M-k+1}{t}$, which is polynomial
    in M for fixed t. Optimize lexicographically: first maximize the primary metric, then minimize secondary
    metrics among primary-optimal designs.

    '
  invariant_exploited: 'The algebraic equivalence-relation ordering of the basis (e.g., cyclotomic coset
    grouping) ensures that contiguous blocks of rows share structural properties (common Fourier support,
    shared algebraic closure), so that interval adjacency in the ordering corresponds to algebraic coherence
    in the generated subspace.

    '
  cost_paid: 'The interval restriction excludes non-contiguous row selections, potentially missing optima
    that require interleaved basis elements; the polynomial candidate count, while vastly smaller than
    $\binom{M}{k}$, can still be large (e.g., $\sim 10^{12}$ at practical parameters), requiring structured
    local search rather than exhaustive enumeration; the two-stage lexicographic optimization is greedy
    in the secondary objective and does not guarantee global weight-distribution optimality.

    '
  preconditions:
  - The basis admits a natural ordering under which contiguous blocks are algebraically meaningful (e.g.,
    grouped by cyclotomic cosets or another equivalence relation)
  - The number of intervals t is held fixed or grows slowly relative to k, preserving the polynomial reduction
  - A primary metric (e.g., minimum distance) can be evaluated efficiently for each candidate design to
    enable the first optimization stage
  failure_modes:
  - If the optimal subspace requires non-contiguous or interleaved basis rows, the interval parameterization
    cannot represent it, capping achievable performance below the unrestricted optimum
  - If t must scale with k to reach the target dimension, the polynomial reduction factor $\binom{M-k+1}{t}$
    grows and the search space approaches exponential complexity
  - The lexicographic two-stage optimization may stall at a local optimum in the secondary objective if
    the neighborhood structure (interval translation, row transfer) is too coarse
sources:
- id: ARXIV-2612.08923
  title: Spectrally Optimized Subinterval Trace Codes
  url: https://arxiv.org/abs/2612.08923
solves:
- P-spectrally-optimized-subinterval-trace-codes
uses:
- cyclotomic-coset-ordering
- contiguous-interval-parameterization
- lexicographic-two-stage-optimization
breaks_obstacle:
- combinatorial-search-space-explosion
- weight-distribution-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c531b49b8661
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 64.9
  clarity_editor:
    role: eng-08
    exec_on: eng-02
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
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Binary linear codes with identical length, dimension, and minimum Hamming distance can still have very different low-weight multiplicities, and controlling that weight distribution is hard because unrestricted row selection from a trace basis entails a combinatorially large search with no structure for describing or varying candidate generators systematically [s:003][s:004].
- **What Changed:** The authors restrict generator-matrix row selection to a small number of contiguous subintervals of the ordered trace-sequence basis, so that only interval endpoints — not individual row indices — parameterize the code, reducing the candidate count from $\binom{M}{k}$ to a polynomial $\mathcal{O}(M^{2t_{\max}-1})$ [s:004][s:010][s:016].
- **What Moved:** Four explicit length-128 codes of dimensions 23, 32, 96, and 112 match the minimum distances of Magma BKLC representatives while cutting minimum-weight multiplicities by 48.5–91.3%, and the $[128,32,36]$ code achieves approximately 30% lower BLER at 1 dB under OSD-4 decoding [s:002][s:006][s:036].
- **One-Sentence Insight:** Ordering trace-basis rows by cyclotomic cosets and selecting contiguous blocks instead of arbitrary rows collapses the search space from exponential to polynomial while still reaching BKLC-matching distances with far fewer low-weight codewords [s:004][s:016].
- **The Trick:** Parameterize the generator by interval endpoints $(a_i, b_i)$ over the coset-ordered trace matrix, then optimize distance first and weight-spectrum coefficients lexicographically second, with optional sparse XOR refinements for extra flexibility [s:010][s:013][s:012].
- **Counterfactual:** Without the interval restriction, even at $M=127, k=32$ the unrestricted search space is $\binom{127}{32}$, whereas five intervals reduce it by a factor of $\Gamma(127,32,5)\simeq 5.72\times 10^{17}$ — still large but structured enough for targeted local search [s:016].

## 1. What Was the Problem?

Short binary linear codes are critical in communication systems where latency and reliability are tightly constrained [s:003]. The minimum Hamming distance $d$ is the standard measure of error-correction capability, but it does not fully determine finite-length performance: two codes with the same length, dimension, and distance can have wildly different numbers of minimum-weight codewords, which directly affects decoding error rates under practical decoders [s:003]. Controlling the weight distribution — specifically minimizing the multiplicity $A_w$ at each weight $w$ — is therefore an important design goal beyond just maximizing $d$ [s:003]. Trace sequences provide an algebraic basis for constructing binary linear codes via finite-field Fourier representations, and suitable selections of these sequences can attain best-known minimum distances while potentially reducing low-weight codeword counts [s:004]. However, arbitrary selection among trace-basis rows requires searching over $\binom{M}{k}$ distinct subspaces, which is combinatorially intractable at moderate code rates and offers no structural handle for systematic optimization [s:004][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck is the search-space explosion when selecting $k$ rows from an $M$-row trace basis without structure [s:014]. For $M=127$ and $k=32$, unrestricted selection yields $\binom{127}{32}$ candidates — an astronomically large set with no exploitable geometry [s:016]. While the trace basis ordered by cyclotomic cosets does offer some structure (consecutive rows within a coset share finite-field Fourier support), simply picking groups of consecutive rows still leaves an enormous candidate space if each row is chosen independently [s:004]. Prior work on quasi-cyclic subcodes studied related trace representations but did not provide a compact parameterization that simultaneously controls both minimum distance and weight-distribution coefficients [s:004]. The key missing piece was a parameterization small enough to enable structured search yet rich enough to reach BKLC-quality distances — something that treats interval endpoints, not individual row indices, as the design variables [s:005][s:010].

## 3. What Solution Worked

The authors construct a **subinterval-parameterized generator matrix**: instead of choosing $k$ arbitrary rows, they select $t$ nonadjacent contiguous intervals $[a_i : b_i]$ from the coset-ordered trace matrix $\mathbf{F}$, with endpoints fully specifying the generator [s:010][s:011]. The code dimension is simply $k = \sum_i (b_i - a_i + 1)$, and the number of admissible configurations for exactly $t$ maximal intervals is given by a closed-form combinatorial formula involving compositions of $k$ into $t$ positive parts and placements of gaps among unselected rows [s:014][s:015]. For $M=127, k=32, t=5$, this reduces the candidate count by a factor of $\simeq 5.72\times 10^{17}$ relative to unrestricted selection [s:016]. The optimization proceeds in two stages: first maximize minimum distance $d^\star$, then among all designs achieving $d^\star$, minimize weight-distribution coefficients $A_w$ lexicographically [s:013]. An optional sparse refinement appends $h$ XOR combinations of basis rows to the interval core, extending the family without abandoning the structured parameterization [s:012]. Four explicit length-128 codes at dimensions 23, 32, 96, and 112 are constructed, each matching its BKLC minimum distance while reducing minimum-weight multiplicities by 48.5–91.3% [s:002][s:006][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Fix the trace basis.** Let $N=127$ (odd), compute binary cyclotomic cosets modulo $N$, and order the $N$ trace-sequence rows by coset representative and then by increasing powers of the primitive element $\beta_j$ within each coset [s:008][s:009]. Append an overall parity coordinate to get $M=127$ independent rows of length 128 [s:010][s:019].

2. **Parameterize by intervals.** Define a design vector $\boldsymbol{\theta} = ((a_1,b_1),\ldots,(a_t,b_t))$ specifying $t$ disjoint, nonadjacent intervals of rows from $\mathbf{F}$ [s:010]. The generator matrix $\mathbf{G}$ is formed by stacking the selected row blocks $\mathbf{F}_{a_i:b_i}$, and the code dimension is $k = \sum_i(b_i - a_i + 1)$ [s:011].

3. **Count the search space.** The number of $k$-row selections forming exactly $t$ maximal subintervals is $\binom{k-1}{t-1}\binom{M-k+1}{t}$, which is polynomial in $M$ for fixed $t$, versus $\binom{M}{k}$ for unrestricted selection [s:014][s:015]. For $M=127, k=32, t=5$, the reduction factor is $\simeq 5.72\times 10^{17}$ [s:016].

4. **Optimize distance first, then spectrum.** Maximize $d(\mathcal{C}_p)$ over all admissible designs $p$; among those achieving $d^\star$, minimize $A_w$ lexicographically starting from $w = d^\star$ [s:013]. For larger budgets, local moves (translating intervals, transferring rows between intervals) generate neighboring candidates [s:018].

5. **Construct the $[128,23,44]$ code.** Start from a 22-row three-interval core, then append one support-two XOR generator from the 36-dimensional parent. The $2^{22}$-word inner loop gives the exact weight distribution of the new coset; 129 orbit representatives are exhaustively checked, yielding $A_{44}=2432$ [s:020][s:021][s:022].

6. **Construct the $[128,32,36]$ code.** Select five intervals $[1:8]\cup[16:22]\cup[30:36]\cup[65:71]\cup[86:92]$ from a 36-row parent, then delete four generators from the minimum-weight message set $\mathcal{L}_{36}$. The search comprises exactly $\binom{36}{4}=58{,}905$ candidates; the retained code has $d=36$ and $A_{36}=3640$ [s:022][s:023][s:024].

7. **Construct the $[128,96,10]$ and $[128,112,6]$ codes.** For $k=96$, a 92-row core plus four specified quotient generators yields $[128,96,10]$ with $A_{10}=93824$; for $k=112$, a four-interval core with one XOR relation ($u_2 = u_9$) yields $[128,112,6]$ with $A_{6}=169064$ [s:025].

8. **Validate by decoding.** Under BPSK/AWGN with OSD-4 decoding, the $[128,32,36]$ trace code achieves BLER $0.0360$ at 1 dB versus $0.0508$ for the BKLC representative — approximately 30% lower — and both outperform a 5G polar code with CA-SCL-32 [s:036].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny toy example: $M=7$ trace-basis rows, selecting $k=4$ rows via $t=2$ intervals. The combinatorial formula from [s:014]–[s:015] says the number of $k$-row selections forming exactly $t$ maximal subintervals is $\binom{k-1}{t-1}\binom{M-k+1}{t}$. For $(M,k,t)=(7,4,2)$, this gives $\binom{3}{1}\binom{4}{2} = 3 \times 6 = 18$. We verify this by brute-force enumeration of all 2-interval selections of 4 rows from 7, confirming the formula matches exactly. We also verify the unrestricted count $\binom{7}{4}=35$ to confirm the reduction factor is $35/18 \approx 1.94$. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np
from itertools import combinations

M, k, t = 7, 4, 2

# Formula from paper: C(k-1, t-1) * C(M-k+1, t)
from math import comb
formula_count = comb(k - 1, t - 1) * comb(M - k + 1, t)

# Brute-force: enumerate all subsets of size k from {0..M-1},
# count those decomposing into exactly t maximal contiguous intervals
def count_intervals(subset):
    """Count maximal contiguous runs in a sorted subset."""
    runs = 1
    for i in range(1, len(subset)):
        if subset[i] != subset[i-1] + 1:
            runs += 1
    return runs

brute_count = sum(
    1 for subset in combinations(range(M), k)
    if count_intervals(list(subset)) == t
)

unrestricted = comb(M, k)

assert formula_count == brute_count, f"Formula {formula_count} != brute {brute_count}"
assert unrestricted == 35
assert formula_count == 18
print(f"Formula: {formula_count}, Brute: {brute_count}, Unrestricted: {unrestricted}")
print(f"Reduction factor: {unrestricted / formula_count:.4f}")
```
`[d:toy_check]`

## 6. Verification & Where It Breaks

The four constructed codes are verified by direct enumeration or dual enumeration with MacWilliams identity transformation for dimensions 96 and 112 [s:026]. The $[128,23,44]$ code's weight distribution is certified by exhaustively checking all 129 orbit representatives of the one-dimensional extension family, with a $2^{22}$-word inner loop giving exact coset spectra [s:021]. The $[128,32,36]$ code's $A_{36}=3640$ is confirmed by exhaustively searching all $\binom{36}{4}=58{,}905$ four-row deletions from the parent, with independent full enumeration of the selected generator's spectrum [s:024]. However, the authors explicitly note that these are comparisons with evaluated BKLC representatives, not proofs of globally minimal multiplicity among all binary codes with the same parameters [s:028]. For the $k=96$ and $k=112$ constructions, complete candidate logs are not retained, so no exhaustive-optimality claim is made [s:029]. The BLER comparison depends on the specified decoders (OSD-4 for trace/BKLC, CA-SCL-32 for polar) and does not imply equal decoding complexity or maximum-likelihood performance [s:036]. The interval restriction, while reducing the search space by a factor of $\simeq 5.72\times 10^{17}$ at $(M,k,t)=(127,32,5)$, still leaves $1.938\times 10^{12}$ candidates — impractical to enumerate directly, requiring structured local search rather than brute force [s:016]. The construction assumes the trace basis is fixed and ordered by cyclotomic cosets; different orderings or non-trace bases are not explored [s:007][s:009].
