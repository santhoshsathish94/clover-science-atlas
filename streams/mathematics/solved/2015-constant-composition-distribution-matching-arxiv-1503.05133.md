---
schema_version: '2.1'
id: ARXIV-1503.05133
kind: solved_problem
title: Constant Composition Distribution Matching
year: 2015
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 717c3fe0b33be993db3eda7cc1cbfa67b61bbebdc003d7227ba2c937abb84cd0
one_sentence_insight: Indexing a constant-composition codebook via arithmetic coding
  with drawing-without-replacement probabilities achieves asymptotically optimal distribution
  matching without exponential codebook storage.
the_trick: Map m Bernoulli(½) input bits to the 2^m lexicographically first sequences
  in the type class T^n by running an arithmetic encoder whose output-side probabilities
  follow drawing-without-replacement (n_a / (n − i + 1) after observing prefix a^{i−1}).
  This makes every sequence in the type class equally probable, so the encoder and
  decoder operate online with O(n) complexity and zero codebook memory, while exact
  type preservation guarantees invertibility.
counterfactual: Without the constant-composition constraint, variable-length matchers
  suffer synchronization errors, error propagation, and varying transmission rates.
  Without arithmetic coding, optimal fixed-to-fixed codebooks require approximately
  1.441 × 10^19 TB of memory at blocklength n = 100, making offline generation and
  storage infeasible.
enabling_conditions:
- Type class T^n has size at least 2^m so an injective mapping from m-bit inputs exists
- Drawing-without-replacement probabilities render all type-class sequences equiprobable,
  enabling uniform interval partitioning
- Periodic rescaling of arithmetic intervals after each identified prefix prevents
  numerical overflow
- Input length m is set to floor(log2 |T^n|), guaranteeing exact codebook cardinality
  2^m
problem_structure:
  objects: Finite-alphabet sequences a^n drawn from a type class T^n_{P_A}, i.i.d.
    Bernoulli(½) input bit strings of length m, and arithmetic coding intervals over
    [0,1).
  unknown: An invertible fixed-to-fixed-length mapping from {0,1}^m to a subset of
    T^n_{P_A} that achieves vanishing normalized informational divergence D(P_A ||
    Q) / n as n → ∞.
  constraints: Output sequences must have exact composition (constant type), the mapping
    must be bijective on its image (zero-error invertibility), and encoder/decoder
    complexity must remain polynomial in n.
  objective: Minimize the normalized informational divergence between the induced
    output distribution and the target distribution P_A, driving it to zero asymptotically
    in blocklength.
  regime: Asymptotic blocklength regime n → ∞ with fixed target distribution P_A;
    finite-blocklength performance is secondary.
  invariants: Every codeword in the type class has exactly n_a occurrences of each
    symbol a, summing to n; the codebook cardinality is exactly 2^m; the mapping is
    injective by construction.
failed_attempts:
- approach: Variable-length distribution matchers using Huffman codes or arithmetic
    coding
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Variable-length matchers achieved asymptotic optimality but introduced
    systematic synchronization errors, error propagation, and varying transmission
    rates that made them unsuitable for fixed-rate channel coding applications.
  span: s:004
- approach: Fixed-to-fixed codebooks constructed by concatenating short codes or employing
    forward error correction decoders
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These dematchers could not always recover input sequences with zero
    error, and optimal f2f codebooks grow exponentially in input length m, requiring
    approximately 1.441 × 10^19 TB of memory for n = 100 symbols, rendering offline
    codebook generation and storage infeasible.
  span: s:016
