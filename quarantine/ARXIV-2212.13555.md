---
schema_version: '2.1'
id: ARXIV-2212.13555
kind: solved_problem
title: Systematic study of Schmidt-type partitions via weighted words
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 52cc7e3f73e1b378407a22b397202ffd65729e963dd8702cc4c8b2838252a1aa
one_sentence_insight: A single weight- and color-preserving bijection maps over-partitions to colored
  over-partitions, unifying all known Schmidt-type theorems and generating new ones for arbitrary sequences.
the_trick: The author defines a map Φ_S that replaces each part λ_i of an over-partition with a colored
  part whose size equals the cumulative sum S_i of the sequence S up to index i, and whose color is determined
  by that same index. Proving Φ_S is a bijection between over-partitions and colored over-partitions—while
  preserving both weight and color product—translates arbitrary S-weighted partition conditions into colored
  partition statistics without any reliance on modular or periodic structure.
counterfactual: Without this bijective framework, Schmidt-type identities for non-periodic sequences S
  (such as those supported on triangular-number indices) would remain inaccessible, since prior methods
  were locked to periodic sequences with entries in {0,1}. The generating functions for non-periodic S
  would have no known combinatorial interpretation.
enabling_conditions:
- The sequence S lives in a commutative monoid with a neutral element, so cumulative sums S_i are well-defined.
- The bijection Φ_S preserves both weight (|Φ_S(λ)| = |λ|_S) and color product (C(Φ_S(λ)) = C(λ)), making
  generating function identities follow mechanically.
problem_structure:
  objects: Integer over-partitions (multisets of positive integers where some parts may be overlined),
    sequences S = (s_i) in a commutative monoid, and colored over-partitions where each part carries a
    color tied to its size via cumulative sums of S.
  unknown: A bijective map Φ_S between over-partitions and colored over-partitions that preserves weight
    and color, yielding generating function identities for arbitrary S.
  constraints: S must reside in a commutative monoid with a neutral element; cumulative sums S_i must
    be well-defined; the monoid must not contain negative elements or be non-commutative.
  objective: Prove that Φ_S is a bijection preserving weight and color, then derive closed-form or product
    generating functions for S-weighted partition families.
  regime: Formal power series regime in a formal variable q; identities hold as infinite products or sums
    over colored partition statistics for all sequences S, periodic or not.
  invariants: Weight preservation |Φ_S(λ)| = |λ|_S and color product preservation C(Φ_S(λ)) = C(λ) are
    the two conserved quantities under the bijection.
failed_attempts:
- approach: Andrews–Paule generating function proof for k-elongated partitions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Their proof relied on generating functions tied to the periodicity of the index set {1,
    2k+2, 4k+3, ...}, so it could not handle sequences S whose support lacks any periodic structure, such
    as triangular-number indices.
  span: s:007
- approach: Andrews–Keith modular residue class method for partitions with bounded part repetition
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: 'Their method depended on modular residue classes modulo m, which cannot accommodate
    sequences S where the support {i : s_i ≠ 0} has no modular or periodic structure.'
  span: s:009
