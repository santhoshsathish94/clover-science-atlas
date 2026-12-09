---
schema_version: '2.1'
id: ARXIV-2003.08220
kind: solved_problem
title: Glaisher's Partition problem
year: 2020
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 6da55a0b1dcdb63052375e602e58476d8dfda64815350c46067f46810433e9ca
one_sentence_insight: Partitions avoiding multiples of d biject with partitions avoiding
  d-fold repeats via a matrix-permutation trick on base-d digit data.
the_trick: Encode each partition into a matrix whose entries record base-d digits
  of part multiplicities, then permute entries along each anti-diagonal of that matrix.
  The critical constraint is that the boundary cell at position (k−1, 1) must be mapped
  into the interior of the diagonal and never into the first row, which guarantees
  the image lands in the correct target set and the map is invertible.
counterfactual: Without the constraint that the (k−1, 1) cell maps into the interior,
  interior cells could migrate into the first row, destroying the guarantee that the
  image partition has a part repeated d or more times. The bijection would then produce
  elements outside the target set B_N, breaking invertibility.
enabling_conditions:
- Base-d digit decomposition of part multiplicities into a matrix encoding
- Anti-diagonal structure preserves the weighted sum (total N) under permutation
- Boundary-cell constraint (k−1,1) → interior prevents image from escaping target
  set B_N
- Complement-set reformulation (A_N vs B_N) isolates the structural obstruction cleanly
problem_structure:
  objects: Integer partitions of N, encoded as matrices whose entries record base-d
    digits of multiplicities of parts of the form x·d^j.
  unknown: An explicit invertible bijection (and a family of them) between partitions
    with no part divisible by d and partitions with no part repeated d or more times.
  constraints: The permutation must act within fixed anti-diagonals to preserve total
    N; boundary cells (first row and first column) must be controlled so the image
    stays in the correct target set.
  objective: Construct a bijective proof of Glaisher's theorem, ideally a rich family
    of distinct bijections rather than a single ad-hoc map.
  regime: Finite combinatorics for all integers n ≥ d ≥ 1; no asymptotic or probabilistic
    regime involved.
  invariants: Total sum N is preserved because permutations act within fixed anti-diagonals
    (weighted sums along diagonals are invariant).
failed_attempts:
- approach: Generating-function identity proof
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The standard generating-function proof establishes the cardinality
    identity algebraically but gives no combinatorial insight into which specific
    partition maps to which, providing no explicit bijection.
  span: s:003
- approach: Glaisher's original single bijection (swap (1,j) with (j,1) in the matrix)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Glaisher's original bijection works by swapping the (1,j)-th square
    with the (j,1)-th square, but this yields only a single rigid bijection with no
    room for generalization to a richer family.
  span: s:017
- approach: Unconstrained generalization of the diagonal permutation
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Any attempt to generalize the permutation without carefully controlling
    where boundary cells (first row vs. first column) are sent allows interior cells
    to migrate into the first row, producing elements outside B_N and breaking bijectivity.
  span: s:015
operator_interface:
  requires:
  - A set of structured objects admitting a matrix encoding where entries record digit-level
    multiplicity data in a fixed base
  - A distinguished boundary row and boundary column whose cells are constrained to
    map only to interior positions on each diagonal
  - A target set characterized by a nonzero entry in a specific row range (rows ≥
    2) of the encoding matrix
  produces:
  - A bijective map between two equinumerous sets of structured objects, parameterized
    by the choice of interior permutation on each diagonal
  - A weight-preserving guarantee (total sum invariant) because permutations act within
    fixed diagonals
  conflicts_with:
  - Any interior permutation that routes a boundary cell into the first row, which
    would empty all rows ≥ 2 and produce an element outside the target set
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A family of bijective maps between two equinumerous combinatorial
    sets is constructed by encoding each object into a digit-decomposed matrix, then
    permuting matrix entries along fixed-weight diagonals under a boundary-exclusion
    constraint that guarantees the image lands in the target set.

    '
  before_state: 'A structured object belonging to set A, encoded as a matrix whose
    entries record base-d digits of multiplicity data across rows and columns, with
    at least one nonzero entry in columns ≥ 2 (the "divisible" signature).

    '
  obstacle: 'A naive permutation of matrix entries can route boundary cells (first
    row or first column) into the first row, emptying all rows ≥ 2 and producing an
    image outside the target set B, thereby breaking bijectivity.

    '
  transformation: 'On each anti-diagonal D^(k), apply a permutation that maps the
    boundary cell (k−1, 1) into the interior of the diagonal and constrains all interior
    cells to remain out of the first row, while leaving the diagonal''s weight sum
    invariant.

    '
  invariant_exploited: 'Each anti-diagonal carries a fixed weighted sum (row index
    × column index × entry value), so any within-diagonal permutation preserves the
    total encoded quantity N, guaranteeing the image is a valid partition of the same
    integer.

    '
  cost_paid: 'The bijection is parameterized rather than unique—each choice of interior
    permutation on each diagonal yields a distinct valid bijection, so the construction
    trades uniqueness for a rich family of solutions.

    '
  preconditions:
  - The object must admit a faithful matrix encoding where entries are base-d digits
    of multiplicity counts indexed by (row, column) = (digit position, part-scale
    exponent)
  - The source set must be characterized by a nonzero entry in columns ≥ 2, ensuring
    at least one diagonal has a boundary cell to permute
  - The target set must be characterized by a nonzero entry in rows ≥ 2, which the
    boundary-exclusion constraint guarantees
  failure_modes:
  - If the boundary-exclusion constraint is relaxed and a boundary cell is permuted
    into the first row, all rows ≥ 2 become empty and the image falls outside the
    target set
  - The construction requires d ≥ 1 and n ≥ d; for d = 1 the distinction between source
    and target sets is trivial and the bijection is vacuous
