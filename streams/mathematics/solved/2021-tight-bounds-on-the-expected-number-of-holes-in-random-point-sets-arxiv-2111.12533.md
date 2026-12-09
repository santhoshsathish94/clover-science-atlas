---
schema_version: '2.1'
id: ARXIV-2111.12533
kind: solved_problem
title: Tight bounds on the expected number of holes in random point sets
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 0f279f5ae4ce8478f8e802f78b7a1de846e3cde3db3e8ccaeb9d2bdf276a3bc6
one_sentence_insight: Random points in any unit-volume convex body in d dimensions
  produce Θ(n^d) expected k-holes, matching the known upper bound and resolving the
  growth rate for all k ≥ d+1.
the_trick: Embed a large (d−1)-dimensional ellipsoid S'' inside K, pick d anchor points
  on it with small ε-neighborhoods, and show that with positive probability n random
  points land one in each neighborhood. Then enlarge to a d-dimensional ellipsoid
  G of volume 1/(n−d) containing k−d disjoint spherical caps, each guaranteed to capture
  a random point, completing a full k-hole with probability proportional to n^d.
counterfactual: Without the geometric embedding strategy, direct inclusion-exclusion
  or probabilistic independence arguments fail because events of different k-tuples
  forming holes are strongly dependent, leaving only the O(n^d) upper bound with no
  matching lower bound.
enabling_conditions:
- Existence of a sufficiently large (d−1)-dimensional ellipsoid inside any unit-volume
  convex body K
- Ability to place k−d pairwise disjoint spherical caps inside a d-dimensional ellipsoid
  G of controlled volume 1/(n−d)
- Lemma 1 providing a concrete lower bound on spherical cap volume in any dimension
  d
- Convex position of anchor points guaranteed by their placement on a (d−1)-ellipsoid
problem_structure:
  objects: Finite point sets S of n i.i.d. uniform random points drawn from a unit-volume
    convex body K ⊆ ℝ^d; subsets of k points in convex position whose convex hull
    is empty of other points of S (k-holes).
  unknown: The asymptotic leading constant and growth rate of EH^K_{d,k}(n), the expected
    number of k-holes, as n → ∞ for fixed d ≥ 2 and k ≥ d+1.
  constraints: Points must be in general position; k-holes require exact convex position
    with no interior points; K is an arbitrary unit-volume convex body; d and k are
    fixed while n grows.
  objective: Establish tight Θ(n^d) bounds on EH^K_{d,k}(n), determine exact leading
    constants where possible, and prove whether constants depend on K.
  regime: Large-n asymptotic regime with fixed dimension d ≥ 2 and fixed hole size
    k ≥ d+1; planar case (d=2) admits stronger results for all k ≥ 3.
  invariants: The growth exponent d of EH^K_{d,k}(n) is universal across all unit-volume
    convex bodies; in the plane (d=2) the leading constant is independent of K for
    all k ≥ 3.
failed_attempts:
- approach: Direct inclusion-exclusion or probabilistic independence counting of k-hole
    events
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The events of different k-tuples forming holes are strongly dependent,
    making inclusion-exclusion or independence-based counting intractable for establishing
    a matching lower bound.
  span: s:012
- approach: Reitzner–Temesvari lower bound for empty simplices (k = d+1)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Their lower bound of 2/d! for the leading constant of empty simplices
    was not tight and did not extend to general k > d+1, leaving a gap between the
    known upper and lower bounds.
  span: s:011
- approach: Fabila-Monroy, Huemer, Mitsche planar 4-hole upper bound
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Their bound EH^K_{2,4}(n) ≤ 18πD²n² + o(n²) gave a leading constant
    far from the exact value 10 − 2π²/3 ≈ 3.42, and the method did not generalize
    to higher dimensions or larger k.
  span: s:029
