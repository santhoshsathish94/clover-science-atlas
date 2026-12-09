---
schema_version: '2.1'
id: W2128859735
kind: solved_problem
title: Clustering by Compression
year: 2005
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: public-domain
source_sha256: 806e54400728a55e7d3f5d92c6d16e7f9f16daf87c8dccfeec17d6ecbc48bebe
raw_observation:
  what_was_getting_in_the_way: Existing similarity metrics required subject-specific features and background
    knowledge for each domain, making it impossible to build a single metric that works across music,
    text, genomes, executables, and other domains simultaneously [s:002].
  what_changed: The authors defined a Normalized Compression Distance (NCD) computed purely from compressed
    file lengths—no domain features needed—and applied hierarchical clustering on top of it [s:001].
  what_moved: The NCD provably minorizes every computable normalized metric satisfying a density requirement,
    approaching the theoretical optimality of Kolmogorov-complexity-based information distance while remaining
    computable with real compressors [s:001].
one_sentence_insight: Compressing two files together and measuring how much smaller the concatenation
  is than each file alone gives a universal, domain-free similarity measure.
the_trick: Use any practical lossless compressor as a proxy for Kolmogorov complexity; the NCD formula
  NCD(x,y) = (C(xy) - min(C(x),C(y))) / max(C(x),C(y)) inherits near-optimality from the theoretical normalized
  information distance while being computable [s:006]. The key insight is that a "normal compressor" satisfying
  four mild properties—idempotency, monotonicity, symmetry, and distributivity—up to O(log n) additive
  precision is sufficient to guarantee the NCD is a quasi-universal metric that minorizes every computable
  normalized metric up to a vanishing error term [s:007], [s:010].
counterfactual: Without normalization by compressed file lengths, absolute differences would mislead—two
  18,000-base genomes differing by 9,000 bases are very different, while two 3×10⁹-base genomes differing
  by 9,000 bases are very similar [s:005]. Without the compressor proxy, one would need Kolmogorov complexity
  itself, which is non-computable, leaving the theoretical framework unusable on real data [s:001].
enabling_conditions:
- A practical lossless compressor exists that approximates Kolmogorov complexity well enough for relative
  comparisons
- The compressor satisfies four normality properties (idempotency, monotonicity, symmetry, distributivity)
  up to O(log n) additive precision
- Normalization by max(C(x),C(y)) makes the distance scale-invariant across domains of different sizes
- Hierarchical clustering with quartet-based tree construction scales to problems of moderate size (up
  to ~40 objects)
problem_structure:
  objects: Pairs of finite data objects (x, y) from arbitrary domains—genomes, text, music, executables—represented
    as binary strings or files.
  unknown: A universal normalized similarity/distance function NCD(x,y) ∈ [0,1] that works across all
    domains without feature engineering.
  constraints: Must be computable with real compressors; must satisfy metric inequalities up to O((log
    n)/n) additive precision; must satisfy the density requirement for quasi-universality; must not require
    domain-specific features or background knowledge [s:009], [s:010].
  objective: Prove that NCD minorizes every computable normalized metric satisfying a density requirement,
    and demonstrate successful clustering across diverse domains with quantitative tree-consistency scores
    S(T) [s:001], [s:016].
  regime: Finite objects of arbitrary size; the O(log n)/n precision guarantees tighten as object sizes
    grow, making the approximation to Kolmogorov-based optimality increasingly accurate for larger files
    [s:007].
  invariants: NCD is bounded in [0,1]; NCD is symmetric up to O((log n)/n); the density requirement ensures
    no computable normalized metric can beat NCD by more than a vanishing factor [s:009], [s:010].
failed_attempts:
- approach: Feature-based clustering requiring domain-specific feature extraction and background knowledge
    for each application area
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Feature-based methods require specific and detailed knowledge of each problem area since
    one needs to know what features to look for in each domain, creating a fundamental barrier where no
    single feature set works across music, text, genomes, and executables simultaneously [s:002].
  span: s:002
- approach: Normalized information distance based on Kolmogorov complexity K(x) as a theoretical similarity
    metric
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The theoretical solution using Kolmogorov complexity is provably optimal in that it minorizes
    every computable normalized metric satisfying a density requirement, but Kolmogorov complexity itself
    is non-computable, making the metric impossible to evaluate on real data [s:001].
  span: s:001