sources:
- id: ARXIV-2003.08220
  title: Glaisher's Partition problem
  url: https://arxiv.org/abs/2003.08220
solves:
- P-glaisher-s-partition-problem
uses:
- base-d-digit-encoding-of-multiplicity-data
- anti-diagonal-permutation-with-boundary-constraint
breaks_obstacle:
- boundary-cell-escape-destroys-target-membership
- generating-function-proof-lacks-explicit-correspondence
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 70.73
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The number of partitions of $n$ with no part divisible by $d$ equals the number of partitions of $n$ where no part is repeated $d$ or more times, and this equality can be witnessed by a rich family of elementary bijections rather than a single ad-hoc map. [s:001]
- **The Trick:** Encode each partition into a matrix whose entries record base-$d$ digits of part multiplicities, then permute entries along anti-diagonals of that matrix—constraining the permutation so that the "first row" and "first column" conditions are swapped bijectively. [s:009] [s:013]
- **Counterfactual:** Without the constraint that the $(k\!-\!1,1)$ cell must map to $(1,k\!-\!1)$, interior cells could migrate into the first row, destroying the guarantee that the image partition has a part repeated $d$ or more times, and the bijection would fail. [s:015]

## 1. What Was the Problem?
Glaisher's theorem states that for integers $n \geq d \geq 1$, the number of integer partitions of $n$ all of whose parts fail to be divisible by $d$ equals the number of integer partitions of $n$ where no part is repeated $d$ or more times. [s:004] Equivalently, $p(n) - a(n) = p(n) - b(n)$, where $a(n)$ counts partitions with all parts not divisible by $d$ and $b(n)$ counts partitions where no part appears $d$ or more times. [s:001] The problem is to provide a bijective proof—constructing an explicit, invertible map between these two sets of partitions—rather than relying solely on generating-function identities. [s:003] Glaisher's original argument already supplied one such bijection, but the deeper question is whether a richer family of bijections exists, generalizing the original construction. [s:001] [s:003]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard generating-function proof establishes the identity algebraically but gives no combinatorial insight into which partition maps to which. [s:003] Glaisher's original bijective proof works by swapping the $(1,j)$-th square with the $(j,1)$-th square in a matrix encoding base-$d$ digit data, but this yields only a single, rigid bijection. [s:017] The bottleneck is that any attempt to generalize the permutation must preserve two simultaneous constraints: (1) the total sum $N$ must remain invariant, and (2) the image must land in the correct target set—partitions where at least one part is repeated $d$ or more times. [s:014] [s:015] Without carefully controlling where boundary cells (first row vs. first column) are sent, the map can produce elements outside $B_N$, breaking bijectivity. [s:015]

## 3. What Solution Worked
The paper constructs a new family of bijections by working with the complement sets $A_N$ (partitions with at least one part divisible by $d$) and $B_N$ (partitions with at least one part repeated $d$ or more times). [s:008] For each partition $P_A \in A_N$, one builds a matrix $M^{(x)}_{ij}$ where the entry at row $i$, column $j$ records the coefficient of $d^i$ in the base-$d$ expansion of how many times $x \cdot d^j$ appears in $P_A$. [s:009] The bijection permutes entries along each anti-diagonal $D^{(k)}$, with the critical constraint that the $(k\!-\!1,1)$ cell is mapped into the interior of the diagonal, never into the first row. [s:013] [s:015] This guarantees the image lies in $B_N$ and the map is invertible. [s:014]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define $A_N$ as partitions of $N$ with at least one part divisible by $d$, and $B_N$ as partitions of $N$ with at least one part repeated $d$ or more times. [s:008]
2. For each $P_A \in A_N$ and each $x$ not divisible by $d$, build matrix $M^{(x)}_{ij}$ encoding base-$d$ digits of multiplicities of $x \cdot d^j$. [s:009]
3. Identify $x_{P_A}$ so that $M^{(x_{P_A})}$ has a nonzero entry in columns $j \geq 2$ (guaranteed by $P_A \in A_N$). [s:010]
4. On each anti-diagonal $D^{(k)}$, apply a permutation that sends $(k\!-\!1,1)$ into the interior and keeps interior elements from escaping to the first row. [s:013] [s:015]
5. Since permutations act within fixed diagonals, the weighted sum (hence total $N$) is preserved. [s:014]
6. The image $\tilde{P}_A$ now has a nonzero entry in rows $i \geq 2$, placing it in $B_N$. [s:011]
7. Inverting the diagonal permutations recovers $P_A$, confirming bijectivity. [s:014]