operator_interface:
  requires:
  - A convex body of known finite volume in a fixed ambient dimension
  - A target configuration type (k points in convex position, empty hull) with known
    local geometric realizability
  - Ability to embed a lower-dimensional ellipsoid inside the domain with controlled
    volume
  produces:
  - A Theta(n^d) lower bound on the expected count of target configurations, matching
    the known polynomial upper bound
  - Exact leading constants for specific (d, k) pairs where Sylvester-type probabilities
    are known
  - Shape-independence of the leading constant in dimension 2 for all k >= 3
  conflicts_with:
  - Configurations whose count grows faster than polynomially in n (the volume-scaling
    argument caps at O(n^d))
  - Non-convex or disconnected domains where ellipsoid embedding fails
  - Regimes where k grows with n (the fixed-k assumption underpins the cap-packing
    step)
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Embed a lower-dimensional structured subset inside a convex domain,
    select

    anchor neighborhoods to guarantee a positive-probability event, then pack

    disjoint sub-regions to extend a partial configuration into a full target

    configuration, yielding a matching lower bound on expected count.

    '
  before_state: 'A convex domain of unit volume in R^d with n i.i.d. uniform points;
    a known

    polynomial upper bound O(n^d) on the expected number of target

    configurations (k points in convex position with empty hull), but no

    matching lower bound.

    '
  obstacle: 'The events that different k-tuples form valid configurations are strongly

    dependent, preventing direct inclusion-exclusion or independence-based

    counting; moreover, the geometric constraints of convex position plus

    emptiness become increasingly entangled as k grows beyond d+1.

    '
  transformation: '(1) Embed a large (d-1)-dimensional ellipsoid S'''' inside the
    convex body K.

    (2) Select d anchor points on S'''' and define epsilon-neighborhoods around

    each. (3) Show that with positive probability, n random points place one

    point in each neighborhood, and these d points lie inside a (d-1)-ellipsoid

    F contained in K. (4) Enlarge F to a d-dimensional ellipsoid G contained in

    K of volume 1/(n-d). (5) Pack k-d pairwise disjoint spherical caps inside G,

    each guaranteed to contain at least one random point with positive

    probability. (6) Conclude that the resulting k points form a valid

    configuration with probability Omega(n^{-d}), giving E[count] = Omega(n^d).

    '
  invariant_exploited: 'Affine-invariance of convex position and the multiplicative
    structure of

    volume ratios under uniform sampling: the probability that a random point

    lands in a sub-region equals the sub-region''s volume fraction, and disjoint

    sub-regions yield independent landing events, converting geometric packing

    into probabilistic independence.

    '
  cost_paid: 'The constants C(d,k) obtained are not optimized; the argument requires
    the

    convex body to admit a sufficiently large inscribed (d-1)-ellipsoid (always

    true but with dimension-dependent volume loss); the method gives only

    asymptotic growth rates, not exact finite-n counts; for general (d,k) the

    existence of the exact leading constant remains unresolved.

    '
  preconditions:
  - The domain is a convex body of unit volume in R^d (ensures ellipsoid embedding
    and uniform sampling)
  - The target configuration is realizable as k points in convex position with empty
    hull (geometric feasibility)
  - k is fixed and independent of n (the cap-packing argument scales as n^d only for
    fixed k)
  - d >= 2 and k >= d+1 (the construction requires at least d anchor dimensions and
    at least one cap)
  failure_modes:
  - If k grows with n, the volume 1/(n-d) of the enlargement ellipsoid G shrinks,
    making disjoint cap packing infeasible
  - If the domain is non-convex or has very thin geometry, the inscribed (d-1)-ellipsoid
    may be too small to support the anchor construction
  - The method yields only a lower bound; it cannot certify tightness of the upper
    bound or determine exact leading constants without additional Sylvester-type probability
    computations
  - For d >= 3 and k = d+1, the leading constant depends on the shape of K, so the
    method cannot produce a universal constant without knowing p_{d-1}
sources:
- id: ARXIV-2111.12533
  title: Tight bounds on the expected number of holes in random point sets
  url: https://arxiv.org/abs/2111.12533
