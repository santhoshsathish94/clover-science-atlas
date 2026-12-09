---
schema_version: '2.1'
id: ARXIV-2505.24072
kind: solved_problem
title: Code-based $[3,1]$-avoiders in finite affine spaces $\mathrm{AG}(n,2)$
year: 2025
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d7fc155408e7d2d791eb9338c8763d6fa0cd0c826855404e473d102ec13105b0
raw_observation:
  what_was_getting_in_the_way: Prior constructions of [k,1]-avoiders in F_2^n relied on random/probabilistic
    methods (evasive sets) or basic geometric unions of flats, which either gave no systematic description
    of the resulting sets or covered only a narrow range of sizes [s:009].
  what_changed: The authors built an explicit deterministic construction that takes any binary linear
    code C as input and outputs a [k,1]-avoider in F_2^{ℓ(k-1)} whose size is determined by evaluating
    the code's weight enumerator at specific arguments [s:011].
  what_moved: For k=3, the construction produces at least c·2^{n/12}/√n distinct sizes of [3,1]-avoiders
    in F_2^n for even n≥4, an exponential improvement over prior explicit methods [s:012].
one_sentence_insight: The weight enumerator of a binary linear code, evaluated at (1, 2^{k-1}-1), directly
  controls the size of an explicit [k,1]-avoider in a higher-dimensional affine space.
the_trick: Map each coordinate of a binary linear code C to a block of k-1 coordinates in F_2^n, then
  define a signature function that records which blocks are all-ones. Declare a point outside the avoider
  exactly when its signature is a codeword of C, so the complement is a union of symmetric differences
  of flats — which is automatically a [k,1]-avoider. Varying C via lengthening transformations produces
  exponentially many distinct weight-enumerator values, hence exponentially many avoider sizes.
counterfactual: Without the code-based construction, one would remain with only random evasive-set arguments
  that give exponentially many sizes but no algebraic handle on the sets themselves, and the MacWilliams
  identity would be unavailable to bound the total number of achievable sizes [s:009], [s:040].
enabling_conditions:
- The dimension n must be a multiple of k-1 so coordinates partition evenly into blocks of size k-1.
- A binary linear code C with a known or computable weight enumerator must be available as algebraic input.
- The symmetric-difference-of-flats construction (Observation 3.3) must hold to guarantee the avoider
  property from any parity-check row.
- Two code-lengthening transformations (appending zeros or parity-check pairs) must generate enough distinct
  weight-enumerator evaluations to yield exponentially many sizes.
problem_structure:
  objects: Binary linear codes C ≤ F_2^ℓ, their weight enumerators W_C(x,y), affine subspaces (k-flats)
    in F_2^n, and signature maps from F_2^n to F_2^ℓ induced by block-partitioning coordinates.
  unknown: The set of achievable sizes m for which explicit [k,1]-avoiders exist in F_2^n, and how many
    distinct such sizes can be produced as n grows.
  constraints: The avoider must intersect every k-flat in 0 or ≥2 points; n must be a multiple of k-1;
    the construction is algebraic (code-driven) so the weight enumerator must be tractable.
  objective: Maximize the number of distinct sizes m of explicit [k,1]-avoiders in F_2^n, proving exponentially
    many exist for k=3.
  regime: Asymptotic regime n→∞ with fixed k≥3 and t=1; the construction requires n=ℓ(k-1) and produces
    results for even n≥4.
  invariants: The weight enumerator W_C evaluated at (1, 2^{k-1}-1) is invariant under code equivalence;
    the symmetric-difference-of-flats structure guarantees the [k,1]-avoider property regardless of which
    code C is used.
failed_attempts:
- approach: Probabilistic / random evasive-set constructions (improving on Guruswami)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These random constructions produce [k,t]-avoiders of size at least K·2^{n(1-k/c)} but
    give no algebraic structure, making it impossible to systematically enumerate or describe the resulting
    sets or to control which sizes appear [s:009].
  span: s:009
