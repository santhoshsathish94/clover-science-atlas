---
schema_version: '2.1'
id: ARXIV-2601.03212
kind: solved_problem
title: Lattice coverings and homogeneous covering congruences
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 130dc2e73ac3d46981410480c5b57c1799cfc6afe003d0739e2078c02f9d79d5
raw_observation:
  what_was_getting_in_the_way: Sublattices of Z² don't decompose into simple residue classes—they form
    a rich subgroup lattice where two cocyclic lattices may intersect cyclically or may be separated,
    and this dichotomy has no direct analogue in the congruence setting [s:010][s:041]. Without a clean
    parametrization of cocyclic lattices and a way to control when two lattices share primitive vectors,
    the covering condition was opaque [s:031][s:038].
  what_changed: The authors established a bijection between P(N) (the projective line over Z/NZ) and the
    set of cocyclic lattices of index N in Z², translating the covering problem into one about covering
    P(Z) with homogeneous residue classes [s:031][s:037]. A projective Chinese Remainder Theorem then
    gives a clean criterion for when two homogeneous classes intersect [s:026][s:029].
  what_moved: They proved that any irredundant covering whose lcm of indices has prime factorization ∏
    pᵢ^eᵢ requires at least t + 1 + ∑ eᵢ(pᵢ − 1) lattices, recovering and extending Simpson's bound for
    congruence coverings [s:007].
one_sentence_insight: Covering Z² by sublattices is the projective shadow of covering Z by congruence
  classes, and this dictionary lets you import projective-line machinery to classify and bound lattice
  coverings.
the_trick: Map each cocyclic lattice L(v;N) bijectively to a point (c:d)_N in P(N), turning the covering
  problem into a combinatorial problem about covering the projective line with homogeneous residue classes.
  A projective Chinese Remainder Theorem then controls when two such classes intersect, giving a clean
  multiplicative structure that drives the lower bound proof. This also enables a refinement operation—replacing
  one lattice by all its cocyclic sublattices of relative prime index p—that generates all p-power coverings
  from the trivial covering.
counterfactual: Without the projective-line reformulation, one would have to work directly with 2×2 integer
  matrices and Smith normal forms, losing the clean multiplicative structure of ψ(N) and the CRT-style
  intersection criterion that drives the lower bound proof [s:024][s:026].
enabling_conditions:
- Bijection between P(N) and cocyclic lattices of index N in Z² via the map (c:d)_N ↦ L(c:d;N)
- Projective Chinese Remainder Theorem providing a clean intersection criterion for homogeneous residue
  classes
- Refinement operation that replaces a lattice by all its cocyclic sublattices of relative prime index
  p, preserving strong minimality
problem_structure:
  objects: Finite-index sublattices of Z² (cocyclic lattices), projective points over Z/NZ, homogeneous
    residue classes, and finite collections thereof intended to cover Z².
  unknown: The complete set of minimal (irredundant) coverings of Z² by finite-index sublattices, a lower
    bound on covering size in terms of the prime factorization of the lcm of indices, and a structural
    classification of how coverings are built up.
  constraints: Coverings must be irredundant (no lattice can be removed without breaking coverage). Cocyclic
    lattices intersect in a way that is either cyclic or separated—a dichotomy with no analogue in the
    congruence setting. The projective CRT intersection criterion governs when two homogeneous classes
    share primitive vectors.
  objective: Prove a tight lower bound on the number of lattices in any irredundant covering, classify
    all minimal coverings of small size, and establish that all p-power coverings arise by successive
    refinement from the trivial covering.
  regime: Finite-index sublattices of Z² with indices sharing a common lcm; classification is complete
    up to covering size 8, beyond which combinatorial explosion (144 → 724 between sizes 7 and 8) suggests
    new structural insights are needed.
  invariants: The index of each sublattice, the lcm of all indices in a covering, the projective point
    (c:d)_N associated to each cocyclic lattice, and the strong minimality property preserved under refinement.
failed_attempts:
- approach: Direct manipulation of 2×2 integer matrices and Smith normal forms to characterize sublattice
    intersections and covering conditions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Sublattices of Z² do not decompose into simple residue classes—they form a rich subgroup
    lattice with non-trivial intersection behavior, and two cocyclic lattices may intersect cyclically
    or may be separated, a dichotomy with no direct analogue in the congruence setting [s:010][s:041].
    Without a clean parametrization, one could not easily tell whether a given collection of lattices
    actually covers Z², nor systematically generate all minimal coverings [s:031][s:038].
  span: s:010