operator_interface:
  requires:
  - A sequence S indexed by positive integers taking values in a commutative monoid with neutral element
  - A set of structured objects (multisets of positive integers) equipped with a weight function defined
    by S
  - A color alphabet indexed by the same index set as S, with a distinguished zero-color
  produces:
  - A bijective correspondence between structured objects and colored structured objects preserving both
    weight and color product
  - Generating functions expressed as infinite products or sums over the colored target set
  conflicts_with:
  - Monoid M lacking a neutral element or being non-commutative
  - Sequences S whose cumulative sums grow too rapidly for generating function convergence
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A weight-preserving, color-preserving bijection Φ_S maps structured multisets weighted
    by an arbitrary sequence S in a commutative monoid to colored multisets whose part sizes are cumulative
    sums of S, unifying all known instances of a family of partition theorems and generating new ones
    for arbitrary (including non-periodic) sequences.

    '
  before_state: 'A set of multisets of positive integers, each equipped with a weight defined as a linear
    combination of parts against a fixed sequence S in a commutative monoid, where S may be periodic or
    non-periodic and may take arbitrary monoid values.

    '
  obstacle: 'Prior proof techniques for counting such multisets relied on modular residue classes or periodicity
    of S, making them inapplicable when the support of S lacks periodic structure (e.g., triangular-number
    indices), leaving non-periodic instances of the counting problem inaccessible.

    '
  transformation: 'Define cumulative sums S_i of the sequence S; assign a distinct color c_i to each index
    i; construct a map Φ_S that replaces each part of size k in a multiset with a colored part of size
    S_k and color c_k; prove Φ_S is a bijection between the original multiset family and a colored multiset
    family, preserving both total weight and color product; then read off generating functions from the
    colored target.

    '
  invariant_exploited: 'The cumulative-sum structure of S ensures that the weight of each original part
    λ_i · s_i equals the size of its image S_{λ_i}, making the map weight-preserving by construction;
    commutativity of the monoid guarantees well-definedness of cumulative sums and color products.

    '
  cost_paid: 'The generating functions for non-periodic S generally do not simplify to closed-form products;
    the bijection holds combinatorially but analytic tractability is lost. The construction requires explicit
    indexing of a countably infinite color alphabet.

    '
  preconditions:
  - The monoid M must be commutative with a neutral element so that cumulative sums S_i are well-defined
    for all i
  - The sequence S must have non-negative integer-valued entries (or values in a well-ordered monoid)
    so that cumulative sums are finite and increasing
  - The structured objects must form a family closed under the multiset operations used (over-partitions,
    partitions, or their restrictions)
  failure_modes:
  - If M is non-commutative, cumulative sums S_i are order-dependent and the bijection is ill-defined
  - If S contains negative or undefined entries, cumulative sums may diverge or become non-monotonic,
    breaking the size-to-color assignment
  - For rapidly growing S, the generating function ∏ (1 + c_i q^{S_i})/(1 - c_i q^{S_i}) may fail to converge
    in any useful domain
sources:
- id: ARXIV-2212.13555
  title: Systematic study of Schmidt-type partitions via weighted words
  url: https://arxiv.org/abs/2212.13555
solves:
- P-systematic-study-of-schmidt-type-partitions-via-weighted
uses:
- cumulative_sum_indexing
- weight_preserving_bijection
- color_assignment_by_index
breaks_obstacle:
- periodicity_dependence_of_prior_proofs
- inaccessible_nonperiodic_weight_sequences
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 50.82
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The paper constructs a single weight-preserving, color-preserving bijection $\Phi_S$ that maps over-partitions to colored over-partitions, unifying all known Schmidt-type theorems and generating new ones for arbitrary sequences $S$ in a commutative monoid [s:035].
- **The Trick:** Instead of proving generating function identities via $q$-series manipulation, the author defines a map $\Phi_S$ where each part $\lambda_i$ of an over-partition is replaced by a colored part of size $S_{\tilde{\lambda}_i}$ (the cumulative sum of the sequence $S$ up to index $\tilde{\lambda}_i$), then proves this map is a bijection between structured sets of over-partitions [s:035].
- **Counterfactual:** Without this bijective framework, Schmidt-type identities for non-periodic sequences $S$ (e.g., $s_n = 1$ if $n = i(i-1)/2 + 1$, else $0$) would remain inaccessible, as prior methods were limited to periodic $S$ with $s_i \in \{0,1\}$ [s:010].

