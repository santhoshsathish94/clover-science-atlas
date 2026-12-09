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
one_sentence_insight: A constant composition code combined with arithmetic coding maps fixed-length bits
  to fixed-length outputs with exact symbol counts, achieving entropy rate without exponential codebook
  storage.
the_trick: Restrict all codewords to a single type class where every sequence has exactly the same symbol
  counts, then use arithmetic coding to index into that type class rather than storing an explicit codebook.
  The output model draws symbols without replacement from a bag of n_a copies per symbol, which makes
  every output sequence equally likely and guarantees exact composition by construction.
counterfactual: Without the constant composition constraint, a fixed-to-fixed length matcher cannot guarantee
  the output distribution matches the target with vanishing normalized divergence, and variable-length
  approaches suffer from synchronization errors and error propagation. Without arithmetic coding as the
  indexing mechanism, the codebook would need exponential memory—roughly 1.441 × 10^19 TB for n=100.
enabling_conditions:
- Target distribution P_A is fixed and known a priori so symbol counts n_a can be precomputed
- Blocklength n is sufficiently large that integer allocation of n_a closely approximates P_A · n and
  the gap between 2^m and |T| becomes negligible
- Arithmetic coding provides a polynomial-time invertible mapping between bit strings and type-class indices
  without explicit codebook enumeration
problem_structure:
  objects: Finite-alphabet sequences of length n drawn from alphabet A, type classes T^n_{P_Ā} (sets of
    sequences with prescribed symbol counts), Bernoulli(1/2) input bit strings of length m, and arithmetic
    coding intervals mapping between input and output probability spaces.
  unknown: An invertible encoding function f_ccdm mapping m input bits to a subset of a type class, such
    that the induced output distribution matches P_A in normalized divergence and the rate m/n approaches
    H(A).
  constraints: Every output codeword must have exactly n_a occurrences of each symbol a (constant composition).
    The mapping must be invertible (zero-error reconstruction by a dematcher). Input length m must satisfy
    m = floor(log2 |T^n_{P_Ā}|) to ensure a well-defined bijection onto a subset of the type class.
  objective: Minimize normalized informational divergence D(P_Ã^n ‖ P_A^n)/n and maximize rate R = m/n
    toward H(A) as n → ∞, subject to invertibility and polynomial-time encoding/decoding.
  regime: Asymptotic blocklength regime n → ∞ with fixed target distribution P_A; finite-blocklength performance
    degrades as the integer allocation gap and the 2^m vs |T| gap widen.
  invariants: Every codeword in the constant composition code has identical symbol counts n_a for each
    symbol a ∈ A. The output model probability is constant across the entire type class, equal to ∏_a
    (n_a! / n!), which is the key property enabling uniform selection via arithmetic coding.
failed_attempts:
- approach: Variable-length distribution matchers (Huffman-based and arithmetic coding-based)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These matchers achieve asymptotically optimal rates but produce variable-length outputs,
    causing synchronization drift, large buffer requirements, and error propagation in practical fixed-length
    transmission systems.
  span: s:004
- approach: Fixed-to-fixed length matchers from prior constructions (refs [14, Sec. 4.8] and [4])
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These constructions cannot always recover the input sequence with zero error, leading
    to systematic reconstruction errors that violate the invertibility requirement.
  span: s:004
- approach: Exhaustive codebook enumeration for optimal fixed-to-fixed length codes
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Storing the full codebook requires memory that grows exponentially in the input blocklength
    m; for n=100 the storage requirement reaches 1.441 × 10^19 TB, making explicit enumeration infeasible.
  span: s:016
operator_interface:
  requires:
  - A fixed, known target distribution P_A over a finite alphabet A
  - Blocklength n large enough that integer symbol counts n_a ≈ P_A · n are meaningful (n >> |A|)
  - Input is i.i.d. uniform bits of length m = floor(log2 |T^n_{P_A}|)
  produces:
  - Fixed-length output codewords of length n, each with exactly n_a copies of symbol a
  - Normalized divergence D(P_out || P_A^n)/n → 0 as n → ∞
  - Invertible mapping (dematcher recovers exact input bits)
  - Rate m/n → H(A) asymptotically
  conflicts_with:
  - Adaptive or time-varying target distributions (requires recomputing n_a and coding model)
  - Small blocklength n where integer rounding of n_a causes significant divergence
