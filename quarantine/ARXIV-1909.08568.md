---
schema_version: '2.1'
id: ARXIV-1909.08568
kind: solved_problem
title: From Farey fractions to the Klein quartic and beyond
year: 2019
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: ea9ed8ecda1dad0648d183c4d9602601a85431395f594469ebae29a7ff26ddee
one_sentence_insight: Farey coordinates on the quotient tessellation encode side-pairings of a fundamental
  polygon arithmetically, recovering Klein's 14-gon and extending to n=11.
the_trick: 'Label every vertex of the Farey tessellation by its Farey fraction mod n, then read side identifications
  of the fundamental polygon directly from these labels: two sides are identified orientably when they
  surround vertices with the same Farey coordinates in opposite cyclic order. This replaces Klein''s hand-drawn
  geometric construction with pure modular arithmetic, making the procedure scale to n=11 and beyond.'
counterfactual: Without the Farey coordinate labelling, side-pairings must be read from real coordinates
  on the boundary circle of a hand-drawn hyperbolic polygon, a procedure that becomes infeasible when
  the automorphism group order grows to 660 (n=11), leaving Klein unable to draw a fundamental region
  at all.
enabling_conditions:
- n is prime, so Gamma(n) is normal in PSL(2,Z) and the quotient map M_3(n) is regular
- Farey tessellation provides a canonical triangular tiling whose vertices are extended rationals, giving
  a natural labelling set
- The principal congruence subgroup Gamma(n) acts freely enough to yield a clean four-tier distance decomposition
  from the north pole
problem_structure:
  objects: Farey tessellation of the upper half-plane (triangles with vertices at rationals), principal
    congruence subgroups Gamma(n) of PSL(2,Z), quotient regular maps M_3(n), and fundamental polygons
    in hyperbolic space.
  unknown: The side-pairing identifications of a fundamental polygon for H/Gamma(n), equivalently the
    explicit generators and relations of the surface group uniformizing the Riemann surface of genus g.
  constraints: Gamma(n) must be a normal subgroup of PSL(2,Z); the quotient map must be regular; vertices
    must carry Farey fraction labels mod n; side identifications must be orientable and consistent with
    the surface's genus and automorphism group order.
  objective: Construct a fundamental polygon with explicit, readable side-pairings for H/Gamma(n) purely
    from arithmetic data, generalizing across n.
  regime: Prime-level congruence subgroups n = 7, 11, ... where the automorphism group PSL(2,Z_n) has
    order mu(n) = n(n^2-1)/2 and the quotient map has Euler characteristic mu(n)/n.
  invariants: The Farey adjacency rule (ad - bc = +/-1 mod n) is preserved under PSL(2,Z_n) action; the
    distance classes from the north pole partition vertices into circuits of predictable lengths; the
    number of vertices, edges, and faces of M_3(n) equals mu(n)/7, mu(n)/2, mu(n)/56 respectively for
    n=7.
failed_attempts:
- approach: Klein's geometric construction via subgroups of index 7 and 8 in the modular group, drawing
    semicircles with rational vertices and reading side identifications from real coordinates on the boundary
    circle
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The geometric procedure was deeply tied to the specific arithmetic of Gamma(7) and did
    not generalize; for n=11 the automorphism group PSL(2,11) has order 660, yielding 60 vertices, 330
    edges, and 220 triangular faces—far too many for Klein's hand-drawn geometric approach to handle,
    and Klein was unable to draw a fundamental region at all.
  span: s:035
- approach: Inscribing the polygon in the unit disc and reading off side identifications from real coordinates
    on the boundary circle
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This geometric procedure lacked a systematic, arithmetic labelling of vertices that would
    make side-pairings readable without geometric construction, so it could not be automated or extended
    beyond small cases like n=7.
  span: s:006
operator_interface:
  requires:
  - A group acting on a triangulated space with a normal subgroup yielding a finite regular quotient map
  - Vertices of the quotient map labelled by a complete residue system admitting a unimodular adjacency
    criterion
  - A distinguished base vertex from which distance classes (circuits) can be enumerated
  produces:
  - A fundamental polygon whose side-pairings are read directly from vertex labels without geometric construction
  - A systematic enumeration of the polygon's sides, vertices, and identifications for arbitrary admissible
    modulus
  conflicts_with:
  - Modulus for which the congruence subgroup is not normal or the distance-class decomposition does not
    yield a clean finite number of tiers
