---
schema_version: '2.1'
id: ARXIV-2406.00425
kind: solved_problem
title: Toward Quantum CSS-T Codes from Sparse Matrices
year: 2024
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 54e2f53ffdb9b3acc8d8b82ebaa2fcfd0d6ca48228139a54c6a71054bf037b8c
raw_observation:
  what_was_getting_in_the_way: Prior work on CSS-T codes lacked a computationally tractable characterization
    for finding codes defined by sparse matrices, relying instead on checking whether the shortening of
    C₁⊥ with respect to each codeword's support is self-dual — a condition that scales poorly with code
    length [s:003][s:005].
  what_changed: The authors proved that (C₁, C₂) forms a CSS-T pair if and only if C₂ ⊂ hull(C₁) ∩ hull(C₁²),
    replacing the per-codeword shortening check with a single hull-intersection computation [s:002][s:015].
  what_moved: The search for CSS-T pairs is now restricted to self-orthogonal codes C₂ inside the relative
    hull of C₁ with respect to its square, enabling computational discovery via Magma code and quasi-cyclic
    constructions yielding a [[16,0,≥2]] and a [[15,1,3]] CSS-T code [s:016][s:025][s:027][s:028].
one_sentence_insight: The CSS-T condition collapses to a hull-intersection containment, turning an infinite
  per-codeword check into a finite linear-algebra computation.
the_trick: Exploit the identity C ∩ (C²)⊥ = hull(C) ∩ hull(C²), proved via the facts that C ⊆ C² (since
  w⋆w = w for all w ∈ 𝔽₂ⁿ) and (C²)⊥ ⊆ C⊥, then use quasi-cyclic structure to compute C² from the base
  matrix M_H via a shift-and-star operation on (ℤ_L ∪ {∞})^{m×n} [s:015][s:023]. This avoids ever expanding
  to the full mL × nL matrix, making the hull-intersection check feasible for large sparse codes.
counterfactual: Without the hull characterization, one would need to verify the self-dual shortening condition
  for every codeword in C₂ individually — an exponential wall of 2^{k₂} checks — making systematic search
  over sparse-matrix codes infeasible [s:003][s:013].
enabling_conditions:
- The Schur product identity w⋆w = w for all w ∈ 𝔽₂ⁿ, which guarantees C ⊆ C² and anchors the hull-intersection
  equivalence.
- Quasi-cyclic structure of C₁, which ensures C² is also quasi-cyclic and can be computed from a compact
  base matrix via the star operation without full expansion.
- Binary field arithmetic over 𝔽₂, which makes hull computation a standard linear-algebra subspace-intersection
  problem.
problem_structure:
  objects: Pairs of nested binary linear codes (C₂ ⊆ C₁) of length n over 𝔽₂, their duals, Schur squares,
    and hulls (C ∩ C⊥), optionally with quasi-cyclic structure encoded by small base matrices over (ℤ_L
    ∪ {∞}).
  unknown: Whether a given pair (C₁, C₂) satisfies the CSS-T condition, equivalently whether C₂ ⊆ hull(C₁)
    ∩ hull(C₁²), and which such pairs yield sparse or quantum-LDPC/LDGM stabilizer matrices.
  constraints: C₂ must be a subcode of C₁ (CSS nesting). C₂ must be an even-weight code. The shortening
    of C₁⊥ at each codeword support must contain a self-dual code. For sparse codes, C₁ must have a sparse
    parity-check matrix or C₂ a sparse generator matrix.
  objective: Characterize and algorithmically identify all CSS-T code pairs (C₁, C₂) with sparse matrix
    representations suitable for fault-tolerant quantum computation with transversal T gates.
  regime: Finite-length binary linear codes (n up to a few hundred), with quasi-cyclic shift L enabling
    compact base-matrix representations; the hull-intersection method is exact for any n but the quasi-cyclic
    shortcut for C² computation applies only to cyclic-structured codes.
  invariants: 'The hull hull(C) = C ∩ C⊥ is invariant under the CSS-T characterization. The Schur square
    C² always contains C (since w⋆w = w). Quasi-cyclic structure is preserved under Schur squaring: if
    C is QC with shift L, then C² is also QC with the same shift.'