- approach: Basic geometric unions of (n-k+1)-flats and their symmetric differences
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These constructions correspond precisely to codewords of the Reed-Muller code RM(n,k-1),
    and for r≥2 (including the critical case k=3, r=2) no description of the possible weights of disjunctions
    of RM(n,2) codewords is known, blocking any systematic enumeration of sizes [s:027]–[s:030].
  span: s:030
operator_interface:
  requires:
  - A binary linear code C ≤ F_2^ℓ with known or computable weight enumerator W_C(x,y)
  - Target dimension n must be a multiple of (k−1) for block partitioning, or padding must be applied
  - A parity-check matrix H for C to define the complement-membership predicate
  produces:
  - An explicit deterministic [k,1]-avoider in F_2^n whose size equals 2^n − W_C(1, 2^{k−1}−1)
  - A family of codes (via lengthening transformations) yielding exponentially many distinct avoider sizes
  conflicts_with:
  - Target dimension n not divisible by (k−1) without padding
  - Need to cover all possible sizes m (MacWilliams identity bounds distinct weight-enumerator values
    subexponentially in 2^n)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: algebraic_code_to_structural_set_construction
  abstract_form: 'Map a binary linear code into a structured subset of a higher-dimensional Boolean cube
    via a block-partition signature map, so that the code''s weight enumerator evaluated at a specific
    argument directly controls the cardinality of the resulting set, which inherits a combinatorial avoidance
    property from the code''s parity-check structure.

    '
  before_state: 'A binary linear code C ≤ F_2^ℓ with known weight enumerator, and a target Boolean cube
    F_2^n with n = ℓ(k−1). No explicit, algebraically parameterized family of subsets with controlled
    cardinality and a prescribed combinatorial avoidance property is available.

    '
  obstacle: 'Prior constructions of subsets with a given avoidance property are either probabilistic (no
    algebraic handle, no systematic enumeration of sizes) or geometric (unions of flats whose weight distributions
    are unknown for the relevant parameters), leaving no controllable algebraic input whose invariants
    can be freely varied to produce many distinct set sizes.

    '
  transformation: 'Partition the n coordinates into ℓ blocks of (k−1) coordinates each. Define a signature
    map s: F_2^n → F_2^ℓ recording, per block, whether all coordinates equal 1. Declare a point outside
    the constructed set if and only if its signature is a codeword of C (equivalently, H·s(x)^T = 0).
    The complement is thus a union of symmetric differences of affine flats indexed by the rows of H,
    inheriting the avoidance property. The set size is 2^n − W_C(1, 2^{k−1}−1).

    '
  invariant_exploited: 'The weight enumerator W_C evaluated at (1, 2^{k−1}−1) decomposes additively over
    codewords because each codeword of weight w contributes exactly (2^{k−1}−1)^w preimages under the
    signature map—blocks with a 1-bit force a unique all-ones pattern, blocks with a 0-bit allow any non-all-ones
    pattern. This factorization is a direct consequence of the product structure of the signature map
    across independent blocks.

    '
  cost_paid: 'The construction requires n to be a multiple of (k−1), restricting the set of achievable
    dimensions without padding. The MacWilliams identity bounds the number of distinct weight-enumerator
    values W_C(1, 2^{k−1}−1) by O(n·(√3)^n), which is subexponential in 2^n, so the construction cannot
    cover all possible set sizes even asymptotically.

    '
  preconditions:
  - A binary linear code C ≤ F_2^ℓ with a known or computable weight enumerator W_C(x,y)
  - Target dimension n = ℓ(k−1) for the desired avoidance parameter k ≥ 3
  - A parity-check matrix H for C to define the complement-membership predicate
  failure_modes:
  - If n is not divisible by (k−1), the block partition is undefined and the construction does not directly
    apply
  - The MacWilliams bound limits the number of distinct achievable sizes to O(n·(√3)^n), far below 2^n,
    so the construction cannot realize all possible cardinalities
  - The construction is specific to the [k,1]-avoidance property; extending to general [k,t] with t ∉
    {0,1} requires a different signature map and is not covered
sources:
- id: ARXIV-2505.24072
  title: Code-based $[3,1]$-avoiders in finite affine spaces $\mathrm{AG}(n,2)$
  url: https://arxiv.org/abs/2505.24072
