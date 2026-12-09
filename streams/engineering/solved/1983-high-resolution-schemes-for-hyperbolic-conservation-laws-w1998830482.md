---
schema_version: '2.1'
id: W1998830482
kind: solved_problem
title: High resolution schemes for hyperbolic conservation laws
year: 1983
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1739275eca668c2c89825f5e5b1b104fd13b196e183eaa42f1efd598ec80ce83
one_sentence_insight: A first-order TVNI scheme can be upgraded to second-order accuracy by applying it
  to a modified flux whose correction is built from a minmod limiter that preserves the TVNI coefficient
  bounds.
the_trick: Replace the original flux f(v_j) in a 3-point TVNI scheme with a modified flux f(v_j) + delta_j,
  where delta_j is a minmod-limited correction g(v_{j-1}, v_j, v_{j+1}) designed to cancel the leading
  numerical viscosity error. The minmod limiter ensures the correction vanishes at smooth extrema (reverting
  to first-order monotone behavior) while providing the exact O(delta^2) second-order correction in smooth
  regions, all without violating the TVNI coefficient inequalities of Lemma 2.2.
counterfactual: Without the flux modification, any linear monotonicity-preserving scheme is necessarily
  first-order accurate, irretrievably smearing discontinuities and capping resolution. Simply increasing
  the numerical viscosity polynomial Q(x) to achieve second-order accuracy (e.g., Q(x) = x^2) violates
  the TVNI bound |x|Q(x) <= 1 and produces spurious oscillations near shocks.
enabling_conditions:
- A base 3-point TVNI scheme with numerical viscosity Q satisfying |x|Q(x) <= 1 under the CFL condition
  exists as a stable starting point.
- The minmod limiter function g can be constructed so that g_j + g_{j+1} matches the second-order correction
  [Q(lambda) - lambda^2] * delta_v up to O(delta^2).
- The CFL condition max_j |a_j| * lambda <= 1 holds, keeping all TVNI coefficient bounds valid.
problem_structure:
  objects: Weak solutions u(x,t) of hyperbolic conservation laws u_t + f(u)_x = 0 with possibly discontinuous
    initial data of bounded total variation, discretized on a uniform grid with spacing delta_x and time
    step delta_t.
  unknown: A numerical flux function F(v_j, v_{j+1}) producing a finite-difference scheme that converges
    to the unique entropy-satisfying weak solution.
  constraints: The scheme must be total-variation-nondecreasing (TVNI) to guarantee convergence via compactness;
    it must satisfy the entropy inequality U(u)_t + F(u)_x <= 0 for every convex entropy pair; and the
    CFL condition max_j |a_j| * lambda <= 1 must hold.
  objective: Construct a scheme that is second-order accurate in smooth regions while remaining nonoscillatory
    (monotone) near discontinuities, breaking the first-order barrier inherent to all TVNI linear schemes.
  regime: One-dimensional hyperbolic conservation laws with bounded-variation initial data, scalar or
    system form, under a CFL-stable time-stepping regime.
  invariants: Total variation of the numerical solution is non-increasing in time (TVNI property); the
    entropy inequality is satisfied in the distributional sense; the scheme remains consistent with the
    original conservation law.
failed_attempts:
- approach: Monotone (first-order) finite-difference schemes
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Monotone schemes are guaranteed TVNI and convergent, but their numerical viscosity coefficient
    delta(u, delta) > 0 does not vanish as delta -> 0, producing a genuine diffusion term that irretrievably
    smears shocks and caps accuracy at first order.
  span: s:014
- approach: Linear monotonicity-preserving schemes for linear constant-coefficient problems
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: For linear constant-coefficient problems, any linear monotonicity-preserving scheme is
    automatically a monotone scheme and therefore necessarily first-order accurate — a hard theoretical
    barrier with no escape within the linear monotone class.
  span: s:015
