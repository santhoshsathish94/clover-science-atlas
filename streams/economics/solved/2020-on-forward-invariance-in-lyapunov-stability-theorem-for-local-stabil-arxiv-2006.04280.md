---
schema_version: '2.1'
id: ARXIV-2006.04280
kind: solved_problem
title: On forward invariance in Lyapunov stability theorem for local stability
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 16d127af908bf8ca75d88bdf3ab7bc770c543b7c23322f9fa60331f94e735c83
one_sentence_insight: A monotone-decrease neighborhood for a Lyapunov function is
  not automatically a basin of attraction because solution paths can escape it, but
  a smaller forward-invariant neighborhood can always be constructed inside it.
the_trick: 'Define a distance-based cutoff set X''_0 at half the boundary distance
  d̄/2 from the equilibrium, then compute the minimum Lyapunov value w̄ on that set.
  Carve out a sublevel set X'''' = W⁻¹([0, w̄/2)) ∩ X'' that is provably forward invariant
  by contradiction: any escaping path must cross a boundary where W ≥ w̄, contradicting
  the monotone-decrease bound W < w̄/2.'
counterfactual: Without this construction, proving local stability requires tracking
  each solution path individually to confirm it never leaves the monotone-decrease
  neighborhood, defeating the purpose of using a Lyapunov function as an intuitive
  shortcut. For transitivity, intermediate sets lack verifiable invariance, making
  chained convergence arguments unsound.
enabling_conditions:
- X' must be open and X (the state space) must be compact, ensuring d̄ > 0 exists
  by the maximum theorem
- Lyapunov function W must be Lipschitz continuous on X' and rate function W̃ must
  be lower semicontinuous to guarantee minimum w̄ exists on compact X'_0
- Carathéodory solutions must be continuous in t, enabling the intermediate value
  argument on d_*(x_t)
- For transitivity, composite condition W̃₁ + W̃₂ ≤ 0 must hold throughout X₁ (not
  just X₂)
problem_structure:
  objects: 'A dynamical system on a compact state space X with equilibrium set X*,
    a Lyapunov function W: X'' → ℝ≥0 defined on an open neighborhood X'' of X*, a
    rate function W̃ bounding the time derivative DW·ẋ, and the distance function
    d_*(x) measuring proximity to X*.'
  unknown: A forward-invariant open neighborhood X'' ⊂ X' of X* such that every solution
    starting in X'' remains in X'' for all future time, constructed purely from W,
    W̃, and geometric data without tracking individual trajectories.
  constraints: W must decrease monotonically along all Carathéodory solutions within
    X' (DW(x)·f(x) ≤ W̃(x) for all x ∈ X'). The state space X is compact. W is Lipschitz
    continuous; W̃ is lower semicontinuous. X' is open.
  objective: Construct X'' explicitly from W, W̃, and the geometry of X' so that forward
    invariance is proved by contradiction using the integral bound on W, eliminating
    the need for direct trajectory analysis.
  regime: Local stability analysis in continuous-time dynamical systems (including
    evolutionary game theory and economics), where equilibria are interior points
    of a compact state space and Lyapunov functions are constructed locally.
  invariants: The Lyapunov function W is non-increasing along any solution within
    X'. The distance d_*(x_t) to the equilibrium set is continuous in t. The minimum
    w̄ on the cutoff set X'_0 is a fixed positive constant determined solely by W
    and the geometry of X'.
failed_attempts:
- approach: Direct application of Lyapunov's direct method assuming the monotone-decrease
    neighborhood is itself a basin of attraction
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Even if W decreases within X', a solution path may escape X' entirely,
    after which the decrease condition no longer applies, so the neighborhood is not
    guaranteed to be forward invariant or a true basin of attraction.
  span: s:004
- approach: Prior Lyapunov theorems (e.g., Theorem 7 in Zusai 2020) requiring every
    Carathéodory solution to satisfy Ẇ(x_t) ≤ W̃(x_t) for almost all t ∈ [0,∞)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The pointwise condition DW(x)·f(x) ≤ W̃(x) only implies the trajectory-level
    integral bound if X' is already forward invariant, creating a circular dependency
    that reintroduces the path-tracking burden Lyapunov's method was meant to avoid.
  span: s:014
- approach: Transitivity theorems requiring X₁ to be forward invariant and X₂ to be
    forward and strongly negative invariant
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The invariance conditions on intermediate sets X₁ and X₂ are difficult
    to verify in practice and may not hold for basins found via Lyapunov functions,
    making the chained convergence argument unsound without additional assumptions.
  span: s:018
operator_interface:
  requires:
  - A continuously differentiable Lyapunov function W with strictly negative derivative
    rate W-tilde on an open neighborhood X' of the target set X*
  - Compactness of the ambient state space X to guarantee positive minimum distance
    bar_d from X\\X' to X*
  - For transitivity, a cross-condition W-tilde_1 + W-tilde_2 <= 0 on the full domain
    X_1 (not just on the intermediate set X_2)
  produces:
  - A provably forward-invariant open sublevel set X'' = W^{-1}([0, bar_w/2)) ∩ X'
    contained in X'
  - A composite Lyapunov function W = 2W_1 + W_2 certifying transitive stability without
    invariance conditions on intermediate sets
  conflicts_with:
  - Non-compact ambient space X where bar_d may be zero or undefined
  - Non-open neighborhood X' where the sublevel-set intersection fails to be open
  - Discontinuous or non-Carathéodory solution paths where the intermediate value
    argument on d_*(x_t) breaks
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'Given a monotonically decreasing scalar function on a neighborhood
    of a fixed-point set, construct a strictly smaller sublevel-set intersection with
    a distance-based cutoff that is provably forward invariant under the system dynamics,
    thereby converting a local decrease certificate into a basin-of-attraction certificate.

    '
  before_state: 'An open neighborhood X'' of a fixed-point set X* in a compact space,
    equipped with a Lyapunov-type function W that decreases along all solution paths
    within X'', but where X'' itself may not be forward invariant (paths can escape).

    '
  obstacle: 'Monotone decrease of W within X'' does not guarantee that solution paths
    remain in X'' forever; without forward invariance, the decrease condition ceases
    to apply after escape, so X'' cannot be certified as a basin of attraction. For
    transitivity, intermediate sets lack verifiable invariance conditions.

    '
  transformation: '(1) Compute bar_d = min distance from X\\X'' to X* (positive by
    compactness). (2) Define X''_0 as the compact set of points in the closure of
    X'' at distance >= bar_d/2 from X*. (3) Compute bar_w = min of W on X''_0 (positive
    since X''_0 excludes X*). (4) Define X'''' = W^{-1}([0, bar_w/2)) ∩ X''. (5) Prove
    forward invariance by contradiction: any escaping path must cross distance bar_d,
    where W >= bar_w, contradicting the integral bound W < bar_w/2. For transitivity,
    form composite W = 2W_1 + W_2 with cross-condition W-tilde_1 + W-tilde_2 <= 0
    on the full domain.

    '
  invariant_exploited: 'Continuity of Carathéodory solutions in time enables an intermediate-value
    argument on the distance function d_*(x_t); the strict positivity of W off X*
    combined with monotone decrease creates a contradiction at any hypothetical boundary-crossing
    time.

    '
  cost_paid: 'The constructed forward-invariant set X'''' is strictly smaller than
    X'' (shrunk by a factor of 1/2 in the Lyapunov sublevel threshold), yielding a
    conservative basin estimate; requires compactness of the ambient space and openness
    of X''; for transitivity, requires the stronger cross-condition on the full domain
    rather than just the intermediate set.

    '
  preconditions:
  - Ambient state space X is compact
  - Neighborhood X' is open
  - Lyapunov function W is continuous and positive definite on X' with W = 0 on X*
  - Derivative rate W-tilde is lower semicontinuous (ensuring minimum bar_w exists
    on compact X'_0)
  - Solutions are Carathéodory (absolutely continuous, satisfying the ODE almost everywhere)
  failure_modes:
  - Non-compact ambient space where bar_d = inf distance may be zero, making X'_0
    empty or X'' trivial
  - Non-open X' where the intersection W^{-1}([0, bar_w/2)) ∩ X' is not open, breaking
    the neighborhood requirement
  - Discontinuous solution paths where the intermediate value theorem on d_*(x_t)
    does not apply, invalidating the contradiction argument
  - For transitivity, failure of the cross-condition W-tilde_1 + W-tilde_2 <= 0 on
    all of X_1, allowing the composite function to increase outside the intermediate
    set
sources:
- id: ARXIV-2006.04280
  title: On forward invariance in Lyapunov stability theorem for local stability
  url: https://arxiv.org/abs/2006.04280
solves:
- P-on-forward-invariance-in-lyapunov-stability-theorem-for-
uses:
- lyapunov_sublevel_set_construction
- distance_based_compact_cutoff
- composite_lyapunov_weighting
breaks_obstacle:
- monotone_decrease_neighborhood_not_forward_invariant
- transitivity_requires_intermediate_invariance
depends_on: []
combines_with:
- ARXIV-2303.10243
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.32
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A monotone-decrease neighborhood for a Lyapunov function is not automatically a basin of attraction because solution paths can escape it, but a smaller forward-invariant neighborhood can always be constructed inside it [s:001][s:004].
- **The Trick:** Define a distance-based cutoff set $X'_0$ at half the boundary distance $\bar{d}/2$, then use the minimum Lyapunov value $\bar{w}$ on that set to carve out a sublevel set $X'' = W^{-1}([0, \bar{w}/2)) \cap X'$ that is provably forward invariant [s:028][s:030].
- **Counterfactual:** Without this construction, proving local stability requires tracking each solution path individually to confirm it never leaves the monotone-decrease neighborhood, defeating the purpose of using a Lyapunov function as an intuitive shortcut [s:004][s:007].

## 1. What Was the Problem?
When applying Lyapunov's direct method to prove local stability, researchers find a neighborhood where a Lyapunov function decreases monotonically and assume this neighborhood is a basin of attraction [s:003]. However, a basin of attraction must be forward invariant—every solution path starting inside must remain inside forever [s:004]. Even if the Lyapunov function decreases within a neighborhood, a solution path may escape that neighborhood, after which the Lyapunov decrease condition no longer applies [s:004]. This gap was overlooked in practice, including in evolutionary game theory papers on local stability of equilibria [s:004][s:022]. The problem extends to transitivity: if $W_1$ drives convergence to $X_2$ and $W_2$ drives convergence to $X^*$ within $X_2$, one cannot conclude $X^*$ is stable in $X_1$ without additional invariance assumptions on intermediate sets [s:005][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard Lyapunov stability theorems require monotone decrease along every solution path starting in the neighborhood, which implicitly demands forward invariance [s:011][s:014]. Prior versions like Theorem 7 in Zusai (2020) imposed the stronger condition that every Carathéodory solution satisfies $\dot{W}(\x_t) \le \tilde{W}(\x_t)$ for almost all $t \in [0,\infty)$, which only follows from the pointwise condition if $X'$ is already forward invariant [s:014]. Verifying forward invariance requires examining the dynamic system's trajectories directly, reintroducing the path-tracking burden that Lyapunov's method was meant to avoid [s:004][s:006]. For transitivity theorems, prior results required $X_1$ to be forward invariant and $X_2$ to be forward and strongly negative invariant—conditions that are difficult to verify and may not hold for basins found via Lyapunov functions [s:005][s:018].

## 3. What Solution Worked
The paper constructs a smaller forward-invariant neighborhood $X''$ from any monotone-decrease neighborhood $X'$ by combining a distance-based cutoff with a Lyapunov sublevel set [s:007][s:024]. The construction uses $\bar{d}$, the minimum distance from the complement of $X'$ to the equilibrium set $X^*$, and $\bar{w}$, the minimum of $W$ on the set $X'_0$ of points in $\overline{X'}$ at distance $\ge \bar{d}/2$ from $X^*$ [s:026][s:029]. The forward-invariant set is $X'' = W^{-1}([0, \bar{w}/2)) \cap X'$, which is an open neighborhood of $X^*$ [s:030]. For transitivity, the paper constructs a composite Lyapunov function $W = 2W_1 + W_2$ with rate $\tilde{W} = 2\tilde{W}_1 + \tilde{W}_2$, requiring only that $\tilde{W}_1 + \tilde{W}_2 \le 0$ throughout $X_1$ rather than invariance conditions on intermediate sets [s:035][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define $d_*(\x) = \min_{\x^* \in X^*} d(\x, \x^*)$, the distance from any point to the equilibrium set, which is continuous and positive off $X^*$ [s:025].
2. Compute $\bar{d} = \min_{\x \in \mathcal{X} \setminus X'} d_*(\x) > 0$, the shortest distance from outside $X'$ to $X^*$, guaranteed positive by compactness [s:026].
3. Construct $X'_0 = \overline{X'} \cap d_*^{-1}([\bar{d}/2, \infty))$, a compact nonempty set of points in $\overline{X'}$ far from $X^*$ [s:028].
4. Compute $\bar{w} = \min_{\x \in X'_0} W(\x) > 0$, the minimum Lyapunov value on $X'_0$, which is strictly positive because $X'_0$ excludes $X^*$ [s:029].
5. Define $X'' = W^{-1}([0, \bar{w}/2)) \cap X'$, an open neighborhood of $X^*$ contained in $d_*^{-1}([0, \bar{d}/2))$ [s:030].
6. Prove forward invariance by contradiction: if a path escapes $X''$, it must either leave $X'$ (requiring $d_* \ge \bar{d}$) or have $W \ge \bar{w}/2$; continuity forces a first time $\bar{T}$ where $d_*(\x_{\bar{T}}) = \bar{d}$, at which $W(\x_{\bar{T}}) \ge \bar{w}$, contradicting the integral bound $W(\x_{\bar{T}}) \le W(\x_0) + \int_0^{\bar{T}} \tilde{W}(\x_\tau) d\tau \le W(\x_0) < \bar{w}/2$ [s:031][s:033][s:034].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a 1D system $\dot{x} = -x$ with equilibrium $X^* = \{0\}$ on $\mathcal{X} = [-2, 2]$. Let $W(x) = x^2$ and $\tilde{W}(x) = -2x^2$. The Lyapunov condition $DW(x)\dot{x} = 2x \cdot (-x) = -2x^2 \le \tilde{W}(x) = -2x^2$ holds with equality. Take $X' = (-2, 2)$. Then $\bar{d} = 2$ (distance from boundary to origin), $X'_0 = \{x : |x| \ge 1\} \cap [-2,2]$, and $\bar{w} = \min_{|x| \ge 1} x^2 = 1$. The forward-invariant set is $X'' = \{x : x^2 < 1/2\} = (-1/\sqrt{2}, 1/\sqrt{2})$. Any solution starting in $X''$ satisfies $|x_t| = |x_0|e^{-t} < 1/\sqrt{2}$ for all $t \ge 0$, confirming forward invariance [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# System: dx/dt = -x, W(x) = x^2, Wtilde(x) = -2x^2
# X' = (-2, 2), X* = {0}
# bar_d = 2, X'_0 = {|x| >= 1} ∩ [-2,2], bar_w = min(x^2 for |x|>=1) = 1
# X'' = {x : x^2 < 0.5} = (-1/sqrt(2), 1/sqrt(2))

bar_d = 2.0
bar_w = 1.0  # min of x^2 on {|x| >= 1}
threshold = bar_w / 2.0  # 0.5

# Simulate solution starting at x0 = 0.7 (inside X'' since 0.7^2 = 0.49 < 0.5)
x0 = 0.7
assert x0**2 < threshold, "x0 should be in X''"

# Solution: x(t) = x0 * exp(-t)
t_vals = np.linspace(0, 100, 10000)
x_t = x0 * np.exp(-t_vals)

# Verify forward invariance: |x_t| < 1/sqrt(2) for all t >= 0
assert np.all(np.abs(x_t) < np.sqrt(threshold)), "Forward invariance violated"

# Verify Lyapunov decrease: W(x_t) = x0^2 * exp(-2t) is monotonically decreasing
W_t = x_t**2
assert np.all(np.diff(W_t) <= 0), "Lyapunov function not decreasing"

# Verify that a point at distance bar_d/2 = 1 has W >= bar_w
assert 1.0**2 >= bar_w, "bar_w should be minimum on X'_0"

# Verify escape would require W >= bar_w/2 at boundary crossing
# At d_* = bar_d = 2: W = 4 >= bar_w = 1, which contradicts W < bar_w/2 = 0.5
assert 4.0 >= bar_w, "Boundary point should have W >= bar_w"

print("All assertions passed: forward invariance and Lyapunov decrease confirmed.")
```

## 6. Verification & Where It Breaks
The construction requires $X'$ to be open and $\mathcal{X}$ to be compact, ensuring $\bar{d} > 0$ exists by the maximum theorem [s:026]. The Lyapunov function $W$ must be Lipschitz continuous on $X'$ and the rate function $\tilde{W}$ must be lower semicontinuous to guarantee the minimum $\bar{w}$ exists on the compact set $X'_0$ [s:011][s:015][s:029]. The proof relies on Carathéodory solutions being continuous in $t$, which allows the intermediate value argument on $d_*(\x_t)$ [s:031][s:033]. For the transitivity theorem, condition c) ($\tilde{W}_1 + \tilde{W}_2 \le 0$ on all of $X_1$) is essential—it suppresses the case where $W_2$ might be increasing outside $X_2$ [s:019]. Without this condition, the composite function $W = 2W_1 + W_2$ might not satisfy the Lyapunov decrease requirement, and the construction fails [s:035]. The method does not apply when $X'$ is not open or when $\mathcal{X}$ is not compact, as $\bar{d}$ could be zero or undefined [s:026].