solves:
- P-code-based-3-1-avoiders-in-finite-affine-spaces-mathrm-a
uses:
- weight-enumerator-evaluation-as-size-functional
- block-partition-signature-mapping
breaks_obstacle:
- no-algebraic-handle-on-explicit-avoider-constructions
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c531b49b8661
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.72
  clarity_editor:
    role: eng-08
    exec_on: eng-03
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

- **What Was Getting In The Way:** Prior constructions of $[k,1]$-avoiders in $\mathbb{F}_2^n$ relied on random/probabilistic methods (evasive sets) or basic geometric unions of flats, which either gave no systematic description of the resulting sets or covered only a narrow range of sizes [s:009]. The conjecture that exponentially many sizes of $[3,1]$-avoiders exist remained open for the smallest unresolved case $(k,t)=(3,1)$ [s:002].
- **What Changed:** The authors built an explicit deterministic construction that takes any binary linear code $C \leq \mathbb{F}_2^\ell$ as input and outputs a $[k,1]$-avoider in $\mathbb{F}_2^{\ell(k-1)}$ whose size is determined by evaluating the code's weight enumerator at specific arguments [s:011].
- **What Moved:** For $k=3$, the construction produces at least $c \cdot 2^{n/12}/\sqrt{n}$ distinct sizes of $[3,1]$-avoiders in $\mathbb{F}_2^n$ for even $n \geq 4$, an exponential improvement over prior explicit methods [s:012].
- **One-Sentence Insight:** The weight enumerator of a binary linear code, evaluated at $(1, 2^{k-1}-1)$, directly controls the size of an explicit $[k,1]$-avoider in a higher-dimensional affine space [s:011].
- **The Trick:** Map each coordinate of the code to a block of $k-1$ coordinates in $\mathbb{F}_2^n$, define a signature function that records which blocks are all-ones, and declare a point outside the avoider exactly when its signature is a codeword of $C$ [s:031]–[s:032].
- **Counterfactual:** Without the code-based construction, one would remain with only random evasive-set arguments that give exponentially many sizes but no algebraic handle on the sets themselves, and the MacWilliams identity would be unavailable to bound the total number of achievable sizes [s:009], [s:040].

## 1. What Was the Problem?