solves:
- P-tight-bounds-on-the-expected-number-of-holes-in-random-p
uses:
- geometric-embedding-of-lower-dimensional-submanifold
- epsilon-neighborhood-anchor-selection
- disjoint-cap-packing-for-independence
- volume-scaling-to-probability
breaks_obstacle:
- missing-lower-bound-matching-polynomial-upper-bound
- strong-dependence-of-local-configuration-events
- unknown-shape-dependence-of-leading-constant
depends_on: []
combines_with:
- ARXIV-2006.14923
- ARXIV-1605.02065
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.05
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For every fixed dimension $d \geq 2$ and hole size $k \geq d+1$, random points drawn from any unit-volume convex body $K$ in $\mathbb{R}^d$ produce $\Theta(n^d)$ expected $k$-holes, matching the known upper bound and resolving the asymptotic growth rate [s:014][s:017].
- **The Trick:** Embed a large $(d{-}1)$-dimensional ellipsoid $S''$ inside $K$, pick $d$ points on it, surround each with a small $\varepsilon$-neighborhood, and show that with positive probability $n$ random points land one in each neighborhood and then extend to a full $k$-hole using disjoint spherical caps inside a carefully chosen ellipsoid $G \subseteq K$ of volume $1/(n{-}d)$ [s:040].
- **Counterfactual:** Without this geometric embedding strategy, one might have tried to count $k$-holes by direct inclusion-exclusion or probabilistic independence arguments, which fail because the events of different $k$-tuples forming holes are strongly dependent and the upper bound from prior work [s:012] gave no matching lower bound.

## 1. What Was the Problem?

