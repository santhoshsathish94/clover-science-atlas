---
schema_version: '2.1'
id: ARXIV-2610.19960
kind: solved_problem
title: Nonlinear fixed-distance codes via real lifts of moment configurations
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 32d42a2aa7e9e1e75c9d433b1c7a81eb525a8fc2fb253fac6f8ab948cd3a4d02
raw_observation:
  what_was_getting_in_the_way: Standard BCH codes impose d-1 moment checks, locking the redundancy coefficient
    at d-2; dropping to d-3 checks leaves dangerous dependencies where d-1 locators lie on affine lines
    in the auxiliary field, which are too dense to avoid with random locators [s:003][s:012][s:013].
  what_changed: The authors restricted code locators to a structured subset built by lifting real algebraic
    numbers via Chebotarev's theorem onto a sphere in a number field, exploiting the geometric fact that
    a line intersects a sphere in at most two points [s:003][s:015][s:017].
  what_moved: The redundancy coefficient for fixed distance d dropped from d-2 (standard BCH) to d-3,
    matching the Hamming bound for d=4,5 and beating linear code bounds for q>2 [s:002][s:005][s:008].
one_sentence_insight: Geometric restriction of locators to a sphere replaces an entire algebraic checksum
  at only sub-polynomial cost in redundancy.
the_trick: The authors identify that the dangerous dependencies left by d-3 moment checks correspond to
  collinearity conditions on specific ratios of locators. They lift these ratios to real algebraic numbers
  in a number field E, then use Chebotarev's density theorem to select primes p where the reductions preserve
  the algebraic structure. By constructing locators on a sphere in E via Behrend's pigeonhole argument,
  they guarantee no three distinct points are collinear (since a line meets a sphere in at most two points),
  geometrically excluding every forbidden dependency without needing an extra checksum.
counterfactual: Without the sphere restriction, the affine-line dependencies left by d-3 checks are too
  dense in a standard finite field to avoid, forcing the redundancy coefficient back up to d-2 or causing
  the code to fail to achieve distance d entirely [s:012][s:013].
enabling_conditions:
- The characteristic p must be sufficiently large (p > (r+2)K) so that the affine-line theorem applies
  and real-lift arguments via Chebotarev remain valid [s:039].
- The number field E must contain the real algebraic lifts of the critical ratios, and the sphere construction
  must use algebraic-integer coordinates so that congruence relations modulo p imply real equalities,
  which are impossible for distinct sphere points [s:017].
problem_structure:
  objects: Code locators (elements of F_{p^m}), codewords over an alphabet of size q, moment checksums
    (power-sum constraints), and auxiliary geometric structures (spheres in number fields, affine lines
    in finite fields).
  unknown: The asymptotic redundancy coefficient c(q,d) such that rho_q(n,d) ≈ c(q,d) · log_q n as n →
    ∞, specifically whether c(q,d) can be reduced below d-2 for fixed d ≥ 4.
  constraints: Minimum Hamming distance d must be maintained; locators must avoid affine-line collinearity
    configurations that create undetected errors; the field characteristic p must be large enough for
    the real-lift machinery to apply.
  objective: Minimize the redundancy coefficient c(q,d) while achieving minimum distance d, approaching
    the Hamming bound from above.
  regime: Asymptotic regime n → ∞ with fixed q and fixed d ≥ 4; the redundancy scales logarithmically
    in block length n.
  invariants: The minimum Hamming distance d is preserved by construction; the moment-check structure
    (d-3 power sums plus a symbol sum) is fixed; the sphere geometry guarantees at most two intersection
    points per line regardless of field size.
failed_attempts:
- approach: Extended BCH codes with d-1 moment checks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: BCH codes impose d-1 moment checks to guarantee distance d, which locks the redundancy
    coefficient at d-2, leaving a gap to the Hamming bound coefficient of t = floor((d-1)/2) for all d
    ≥ 4 [s:003][s:008].
  span: s:008
- approach: Linear codes via cap-set constructions (parity-check matrix columns with no three-term arithmetic
    progression)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: For linear codes, the columns of the parity-check matrix must form a cap set, whose density
    is exponentially small, forcing a redundancy coefficient strictly larger than the Hamming bound for
    q > 2 (e.g., ≈1.084 for q=3, d=4) [s:007][s:030].
  span: s:007