operator_card:
  operator_class: error_correction_or_channel_polarization
  abstract_form: 'A fixed-to-fixed-length invertible mapping from uniform bits to sequences of prescribed
    composition is constructed by indexing a subset of a type class via arithmetic coding with a sampling-without-replacement
    output model, achieving asymptotically optimal rate without exponential codebook storage.

    '
  before_state: 'A stream of i.i.d. uniform bits of length m that must be converted into length-n sequences
    whose empirical symbol distribution matches a prescribed target P_A, with zero-error invertibility
    and rate m/n approaching H(P_A).

    '
  obstacle: 'Variable-length matchers suffer synchronization and error propagation; fixed-to-fixed matchers
    either lack zero-error invertibility or require codebooks of exponential size in m (e.g., 10^{19}
    TB for n=100), making direct enumeration of the type class infeasible.

    '
  transformation: 'Restrict the output alphabet to a single type class T^n_{P_A} (all sequences with exactly
    n_a copies of each symbol a). Define a sampling-without-replacement output model that assigns equal
    probability to every sequence in the type class. Use arithmetic coding to bijectively index m = floor(log2
    |T^n_{P_A}|) input bits into a subset of the type class, exploiting the fact that the output model
    probability is constant (= ∏_a n_a!/n!) across the entire type class.

    '
  invariant_exploited: 'The type class T^n_{P_A} has uniform probability under sampling without replacement:
    every sequence in the class receives identical probability ∏_a (n_a!/n!), so selecting a uniform subset
    of the type class is equivalent to selecting a uniform distribution over constant-composition sequences.
    The size |T^n_{P_A}| ≈ 2^{nH(A)}/poly(n) ensures the rate m/n → H(A).

    '
  cost_paid: 'Finite-blocklength overhead: the gap between 2^m and |T^n_{P_A}| wastes at most log2(n+1)
    bits (k = |A| factor), requiring roughly 4× the blocklength of an optimal fixed-to-fixed scheme to
    reach a given normalized divergence. Integer rounding of n_a to nearest integers introduces a small
    divergence floor at finite n.

    '
  preconditions:
  - Target distribution P_A is fixed and known a priori
  - Blocklength n is sufficiently large for integer allocation n_a ≈ P_A · n to be meaningful
  - Input is i.i.d. uniform (or can be pre-whitened to uniform)
  - Alphabet A is finite and fixed
  failure_modes:
  - Small n where integer rounding of n_a causes large normalized divergence (gap between 2^m and |T^n|
    dominates)
  - Adaptive or time-varying target distributions requiring recomputation of n_a and coding model at each
    block
  - Non-uniform input bits (requires an additional pre-processing whitening step)
  - Channels or applications requiring variable-length output synchronization (inherent to fixed-length
    design)
sources:
- id: ARXIV-1503.05133
  title: Constant Composition Distribution Matching
  url: https://doi.org/10.1109/tit.2015.2499181
solves:
- P-constant-composition-distribution-matching
uses:
- arithmetic-coding-as-indexed-enumeration
- type-class-uniform-sampling
- sampling-without-replacement-as-uniform-composition-enforcer
breaks_obstacle:
- exponential-codebook-storage-for-fixed-to-fixed-length-distribution-matching
- synchronization-and-error-propagation-in-variable-length-matchers
- zero-error-invertibility-under-rate-constraint
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 61.98
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A fixed-to-fixed length, invertible distribution matcher can be built by selecting codewords from a constant composition code (all codewords share the same symbol counts) and indexing them via arithmetic coding, achieving the entropy rate asymptotically without storing an exponential-size codebook. [s:002] [s:005]
- **The Trick:** Instead of enumerating all sequences of a given type, use arithmetic coding to map $m$ Bernoulli$(\frac{1}{2})$ input bits to a subset of the type class $\mathcal{T}_{P_{\bar{A}}}^{n}$, where the output model draws symbols without replacement from a bag of $n_a$ copies of each symbol $a$, ensuring every output has exactly the desired composition. [s:018] [s:021]
- **Counterfactual:** Without the constant composition constraint, a fixed-to-fixed length matcher cannot guarantee the output distribution matches $P_{\mathsf{A}}$ with vanishing normalized divergence, and variable-length approaches suffer from synchronization errors and error propagation. [s:004] [s:010]