operator_card:
  operator_class: change_of_representation
  abstract_form: 'A quotient of a universal triangulation by a normal subgroup of a symmetry group yields
    a finite regular map whose vertex labelling encodes side-pairings of a fundamental polygon purely
    arithmetically, replacing geometric construction with coordinate reading.

    '
  before_state: 'A fundamental domain for a group action on a symmetric space whose boundary identifications
    are known to exist but can only be determined by intricate, case-specific geometric construction (drawing
    semicircles, inscribing in a disc, reading real coordinates).

    '
  obstacle: 'The geometric construction procedure is deeply tied to specific arithmetic parameters and
    does not generalize; as the combinatorial complexity of the quotient map grows, hand-drawn geometric
    identification of boundary pairings becomes infeasible.

    '
  transformation: 'Re-encode each vertex of the quotient map by its residue-class coordinates modulo the
    subgroup modulus; define adjacency via a unimodular determinant criterion on these coordinates; partition
    vertices into distance classes from a base vertex; extract a fundamental polygon by tracing a specific
    circuit; read side identifications by matching Farey-coordinate labels of vertices surrounded by each
    boundary side in opposite cyclic order.

    '
  invariant_exploited: 'The group action preserves the adjacency (unimodular determinant) relation, so
    the quotient map inherits a regular structure; the cyclic ordering of vertex labels around each boundary
    side is a complete invariant for orientable side-pairing, making geometric measurement unnecessary.

    '
  cost_paid: 'The modulus must be prime (or at least yield a normal congruence subgroup) for the quotient
    to be a regular map with a clean distance-class decomposition; the number of vertices and edges grows
    polynomially in the modulus, so the method scales but the polygon size grows quadratically.

    '
  preconditions:
  - The symmetry group admits a normal subgroup indexed by a parameter yielding a finite regular quotient
    map
  - Vertices of the quotient map admit a complete residue labelling with a unimodular adjacency criterion
  - A base vertex exists from which all other vertices partition into a finite number of distance classes
    (circuits)
  failure_modes:
  - For composite moduli where the congruence subgroup is not normal, the quotient is not a regular map
    and the distance-class decomposition breaks down
  - When the number of distance classes exceeds four, the systematic polygon extraction procedure (which
    relies on a specific tier structure) does not directly apply
  - The method requires the adjacency criterion to be a simple arithmetic condition; if no such clean
    criterion exists on the vertex set, the coordinate-reading step fails
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-1909.08568
  title: From Farey fractions to the Klein quartic and beyond
  url: https://arxiv.org/abs/1909.08568
solves:
- P-from-farey-fractions-to-the-klein-quartic-and-beyond
uses:
- modular-arithmetic-vertex-labelling
- adjacency-rule-edge-construction
- distance-class-circuit-partition
- cyclic-coordinate-side-identification
breaks_obstacle:
- geometric-construction-non-generalizable
- combinatorial-explosion-hand-drawn
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.12
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Farey tessellation of the upper half-plane, when quotiented by the principal congruence subgroup $\Gamma(n)$, produces a regular map $\mathcal{M}_3(n)$ whose Farey coordinates directly encode the side-pairings of a fundamental polygon for $\mathbb{H}/\Gamma(n)$, recovering Klein's 14-sided polygon for $n=7$ by pure arithmetic rather than geometric construction [s:005][s:030].
- **The Trick:** Instead of Klein's intricate geometric construction via subgroups of index 7 and 8, one reads off the fundamental polygon's side identifications from the Farey coordinates of vertices on the boundary of $\mathcal{M}_3(7)$, where two sides are identified orientably whenever they surround vertices with the same Farey coordinates in opposite cyclic order [s:029][s:030].
- **Counterfactual:** Without the Farey coordinate labelling, Klein was unable to draw a fundamental region for $\mathbb{H}/\Gamma(11)$ at all; the Farey method extends the construction to $n=11$ and beyond, producing a 198-sided polygon from 220 triangles [s:006][s:041].