- approach: Nonlinear codes with d-3 moment checks and random locators
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Reducing to d-3 checks leaves dependencies where d-1 locators satisfy a linear relation
    confined to affine lines in F_{p^m}; random locators cannot avoid these dense affine-line configurations
    while maintaining a large code size, preventing the redundancy coefficient from dropping below d-2
    [s:010][s:012][s:013].
  span: s:012
operator_interface:
  requires:
  - A finite set of forbidden algebraic dependency relations (collinearity or equivalent) that must be
    excluded from a chosen locator set
  - A number field E containing real algebraic lifts of the dependency-defining ratios, with a known Chebotarev-eligible
    prime set
  - A geometric embedding (e.g., sphere) in E whose intersection with any affine line is bounded by a
    small constant
  produces:
  - A large subset S of F_{p^m} free of the forbidden dependency configurations, with |S| = Omega(n^{1-o(1)})
  - A redundancy coefficient reduced by one unit relative to the standard algebraic-checksum baseline
  conflicts_with:
  - When the characteristic p is too small for the real-lift / Chebotarev argument to apply (p must exceed
    a threshold proportional to the algebraic complexity of the dependency ratios)
  - When the forbidden dependency structure is not captured by affine-line collinearity (e.g., higher-degree
    algebraic varieties), the sphere-intersection bound no longer excludes all dependencies
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: geometric_dependency_exclusion_via_ambient_embedding
  abstract_form: 'Embed a discrete configuration into a curved ambient geometric object whose low-dimensional
    intersections are intrinsically bounded, then reduce modulo a carefully chosen prime to obtain a large
    finite subset free of forbidden algebraic dependencies, thereby allowing one fewer algebraic constraint
    than standard methods require.

    '
  before_state: 'A finite set of locators in F_{p^m} that must avoid specific algebraic dependency configurations
    (e.g., collinear triples arising from moment-checksum degeneracies), where standard random or algebraic
    constructions cannot exclude these dependencies without paying an extra checksum constraint.

    '
  obstacle: 'The forbidden dependency configurations (affine-line collinearity in the auxiliary field)
    are too dense in F_{p^m} to be avoided by random selection while maintaining a large code size; reducing
    the number of algebraic checks by one leaves these dependencies unconstrained, forcing either higher
    redundancy or loss of minimum distance.

    '
  transformation: '(1) Lift the dependency-defining ratios to real algebraic numbers in a number field
    E. (2) Construct a large set of points on a sphere in E (via a pigeonhole/grid argument). (3) Select
    primes p via Chebotarev density so that the sphere points reduce to distinct, dependency-free locators
    in F_{p^m}. (4) Use only d-3 moment checks instead of d-1, relying on the sphere geometry to exclude
    the remaining dependencies.

    '
  invariant_exploited: 'A line in Euclidean space intersects a sphere in at most two points; therefore
    no three distinct points on a sphere are collinear, which geometrically eliminates the affine-line
    dependencies that the reduced checksum system would otherwise permit.

    '
  cost_paid: 'Sub-polynomial overhead O(sqrt(log n)) in redundancy from the sphere-construction density
    loss; restriction to sufficiently large characteristic p; nonlinearity of the resulting code (no positive
    packing density or asymptotic perfection guaranteed).

    '
  preconditions:
  - The forbidden dependency relations must be characterizable as affine-line collinearity (or a condition
    reducible to it) in the auxiliary field
  - The dependency-defining ratios must be expressible as reductions of a finite set of real algebraic
    numbers
  - The prime p must satisfy p > (r+2)K where r and K are parameters of the algebraic complexity of the
    dependency ratios
  failure_modes:
  - If the dependency structure involves higher-degree algebraic varieties rather than affine lines, the
    sphere-intersection bound does not exclude all dependencies
  - If p is too small, the Chebotarev density argument fails and the real-lift congruence conditions break
    down
  - For larger d (e.g., d >= 6), the gap between the achieved coefficient (d-3) and the Hamming bound
    coefficient (floor((d-1)/2)) remains open, indicating the method does not saturate the bound universally
sources:
- id: ARXIV-2610.19960
  title: Nonlinear fixed-distance codes via real lifts of moment configurations
  url: https://arxiv.org/abs/2610.19960