operator_interface:
  requires:
  - A discrete target distribution P_A over a finite alphabet with rational or integer-scaled
    probabilities
  - Blocklength n large enough that type class size |T_P^n| >= 2^m for desired input
    length m
  - Ability to compute drawing-without-replacement conditional probabilities n_a /
    (n - i + 1) online
  produces:
  - A bijective mapping from {0,1}^m to a subset of type class T_P^n of size 2^m
  - Normalized informational divergence D(P_output || P_A) / n approaching zero as
    n grows
  - Exact constant composition of every output sequence (zero-error type preservation)
  conflicts_with:
  - Blocklengths so short that floor(log2 |T_P^n|) yields negligible rate (rate loss
    dominates)
  - Target distributions requiring irrational or non-integer-scaled symbol counts
    (exact type constraint cannot be met)
  - Applications requiring variable-length output or non-invertible (lossy) compression
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'A fixed-to-fixed-length invertible mapping from uniform binary inputs
    of length m to a lexicographically indexed subset of a constrained-composition
    output set of length n, realized via online arithmetic coding with drawing-without-replacement
    probabilities, achieving asymptotic entropy-rate optimality without explicit exponential-size
    codebook storage.

    '
  before_state: 'A stream of i.i.d. uniform binary symbols of length m that must be
    converted into output symbols of length n whose empirical composition matches
    a prescribed target distribution, with the constraint that the mapping is invertible
    and of fixed length.

    '
  obstacle: 'The set of all sequences with the target composition (the type class)
    grows exponentially, making explicit codebook enumeration and storage infeasible
    at blocklengths needed for asymptotic optimality; variable-length alternatives
    introduce synchronization errors and rate variability.

    '
  transformation: 'Index the 2^m lexicographically first sequences in the type class
    T_P^n by mapping each input bit-string to an arithmetic-coding interval, where
    the output-side interval refinement uses drawing-without-replacement conditional
    probabilities n_a/(n-i+1) that enforce exact composition. The encoder and decoder
    run online arithmetic coding/decoding, avoiding any stored codebook.

    '
  invariant_exploited: 'The uniform distribution over a type class T_P^n assigns equal
    probability to every sequence in the class, so arithmetic coding intervals for
    type-class sequences are equally sized; this uniformity allows a simple lexicographic
    indexing of the 2^m smallest-indexed sequences without explicit enumeration, and
    the drawing-without-replacement conditional probabilities exactly preserve the
    composition constraint at every step.

    '
  cost_paid: 'Approximately 4x blocklength overhead compared to optimal fixed-to-fixed
    schemes to reach a given informational divergence target; numerical interval refinement
    requires periodic rescaling to prevent floating-point overflow, adding implementation
    complexity; rate loss of floor(log2 |T_P^n|) bits per block.

    '
  preconditions:
  - Target distribution P_A must have probabilities that can be scaled to integer
    symbol counts summing to n
  - Blocklength n must satisfy |T_P^n| >= 2^m for the desired input length m (i.e.,
    n sufficiently large for non-trivial rate)
  - Alphabet must be finite and discrete
  failure_modes:
  - At very short blocklengths, floor(log2 |T_P^n|) may be zero or negligible, yielding
    no useful rate
  - Floating-point interval refinement without rescaling causes numerical overflow
    and decoding failure
  - If the target distribution cannot be expressed with integer-scaled counts, exact
    type preservation is impossible and the method does not apply
sources:
- id: ARXIV-1503.05133
  title: Constant Composition Distribution Matching
  url: https://doi.org/10.1109/tit.2015.2499181
solves:
- P-constant-composition-distribution-matching
uses:
- arithmetic-coding-interval-bisection
- type-class-uniform-indexing
breaks_obstacle:
- exponential-codebook-storage
- variable-length-sync-error
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dc74d54bd727
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 64.75
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A fixed-to-fixed length, invertible distribution matcher can be built by indexing a constant composition codebook via arithmetic coding, achieving the entropy rate asymptotically in blocklength while keeping encoder and decoder complexity low [s:005].
- **The Trick:** Map $m$ Bernoulli $(\frac{1}{2})$ bits to the $2^m$ lexicographically first sequences in the type class $\mathcal{T}_{P_{\bar{\mathsf{A}}}}^{n}$ using online arithmetic coding with drawing-without-replacement probabilities, ensuring exact type preservation without storing an exponential codebook [s:018][s:021].
- **Counterfactual:** Without constant composition constraints, variable-length matchers suffer synchronization errors and varying rates; without arithmetic coding, optimal f2f codebooks require $1.441\times 10^{19}$ TB memory for $n=100$ [s:004][s:016].