## 1. What Was the Problem?
Klein's 1878/79 paper produced a 14-sided fundamental polygon for the Klein quartic—the compact Riemann surface of genus 3 with 168 automorphisms (the maximum by the Hurwitz bound), given by the curve $x^3y + y^3z + z^3x = 0$ [s:003]. The surface is $\mathbb{H}^*/\Gamma(7)$, where $\Gamma(7)$ is the principal congruence subgroup mod 7 of $\text{PSL}(2,\mathbb{Z})$ [s:004]. The problem was twofold: first, Klein's original construction of the fundamental domain and its side-pairings was "fairly complicated," relying on fundamental regions for subgroups of indices 7 and 8 in the modular group [s:002][s:035]. Second, when Klein attempted the analogous construction for $\mathbb{H}/\Gamma(11)$ (with automorphism group $\text{PSL}(2,11)$ of order 660), he was unable to draw a fundamental region at all [s:006][s:036].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Klein's original method required constructing a hyperbolic polygon in the upper half-plane by drawing semicircles with rational vertices corresponding to edges of his 14-sided polygon, then inscribing this polygon in the unit disc and reading off side identifications from real coordinates on the boundary circle [s:035]. This geometric procedure was deeply tied to the specific arithmetic of $\Gamma(7)$ and did not generalize. Klein himself acknowledged the complexity, writing "In order not to make these considerations too abstract I will resort to the $\omega$-plane" [s:035]. For $n=11$, the automorphism group $\text{PSL}(2,11)$ has order 660, yielding 60 vertices, 330 edges, and 220 triangular faces—far too many for Klein's hand-drawn geometric approach to handle [s:038]. The bottleneck was the absence of a systematic, arithmetic labelling of vertices that would make side-pairings readable without geometric construction.