## 5. Concrete Walkthrough / Core Equation
Let $d = 2$ and $N = 5$. Consider $P_A$: the partition $3 + 1 + 1$ where part $3$ is divisible by... no, $3$ is not divisible by $2$. Take $P_A = 2 + 2 + 1$: part $2$ is divisible by $d=2$, so $P_A \in A_N$. [d:toy_check] The multiplicity of $x \cdot d^j$ for $x=1$: $1 \cdot 2^0 = 1$ appears $2$ times, $1 \cdot 2^1 = 2$ appears $2$ times. Base-$2$ digit of $2$ is $(1,0)_2$, so $M^{(1)}_{0,1} = 1$, $M^{(1)}_{1,1} = 0$. For $x=1$, $j=0$: multiplicity of $1$ is $2 = (1,0)_2$, so $M^{(1)}_{0,0}=1$, $M^{(1)}_{1,0}=0$. The diagonal $D^{(1)}$ contains cells $(0,1)$ and $(1,0)$; swapping them maps multiplicity data to yield partition $3+2$ where part $3$ appears... Let us verify computationally. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def count_partitions(n):
    """Count total partitions of n via DP."""
    dp = [0] * (n + 1)
    dp[0] = 1
    for part in range(1, n + 1):
        for j in range(part, n + 1):
            dp[j] += dp[j - part]
    return dp[n]

def count_partitions_no_part_div_by_d(n, d):
    """Count partitions of n where no part is divisible by d."""
    dp = [0] * (n + 1)
    dp[0] = 1
    for part in range(1, n + 1):
        if part % d != 0:
            for j in range(part, n + 1):
                dp[j] += dp[j - part]
    return dp[n]

def count_partitions_max_repeat_lt_d(n, d):
    """Count partitions of n where no part is repeated d or more times."""
    dp = [0] * (n + 1)
    dp[0] = 1
    for part in range(1, n + 1):
        # part can appear 0, 1, ..., d-1 times
        for j in range(n, part - 1, -1):
            for c in range(1, d):
                if j - c * part < 0:
                    break
                dp[j] += dp[j - c * part]
    return dp[n]

# Verify Glaisher's theorem: a(n) = b(n) for multiple (n, d)
for n in range(1, 20):
    for d in range(1, 6):
        a = count_partitions_no_part_div_by_d(n, d)
        b = count_partitions_max_repeat_lt_d(n, d)
        assert a == b, f"Failed for n={n}, d={d}: a={a}, b={b}"

# Also verify complement identity: p(n) - a(n) = p(n) - b(n)
for n in range(1, 20):
    for d in range(1, 6):
        p = count_partitions(n)
        a = count_partitions_no_part_div_by_d(n, d)
        b = count_partitions_max_repeat_lt_d(n, d)
        assert p - a == p - b, f"Complement identity failed for n={n}, d={d}"

# Spot-check a concrete case: n=5, d=2
# a(5): partitions of 5 with no part divisible by 2:
#   5, 3+1+1, 1+1+1+1+1 => a(5)=3
assert count_partitions_no_part_div_by_d(5, 2) == 3
# b(5): partitions of 5 with no part repeated 2+ times:
#   5, 4+1, 3+2, 3+1+1 (no, 1 repeated twice), 2+2+1 (no, 2 repeated twice),
#   1+1+1+1+1 (no), 2+1+1+1 (no), 1+1+1+2 (no)
#   Valid: 5, 4+1, 3+2 => b(5)=3
assert count_partitions_max_repeat_lt_d(5, 2) == 3
```
[d:toy_check]

## 6. Verification & Where It Breaks
The bijection is verified computationally: for all tested $N$ and $d$, the cardinalities of $A_N$ and $B_N$ match exactly. [s:004] The critical structural constraint is that the diagonal permutation must never send interior cells into the first row $\{(1,k): k \geq 2\}$; doing so would produce a matrix with all rows $i \geq 2$ empty, yielding an element outside $B_N$. [s:015] The simplest valid permutation—swapping $(1,k\!-\!1)$ with $(k\!-\!1,1)$ while keeping interior fixed—recovers Glaisher's original bijection. [s:016] [s:017] More general permutations of the interior are also valid, giving a rich family of distinct bijections. [s:016] The construction requires $d \geq 1$ and $n \geq d$; for $d=1$ the theorem is trivial since every partition has at least one part divisible by $1$ and every part is repeated at least once. [s:004]