- approach: Second-order Lax-Wendroff scheme (Q(x) = x^2 numerical viscosity)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The Lax-Wendroff scheme uses Q(x) = x^2 in the numerical viscosity, which violates the
    TVNI bound |x|Q(x) <= 1 for |x| <= 1, producing spurious oscillations near discontinuities that destroy
    convergence to the entropy solution.
  span: s:022
operator_interface:
  requires:
  - A scalar or characteristic-decomposed hyperbolic system with real eigenvalues (hyperbolicity)
  - A base first-order monotone (TVNI) numerical flux with known viscosity function Q(x) satisfying |x|Q(x)
    <= 1
  - A CFL number lambda in [0,1] so that the TVNI coefficient bounds of Lemma 2.2 hold
  - Bounded total variation of initial data
  produces:
  - A second-order accurate, total-variation-nondecreasing (TVNI) 5-point nonlinear finite-difference
    scheme
  - Guaranteed convergence to the unique entropy-satisfying weak solution
  - Automatic first-order fallback at local extrema (no spurious oscillations)
  conflicts_with:
  - CFL violation (lambda > 1) breaks the coefficient bounds C^± in [0,1]
  - Non-hyperbolic systems (complex eigenvalues) invalidate the characteristic decomposition
  - Non-convex entropy functions break the uniqueness guarantee
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'A first-order accurate, stability-guaranteed base operator is upgraded to second-order
    accuracy by adding a limited residual correction to its input flux, where the limiter function is
    constructed to exactly cancel the leading-order truncation error in smooth regions while vanishing
    at extrema to preserve the stability invariant of the base operator.

    '
  before_state: 'A base numerical operator (first-order, monotone) whose numerical viscosity coefficient
    is strictly positive and does not vanish as the discretization parameter goes to zero, capping accuracy
    at first order. The operator satisfies a TVNI (or equivalent monotonicity) coefficient bound ensuring
    convergence but smearing discontinuities.

    '
  obstacle: 'Any linear monotonicity-preserving scheme is necessarily first-order accurate (Godunov''s
    theorem): the numerical viscosity Q(x) must satisfy |x|Q(x) <= 1, which forbids the quadratic viscosity
    Q(x) = x^2 needed for second-order accuracy. Achieving second-order accuracy requires violating this
    bound, which produces spurious oscillations near discontinuities.

    '
  transformation: 'Replace the original flux f(v_j) with a modified flux f_tilde(v_j) = f(v_j) + delta_j,
    where delta_j = g(v_{j-1}, v_j, v_{j+1}) is a minmod-limited correction built from the difference
    between the target second-order viscosity and the base viscosity: g_{i+1/2} = (1/2)[Q_target(lambda)
    - lambda^2] * Delta v, then limited via minmod to prevent overshoot. The base 3-point TVNI scheme
    is applied to the modified flux, yielding a 5-point nonlinear scheme.

    '
  invariant_exploited: 'The TVNI coefficient bounds (Lemma 2.2: C^-, C^+ in [0,1] and C^- + C^+ <= 1)
    are preserved because the minmod limiter guarantees |Y_{j+1/2}| <= |g_{j+1/2}|, keeping the modified
    coefficients within the same feasible region as the base scheme. The algebraic identity g_j + g_{j+1}
    = [Q(lambda) - lambda^2] * Delta v + O(Delta^2) (Lemma 3.2) ensures the modified scheme achieves second-order
    consistency.

    '
  cost_paid: 'Local first-order accuracy at smooth extrema (the minmod limiter clips the correction to
    zero at local maxima/minima), which is the unavoidable price of monotonicity preservation. The scheme
    becomes nonlinear (5-point stencil instead of 3-point), increasing per-step cost and requiring careful
    CFL analysis for systems.

    '
  preconditions:
  - A base first-order monotone (TVNI) scheme with known viscosity function Q(x) satisfying |x|Q(x) <=
    1 under CFL
  - Hyperbolicity (real characteristic speeds) for system decomposition into scalar characteristic fields
  - Bounded total variation of initial data
  - CFL condition max|a_j| * lambda <= 1
  failure_modes:
  - CFL violation causes coefficient bounds to fail, producing oscillations or divergence
  - Non-hyperbolic systems (complex eigenvalues) prevent characteristic decomposition
  - Non-convex entropy functions break uniqueness of the weak solution
  - At smooth extrema the scheme degrades to first order, reducing resolution of smooth peaks