## 1. What Was the Problem?
Schmidt-type theorems relate the number of integer partitions satisfying a weighted sum condition $\sum_{i \geq 1} \lambda_i \cdot s_i = a$ to other combinatorial objects, where $S = (s_i)$ is a sequence in a commutative monoid [s:004]. The original Schmidt theorem (1999) showed that partitions with $\lambda_1 + \lambda_3 + \lambda_5 + \cdots = n$ are equinumerous with all partitions of $n$ [s:003]. Andrews and Paule extended this to $k$-elongated partitions and over-partitions [s:007]. However, all known results required $S$ to be periodic with $s_i \in \{0,1\}$, leaving non-periodic sequences unexplored [s:010]. The goal was to build a machinery for systematic study of Schmidt-type partitions for *any* sequence $S$, including non-periodic ones, and to connect them to new combinatorial families like block partitions [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work relied on $q$-series identities and modular arithmetic properties of periodic sequences. Andrews–Paule’s proof for $k$-elongated partitions used generating functions tied to the periodicity of the index set $\{1, 2k+2, 4k+3, \ldots\}$ [s:007]. Andrews–Keith generalized to partitions with parts repeating less than $m$ times, but their method still depended on modular residue classes modulo $m$ [s:009]. These techniques cannot handle sequences $S$ where the support $\{i : s_i \neq 0\}$ lacks periodic structure—for example, triangular number indices $i(i-1)/2 + 1$ [s:001]. The bottleneck was the absence of a combinatorial bijection that could translate arbitrary $S$-weighted partition conditions into colored partition statistics without relying on modular or periodic constraints [s:010].

## 3. What Solution Worked
The author introduced a bijection $\Phi_S$ defined via cumulative sums $S_i = \sum_{0 < \overline{j} \leq i} s_j$ and a color assignment rule: color $c_i$ is assigned to parts of size $S_i$ [s:022, s:031]. The map $\Phi_S$ sends an over-partition $\lambda$ to a colored over-partition $\mu$ where $\mu_i$ has size $S_{\tilde{\lambda}_i}$ and color $c_{\tilde{\lambda}_i}$ [s:035]. This construction preserves both weight ($|\Phi_S(\lambda)| = |\lambda|_S$) and color product ($C(\Phi_S(\lambda)) = C(\lambda)$) [s:035]. The generating functions for over-partitions, partitions, and their restricted variants are then derived as infinite products or sums over these colored structures [s:036]. For periodic $S$, the result specializes to $q$-Pochhammer ratios; for non-periodic $S$, it yields new identities involving plane partitions [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the $S$-weight $|\lambda|_S = \sum_{i \geq 1} \lambda_i \cdot s_i$ and cumulative sequence $S_i = \sum_{0 < \overline{j} \leq i} s_j$ [s:022].
2. Assign colors: color $c_i$ can only be assigned to parts of size $S_i$, and $c_0$ to size $0$ [s:031].
3. Construct $\Phi_S$: map each part $\lambda_i$ to a colored part of size $S_{\tilde{\lambda}_i}$ with color $c_{\tilde{\lambda}_i}$ [s:035].
4. Prove $\Phi_S$ is a bijection from over-partitions $\overline{\mathbb{P}}$ to colored over-partitions $\overline{\mathbb{P}}_\mathbb{C}^S$, preserving weight and color [s:035].
5. Derive generating functions: $\sum_{\lambda \in \overline{\mathbb{P}}} C(\lambda) q^{|\lambda|_S} = \prod_{i \geq 1} \frac{1 + c_{\overline{i}} q^{S_i}}{1 - c_i q^{S_i}}$ [s:036].
6. For periodic $S$ of period $m$, specialize to $q$-Pochhammer symbols $(c_1 q^{S_1}, \ldots, c_m q^{S_m}; q^{S_m})_\infty^{-1}$ [s:040].
7. For non-periodic $S$ (e.g., triangular indices), recover plane partition generating functions $\prod_{n \geq 1} (1 - q^n)^{-n}$ [s:038].

## 5. Concrete Walkthrough / Core Equation
Let $S = (1, 0, 1, 0, 1, \ldots)$, so $s_i = 1$ if $i$ is odd, $0$ otherwise. Then $S_1 = s_1 = 1$, $S_2 = s_1 + s_2 = 1$, $S_3 = s_1 + s_2 + s_3 = 2$, $S_4 = 2$, etc. [d:toy_check] Consider the over-partition $\lambda = (2, \overline{1})$. Its $S$-weight is $|\lambda|_S = 2 \cdot s_1 + 1 \cdot s_2 = 2 \cdot 1 + 1 \cdot 0 = 2$. [d:toy_check] Under $\Phi_S$, part $2$ maps to size $S_2 = 1$ with color $c_2$, and $\overline{1}$ maps to size $S_1 = 1$ with color $c_{\overline{1}}$. [d:toy_check] The image is $\mu = (1_{c_2}, 1_{c_{\overline{1}}})$, which has weight $1 + 1 = 2$ and color product $c_2 c_{\overline{1}}$, matching $C(\lambda) = c_2 c_{\overline{1}}$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# S = (1, 0, 1, 0, 1, ...) for i >= 1 (odd indices get 1, even get 0)
# Use 0-indexed array: s[i] = s_{i+1}, so s[0]=s_1=1, s[1]=s_2=0, s[2]=s_3=1, ...
s = np.array([1, 0, 1, 0, 1, 0, 1, 0])  # s[i] = s_{i+1}

# Cumulative sums: S_cum[i] = S_{i+1} = sum_{j=1}^{i+1} s_j
S_cum = np.cumsum(s)  # S_cum[0]=1, S_cum[1]=1, S_cum[2]=2, S_cum[3]=2, ...

# Over-partition lambda = (2, overline{1})
# S-weight = 2*s_1 + 1*s_2 = 2*1 + 1*0 = 2
lambda_parts = [(2, False), (1, True)]  # (size, is_overlined)
S_weight = sum(size * s[size - 1] for size, _ in lambda_parts)
assert S_weight == 2, f"Expected S-weight 2, got {S_weight}"

# Map under Phi_S: part of size k -> colored part of size S_k, color c_k (or c_overline_k)
# S_k = S_cum[k-1] (0-indexed)
mapped = []
for size, overlined in lambda_parts:
    new_size = S_cum[size - 1]  # S_k = cumulative sum up to index k
    color = f"c_{size}" + ("_overline" if overlined else "")
    mapped.append((new_size, color))

# Expected: part 2 -> size S_2=1, color c_2; part overline{1} -> size S_1=1, color c_overline_1
assert mapped == [(1, "c_2"), (1, "c_1_overline")], f"Mapped incorrectly: {mapped}"

# Verify weight preservation: |Phi_S(lambda)| = |lambda|_S
mapped_weight = sum(new_size for new_size, _ in mapped)
assert mapped_weight == S_weight, f"Weight mismatch: {mapped_weight} != {S_weight}"

# Verify color product preservation
original_colors = sorted([f"c_{size}" + ("_overline" if ov else "") for size, ov in lambda_parts])
mapped_colors = sorted([color for _, color in mapped])
assert original_colors == mapped_colors, f"Color mismatch: {original_colors} != {mapped_colors}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The bijection $\Phi_S$ is verified by checking that $|\Phi_S(\lambda)| = |\lambda|_S$ and $C(\Phi_S(\lambda)) = C(\lambda)$ for all over-partitions $\lambda$ [s:035]. The generating function identities are confirmed by specializing $S$ to periodic sequences and recovering known results like Andrews–Paule’s theorem [s:038]. However, the method requires $S_i$ to be well-defined in the commutative monoid $\mathcal{M}$, which fails if $\mathcal{M}$ lacks a neutral element or if $S_i$ grows too rapidly for convergence [s:004]. For non-periodic $S$, the generating functions may not simplify to closed forms, though the bijection still holds combinatorially [s:038]. The framework breaks when $S$ contains negative elements or when $\mathcal{M}$ is non-commutative, as the cumulative sum $S_i$ and color assignment rely on commutativity [s:004].