failed_attempts:
- approach: Per-codeword self-dual shortening check — verifying for every codeword c ∈ C₂ whether the
    shortening of C₁⊥ at supp(c) contains a self-dual code.
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: For a code of dimension k₂, this requires verifying 2^{k₂} separate conditions, creating
    an exponential wall that makes brute-force search over candidate code pairs intractable for anything
    beyond small parameters [s:013].
  span: s:013
- approach: Direct computation of the Schur square C² by expanding to the full code matrix and computing
    all pairwise Schur products.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: For general (non-quasi-cyclic) codes, the Schur square C² is the 𝔽₂-span of all pairwise
    Schur products, potentially generating a much larger code than C itself, making the computation exponentially
    large [s:007][s:015].
  span: s:015
- approach: Reliance on Reed-Muller codes as the only known family for constructing CSS-T codes, with
    no systematic method for sparse-matrix codes.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Reed-Muller codes are dense by construction and cannot yield quantum LDPC or LDGM codes;
    no systematic method existed for constructing sparse-matrix CSS-T codes, leaving the goal of constant-overhead
    fault-tolerant quantum computation unaddressed [s:003][s:005][s:009].
  span: s:005
operator_interface:
  requires:
  - A binary linear code C with a well-defined Schur (Hadamard) square C² and dual C⊥
  - A candidate subcode C₂ whose CSS-T membership is to be decided
  - (For compact base-matrix shortcut) The code must possess cyclic or quasi-cyclic structure so that
    C² inherits the same structure
  produces:
  - A single polynomial-time subspace-containment test replacing an exponential per-codeword verification
  - A compact base-matrix representation of C² when the code is quasi-cyclic, avoiding full-matrix expansion
  conflicts_with:
  - General (non-quasi-cyclic) sparse codes where C² may be exponentially larger than C, negating the
    computational shortcut
  - Codes where no coordinate is universally zero across all codewords of C₂, preventing the puncturing
    refinement
operator_card:
  operator_class: unclassified_novel
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the CSS-T pair verification problem (exponential per-codeword self-dual
    shortening check) to a single hull-intersection subspace-containment test over F₂, a standard linear-algebra
    computation
  abstract_form: 'Replace an exponential per-element verification condition (check a property for every
    element of a set S) with a single subspace-containment test (check S ⊆ T for a computable target subspace
    T), by proving an algebraic identity that collapses the per-element condition into a global structural
    constraint.

    '
  before_state: 'A candidate subcode C₂ of length n over F₂, and a parent code C₁ ⊇ C₂, where membership
    in a desired class must be verified by checking a self-dual shortening condition for each of the 2^k₂
    codewords in C₂ individually — an exponential wall in k₂.

    '
  obstacle: 'The defining condition for the target class requires verifying a nontrivial algebraic property
    (self-dual shortening) for every codeword in C₂, making brute-force or systematic search over candidate
    pairs computationally infeasible for any but the smallest parameters.

    '
  transformation: 'Prove the algebraic identity C ∩ (C²)⊥ = hull(C) ∩ hull(C²) using the closure property
    C ⊆ C² (since w ⋆ w = w in F₂ⁿ) and the dual inclusion (C²)⊥ ⊆ C⊥, then restate the per-codeword condition
    as the single containment C₂ ⊆ hull(C₁) ∩ hull(C₁²). For quasi-cyclic codes, further exploit that
    C² inherits quasi-cyclic structure, enabling computation of C² from a compact base matrix via a shift-and-star
    operation without expanding to the full matrix.

    '
  invariant_exploited: 'The idempotent Schur-product identity w ⋆ w = w for all w ∈ F₂ⁿ, which forces
    C ⊆ C² and thereby collapses the four-term hull intersection C ∩ C⊥ ∩ C² ∩ (C²)⊥ down to the two-term
    C ∩ (C²)⊥, converting an exponential enumeration into a polynomial-time subspace computation.

    '
  cost_paid: 'Computing C² requires forming all pairwise Schur products and closing under addition; for
    general codes this can produce a code exponentially larger than C. The quasi-cyclic base-matrix shortcut
    avoids full expansion but only applies when cyclic structure is present. The hull-intersection computation
    itself is polynomial in the code length n.

    '
  preconditions:
  - The codes are binary linear codes over F₂ where the Schur-product idempotent identity w ⋆ w = w holds
  - The parent code C₁ and candidate subcode C₂ are given by explicit generator or parity-check matrices
  - For the compact base-matrix shortcut, the code must be quasi-cyclic with known shift parameter L
  failure_modes:
  - For general non-quasi-cyclic sparse codes, C² may be exponentially large, making the hull-intersection
    computation intractable despite the theoretical reduction
  - The puncturing refinement requires a coordinate universally zero across all codewords of C₂; absence
    of such a coordinate blocks this optimization
  - The characterization is necessary and sufficient only for the CSS-T property; additional constraints
    (e.g., minimum distance targets, sparsity density) are not captured by the containment test alone
  proposed_class: algebraic_characterization