- approach: Extending the classical covering congruence toolkit (Erdős 1952) directly to the lattice setting
    without a projective reformulation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The classical covering congruence problem had been studied extensively since 1952, but
    the lattice version required a fundamentally different toolkit because the subgroup structure of Z²
    introduces intersection dichotomies (cyclic vs. separated) that have no analogue in the congruence
    setting [s:010][s:041][s:042].
  span: s:041
operator_interface:
  requires:
  - A covering problem on a free module Z^n (or Z^2) by finite-index subgroups, where subgroups admit
    a projective-line parametrization
  - A prime-factorization of the lcm of subgroup indices to drive the refinement tree and lower-bound
    computation
  produces:
  - A bijective dictionary between covering configurations and projective-line point sets, enabling CRT-based
    intersection tests and recursive refinement enumeration
  - A tight lower bound on covering cardinality as a function of the prime factorization of the lcm of
    indices
  conflicts_with:
  - Coverings whose indices involve primes outside the factorization of the lcm (bound does not apply)
  - Non-cocyclic subgroup intersections where the projective-line parametrization degenerates (intersection
    is not a single projective point)
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A bijective dictionary is established between two a priori unrelated algebraic structures
    (subgroups of a free module of finite index and points on a projective line over a residue ring),
    converting a covering problem in one domain into a combinatorial covering problem in the other, where
    a CRT-style intersection criterion and a recursive refinement tree become available.

    '
  before_state: 'A collection of finite-index subgroups of Z^2 whose covering property (every element
    lies in at least one subgroup) must be verified, classified, or bounded, with no tractable parametrization
    of the subgroups or their pairwise intersections.

    '
  obstacle: 'Subgroups of Z^2 lack a simple residue-class description; their intersection behavior (cyclic
    vs. separated) is opaque, making it impossible to systematically test whether a collection covers
    the ambient module or to count minimal coverings.

    '
  transformation: 'Map each cocyclic subgroup of index N bijectively to a point in P(Z/NZ) via a unimodular-matrix
    construction, then apply a projective CRT to reduce subgroup-intersection queries to modular arithmetic
    on projective coordinates, and define a prime-index refinement operation that recursively decomposes
    any p-power covering into a tree rooted at the full module.

    '
  invariant_exploited: 'The bijection between primitive vectors modulo N (up to scaling) and cocyclic
    subgroups of index N, together with the multiplicativity of the CRT across coprime moduli, ensures
    that intersection structure is fully determined by projective-coordinate congruences.

    '
  cost_paid: 'The bijection is exact (no approximation), but the refinement tree only generates strongly
    minimal coverings; minimal coverings that are not strongly minimal (first appearing at size 7) fall
    outside the tree, and the combinatorial explosion of coverings (55 → 144 → 724 for sizes ≤6 → 7 →
    8) means exhaustive classification beyond size 8 is intractable without new structural input.

    '
  preconditions:
  - The ambient module must be Z^2 (or a rank-2 free module) so that cocyclic subgroups correspond to
    projective-line points
  - Subgroup indices must be finite and their lcm must have a known prime factorization to apply the refinement
    tree and lower bound
  failure_modes:
  - Non-cocyclic subgroup intersections (where the intersection is not itself cocyclic) break the projective-line
    parametrization and the CRT intersection criterion
  - Coverings involving indices with mixed prime powers cannot be generated by a single-prime refinement
    tree, requiring ad-hoc combination of multiple refinement branches
  - The lower bound t + 1 + Σ e_i(p_i − 1) is tight only for refinement-generated coverings; non-refinement
    minimal coverings may achieve fewer lattices (though none are known below the bound)
sources:
- id: ARXIV-2601.03212
  title: Lattice coverings and homogeneous covering congruences
  url: https://arxiv.org/abs/2601.03212