## 1. What Was the Problem?
Distribution matching transforms independent Bernoulli $(\frac{1}{2})$ input bits into output symbols following a desired distribution $P_{\mathsf{A}}$, serving as a building block for bootstrap schemes achieving channel capacity [s:003]. The critical requirement is constructing an invertible fixed-to-fixed (f2f) length mapping where the normalized informational divergence between encoder output and desired distribution vanishes asymptotically [s:002]. Prior variable-length approaches caused varying transmission rates, large buffer sizes, error propagation, and synchronization problems [s:004]. Existing f2f solutions either could not guarantee zero-error recovery or required exponential storage for codebooks at blocklengths necessary to achieve maximum rate [s:004][s:016]. The problem demands practical, low-complexity encoders/decoders that are both invertible and asymptotically optimal [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Variable-length matchers using Huffman codes or arithmetic coding achieved asymptotic optimality but introduced systematic errors through error propagation and synchronization issues inherent to variable-rate transmission [s:004]. Fixed-to-fixed alternatives suggested in prior literature either concatenated short codes or employed forward error correction decoders, yet these dematchers could not always recover input sequences with zero error [s:004]. The fundamental bottleneck was computational: optimal f2f codebooks grow exponentially in input length $m$, requiring approximately $1.441\times 10^{19}$ TB of memory for $n=100$ symbols [s:016]. This made offline codebook generation and storage infeasible for the blocklengths needed to approach entropy rate [s:004]. The challenge was finding an online indexing method that avoids explicit codebook storage while maintaining exact type constraints and invertibility [s:005].

## 3. What Solution Worked
The solution constructs a constant composition distribution matcher (ccdm) by indexing sequences in type class $\mathcal{T}_{P_{\bar{\mathsf{A}}}}^{n}$ via arithmetic coding [s:005]. Input length is set to $m=\lfloor\log_{2}|\mathcal{T}_{P_{\bar{\mathsf{A}}}}^{n}|\rfloor$, ensuring the mapping is invertible since codebook size equals $2^{m}$ [s:011][s:012]. The encoder uses drawing-without-replacement probabilities: after observing prefix $a^{i-1}$, the next symbol probability is $n_{a}/(n-i+1)$ where $n_{a}$ counts remaining symbols of kind $a$ [s:021][s:023]. This creates equally probable intervals for all sequences in the type class, enabling efficient arithmetic encoding without storing the full codebook [s:024][s:025]. The decoder performs inverse arithmetic decoding, recovering input bits exactly from output symbols [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define target type:** Choose integer counts $n_{a}$ approximating $P_{\mathsf{A}}n$ that sum to $n$, solving allocation problem (10) efficiently via [18, Algorithm 2] [s:010][s:011].
2. **Set input length:** Compute $m=\lfloor\log_{2}|\mathcal{T}_{P_{\bar{\mathsf{A}}}}^{n}|\rfloor$ so that $2^{m}\leq|\mathcal{T}_{P_{\bar{\mathsf{A}}}}^{n}|$, guaranteeing injective mapping from $\{0,1\}^{m}$ to type class [s:011][s:012].
3. **Initialize arithmetic intervals:** Input interval spans $[0,1)$ with Bernoulli $(\frac{1}{2})$ model; output interval spans $[0,1)$ with uniform distribution over $\mathcal{T}_{P_{\bar{\mathsf{A}}}}^{n}$ [s:018].
4. **Process input bits sequentially:** For each input bit, split input interval in half; simultaneously refine output interval using conditioned probabilities $P_{\bar{\mathsf{A}}_{i}|\mathsf{\bar{A}}^{i-1}}(a|a^{i-1})=n_{a}/(n-i+1)$ from drawing without replacement [s:021][s:023].
5. **Link intervals:** When input interval lower border falls inside output interval, link them; encoder selects output sequence with lowest interval border when multiple choices exist [s:020].
6. **Rescale periodically:** After identifying output prefix, scale both intervals so output interval becomes $[0,1)$, preventing numerical overflow [s:026][s:027].
7. **Verify asymptotic optimality:** Normalized divergence approaches zero as $n\rightarrow\infty$ because $\mathbb{H}(\mathsf{\bar{A}})\rightarrow\mathbb{H}(\mathsf{A})$ and type class size bounds ensure rate approaches entropy [s:013][s:012].

## 5. Concrete Walkthrough / Core Equation
Consider Example 2 with $n=4$, $P_{\bar{\mathsf{A}}}(0)=P_{\bar{\mathsf{A}}}(1)=0.5$, giving type class $\mathcal{T}_{P_{\bar{\mathsf{A}}}}^{4}$ containing 6 sequences: $\{0011, 0101, 0110, 1001, 1010, 1100\}$ [s:017][s:019]. Input length is $m=\lfloor\log_{2}6\rfloor=2$, so we map 4 input sequences to 4 output sequences [s:019]. The arithmetic encoder assigns input intervals $[0,0.25), [0.25,0.5), [0.5,0.75), [0.75,1)$ and output intervals $[0,\frac{1}{6}), [\frac{1}{6},\frac{2}{6}), \ldots, [\frac{5}{6},1)$ [s:019]. The codebook becomes $\{$'0011', '0110', '1001', '1100'$\}$ by selecting outputs whose lower interval borders fall within input intervals [s:020]. This verifies the constant composition property: each codeword contains exactly two '0's and two '1's [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from itertools import product

# Verify constant composition for n=4, two 0s and two 1s
n, n_0 = 4, 2
codewords = ['0011', '0110', '1001', '1100']

# Check each codeword has exactly n_0 zeros
for cw in codewords:
    assert cw.count('0') == n_0, f"Codeword {cw} violates composition"
    assert cw.count('1') == n - n_0, f"Codeword {cw} violates composition"

# Verify type class size formula: C(n, n_0) = 6
from math import comb
assert comb(n, n_0) == 6, "Type class size mismatch"

# Verify input length m = floor(log2(6)) = 2
m = int(np.floor(np.log2(comb(n, n_0))))
assert m == 2, "Input length calculation error"

# Verify codebook size equals 2^m
assert len(codewords) == 2**m, "Codebook cardinality mismatch"
```

## 6. Verification & Where It Breaks
The ccdm achieves normalized divergence approaching zero as blocklength increases, with empirical performance shown in Figure 2 for $P_{\mathsf{A}}=(0.0722,0.1654,0.3209,0.4415)$ [s:014][s:016]. The ccdm requires about 4 times the blocklength of optimal f2f schemes to reach informational divergence of $0.06$ bits per symbol, but avoids exponential memory growth [s:016]. For short blocklengths up to $100$ symbols, ccdm outperforms adaptive arithmetic distribution matching (aadm) [s:016]. The method breaks down when numerical precision fails during interval refinement; rescaling after each identified prefix prevents overflow but introduces implementation complexity [s:025][s:026]. The approach assumes exact type constraints; relaxing to approximate types would require different analysis [s:010]. Future work targets finite blocklength performance improvements beyond the asymptotic regime proven here [s:028].