Given a set $S \subseteq \mathbb{F}_2^n$ of size $m$, one asks whether $S$ must contain a $k$-dimensional affine subspace (a $k$-flat) intersecting $S$ in exactly $t$ points [s:002]. The notation $[n,m] \to [k,t]$ means every set of size $m$ in $\mathbb{F}_2^n$ induces such a $[k,t]$-flat [s:005]. The central conjecture states that for every fixed $(k,t)$, the density of values $m$ for which $[n,m] \to [k,t]$ tends to 1 as $n \to \infty$ [s:006]. This was already proven for $t \in \{0, 2^{k-1}, 2^k\}$ when $k \geq 3$, and for all $t$ when $k \in \{1,2\}$ [s:007]. The smallest open case is $(k,t) = (3,1)$: does every sufficiently dense subset of $\mathbb{F}_2^n$ contain a 3-flat meeting it in exactly one point? [s:010]. To make progress, one needs explicit constructions of $[3,1]$-avoiders—sets that intersect every 3-flat in 0 or $\geq 2$ points—covering exponentially many distinct sizes $m$ [s:010]. Prior probabilistic methods gave $[3,1]$-avoiders of sizes $2^n - K \cdot 2^{n/2} \leq m \leq 2^n$ but with no systematic algebraic description [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The probabilistic method, improving on Guruswami, produced $[k,c]$-evasive sets of size at least $K \cdot 2^{n(1-k/c)}$, which yield $[k,t]$-avoiders for $t > c$ by taking complements [s:008]–[s:009]. However, these random constructions give no algebraic structure: there is no way to systematically enumerate or describe the resulting sets, making it impossible to control which sizes appear or to connect the construction to known combinatorial invariants [s:009]. The basic geometric constructions—unions of $(n-k+1)$-flats and their symmetric differences—do give explicit $[k,1]$-avoiders, but they correspond precisely to codewords of the Reed-Muller code $\mathrm{RM}(n,k-1)$, and the weight distribution of disjunctions of such codewords is unknown for $r \geq 2$ [s:027]–[s:030]. For $r=2$ (the case $k=3$), no description of the possible weights of disjunctions of $\mathrm{RM}(n,2)$ codewords is known, blocking any systematic enumeration of sizes from this approach [s:030]. The bottleneck is thus the lack of a controllable algebraic input whose weight enumerator can be freely varied to produce many distinct avoider sizes.

## 3. What Solution Worked

The authors introduce a code-based construction: given any binary linear code $C \leq \mathbb{F}_2^\ell$ and integer $k \geq 3$, they build a set $S_C(k) \subseteq \mathbb{F}_2^n$ with $n = \ell(k-1)$ by partitioning each of the $n$ coordinates into $\ell$ blocks of $k-1$ coordinates [s:031]. A point $\mathbf{x} \in \mathbb{F}_2^n$ gets a signature $\mathbf{s}(\mathbf{x}) \in \mathbb{F}_2^\ell$ recording, for each block, whether all $k-1$ coordinates in that block equal 1 [s:032]. The complement of $S_C(k)$ consists of exactly those points whose signature is a codeword of $C$ [s:032]. The size formula is $|S_C(k)| = 2^n - W_C(1, 2^{k-1}-1)$, where $W_C$ is the weight enumerator of $C$ [s:011], [s:033]. The key structural fact is that $S_C(k)$ is a union of symmetric differences of $(n-k+1)$-flats, hence a $[k,1]$-avoider by Observation 3.3(c) [s:035]. To get exponentially many sizes, the authors apply two code-lengthening transformations (appending zeros or appending parity-check pairs) iteratively, producing a family of codes whose weight enumerators evaluated at $(1, 2^{k-1}-1)$ take exponentially many distinct values [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Partition coordinates into blocks.** Set $n = \ell(k-1)$ and divide the $n$ coordinates of $\mathbb{F}_2^n$ into $\ell$ consecutive blocks of $k-1$ coordinates each [s:031].
2. **Define indicator functions.** For each block $i$, define $I_i(\mathbf{x}) = 1$ if and only if all $k-1$ coordinates in block $i$ equal 1; otherwise $I_i(\mathbf{x}) = 0$ [s:031].
3. **Define the signature map.** Map $\mathbf{x} \mapsto \mathbf{s}(\mathbf{x}) = (I_1(\mathbf{x}), \ldots, I_\ell(\mathbf{x})) \in \mathbb{F}_2^\ell$ [s:032].
4. **Define the avoider via the code.** Declare $\mathbf{x} \notin S_C(k)$ if and only if $\mathbf{s}(\mathbf{x}) \in C$, i.e., $H\mathbf{s}(\mathbf{x})^T = \mathbf{0}$ where $H$ is a parity-check matrix for $C$ [s:032], [s:034].
5. **Compute the size.** For a codeword $\mathbf{c}$ of weight $w$, the number of $\mathbf{x}$ with signature $\mathbf{c}$ is $(2^{k-1}-1)^w \cdot 1^{\ell-w} = (2^{k-1}-1)^w$, since blocks with $c_i=1$ force all-ones (1 choice) and blocks with $c_i=0$ allow any non-all-ones pattern ($2^{k-1}-1$ choices) [s:033]. Summing over all codewords gives $|\overline{S_C(k)}| = W_C(1, 2^{k-1}-1)$, so $|S_C(k)| = 2^n - W_C(1, 2^{k-1}-1)$ [s:033].
6. **Verify the avoider property.** Each row $r$ of $H$ with support $\{j_{r,1}, \ldots, j_{r,b_r}\}$ defines a condition that $\mathbf{x}$ lies in the symmetric difference $\bigtriangleup_{i=1}^{b_r} F_{j_{r,i}}$, which is a $[k,1]$-avoider by Observation 3.3(b) [s:034]–[s:035]. The complement of $S_C(k)$ is a union of such symmetric differences, so $S_C(k)$ itself is a union of symmetric differences of $(n-k+1)$-flats, hence a $[k,1]$-avoider [s:035].
7. **Generate exponentially many sizes.** Apply two transformations that increase code length by 2 (appending two zeros, or appending a parity-check pair), iterate them, and use a group-theoretical argument to show the resulting codes produce exponentially many distinct values of $W_C(1, 2^{k-1}-1)$, yielding at least $c \cdot 2^{n/12}/\sqrt{n}$ distinct avoider sizes for $k=3$ [s:012], [s:042].

## 5. Concrete Walkthrough / Core Equation

Let us verify the size formula $|S_C(k)| = 2^n - W_C(1, 2^{k-1}-1)$ on a tiny example. Take $k=3$, so each block has $k-1=2$ coordinates. Take $C$ to be the repetition code of length $\ell=2$: $C = \{00, 11\}$, so $n = \ell(k-1) = 4$. The weight enumerator is $W_C(x,y) = x^2 + y^2$, so $W_C(1, 2^{k-1}-1) = W_C(1,3) = 1 + 9 = 10$. Thus $|S_C(3)| = 2^4 - 10 = 6$. We verify by brute force: a point $\mathbf{x} \in \mathbb{F}_2^4$ has signature $(I_1, I_2)$ where $I_1=1$ iff coordinates $(x_1,x_2)=(1,1)$ and $I_2=1$ iff $(x_3,x_4)=(1,1)$. The complement consists of points with signature in $\{00, 11\}$. Signature $00$: neither block is all-ones, so $x_1x_2 \neq 11$ and $x_3x_4 \neq 11$, giving $3 \times 3 = 9$ points. Signature $11$: both blocks are all-ones, giving $1$ point. Total complement size $= 10$, so $|S_C(3)| = 16 - 10 = 6$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

k = 3
ell = 2
n = ell * (k - 1)  # n = 4
# Code C = {00, 11} (repetition code of length 2)
codewords = [(0,0), (1,1)]

# Brute-force: enumerate all 2^4 points, compute signature, check membership
count_in_S = 0
for x_int in range(2**n):
    x = [(x_int >> (n-1-j)) & 1 for j in range(n)]
    # Block 1: coords 0,1; Block 2: coords 2,3
    I1 = 1 if (x[0] == 1 and x[1] == 1) else 0
    I2 = 1 if (x[2] == 1 and x[3] == 1) else 0
    sig = (I1, I2)
    if sig not in codewords:
        count_in_S += 1

# Formula: |S| = 2^n - W_C(1, 2^(k-1)-1)
# W_C(1,3) = 1*1^2 + 1*3^2 = 1 + 9 = 10
W_C_val = 1**2 + 3**2  # = 10
formula_size = 2**n - W_C_val

assert count_in_S == formula_size == 6, f"Brute force={count_in_S}, formula={formula_size}"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The construction is verified algebraically: the size formula follows from counting preimages of each signature under the map $\mathbf{s}$, and the avoider property follows from the fact that each parity-check row of $H$ defines a symmetric difference of $(n-k+1)$-flats, which is a $[k,1]$-avoider by the dimension theorem [s:033]–[s:035]. The construction extends to binary affine codes $C = L + \mathbf{y}_0$ by replacing some parity-check conditions with their complements, which still yields a $[k,1]$-avoider since $\mathbb{F}_2^n$ itself is a symmetric difference of $(n-k+1)$-flats [s:036]. However, the construction cannot disprove Conjecture 1.1 for $t=1$: the MacWilliams identity bounds the number of distinct values $W_C(1, 2^{k-1}-1)$ by $O(n \cdot (\sqrt{3})^n)$ for $k=3$, which is subexponential in $2^n$ [s:039]–[s:040]. The construction also requires $n$ to be a multiple of $k-1$ (here $n = \ell(k-1)$), so it does not directly produce avoiders for all $n$ without padding [s:011]. The exponential lower bound on distinct sizes ($c \cdot 2^{n/12}/\sqrt{n}$) relies on a specific family of code transformations whose group-theoretic properties guarantee distinct weight-enumerator evaluations, and the gap between this lower bound and the $\sqrt{3}^n$ upper bound remains open [s:012], [s:040].