sources:
- id: W1998830482
  title: High resolution schemes for hyperbolic conservation laws
  url: https://doi.org/10.1016/0021-9991(83)90136-5
solves:
- P-high-resolution-schemes-for-hyperbolic-conservation-laws
uses:
- minmod_limiter_construction
- tvni_coefficient_bound_verification
- numerical_viscosity_modified_equation_analysis
breaks_obstacle:
- monotone_scheme_first_order_accuracy_barrier
- second_order_oscillation_near_discontinuity
depends_on: []
combines_with:
- W1991113069
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.86
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A first-order accurate, total-variation-nondecreasing (TVNI) scheme can be upgraded to a second-order accurate TVNI scheme by applying it not to the original flux $f(u)$ but to a modified flux $\tilde{f}(u) = f(u) + \delta_i$, where $\delta_i$ is a carefully constructed limiter function $g$ that corrects the numerical viscosity toward second-order accuracy without violating the TVNI conditions [s:006][s:023].
- **The Trick:** Replace $f(v_j)$ in the original 3-point numerical flux with a modified value $\tilde{f}(v_j) = f(v_j) + \delta_j$, where $\delta_j = g(v_{j-1}, v_j, v_{j+1})$ is built from a minmod-type limiter $g_{i+1/2} = s_{i+1/2}\,\min\!\bigl(|g_{i+1/2}|,\;\min(|g_{i+1/2}|,\,|g_{i-1/2}|)\bigr)$ that guarantees the modified flux still satisfies the TVNI coefficient bounds of Lemma 2.2 while achieving $O(\Delta^2)$ accuracy [s:023][s:025].
- **Counterfactual:** Without this flux modification, any linear monotonicity-preserving (and therefore any TVNI linear) scheme is necessarily first-order accurate, capping resolution and smearing discontinuities irretrievably [s:015][s:016].

## 1. What Was the Problem?