solves:
- P-lattice-coverings-and-homogeneous-covering-congruences
uses:
- projective-line-to-subgroup-bijection
- chinese-remainder-intersection-criterion
- prime-power-refinement-tree
breaks_obstacle:
- opaque-subgroup-covering-verification
- missing-lower-bound-on-covering-size
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 55943dac58ba
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.69
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The classical covering congruence problem asks which finite sets of residue classes cover $\mathbb{Z}$, but translating that problem into the language of lattices in $\mathbb{Z}^2$ required a bridge between projective geometry over $\mathbb{Z}/N\mathbb{Z}$ and subgroup structure of $\mathbb{Z}^2$, which had not been systematically built [s:010][s:002].
- **What Changed:** The authors identified that covering $\mathbb{Z}^2$ by finite-index sublattices is equivalent to a projective (homogeneous) version of covering congruences, where one covers $\mathbb{P}(\mathbb{Z})$ with homogeneous residue classes, and then translated this into a clean bijection between $\mathbb{P}(N)$ and cocyclic lattices of index $N$ in $\mathbb{Z}^2$ [s:029][s:031].
- **What Moved:** They proved a lower bound on the number of lattices in any irredundant covering: if the least common multiple of indices has prime factorization $\prod p_i^{e_i}$, then at least $t+1+\sum e_i(p_i-1)$ lattices are needed, recovering and extending Simpson's bound for congruence coverings [s:007].
- **One-Sentence Insight:** Covering $\mathbb{Z}^2$ by sublattices is the projective shadow of covering $\mathbb{Z}$ by congruence classes, and this dictionary lets you import projective-line machinery to classify and bound lattice coverings [s:010][s:002].
- **The Trick:** Map each cocyclic lattice $L(v;N)$ bijectively to a point $(c:d)_N \in \mathbb{P}(N)$, turning the covering problem into a combinatorial problem about covering the projective line with homogeneous residue classes, where a projective Chinese Remainder Theorem controls intersections [s:031][s:026].
- **Counterfactual:** Without the projective-line reformulation, one would have to work directly with $2\times 2$ integer matrices and Smith normal forms, losing the clean multiplicative structure of $\psi(N)$ and the CRT-style intersection criterion that drives the lower bound proof [s:024][s:026].

## 1. What Was the Problem?