operator_interface:
  requires:
  - Objects representable as finite byte strings (or equivalent serializable binary form)
  - A lossless compressor satisfying normal-compressor properties (idempotency, monotonicity, symmetry,
    distributivity) up to O(log n) additive precision
  - Pairwise compressed lengths C(x), C(y), C(xy) computable for all object pairs
  produces:
  - Symmetric quasi-metric NCD(x,y) ∈ [0,1] that minorizes every computable normalized metric satisfying
    the density requirement up to a vanishing error term
  - Distance matrix suitable for any downstream clustering or embedding algorithm
  conflicts_with:
  - Objects whose similarity depends on encoding or representation differences invisible to the compressor
    (e.g., same content in different encodings)
  - Objects where the dominant similarity feature is not captured by byte-level redundancy exploitable
    by compression
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces domain-specific similarity measurement to a single universal compression-ratio
    computation, unifying music, text, genomes, executables, and arbitrary data types under one computable
    distance formula
  abstract_form: 'Replace a non-computable optimal similarity measure (based on Kolmogorov complexity)
    with a computable proxy obtained by substituting real lossless compressor output lengths, then normalize
    by the larger compressed size to yield a scale-free quasi-metric in [0,1].

    '
  before_state: 'A set of objects from one or more heterogeneous domains, each requiring domain-specific
    feature extraction to define pairwise similarity; no single feature set works across domains.

    '
  obstacle: 'The theoretically optimal universal similarity measure (normalized information distance via
    Kolmogorov complexity) is non-computable, and all practical alternatives require domain-specific features
    that do not transfer across application boundaries.

    '
  transformation: '(1) Serialize each object to bytes. (2) Compute C(x), C(y), C(xy) using any normal
    compressor. (3) Apply NCD(x,y) = (C(xy) − min(C(x),C(y))) / max(C(x),C(y)). (4) Feed the resulting
    symmetric distance matrix into any clustering or embedding algorithm.

    '
  invariant_exploited: 'The density requirement and minorization property: NCD provably lower-bounds every
    computable normalized metric satisfying the density condition up to a vanishing additive error (a
    + O(1))/C(x) → 0, inheriting near-optimality from Kolmogorov complexity without computing it.

    '
  cost_paid: 'O(n²) pairwise compressor invocations (each O(file_size) in time); approximation error O(log
    n / n) from using a practical compressor instead of the optimal one; sensitivity to byte-level encoding
    choices that the compressor cannot normalize away.

    '
  preconditions:
  - Objects must be serializable to finite byte strings
  - Compressor must satisfy normal-compressor properties (idempotency, monotonicity, symmetry, distributivity)
    up to O(log n) additive precision
  - Compressed sizes must be meaningfully larger than O(log n) for the normalization to be informative
  failure_modes:
  - Encoding mismatch — identical semantic content in different byte encodings yields artificially high
    NCD because the compressor cannot detect cross-encoding redundancy
  - Discretization sensitivity — continuous signals (e.g., waveforms) compressed at different discretizations
    produce misleading distances
  - Dominant-feature mismatch — the feature detected by compression (byte-level redundancy) may not correspond
    to the semantically relevant similarity dimension
  - Small-object degeneracy — when C(x) or C(y) is very small, the O(log n)/C(x) error term dominates
    and the quasi-metric guarantee degrades
sources:
- id: W2128859735
  title: Clustering by Compression
  url: https://doi.org/10.1109/tit.2005.844059
solves:
- P-clustering-by-compression
uses:
- compression-length-proxy-for-complexity
- normalized-pairwise-distance-matrix
breaks_obstacle:
- domain-specific-feature-extraction-barrier
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c57f63736739
  domain_engineer:
    role: eng-01
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 55.81
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    exec_on: eng-14
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Existing similarity metrics required subject-specific features and background knowledge for each domain, making it impossible to build a single metric that works across music, text, genomes, executables, and other domains simultaneously [s:002].
- **What Changed:** The authors defined a Normalized Compression Distance (NCD) computed purely from compressed file lengths—no domain features needed—and applied hierarchical clustering on top of it [s:001].
- **What Moved:** The NCD provably minorizes every computable normalized metric satisfying a density requirement, approaching the theoretical optimality of Kolmogorov-complexity-based information distance while remaining computable with real compressors [s:001].
- **One-Sentence Insight:** Compressing two files together and measuring how much smaller the concatenation is than each file alone gives a universal, domain-free similarity measure [s:002].
- **The Trick:** Use any practical lossless compressor as a proxy for Kolmogorov complexity; the NCD formula `NCD(x,y) = (C(xy) - min(C(x),C(y))) / max(C(x),C(y))` inherits near-optimality from the theoretical normalized information distance while being computable [s:006].
- **Counterfactual:** Without normalization by compressed file lengths, absolute differences would mislead—two 18,000-base genomes differing by 9,000 bases are very different, while two 3×10⁹-base genomes differing by 9,000 bases are very similar [s:005].