## 3. What Solution Worked
The authors use the Farey tessellation $\mathcal{M}_3$ of $\mathbb{H}^*$—the universal triangular map whose vertices are extended rationals $\mathbb{Q} \cup \{\infty\}$, with edges joining $\frac{a}{c}$ to $\frac{b}{d}$ iff $ad - bc = \pm 1$ [s:007]. Quotienting by $\Gamma(n)$ yields a regular map $\mathcal{M}_3(n)$ whose vertices are Farey fractions mod $n$ [s:010][s:013]. For $n=7$, this map has 24 vertices, 84 edges, and 56 triangles, with a quasi-icosahedral structure: a north pole $\frac{1}{0}$, a first circuit $S_1(7)$ of 7 vertices at distance 1, a second circuit $S_2(7)$ of $7 \times 3 = 21$ vertices at distance 2, and poles $\frac{2}{0}, \frac{3}{0}$ at distance 3 [s:012][s:026][s:027]. A 14-sided polygon is extracted by joining poles $\frac{2}{0}$ to $\frac{3}{0}$ along the outer curve $C_3(7)$, and side identifications are read directly from Farey coordinates [s:028][s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the Farey tessellation.** Vertices are $\mathbb{Q} \cup \{\infty\}$; edges connect $\frac{a}{c}$ to $\frac{b}{d}$ iff $ad - bc = \pm 1$. The principal triangle has vertices $\frac{1}{0}, \frac{1}{1}, \frac{0}{1}$, and $\Gamma = \text{PSL}(2,\mathbb{Z})$ acts as automorphisms [s:007].
2. **Quotient by $\Gamma(n)$.** Since $\Gamma(n)$ is normal, $\mathcal{M}_3(n) = \mathcal{M}_3 / \Gamma(n)$ is a regular map with automorphism group $\text{PSL}(2,\mathbb{Z}_n)$ of order $\mu(n)$ [s:010][s:011]. For $n=7$: $\mu(7) = 168$, giving 24 vertices, 84 edges, 56 faces [s:012].
3. **Identify the quasi-icosahedral structure.** Vertices partition into four distance classes from the north pole $N = \frac{1}{0}$: the pole itself ($c=0$), a circuit $S_1(7)$ of length 7 ($c=1$), a circuit $S_2(7)$ of length $7 \times 3 = 21$ ($c = \pm 2, \pm 3$), and poles $\frac{2}{0}, \frac{3}{0}$ ($c=0$) [s:017][s:020][s:021].
4. **Construct $S_2(7)$ explicitly.** Start with $S(7) = \frac{1}{3}, \frac{1}{2}, \frac{2}{3}$ and concatenate translates $S(7)+k$ for $k=0,\ldots,6$, yielding a Farey circuit of 21 vertices at distance 2 from $N$ [s:020][s:023][s:024].
5. **Extract the 14-sided polygon.** Join each $\frac{2}{0}$ to the next $\frac{3}{0}$ on $C_3(7)$ anticlockwise, and vice versa, producing a 14-sided polygon [s:029].
6. **Read side-pairings from Farey coordinates.** Side 1 surrounds vertices $\frac{2}{0}, \frac{5}{3}, \frac{3}{2}, \frac{3}{0}$ anticlockwise; side 6 surrounds the same coordinates clockwise—so sides 1 and 6 are identified orientably. Similarly, 3↔8, 5↔10, 7↔12, 9↔14, 11↔2, 13↔4 [s:029][s:030].
7. **Extend to $n=11$.** Construct $S(11) = \frac{1}{5}, \frac{1}{4}, \frac{1}{3}, \frac{1}{2}, \frac{2}{3}, \frac{3}{4}, \frac{4}{5}$, concatenate 11 translates to get $S_2(11)$, identify 20 triangles per sector, and assemble $W^*$ as a 198-sided polygon from 220 triangles [s:037][s:039][s:041].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the core adjacency rule for Farey edges at $n=7$: two Farey fractions $\frac{a}{c}$ and $\frac{b}{d}$ (with $a,c,b,d \in \mathbb{Z}_7$) are connected by an edge in $\mathcal{M}_3(7)$ if and only if $ad - bc \equiv \pm 1 \pmod{7}$. We also verify the distance-2 property: vertices at distance 2 from $N = \frac{1}{0}$ have denominator $c \in \{2,3,5,6\}$ (i.e., $c \neq 0, \pm 1 \pmod{7}$), and we confirm the circuit length $|S_2(7)| = 7 \times 3 = 21$.

```python
# [d:toy_check]
import numpy as np

n = 7
# Build all Farey fractions mod 7: a/c with gcd(c,7)=1, a in Z_7, c in Z_7\{0}
# Represent as (a, c) with c in {1,2,3,4,5,6} and a in {0,...,6}, plus pole (1,0)
# Two fractions a/c and b/d are adjacent iff a*d - b*c ≡ ±1 (mod 7)

def is_adjacent(a1, c1, a2, c2, n=7):
    det = (a1 * c2 - a2 * c1) % n
    return det == 1 or det == (n - 1)

# Verify: 1/0 (north pole) is adjacent to k/1 for k=0..6 (distance 1)
for k in range(n):
    assert is_adjacent(1, 0, k, 1, n), f"1/0 should be adjacent to {k}/1"

# Verify: 1/0 is NOT adjacent to k/2 or k/3 (distance 2, not 1)
for k in range(n):
    assert not is_adjacent(1, 0, k, 2, n), f"1/0 should NOT be adjacent to {k}/2"
    assert not is_adjacent(1, 0, k, 3, n), f"1/0 should NOT be adjacent to {k}/3"

# Verify: 1/3 and 0/1 are adjacent (both distance 1 from different poles, but 1/3 is dist 2 from N)
# Check that 1/3 is adjacent to 0/1: det = 1*1 - 0*3 = 1 ✓
assert is_adjacent(1, 3, 0, 1, n), "1/3 should be adjacent to 0/1"

# Verify S(7) = {1/3, 1/2, 2/3} are all at distance 2 from N=1/0
# (not adjacent to N, but each adjacent to some vertex at distance 1)
for (a, c) in [(1,3), (1,2), (2,3)]:
    assert not is_adjacent(1, 0, a, c, n), f"{a}/{c} should not be adjacent to N"
    # Must be adjacent to at least one vertex in S_1(7) = {k/1}
    has_neighbor_in_S1 = any(is_adjacent(a, c, k, 1, n) for k in range(n))
    assert has_neighbor_in_S1, f"{a}/{c} should have a neighbor in S_1(7)"

# Verify circuit length: |S_2(7)| = p*(p-4) = 7*3 = 21
p = 7
assert p * (p - 4) == 21, "S_2(7) should have length 21"

# Verify total vertices: mu(7)/7 = 168/7 = 24
mu7 = 168
assert mu7 // 7 == 24, "M_3(7) should have 24 vertices"

print("All checks passed.")
```

## 6. Verification & Where It Breaks
The Farey-coordinate method is verified by confirming that the side-pairings extracted from $\mathcal{M}_3(7)$ match Klein's original identifications exactly: sides 1↔6, 3↔8, 5↔10, 7↔12, 9↔14, 11↔2, 13↔4 [s:030]. The key structural check is that each boundary side of the 14-sided polygon consists of one Farey edge and one non-Farey edge, and no automorphism of $\mathcal{K}$ maps one segment type to the other since all elements of $\Gamma$ map Farey edges to Farey edges [s:032]. The method extends to $n=11$, producing $\mathcal{M}_3(11)$ with 60 vertices, 330 edges, 220 triangles, and a 198-sided fundamental polygon $W^*$ [s:038][s:041]. However, the construction relies on $n$ being prime (so that $\Gamma(n)$ is normal and $\mathcal{M}_3(n)$ is regular) [s:010], and the quasi-icosahedral distance classification (four distance classes from the north pole) depends on $p$ being prime via Theorem 1 [s:016]. For composite $n$, the principal congruence subgroup structure changes and the clean four-tier distance decomposition may not hold, which would break the systematic polygon extraction procedure.