The problem is to determine all finite collections of finite-index sublattices of $\mathbb{Z}^2$ that cover every point of $\mathbb{Z}^2$, and to understand their structure—specifically, which coverings are minimal (no lattice can be shrunk without breaking the covering) and how many lattices are needed [s:001][s:003]. This is a homogeneous or projective analogue of the classical covering congruence problem introduced by Erdős in 1952, where one asks which finite systems of congruences $x \equiv a_i \pmod{N_i}$ cover all of $\mathbb{Z}$ [s:010][s:013]. The lattice version replaces residue classes with sublattices, turning a problem about integers into one about subgroups of $\mathbb{Z}^2$, and the authors seek systematic constructions, lower bounds on covering size, and a complete classification for small coverings [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The classical covering congruence problem had been studied since Erdős in 1952 and generated a vast literature, but the lattice version required a fundamentally different toolkit because sublattices of $\mathbb{Z}^2$ do not decompose into simple residue classes—they form a rich subgroup lattice with non-trivial intersection behavior [s:010][s:041]. Two cocyclic lattices may intersect cyclically or may be separated (their intersection is not cocyclic), and this dichotomy has no direct analogue in the congruence setting [s:041][s:042]. Without a clean parametrization of cocyclic lattices and a way to control when two lattices share primitive vectors, the covering condition was opaque: one could not easily tell whether a given collection of lattices actually covers $\mathbb{Z}^2$, nor systematically generate all minimal coverings [s:031][s:038].

## 3. What Solution Worked

The authors' key move was to establish a bijection between $\mathbb{P}(N)$ (the projective line over $\mathbb{Z}/N\mathbb{Z}$) and the set $\mathbb{L}(N)$ of cocyclic lattices of index $N$ in $\mathbb{Z}^2$, via the map $(c:d)_N \mapsto L(c:d;N)$ [s:031][s:037]. This translated the covering problem into one about covering $\mathbb{P}(\mathbb{Z})$ with homogeneous residue classes, where a projective Chinese Remainder Theorem (Proposition 2.7) gives a clean criterion for when two homogeneous classes intersect [s:026][s:029]. With this dictionary in hand, the authors introduced a refinement operation—replacing one lattice by all its cocyclic sublattices of relative prime index $p$—and proved that all coverings by $p$-power indices arise by repeated refinement from the trivial covering $\{\mathbb{Z}^2\}$ [s:005][s:006]. They then proved a lower bound (Theorem B) on covering size in terms of the prime factorization of the lcm of indices, and used these tools to classify all minimal coverings of size at most 8 [s:007][s:008][s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the projective covering problem.** A covering of $\mathbb{P}(\mathbb{Z})$ by homogeneous residue classes $R(c_i:d_i;N_i)$ is the projective analogue of a covering system of congruences, and the two problems are equivalent [s:029][s:010].
2. **Parametrize cocyclic lattices by $\mathbb{P}(N)$.** Each cocyclic lattice of index $N$ in $\mathbb{Z}^2$ corresponds bijectively to a point $(c:d)_N \in \mathbb{P}(N)$, via $L(v;N) = \mathbb{Z}^2 D_N V$ where $V \in \SL(2,\mathbb{Z})$ has second row $v = (c,d)$ [s:031][s:037].
3. **Establish the projective CRT.** Two homogeneous classes $R(c_1:d_1;N_1)$ and $R(c_2:d_2;N_2)$ intersect if and only if $(c_1:d_1)_M = (c_2:d_2)_M$ where $M = \gcd(N_1,N_2)$, equivalently $c_1 d_2 \equiv c_2 d_1 \pmod{M}$ [s:026].
4. **Define refinement.** A $p$-refinement replaces one lattice $L$ in a covering by all cocyclic sublattices of $L$ of relative index $p$, and this operation preserves strong minimality [s:005].
5. **Prove the classification for $p$-power coverings.** Every irredundant covering whose indices are all powers of a single prime $p$ arises from $\{\mathbb{Z}^2\}$ by successive $p$-refinements (Theorem A) [s:006].
6. **Prove the lower bound.** For any irredundant covering with lcm of indices having prime factorization $\prod p_i^{e_i}$, the number of lattices is at least $t + 1 + \sum e_i(p_i - 1)$ (Theorem B) [s:007].
7. **Classify small coverings.** Using refinement and the lower bound, enumerate all minimal coverings of size $\leq 8$: 55 of size $\leq 6$, 144 of size 7, and 724 of size 8 [s:008][s:009].

## 5. Concrete Walkthrough / Core Equation

Let us verify the bijection between $\mathbb{P}(N)$ and cocyclic lattices of index $N$ for a small case. Take $N = 3$. The projective line $\mathbb{P}(3)$ has $\psi(3) = 3 + 1 = 4$ elements: $(0:1)_3, (1:1)_3, (2:1)_3, (1:0)_3$ [s:024]. Each corresponds to a cocyclic lattice of index 3 in $\mathbb{Z}^2$. For $(c:d)_3 = (1:0)_3$, we need $V \in \SL(2,\mathbb{Z})$ with second row $(1,0)$, e.g. $V = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, and then $L = \mathbb{Z}^2 D_3 V = \mathbb{Z}^2 \begin{pmatrix} 0 & -3 \\ 1 & 0 \end{pmatrix}$, which is the lattice generated by $(0,-3)$ and $(1,0)$ [s:036]. We verify that this lattice has index 3 and that the primitive vector $(1,0)$ lies in it. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# Cocyclic lattice L(1:0; 3) = Z^2 * D_3 * V where V = [[0,-1],[1,0]]
D3 = np.array([[3, 0], [0, 1]])
V = np.array([[0, -1], [1, 0]])
A = D3 @ V  # basis matrix for the lattice
# Check index = |det(A)|
det_A = int(round(np.linalg.det(A)))
assert abs(det_A) == 3, f"Index should be 3, got {abs(det_A)}"

# Check that (1,0) is in the lattice: (1,0) = 0*(0,-3) + 1*(1,0)
row0 = A[0]
row1 = A[1]
assert np.array_equal(row0 * 0 + row1 * 1, np.array([1, 0]))

# psi(3) = 4 elements in P(3): (0:1), (1:1), (2:1), (1:0) mod 3
elements_P3 = [(0, 1), (1, 1), (2, 1), (1, 0)]
assert len(elements_P3) == 4  # psi(3) = 3 + 1 = 4

# Each primitive vector mod 3 lies in exactly one cocyclic lattice of index 3
# (x,y) is in L(c:d;3) iff c*y ≡ d*x (mod 3)
for (x, y) in [(1, 0), (0, 1), (1, 1), (1, 2), (2, 1), (1, -1)]:
    if np.gcd(x, y) != 1:
        continue
    memberships = []
    for (c, d) in elements_P3:
        if (c * y - d * x) % 3 == 0:
            memberships.append((c, d))
    assert len(memberships) == 1, f"Primitive ({x},{y}) in {len(memberships)} lattices"
```

## 6. Verification & Where It Breaks

The classification is verified exhaustively for coverings of size at most 8: there are 55 minimal coverings of size $\leq 6$ (all strongly minimal, all obtained by refinement), 144 of size 7 (126 strongly minimal, 18 not), and 724 of size 8 (550 strongly minimal, 174 not) [s:008][s:009]. The lower bound $t+1+\sum e_i(p_i-1)$ is tight—it is attained by coverings constructed via refinement (Theorem 5.7) [s:007]. The framework breaks down in two places: first, not all minimal coverings are strongly minimal (first appearing at size 7), so refinement alone does not generate all minimal coverings [s:005][s:008]; second, the classification is only complete up to size 8, and the combinatorial explosion (from 144 to 724 between sizes 7 and 8) suggests that a full classification would require fundamentally new structural insights beyond the refinement machinery [s:008][s:009]. The projective CRT intersection criterion (Proposition 2.7) remains valid for all moduli, but determining whether a given collection of lattices covers $\mathbb{Z}^2$ for large coverings remains computationally hard without the refinement decomposition [s:026][s:006].