solves:
- P-nonlinear-fixed-distance-codes-via-real-lifts-of-moment-
uses:
- random-coefficient-linear-coding-over-finite-field
breaks_obstacle:
- ad-hoc-constructions-block-generalization-beyond-order-two
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f7f77bc1dede
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.34
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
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
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** To achieve minimum Hamming distance $d$ with moment checksums, one normally requires $d-1$ checks, costing a leading redundancy of $(d-2)\log_q n$; the "one fewer check" approach leaves dangerous dependencies on exactly $d-1$ locators that lie on affine lines, which are too dense to avoid in a standard finite field [s:003][s:012][s:013].
- **What Changed:** The authors restricted the code locators to a "specially structured subset" of the field, constructed by lifting real algebraic numbers via Chebotarev's theorem and placing them on a sphere in a number field, exploiting the fact that a line intersects a sphere in at most two points [s:003][s:015][s:017].
- **What Moved:** The redundancy coefficient for fixed distance $d$ dropped from $d-2$ (standard BCH) to $d-3$, matching the Hamming bound for $d=4,5$ and beating linear code bounds for $q>2$ [s:002][s:005][s:008].
- **One-Sentence Insight:** Geometric restriction of locators to a sphere can replace an entire algebraic checksum at only a sub-polynomial cost in redundancy [s:018].
- **The Trick:** Use "real lifts" of moment configuration ratios to define a sphere over a number field, then reduce modulo primes $p$ chosen via Chebotarev density to ensure that collinearity on the sphere is impossible [s:016][s:017].
- **Counterfactual:** Without the sphere restriction, the dependencies left by $d-3$ checks would force the code to either increase redundancy to $d-2$ or fail to achieve distance $d$ [s:012][s:013].

## 1. What Was the Problem?
The problem is to determine $A_q(n,d)$, the maximum size of a code of length $n$ and minimum Hamming distance $d$ over an alphabet of size $q$, specifically focusing on the redundancy $\rho_q(n,d) = n - \log_q A_q(n,d)$ as $n \to \infty$ [s:004]. For fixed $q$ and $d$, the Hamming bound suggests a redundancy of at least $t \log_q n$, where $t = \lfloor (d-1)/2 \rfloor$ [s:004]. The challenge lies in constructing codes that approach this bound, particularly for $d \ge 4$ where linear codes over $\mathbb{F}_q$ (for prime power $q$) are constrained by the polynomial method bound for cap sets [s:002][s:007]. The goal is to find nonlinear codes that achieve a redundancy coefficient $c(q,d)$ such that $\rho_q(n,d) \approx c(q,d) \log_q n$, improving upon the $d-2$ coefficient provided by extended BCH codes [s:005][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches relied heavily on algebraic structures like BCH codes, which impose $d-1$ moment checks, resulting in a redundancy coefficient of $d-2$ [s:003][s:008]. For linear codes, the columns of the parity-check matrix must form a "cap set" (no three-term arithmetic progression for $q=3$), and the density of such sets is exponentially small, leading to a strictly larger coefficient than the Hamming bound for $q>2$ [s:007][s:030]. The bottleneck for nonlinear codes using moment checksums was that reducing the number of checks to $d-3$ leaves "dependencies" where $d-1$ locators satisfy a specific linear relation [s:012][s:013]. These dependencies were shown to lie on affine lines in the auxiliary field $\mathbb{F}_{p^m}$ [s:013]. Simply choosing random locators failed because these affine-line configurations were too dense to be avoided while maintaining a large code size, preventing the reduction of the redundancy coefficient below $d-2$ without sacrificing distance [s:010][s:012].

## 3. What Solution Worked
The solution constructs a nonlinear code by assigning locators $x_i$ from a subset $S$ of $\mathbb{F}_{p^m}$ and imposing only $d-3$ moment checksums (plus a symbol sum) [s:011]. The set $S$ is constructed to be "admissible," meaning it contains no locators forming the specific dependencies allowed by the reduced checks [s:033]. The authors achieve this by mapping the problem to a sphere construction over a number field $E \subseteq \mathbb{R}$ [s:017]. They use Chebotarev's density theorem to select primes $p$ such that the "ratios" defining the dependencies are reductions of fixed real algebraic numbers [s:016]. By placing the locators on a sphere in $E$ (using Behrend's construction), they ensure that no three distinct points are collinear, which geometrically excludes the required dependencies [s:015][s:017]. This allows the code to maintain distance $d$ with only $d-3$ checks, achieving a redundancy of $(d-3)\log_q n + O(\sqrt{\log n})$ [s:002][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Moment Checksums:** The code is defined by a symbol sum and $d-3$ moment sums $\sum u_i x_i^j$ for $j=1, \dots, d-3$ modulo a prime $p$ [s:011]. This setup ensures that any two codewords differing in $d-2$ or fewer positions are distinct [s:012].
2.  **Dependency Analysis:** A failure occurs if two words differ in exactly $d-1$ positions, creating a "dependency" relation $\sum_{i=1}^{d-1} \delta_i x_i^j = 0$ for $0 \le j \le d-3$ [s:012][s:032]. The Yekhanin-Dumer affine-line theorem states that such dependencies imply the locators $x_i$ lie on an affine line over $\mathbb{F}_p$ [s:013][s:039].
3.  **Geometric Exclusion:** To prevent these dependencies, the locators must be chosen from a set $S$ containing no such collinear configurations [s:013]. The authors identify that these dependencies correspond to specific ratios $y_1 = (x_3-x_1)/(x_2-x_1)$ [s:014].
4.  **Real Lifts:** The authors prove that for suitable primes $p$, the relevant ratios are reductions of a finite set of real algebraic numbers (real lifts) [s:016]. They work in a number field $E$ containing these lifts [s:017].
5.  **Sphere Construction:** They construct a large set of points on a sphere in $E$ using Behrend's pigeonhole principle on grid points [s:015][s:025]. Since a line intersects a sphere in at most two points, no three distinct locators in $S$ can be collinear [s:015][s:026].
6.  **Reduction:** The sphere points are reduced modulo $p$ to form the locators in $\mathbb{F}_{p^m}$ [s:017]. The "algebraic integer" coordinates ensure that the congruences required for dependencies would imply equalities in $\mathbb{R}$, which is impossible for distinct points on a sphere [s:017].

## 5. Concrete Walkthrough / Core Equation
We verify the geometric core of the construction: that three distinct points on a sphere cannot form a weighted average that lands back on the sphere (which would imply a dependency). This corresponds to the "No carries" and "Three points of a sphere are not collinear" logic in [s:026].

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] Setup: 3 points on a sphere of radius sqrt(3) in 3D
# Points u, v, w are distinct grid points on the sphere ||x||^2 = 3
u = np.array([1, 1, 1])
v = np.array([1, -1, -1])
w = np.array([-1, 1, -1])