## 1. What Was the Problem?
Distribution matching transforms independent Bernoulli$(\frac{1}{2})$ distributed input bits into output symbols with a desired distribution $P_{\mathsf{A}}$, measured by normalized informational divergence (Kullback-Leibler divergence). [s:002] [s:003] The matcher must be invertible (a dematcher recovers the input bits) and achieve rate $R = m/n$ approaching the entropy $\mathbb{H}(\mathsf{A})$ as blocklength $n \to \infty$. [s:008] [s:002] Prior variable-length matchers suffer from varying transmission rate, large buffer sizes, error propagation, and synchronization problems. [s:004] Fixed-to-fixed length codes avoid these issues but existing constructions either cannot achieve zero-error reconstruction or require exponential memory for codebook storage. [s:004] [s:016]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Variable-length distribution matchers (Huffman-based, arithmetic coding-based) achieve asymptotically optimal rates but produce variable-length outputs, causing synchronization and buffer management problems in practical systems. [s:004] [s:003] Fixed-to-fixed length matchers proposed in [14, Sec. 4.8] and [4] cannot always recover the input sequence with zero error, leading to systematic errors. [s:004] Optimal fixed-to-fixed length codes require storing codebooks whose memory grows exponentially in the input blocklength $m$; for $n=100$, storage would require $1.441 \times 10^{19}$ TB. [s:016] The bottleneck is achieving both invertibility and asymptotically optimal rate without exponential codebook storage. [s:004] [s:016]

## 3. What Solution Worked
The solution uses a constant composition code $\mathcal{C}_{\text{ccdm}} \subseteq \mathcal{A}^n$ where all codewords have the same symbol counts $n_a \approx P_{\mathsf{A}} n$. [s:010] The input length is set to $m = \lfloor \log_2 |\mathcal{T}_{P_{\bar{A}}}^n| \rfloor$, and the encoding function $f_{\text{ccdm}}$ maps input bits to codewords via arithmetic coding with an output model based on drawing without replacement from a bag containing $n_a$ symbols of each kind $a$. [s:011] [s:021] This achieves rate $R = m/n$ approaching $\mathbb{H}(\mathsf{A})$ and normalized divergence approaching zero as $n \to \infty$, with polynomial-time encoding and decoding. [s:013] [s:005]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Choose target distribution $P_{\mathsf{A}}$ and output blocklength $n$. Compute symbol counts $n_a$ by solving the integer allocation problem (10) to minimize divergence. [s:010]
2. Define the type class $\mathcal{T}_{P_{\bar{A}}}^n$ as all length-$n$ sequences with exactly $n_a$ occurrences of symbol $a$. [s:011]
3. Set input length $m = \lfloor \log_2 |\mathcal{T}_{P_{\bar{A}}}^n| \rfloor$ to ensure the mapping is invertible. [s:011]
4. Use arithmetic coding with input model Bernoulli$(\frac{1}{2})$ and output model based on sequential sampling without replacement from a bag of $n_a$ symbols per type. [s:018] [s:021]
5. The arithmetic encoder maps each $m$-bit input to a unique codeword in $\mathcal{C}_{\text{ccdm}} \subseteq \mathcal{T}_{P_{\bar{A}}}^n$ by checking if the output interval lower border falls inside the input interval. [s:020]
6. The output distribution $P_{\tilde{\mathsf{A}}^n}$ is uniform over $\mathcal{C}_{\text{ccdm}}$, so normalized divergence $D(P_{\tilde{\mathsf{A}}^n} \| P_{\mathsf{A}}^n)/n$ approaches zero as $n \to \infty$ by (17), (19), and (23). [s:012] [s:013]
7. The rate $m/n$ approaches $\mathbb{H}(\bar{A}) \to \mathbb{H}(A)$ by (19) and Proposition 6 from [16]. [s:013]