## 1. What Was the Problem?
The challenge was to create a single similarity metric that works universally across all domains—music, text, literature, programs, genomes, executables—without requiring domain-specific feature extraction or background knowledge [s:002]. Prior methods needed detailed knowledge of each problem area to determine what features to look for, making them non-portable across application boundaries [s:002]. The theoretical ideal, normalized information distance based on Kolmogorov complexity, is provably optimal but non-computable because Kolmogorov complexity itself cannot be computed [s:001]. The authors needed a practical, computable approximation that retained the universality property while working with real data across diverse domains [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Feature-based clustering methods require specific and detailed knowledge of the problem area since one needs to know what features to look for in each domain [s:002]. This creates a fundamental barrier: no single feature set works across music, text, genomes, and executables simultaneously [s:002]. The theoretical solution—normalized information distance using Kolmogorov complexity K(x)—is provably optimal in that it minorizes every computable normalized metric satisfying a density requirement, but Kolmogorov complexity is non-computable [s:001]. Prior work had the right mathematical framework but no way to instantiate it with real compressors while preserving the optimality guarantees [s:006]. The bottleneck was bridging the gap between theoretical optimality and practical computation without losing the universality property [s:001].

## 3. What Solution Worked
The authors defined the Normalized Compression Distance (NCD) using real compressors as proxies for Kolmogorov complexity [s:001]. They formalized the concept of a "normal compressor" satisfying four properties up to O(log n) additive precision: idempotency (C(xx) = C(x)), monotonicity (C(xy) ≥ C(x)), symmetry (C(xy) = C(yx)), and distributivity (C(xy) + C(z) ≤ C(xz) + C(yz)) [s:007]. Under these mild assumptions, the NCD is a quasi-universal similarity metric that minorizes every computable normalized metric up to a vanishing error term (a + O(1))/C(x) → 0 [s:010]. The method requires no subject-specific features or background knowledge and works across application area boundaries [s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Compute pairwise compressed lengths:** For each pair of files (x, y), compress each file individually to get C(x) and C(y), then compress their concatenation to get C(xy) [s:001].
2. **Apply the NCD formula:** Calculate NCD(x,y) = (C(xy) - min(C(x),C(y))) / max(C(x),C(y)), which measures the improvement from compressing y using x as a previously compressed database [s:008].
3. **Verify metric properties:** The NCD satisfies metric inequalities up to O((log n)/n) additive precision, with range [0,1], and satisfies the density requirement that makes it quasi-universal [s:009].
4. **Build distance matrix:** Compute NCD for all pairs to create a symmetric distance matrix [s:018].
5. **Apply hierarchical clustering:** Use quartet-based tree construction to find the tree T maximizing S(T), the fraction of consistent quartet topologies, achieving S(T) ≥ 0.9 within half an hour for problems up to 40 objects [s:013].
6. **Validate across domains:** The method successfully clustered 24 mammalian mitochondrial genomes (S(T) = 0.996), 15 virus genomes including SARS (S(T) = 0.988), Russian authors' works (S(T) = 0.949), and music by genre with almost perfect separation [s:016], [s:019], [s:021], [s:004].

## 5. Concrete Walkthrough / Core Equation
Let's verify the NCD formula with a concrete example using compressed file lengths. [d:toy_check]

Consider three files with compressed sizes: C(x) = 100, C(y) = 150, C(xy) = 200. [d:toy_check]

The NCD formula is: NCD(x,y) = (C(xy) - min(C(x),C(y))) / max(C(x),C(y)) [d:toy_check]

For this example: NCD(x,y) = (200 - min(100,150)) / max(100,150) = (200 - 100) / 150 = 100/150 = 0.667 [d:toy_check]

This means compressing y (size 150) using x as a database improved compression to 200 total, which is 66.7% of y's original compressed size [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Compressed file sizes
C_x = 100
C_y = 150
C_xy = 200

# NCD formula from [s:008]
ncd = (C_xy - min(C_x, C_y)) / max(C_x, C_y)

# Verify the formula
assert abs(ncd - 2/3) < 1e-10, f"NCD should be 2/3, got {ncd}"
assert 0 <= ncd <= 1, "NCD must be in [0,1]"
print(f"NCD(x,y) = {ncd:.4f}")
```

## 6. Verification & Where It Breaks
The method was validated across diverse domains with quantitative tree-consistency scores: mammalian phylogeny achieved S(T) = 0.996 [s:016], SARS virus clustering reached S(T) = 0.988 [s:019], Russian authors clustering scored S(T) = 0.949 [s:021], and artificial files with repeated tags achieved S(T) = 0.905 [s:014]. The NCD matrix for 24 mammalian mitochondrial genomes showed Kruskal's stress-1 = 0.389 in multidimensional clustering [s:016]. However, the method fails in specific scenarios: comparing text files by the same authors in different encodings (Unicode vs. 8-bit) is bound to fail because practical compressors cannot handle encoding differences, though the ideal Kolmogorov-complexity-based metric would not have this problem [s:015]. Similarly, using wave-format music files instead of symbolic MIDI format may fail because discretized waveforms are too sensitive to discretization choices [s:015]. The dominant feature detected by NCD may not correspond to our a priori conception—for example, in music clustering, the method detects genre separation almost perfectly, but misplacements occur when genres are evenly mixed or when the dominant feature between a pair is unexpected [s:004].