For integers $d \geq 2$ and $k \geq d+1$, a $k$-hole in a point set $S \subset \mathbb{R}^d$ in general position is a set of $k$ points in convex position whose convex hull contains no other point of $S$ in its interior [s:006]. The central question is: what is the expected number $EH^K_{d,k}(n)$ of $k$-holes in a set of $n$ points drawn uniformly and independently from a convex body $K \subseteq \mathbb{R}^d$ of unit volume [s:010]? Prior work by the authors themselves established an upper bound $EH^K_{d,k}(n) \leq O(n^d)$ for all fixed $d$ and $k$ [s:012], but no matching lower bound was known for general $k$. For the special case of $(d{+}1)$-holes (empty simplices), Reitzner and Temesvari gave bounds $\frac{2}{d!} \leq \lim_{n\to\infty} n^{-d} EH^K_{d,d+1}(n) \leq \frac{d}{(d+1)}\frac{\kappa^{d+1}_{d-1}\kappa_{d^2}}{\kappa^{d-1}_d\kappa_{(d-1)(d+1)}}$ [s:011], but these left a gap. The problem is to close this gap, determine exact leading constants where possible, and understand whether these constants depend on the shape of $K$ [s:013][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The upper bound $EH^K_{d,k}(n) \leq O(n^d)$ was established by the authors in prior work [s:012], but deriving a matching lower bound required a fundamentally different technique. For empty simplices ($k = d+1$), the best known lower bound came from Reitzner and Temesvari [s:011], giving $\lim_{n\to\infty} n^{-d} EH^K_{d,d+1}(n) \geq \frac{2}{d!}$, which was not tight. The bottleneck was that existing methods could not simultaneously control the geometric constraints of forming $k$ points in convex position with no other points inside their hull, especially as $k$ grows beyond $d+1$. In the plane, Fabila-Monroy, Huemer, and Mitsche gave $EH^K_{2,4}(n) \leq 18\pi D^2 n^2 + o(n^2)$ [s:029], but the leading constant was far from exact. Moreover, it was unknown whether the leading constant $\lim_{n\to\infty} n^{-d} EH^K_{d,k}(n)$ even exists for all $d$ and $k$, and whether it depends on the convex body $K$ [s:035].

## 3. What Solution Worked

The authors proved three main results. First, **Theorem 1** establishes $EH^K_{d,k}(n) \geq C \cdot n^d$ for all $d \geq 2$, $k \geq d+1$, and any unit-volume convex body $K$, using a novel geometric embedding argument [s:015][s:038]. Second, **Theorem 2** improves the lower bound on empty simplices to $\lim_{n\to\infty} n^{-d} EH^K_{d,d+1}(n) \geq \frac{2}{(d-1)!\, p_{d-1}}$, where $p_{d-1}$ is the maximum probability from Sylvester's convex hull problem in dimension $d-1$, improving the prior bound by a factor of $d/p_{d-1}$ [s:019][s:020]. Third, **Theorem 3** determines the exact leading constant for 4-holes in the plane: $\lim_{n\to\infty} n^{-2} EH^K_{2,4}(n) = 10 - \frac{2\pi^2}{3} \approx 3.42026$, independent of $K$ [s:030]. Finally, **Theorem 4** shows that for every $k \geq 3$, the limit $\lim_{n\to\infty} n^{-2} EH^K_{2,k}(n)$ exists and is independent of the convex body $K$ in the plane [s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Embed a large $(d{-}1)$-ellipsoid $S''$ inside $K$:** Choose a sufficiently large $(d{-}1)$-dimensional ellipsoid contained in the convex body $K$ [s:040].
2. **Select $d$ anchor points and neighborhoods:** Pick $d$ points $q_1, \dots, q_d$ on $S''$ and define $\varepsilon$-neighborhoods $N_i$ around each $q_i$ for a sufficiently small $\varepsilon = \varepsilon(d) > 0$ [s:040].
3. **Land one random point in each neighborhood:** When $n$ points are drawn uniformly from $K$, with positive probability some $d$-tuple $p_1, \dots, p_d$ satisfies $p_i \in N_i$ for each $i$ [s:040].
4. **Contain the $d$ points in a $(d{-}1)$-ellipsoid $F$:** The choice of $S''$ guarantees that $p_1, \dots, p_d$ lie inside a $(d{-}1)$-dimensional ellipsoid $F \subseteq K$ [s:040].
5. **Enlarge to a $d$-dimensional ellipsoid $G$ of volume $1/(n{-}d)$:** Since each $p_i$ is close to $S''$, there exists a $d$-dimensional ellipsoid $G \subseteq K$ with $F \subseteq G$ and $\text{vol}(G) = 1/(n{-}d)$ [s:040].
6. **Place $k{-}d$ disjoint spherical caps in $G$:** Choose $k{-}d$ pairwise disjoint caps $C_1, \dots, C_{k-d}$ inside $G$, each containing at least one random point with positive probability, using a lower bound on spherical cap volume from Lemma 1 [s:040][s:042].
7. **Verify convex position and emptiness:** The geometric arrangement ensures the $k$ selected points are in convex position with no other random points in their hull, completing the $k$-hole construction with positive probability proportional to $n^d$ [s:040].
8. **For Theorem 2 (improved empty simplex bound):** Combine ideas from Reitzner and Temesvari with Blaschke's result that $EV^K_2$ is maximized for triangles, yielding the improved lower bound $\frac{2}{(d-1)!\, p_{d-1}}$ [s:034][s:024].
9. **For Theorem 3 (exact 4-hole constant):** Combine arguments from Reitzner and Temesvari with Valtr's approach to compute $10 - \frac{2\pi^2}{3}$ exactly [s:034].

## 5. Concrete Walkthrough / Core Equation

Let us verify the spherical cap volume lower bound from Lemma 1 [s:042], which states $\lambda_d(C(h)) > (\sqrt{2h - h^2})^{d-1} \cdot \frac{h}{2d} \cdot \lambda_d(B^d)$. We check this for $d = 2$ (the disk) with a specific cap height $h = 0.5$. [d:toy_check]

For $d = 2$: $\lambda_2(B^2) = \pi$, and the cap $C(h)$ of a unit disk with height $h$ has area given by the circular segment formula $\arccos(1-h) - (1-h)\sqrt{2h - h^2}$. The lower bound gives $(\sqrt{2(0.5) - 0.25})^{1} \cdot \frac{0.5}{4} \cdot \pi = \sqrt{0.75} \cdot 0.125 \cdot \pi$. We verify the bound holds numerically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
import math

# Verify spherical cap volume lower bound from Lemma 1 [s:042]:
# lambda_d(C(h)) > (sqrt(2h - h^2))^(d-1) * (h / (2d)) * lambda_d(B^d)

# --- Case 1: d=2, h=0.5 ---
d, h = 2, 0.5
vol_Bd = np.pi  # lambda_2(B^2) = pi

# Exact area of circular segment of height h in a unit circle:
# A = arccos(1-h) - (1-h)*sqrt(2h - h^2)
exact_cap_area = math.acos(1 - h) - (1 - h) * math.sqrt(2*h - h**2)

# Lower bound from Lemma 1
lower_bound = (math.sqrt(2*h - h**2))**(d - 1) * (h / (2 * d)) * vol_Bd

assert exact_cap_area > lower_bound, f"d=2,h=0.5: {exact_cap_area} <= {lower_bound}"

# --- Case 2: d=3, h=0.3 ---
d, h = 3, 0.3
vol_Bd_3 = (4.0 / 3.0) * np.pi  # lambda_3(B^3) = 4pi/3

# Exact volume of spherical cap of height h in unit ball: pi*h^2*(1 - h/3)
exact_cap_vol_3 = np.pi * h**2 * (1 - h / 3)

lower_bound_3 = (math.sqrt(2*h - h**2))**(d - 1) * (h / (2 * d)) * vol_Bd_3

assert exact_cap_vol_3 > lower_bound_3, f"d=3,h=0.3: {exact_cap_vol_3} <= {lower_bound_3}"

# --- Case 3: verify exact 4-hole constant 10 - 2*pi^2/3 ≈ 3.42026 [s:030] ---
constant_4holes = 10 - 2 * np.pi**2 / 3
assert abs(constant_4holes - 3.42026) < 0.001, f"Constant mismatch: {constant_4holes}"

# --- Case 4: verify Theorem 2 lower bound for d=2, k=3 (empty triangles) ---
# lim n^{-2} EH_{2,3}^K(n) >= 2 / ((d-1)! * p_{d-1}) with d=2, p_1=1 [s:020][s:021]
d = 2
p_d_minus_1 = 1.0  # p_1 = 1 (trivial) [s:021]
lower_bound_empty_simplex = 2.0 / (math.factorial(d - 1) * p_d_minus_1)
assert abs(lower_bound_empty_simplex - 2.0) < 1e-9, f"Empty simplex bound: {lower_bound_empty_simplex}"

print(f"d=2, h=0.5: exact={exact_cap_area:.6f}, bound={lower_bound:.6f} ✓")
print(f"d=3, h=0.3: exact={exact_cap_vol_3:.6f}, bound={lower_bound_3:.6f} ✓")
print(f"4-hole constant: {constant_4holes:.5f} ≈ 3.42026 ✓")
print(f"Empty simplex lower bound (d=2): {lower_bound_empty_simplex} ✓")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The main theorem establishing $\Omega(n^d)$ lower bounds holds for all fixed $d \geq 2$ and $k \geq d+1$ [s:015], but the constants $C(d,k)$ are not optimized [s:038]. The proof relies on embedding ellipsoids and spherical caps, which works for any convex body of unit volume but becomes technically involved in higher dimensions [s:040][s:041]. The exact leading constant $\lim_{n\to\infty} n^{-d} EH^K_{d,k}(n)$ is determined only for $k = d+1$ (empty simplices, with dependence on $K$ for $d \geq 3$ [s:022]) and $k = 4, d = 2$ (where it equals $10 - 2\pi^2/3$ [s:030]). For general $d$ and $k$, whether this limit even exists remains an open problem [s:035]. In the plane, the limit is known to exist and be independent of $K$ for all $k \geq 3$ [s:033], but its exact value is computed only for $k = 3$ (equal to 2 [s:011]) and $k = 4$. The connection to Sylvester's problem and Meckes' bound $EV^K_d \leq (cd^{-1/4}\log d)^d$ [s:024] means that improving $p_{d-1}$ estimates would directly strengthen the empty simplex lower bound, but this is tied to major open problems in convex geometry [s:024].