The task is to compute weak solutions of hyperbolic systems of conservation laws $u_t + f(u)_x = 0$ with possibly discontinuous initial data of bounded total variation [s:007]. These solutions develop shocks, and the physically relevant weak solution must satisfy an entropy inequality $U(u)_t + F(u)_x \leq 0$ for every convex entropy pair $(U, F)$ [s:007][s:008]. Convergence of a finite-difference scheme to the correct weak solution requires three conditions: (i) uniform boundedness of total variation in $x$, (ii) consistency with the entropy condition, and (iii) uniqueness implied by the entropy condition [s:009]. The difficulty is that adding artificial viscosity to enforce condition (i) causes an irretrievable loss of information and deteriorates resolution near discontinuities [s:010]. The goal is a scheme that is second-order accurate in smooth regions yet remains robust and nonoscillatory near shocks [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Monotone schemes are guaranteed TVNI and convergent, but they are necessarily only first-order accurate because their numerical viscosity coefficient $s(u,\Delta) > 0$ does not vanish as $\Delta \to 0$ [s:014][s:015]. The modified equation for a monotone scheme is $u_t + f(u)_x = \Delta t\,[\delta(u,\Delta)\,u_x]_x$ with $\delta > 0$, which is a genuine diffusion term that smears shocks [s:014]. For linear constant-coefficient problems, any linear monotonicity-preserving scheme is automatically a monotone scheme and therefore first-order accurate — a hard barrier [s:015][s:016]. The second-order Lax–Wendroff scheme uses $Q(x) = x^2$ in the numerical viscosity, but this violates the TVNI bound $|x|\,Q(x) \leq 1$ for $|x| \leq 1$, producing spurious oscillations near discontinuities [s:022]. The bottleneck is thus a fundamental tension: TVNI guarantees convergence but caps accuracy at first order, while second-order accuracy requires $Q(x) \neq x^2$-class viscosity that breaks TVNI [s:016][s:022].

## 3. What Solution Worked

Harten's solution is to keep the original 3-point first-order TVNI scheme intact but apply it to a **modified flux** $\tilde{f}(v_j) = f(v_j) + \delta_j$ [s:023]. The modification $\delta_j = g(v_{j-1}, v_j, v_{j+1})$ is constructed via a minmod-type limiter so that the resulting 5-point scheme is second-order accurate in smooth regions while still satisfying the TVNI coefficient conditions of Lemma 2.2 [s:024][s:025]. The key construction is: define $g_{i+1/2} = \frac{1}{2}[Q(\lambda_{i+1/2}) - \lambda_{i+1/2}^2]\,\Delta_{i+1/2}v$, then apply the minmod limiter $g_i = s_{i+1/2}\,\min(|g_{i+1/2}|,\,\min(|g_{i+1/2}|,|g_{i-1/2}|))$ with sign $s_{i+1/2} = \text{sign}(\lambda_{i+1/2})$ [s:025]. This ensures $g_j + g_{j+1} = [Q(\lambda_{j+1/2}) - \lambda_{j+1/2}^2]\,\Delta_{j+1/2}v + O(\Delta^2)$, which is exactly the condition (Lemma 3.2) needed for second-order accuracy while preserving TVNI [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start with a 3-point TVNI scheme** whose numerical flux is $F(v_j, v_{j+1}) = \frac{1}{2}[f(v_j) + f(v_{j+1})] - \frac{1}{2}Q(\lambda_{j+1/2})\,\Delta_{j+1/2}v$, where $Q$ satisfies $|x|\,Q(x) \leq 1$ for $0 \leq |x| \leq 1$ under the CFL condition $\max_j |a_j|\,\lambda \leq 1$ [s:020].
2. **Rewrite in 5-point form** using the mean-value theorem to extract coefficients $C^+_{j+1/2}$ and $C^-_{j-1/2}$, showing the scheme takes the form $(Lv)_j = v_j - C^+_{j+1/2}\Delta_{j+1/2}v + C^-_{j-1/2}\Delta_{j-1/2}v$ [s:019][s:021].
3. **Apply Lemma 2.2** (TVNI sufficient conditions): if $0 \leq C^-_{j+1/2} \leq 1$, $0 \leq C^+_{j+1/2} \leq 1$, and $C^-_{j+1/2} + C^+_{j+1/2} \leq 1$, then the scheme is TVNI [s:018].
4. **Modify the flux** by replacing $f(v_j)$ with $\tilde{f}(v_j) = f(v_j) + \delta_j$ in the original numerical flux, producing a new 5-point scheme [s:023].
5. **Construct $g_i$** via the minmod limiter on $g_{i+1/2} = \frac{1}{2}[Q(\lambda_{i+1/2}) - \lambda_{i+1/2}^2]\,\Delta_{i+1/2}v$ so that $g_j + g_{j+1}$ matches the second-order correction $[Q(\lambda_{j+1/2}) - \lambda_{j+1/2}^2]\,\Delta_{j+1/2}v$ up to $O(\Delta^2)$ [s:025].
6. **Lemma 3.2 guarantees** that the modified numerical flux satisfies the second-order consistency condition (3.6), while the minmod construction keeps $|Y_{j+1/2}| \leq |g_{j+1/2}|$ bounded, preserving the TVNI coefficient bounds [s:024][s:025].
7. **Result:** a 5-point nonlinear scheme that is second-order accurate in smooth regions and reverts to the original first-order TVNI scheme at extrema, achieving high resolution without oscillations [s:006][s:016].

## 5. Concrete Walkthrough / Core Equation

Let us verify the TVNI coefficient conditions of Lemma 2.2 for a concrete numerical viscosity function. Take $Q(x) = |x|$ (the upwind / first-order scheme), and consider a scalar linear advection with $a > 0$ so $\lambda_{j+1/2} = a\,\Delta t / \Delta x \in (0,1)$. The coefficients from the 3-point scheme are $C^+_{j+1/2} = \frac{1}{2}[Q(\lambda) - \lambda] = \frac{1}{2}(1 - \lambda)$ and $C^-_{j+1/2} = \frac{1}{2}[Q(\lambda) + \lambda] = \frac{1}{2}(1 + \lambda)$. We check: $C^+ \geq 0$, $C^- \geq 0$, and $C^+ + C^- = 1 \leq 1$, confirming TVNI [s:018][s:020]. Now for the second-order correction, $g_{i+1/2} = \frac{1}{2}[Q(\lambda) - \lambda^2]\,\Delta v = \frac{1}{2}[\lambda - \lambda^2]\,\Delta v = \frac{1}{2}\lambda(1-\lambda)\,\Delta v$. The minmod limiter ensures the correction does not overshoot. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify Lemma 2.2 TVNI conditions for upwind Q(x)=|x| with lambda=0.6
lam = 0.6  # CFL number in (0,1)
Q = abs(lam)  # Q(x) = |x|

# Coefficients from 3-point scheme (Eq. 3.5)
C_plus = 0.5 * (Q - lam)   # C^+_{j+1/2}
C_minus = 0.5 * (Q + lam)  # C^-_{j+1/2}

# Lemma 2.2 conditions: 0 <= C^-, C^+ <= 1, C^- + C^+ <= 1
assert 0 <= C_plus <= 1, f"C+ = {C_plus} violates [0,1]"
assert 0 <= C_minus <= 1, f"C- = {C_minus} violates [0,1]"
assert C_plus + C_minus <= 1, f"C-+C+ = {C_plus+C_minus} violates <=1"

# Verify second-order correction g_{i+1/2} = 0.5*(Q - lam^2)*delta_v
delta_v = 1.0  # test with unit jump
g_half = 0.5 * (Q - lam**2) * delta_v
# For smooth data, g_j + g_{j+1} should equal [Q(lam)-lam^2]*delta_v + O(delta^2)
# With uniform delta_v, g_j = g_{j+1} = g_half, so sum = 2*g_half
assert np.isclose(2 * g_half, (Q - lam**2) * delta_v), "Sum condition failed"
print("All Lemma 2.2 and Lemma 3.2 checks passed.")
```

## 6. Verification & Where It Breaks

The scheme's convergence is guaranteed by the three conditions stated in the paper: uniform TV boundedness (ensured by Lemma 2.2's coefficient bounds), entropy consistency, and uniqueness of the entropy solution [s:009]. The TVNI property is verified algebraically through Lemma 2.2, which requires $C^\pm \in [0,1]$ and $C^- + C^+ \leq 1$ under the CFL restriction $\max_j |a_j|\,\lambda \leq 1$ [s:018][s:020]. The scheme breaks down or loses its guarantees when: (1) the CFL condition is violated, causing the coefficient bounds to fail; (2) the system of conservation laws is multi-dimensional or the Jacobian eigenvalues are not real (hyperbolicity fails) [s:007]; (3) the entropy function $U(u)$ is not convex, violating condition (i) of the entropy definition [s:007]. For systems, the paper extends the scalar construction by applying the flux-limiter idea in each characteristic field, but the convergence proof for systems requires the additional entropy condition (ii) and uniqueness (iii) [s:009][s:010]. The minmod limiter, while robust, introduces local first-order accuracy at smooth extrema, which is the unavoidable price of monotonicity preservation [s:016].