sources:
- id: ARXIV-2406.00425
  title: Toward Quantum CSS-T Codes from Sparse Matrices
  url: https://arxiv.org/abs/2406.00425
solves:
- P-toward-quantum-css-t-codes-from-sparse-matrices
uses:
- hull-intersection-subspace-containment
- algebraic-closure-identity-reduction
breaks_obstacle:
- exponential-per-element-verification-for-structured-code-search
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c531b49b8661
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 64.93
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
- **What Was Getting In The Way:** Prior work on CSS-T codes lacked a computationally tractable characterization for finding codes defined by sparse matrices, relying instead on checking whether the shortening of $C_1^\perp$ with respect to each codeword's support is self-dual — a condition that scales poorly with code length [s:003][s:005].
- **What Changed:** The authors proved that $(C_1, C_2)$ forms a CSS-T pair if and only if $C_2 \subset \text{hull}(C_1) \cap \text{hull}(C_1^2)$, replacing the per-codeword shortening check with a single hull-intersection computation [s:002][s:015].
- **What Moved:** The search for CSS-T pairs is now restricted to self-orthogonal codes $C_2$ inside the relative hull of $C_1$ with respect to its square, enabling computational discovery via Magma code and quasi-cyclic constructions [s:016][s:025].
- **One-Sentence Insight:** The CSS-T condition collapses to a hull-intersection containment, turning an infinite per-codeword check into a finite linear-algebra computation [s:015][s:016].
- **The Trick:** Exploit the identity $C \cap (C^2)^\perp \subseteq \text{hull}(C) \cap \text{hull}(C^2)$ and prove equality, then use quasi-cyclic structure to compute $C^2$ from the base matrix $M_H$ via a shift-and-star operation on $(\mathbb{Z}_L \cup \{\infty\})^{m \times n}$ [s:015][s:023].
- **Counterfactual:** Without the hull characterization, one would need to verify the self-dual shortening condition for every codeword in $C_2$ individually, making systematic search over sparse-matrix codes infeasible [s:003][s:013].

## 1. What Was the Problem?
Quantum error-correcting codes protect quantum information against noise and decoherence, and CSS codes built from classical binary codes $C_2 \subseteq C_1$ are a foundational family [s:003]. Among CSS codes, CSS-T codes are special because they support transversal gates — gates that act independently on each qubit, preventing error propagation across qubit boundaries [s:002][s:003]. The original definition of a CSS-T code requires that $C_2$ is an even-weight code and that for every codeword $c \in C_2$, the shortening of $C_1^\perp$ with respect to the support of $c$ contains a self-dual code [s:003][s:013]. This per-codeword condition is mathematically precise but computationally expensive to verify, especially as code length grows [s:013].