# [d:toy_check] Verify they are on the sphere
assert np.dot(u, u) == 3
assert np.dot(v, v) == 3
assert np.dot(w, w) == 3

# [d:toy_check] Attempt to form a weighted average (dependency)
# We check if w can be written as lambda*u + (1-lambda)*v
# This implies w - v = lambda * (u - v)
# We check if (w - v) is parallel to (u - v)
diff_wv = w - v
diff_uv = u - v

# [d:toy_check] Check for parallel vectors (collinearity)
# Cross product is zero if and only if vectors are parallel
cross = np.cross(diff_wv, diff_uv)

# [d:toy_check] Assert they are NOT collinear (cross product is non-zero)
# This proves w is NOT on the line segment connecting u and v
assert not np.all(cross == 0), "Points should not be collinear"

# [d:toy_check] Verify the algebraic identity from [s:026]:
# lambda(1-lambda)||u-v||^2 = 0 implies u=v for lambda in (0,1)
# Since u != v, ||u-v||^2 > 0.
dist_sq = np.dot(diff_uv, diff_uv)
assert dist_sq > 0
```

## 6. Verification & Where It Breaks
The construction is verified to achieve a redundancy coefficient of $d-3$ for all $q \ge 2$ and $d \ge 4$ [s:002]. For $d=4$ and $d=5$, this matches the Hamming bound coefficient, meaning the redundancy is determined up to lower-order terms [s:002]. The code is provably better than linear codes for $d=4$ and $q>2$, where linear codes require a coefficient of approximately $1.084$ (for $q=3$), whereas this construction achieves $1$ [s:007]. However, for $d=6$, the construction gives coefficient $3$, while the Hamming bound suggests $2$, leaving a gap [s:006]. The method relies on the "affine-line theorem" which requires the characteristic $p$ to be sufficiently large ($p > (r+2)K$) [s:039]. If $p$ is too small, the "real lift" argument via Chebotarev's theorem may not apply, or the dependencies might not be confined to affine lines in the same way [s:016][s:039]. Additionally, the construction is nonlinear and does not yield positive packing density or asymptotically perfect codes [s:006].