## 5. Concrete Walkthrough / Core Equation
Consider $n=4$, $P_{\bar{A}}(0) = P_{\bar{A}}(1) = 0.5$, so $n_0 = n_1 = 2$. The type class $\mathcal{T}_{P_{\bar{A}}}^4$ contains $\binom{4}{2} = 6$ sequences: $\{0011, 0101, 0110, 1001, 1010, 1100\}$. [s:017] [s:019] With $m = \lfloor \log_2 6 \rfloor = 2$, we have $2^2 = 4$ input sequences mapping to 4 codewords. [s:019] [s:020] The arithmetic encoder uses input intervals $[0, 0.25), [0.25, 0.5), [0.5, 0.75), [0.75, 1)$ and output intervals of size $1/6$ each. [s:019] The codebook is $\mathcal{C}_{\text{ccdm}} = \{0011, 0110, 1001, 1100\}$. [s:020] The key identity is that the output model probability for any sequence in $\mathcal{T}_{P_{\bar{A}}}^n$ equals $\prod_{a} \frac{n_a!}{n!}$, which is constant across the type class. [s:025]

```python
# [d:toy_check]
import numpy as np
from math import factorial, comb, log2

# Verify constant composition code size for n=4, n_0=n_1=2
n = 4
n_0, n_1 = 2, 2
type_class_size = comb(n, n_0)  # = 6
assert type_class_size == 6, f"Type class size should be 6, got {type_class_size}"

# Verify m = floor(log2(|T|))
m = int(log2(type_class_size))
assert m == 2, f"Input length should be 2, got {m}"

# Verify codebook size is 2^m
codebook_size = 2**m
assert codebook_size == 4, f"Codebook size should be 4, got {codebook_size}"

# Verify output model probability is constant on type class
# For sequence with n_0 zeros and n_1 ones, probability = (n_0! * n_1!) / n!
prob = factorial(n_0) * factorial(n_1) / factorial(n)
assert abs(prob - 1/6) < 1e-10, f"Probability should be 1/6, got {prob}"

# Verify rate approaches entropy for large n
# For P_A = (0.5, 0.5), H(A) = 1 bit
# Rate = m/n = floor(log2(|T|))/n
# For n=100, n_0=n_1=50: |T| = C(100,50)
n_large = 100
n_0_large = 50
type_class_large = comb(n_large, n_0_large)
m_large = int(log2(type_class_large))
rate = m_large / n_large
# Should be close to 1 bit per symbol
assert abs(rate - 1.0) < 0.1, f"Rate should approach 1.0, got {rate}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The normalized divergence $D(P_{\tilde{\mathsf{A}}^n} \| P_{\mathsf{A}}^n)/n$ approaches zero as $n \to \infty$ by the bound in (17), where the third term vanishes as $k \log_2(n+1)/n$ with $k = |\mathcal{A}|$. [s:012] [s:013] The rate $m/n$ approaches $\mathbb{H}(\mathsf{A})$ by (19) and Proposition 6 from [16]. [s:013] For finite blocklength, the ccdm needs about 4 times the blocklength of the optimal fixed-to-fixed scheme to reach a normalized divergence of 0.06 bits per symbol. [s:016] The approach breaks down when $n$ is small because the integer allocation of $n_a$ cannot closely match $P_{\mathsf{A}} n$, and the gap between $2^m$ and $|\mathcal{T}_{P_{\bar{A}}}^n|$ becomes significant. [s:010] [s:020] The method assumes the desired distribution $P_{\mathsf{A}}$ is fixed and known; adaptive or time-varying distributions would require recomputing $n_a$ and the arithmetic coding model. [s:010]