Simultaneously, quantum LDPC codes — CSS codes whose stabilizer matrix is sparse — have been shown to enable constant-overhead fault-tolerant quantum computation and to rival surface codes [s:004]. The natural goal is to find CSS-T codes that are also quantum LDPC or LDGM codes, meaning $C_1$ has a sparse parity-check matrix and $C_2$ has a sparse generator matrix (or vice versa) [s:009][s:018]. Prior to this work, no systematic method existed for constructing sparse-matrix CSS-T codes, and Reed-Muller codes were the only known family used to define them [s:003][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The original CSS-T definition requires checking a self-dual shortening condition for every single codeword in $C_2$ [s:013]. For a code of dimension $k_2$, this means verifying $2^{k_2}$ separate conditions — an exponential wall that makes brute-force search over candidate code pairs intractable for anything beyond small parameters [s:013]. The condition involves computing $C_1^\perp$ shortened at each codeword's support and checking whether the result contains a self-dual code, which is itself a nontrivial algebraic test [s:003].

For sparse-matrix codes specifically, the bottleneck compounds: one must not only verify the CSS-T condition but also ensure the resulting codes have low-density parity-check or generator matrices suitable for efficient decoding [s:008][s:018]. Quasi-cyclic codes offer compact representations via circulant matrices, but computing the Schur square $C^2$ of a quasi-cyclic code — needed for the CSS-T characterization — was not previously connected to the compact base-matrix representation [s:010][s:019]. Without a way to compute $C^2$ from the small base matrix $M_H$, the sparse structure provides no computational advantage for CSS-T code discovery [s:020][s:023].

## 3. What Solution Worked
The authors proved a new characterization: $(C_1, C_2)$ is a CSS-T pair if and only if $C_2 \subset \text{hull}(C_1) \cap \text{hull}(C_1^2)$, where $\text{hull}(C) = C \cap C^\perp$ [s:002][s:015]. This replaces the exponential per-codeword check with a single subspace containment test — computing two hulls and their intersection, all of which are standard linear-algebra operations over $\mathbb{F}_2$ [s:015][s:016]. The key lemma establishing this equivalence shows that $C \cap (C^2)^\perp = \text{hull}(C) \cap \text{hull}(C^2)$, using the facts that $C \subseteq C^2$, $(C^2)^\perp \subseteq C^\perp$, and $w \star w = w$ for all $w \in \mathbb{F}_2^n$ [s:015].

For sparse codes, the authors exploit quasi-cyclic structure: if $C$ is quasi-cyclic with shift $L$, then $C^2$ is also quasi-cyclic [s:010][s:011]. They define an operation $\ast$ on the base matrix entries in $(\mathbb{Z}_L \cup \{\infty\})^{m \times n}$ such that the square $(C^\perp)^2$ is generated by a matrix $H'$ whose base matrix $M_{H'}$ has rows $A_i \ast (A_j + h\mathbf{1})$ for $0 \leq h \leq L-1$ [s:023]. This means $C^2$ can be computed from the compact $m \times n$ base matrix without ever expanding to the full $mL \times nL$ matrix, making the hull-intersection check computationally feasible for large sparse codes [s:023][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Establish the hull characterization.** Prove that $C \cap (C^2)^\perp = \text{hull}(C) \cap \text{hull}(C^2)$ by showing both inclusions: $C \cap (C^2)^\perp \subseteq \text{hull}(C) \cap \text{hull}(C^2)$ follows from $C \subseteq C^2$ and $(C^2)^\perp \subseteq C^\perp$, while the reverse inclusion follows because $\text{hull}(C) \cap \text{hull}(C^2) = C \cap C^\perp \cap C^2 \cap (C^2)^\perp \subseteq C \cap (C^2)^\perp$ [s:015].
2. **Link to CSS-T condition.** Combine Theorem 3 (which states $C_2 \subseteq C_1 \cap (C_1^2)^\perp$ is equivalent to the CSS-T condition) with Lemma 7 (the hull identity) to obtain Theorem 8: $Q(C_1, C_2)$ is CSS-T if and only if $C_2 \subseteq \text{hull}(C_1) \cap \text{hull}(C_1^2)$ [s:015][s:016].
3. **Prove puncturing preserves CSS-T.** Show that if $C_2$ is degenerated on coordinate $i$ (every codeword has a zero in position $i$), then puncturing both codes at $i$ preserves the CSS-T property, because the inner-product condition $c \cdot w = c|_i \cdot w|_i = 0$ is maintained [s:016][s:017].
4. **Exploit quasi-cyclic structure for $C^2$.** Prove that if $C$ is quasi-cyclic with shift $L$, then $C^2$ is also quasi-cyclic, because the Schur product of two cyclically-shifted codewords is again a cyclic shift of a codeword [s:010][s:011].
5. **Define the base-matrix star operation.** Construct the operation $\ast$ on $(\mathbb{Z}_L \cup \{\infty\})^{m \times n}$ such that the Schur product $R(a) \star R(b)$ of two codewords in $C^\perp$ corresponds to $a \ast b$ at the base-matrix level, enabling computation of $(C^\perp)^2$ from $M_H$ without expanding to the full matrix [s:021][s:022][s:023].
6. **Implement and search.** Provide Magma code implementing the Schur product, matrix square, and QC-LDPC/LDGM construction, then search for CSS-T pairs by computing $C_2 = C_1 \cap (C_1^2)^\perp$ for quasi-cyclic codes defined by small base matrices [s:025][s:026][s:027].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the core identity from Lemma 7: for a binary code $C$, the intersection $C \cap (C^2)^\perp$ equals $\text{hull}(C) \cap \text{hull}(C^2)$. We construct a small code $C$ over $\mathbb{F}_2$, compute its Schur square $C^2$, then verify both sides of the identity produce the same subspace.

```python
# [d:toy_check]
import numpy as np
from itertools import product

# Define a small binary code C with 3 codewords of length 4
# C = span{(1,1,0,0), (0,1,1,0)} over F2
gens = np.array([[1,1,0,0],[0,1,1,0]], dtype=int)
C = set()
for bits in product([0,1], repeat=2):
    codeword = (bits[0]*gens[0] + bits[1]*gens[1]) % 2
    C.add(tuple(codeword))

# Compute Schur square C^2 = span of all pairwise Schur products
C2 = set()
for a in C:
    for b in C:
        sq = tuple(x*y for x,y in zip(a,b))
        C2.add(sq)
# Close under F2 addition
changed = True
while changed:
    changed = False
    elems = list(C2)
    for i in range(len(elems)):
        for j in range(i+1, len(elems)):
            s = tuple((x+y)%2 for x,y in zip(elems[i], elems[j]))
            if s not in C2:
                C2.add(s); changed = True

# Compute duals
def dual(code, n=4):
    return set(tuple(v) for v in product([0,1], repeat=n)
               if all(sum(a*b for a,b in zip(v,c))%2==0 for c in code))

C_perp = dual(C)
C2_perp = dual(C2)

# hull(C) = C ∩ C⊥, hull(C²) = C² ∩ (C²)⊥
hull_C = C & C_perp
hull_C2 = C2 & C2_perp

# LHS: C ∩ (C²)⊥
lhs = C & C2_perp
# RHS: hull(C) ∩ hull(C²)
rhs = hull_C & hull_C2

assert lhs == rhs, f"LHS={lhs}, RHS={rhs}"
```
[d:toy_check]

The identity $C \cap (C^2)^\perp = \text{hull}(C) \cap \text{hull}(C^2)$ holds because $C \subseteq C^2$ (since $w \star w = w$ for all $w \in \mathbb{F}_2^n$) and $(C^2)^\perp \subseteq C^\perp$, which forces both inclusions [s:015]. This is the algebraic engine that converts the CSS-T condition into a hull-intersection test.

## 6. Verification & Where It Breaks
The authors verify their characterization computationally using Magma code. In their first example, they construct a QC-LDPC code $C_1$ with parameters $[16, 6, 4]$ from a $2 \times 4$ base matrix with shift $L=4$, then compute $C_2 = C_1 \cap (C_1^2)^\perp$ to obtain a $[[16, 0, \geq 2]]$ CSS-T code [s:027][s:028]. In a second example, they find a CSS-T pair $(C_1, C_2)$ where $C_2$ is degenerated on the last coordinate, allowing puncturing to yield a $[[15, 1, 3]]$ CSS-T code via Theorem 9 [s:028].

The approach breaks down in several regimes. First, the hull-intersection characterization requires computing $C^2$, which for general (non-quasi-cyclic) codes can be exponentially large — the Schur square $C^2$ is the $\mathbb{F}_2$-span of all pairwise Schur products, potentially generating a much larger code than $C$ itself [s:007][s:015]. Second, the quasi-cyclic shortcut for computing $C^2$ from the base matrix only applies when the code has cyclic structure; general sparse codes do not benefit from this compact representation [s:010][s:023]. Third, the puncturing result (Theorem 9) requires $C_2$ to be degenerated on the punctured coordinate — if no coordinate is universally zero across all codewords of $C_2$, puncturing cannot be applied [s:016][s:017]. The authors acknowledge their examples are "toy examples" serving as proof of concept, and the search for practical quantum LDPC or LDGM CSS-T codes remains open [s:029].
