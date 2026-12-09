---
schema_version: '2.1'
id: ARXIV-2004.03648
kind: solved_problem
title: LQG Control Performance with Low Bitrate Periodic Coding
year: 2020
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: cf74af55613063472735e52841dfa2abe0325fe55d7dc51f31afb3da8a5df22c
one_sentence_insight: Decomposing a saturating quantizer into a linear staircase plus
  saturation and using period-two bit-allocation strategies yields exact steady-state
  Kalman covariances and LQ control costs for each coding scheme.
the_trick: Subtractive dithered quantization renders the quantization error as additive
  white noise independent of the signal, so standard Kalman filter machinery computes
  exact covariances for each bit-allocation strategy. A separate escape-time analysis
  handles the saturation nonlinearity that the dithered decomposition cannot capture,
  tying control performance to the choice of saturation bound.
counterfactual: Without the dithered-quantizer decomposition, the quantization error
  becomes signal-dependent and non-white, making the Kalman filter suboptimal and
  the covariance recursion intractable. Only conservative bounds on LQ performance
  would remain available, with no exact closed-form costs per coding strategy.
enabling_conditions:
- Noise-free fixed-bitrate memoryless channel between sensor and controller
- Subtractive dither satisfying the characteristic-function condition so quantization
  error is white and signal-independent
- Quantizer saturation bound chosen large enough that escape-time analysis keeps saturation
  probability negligible
- Closed-loop system assumed stable so performance analysis is meaningful
- Period-two bit-allocation structure allowing alternating covariance recursions to
  converge to steady-state DARE solutions
problem_structure:
  objects: Linear time-invariant plant with Gaussian process and measurement noise,
    a uniform subtractive dithered quantizer with saturation bound, three period-two
    bit-allocation coding strategies, discrete algebraic Riccati equations for steady-state
    prediction covariances, and an infinite-horizon LQ cost functional.
  unknown: Exact steady-state Kalman prediction covariance and resulting LQ control
    cost for each of the three period-two bit-allocation strategies under a fixed
    low bitrate.
  constraints: '[''Fixed bitrate b per transmission on a noise-free memoryless channel'',
    ''Quantizer output bounded by saturation level zeta'', ''Quantization error must
    be white and signal-independent (enforced by dither)'', ''Closed-loop stability
    required for steady-state covariance to exist'']'
  objective: Compute and compare the steady-state LQ quadratic cost J_LQ for each
    coding strategy, revealing how bit-allocation structure maps to closed-loop control
    performance.
  regime: Low-bitrate regime where coding choices critically affect performance; discrete-time
    steady-state (infinite-horizon) with Gaussian noise and linear dynamics.
  invariants: The quantization noise covariance S_b = zeta^2 / (3 * 2^{2b}) is fixed
    by bitrate and saturation bound; the LQ gain K from the control-side DARE is decoupled
    from estimation by the separation theorem; the period-two structure ensures two
    alternating covariance values suffice to characterize steady state.
failed_attempts:
- approach: Stabilization-only design without controlled performance analysis
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior work focused on whether the system could be stabilized over
    a constrained channel but did not address the quantitative LQ control cost, leaving
    the performance question unanswered.
  span: s:009
- approach: Optimal coding over all causal encoders
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The optimal causal encoder requires memory and look-ahead over an
    unbounded strategy space, making the optimization intractable for practical computation
    or closed-form analysis.
  span: s:008
- approach: Borkar and Mitter vector quantization with coding delay
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Their analysis was limited to stable systems and did not connect
    the quantization strategy to controlled LQ performance under fixed bitrate constraints.
  span: s:007
- approach: Kostina and Hassibi minimal capacity for LQ cost bound via side channel
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Their approach required a side channel conveying the controller's
    state prediction back to the encoder, which sidestepped the stability and quantization
    challenges by changing the communication structure entirely.
  span: s:012
operator_interface:
  requires:
  - Linear time-invariant plant dynamics with additive Gaussian process and measurement
    noise
  - A uniform quantizer with subtractive dither satisfying the characteristic-function
    condition (rendering quantization error white and signal-independent)
  - A fixed bitrate b per transmission and a saturation bound zeta chosen so that
    escape-time analysis is valid
  - Closed-loop stability of the plant under the chosen coding strategy
  produces:
  - Exact steady-state Kalman prediction covariance for each period-two coding strategy
    via a strategy-specific DARE
  - Closed-form steady-state LQ cost J_LQ as a function of bitrate, saturation bound,
    and strategy choice
  - A principled comparison metric (J_LQ) for ranking low-bitrate coding strategies
    on a given plant
  conflicts_with:
  - Quantizer saturation occurs (escape-time analysis invalidates white-noise assumption)
  - Plant is unstable and bitrate/saturation bound do not satisfy stabilization conditions
  - Strategy II/III MSB-only transmission introduces non-white, signal-dependent error
    on undithered half-steps (approximation gap)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a saturating quantizer into an infinite linear staircase
    (yielding white uniform noise via dither) and a saturation nonlinearity (handled
    by escape-time analysis), then apply period-two bit-allocation strategies to compute
    exact steady-state estimation covariances and quadratic costs for each coding
    scheme under a fixed low-bitrate channel.

    '
  before_state: 'A linear stochastic system observed through a noisy sensor whose
    output must be quantized at a fixed low bitrate and transmitted to a controller;
    the quantization error is signal-dependent and non-white, making the Kalman covariance
    recursion intractable and preventing exact LQ cost evaluation.

    '
  obstacle: 'The saturating quantizer introduces a nonlinearity that couples the quantization
    error to the signal, destroying the additive-white-noise assumption required by
    standard Kalman filtering and Riccati-based cost evaluation; prior methods either
    sidestepped stability, required intractable optimization over all causal codes,
    or needed a side channel.

    '
  transformation: '(1) Apply subtractive dither to decompose the quantizer into a
    linear staircase plus saturation, rendering the staircase error white and signal-independent
    with known covariance S_b = zeta^2/(3*2^{2b}). (2) Define period-two bit-allocation
    strategies that alternate quantization resolutions across time steps. (3) For
    each strategy, derive a strategy-specific discrete algebraic Riccati equation
    (DARE) with the appropriate effective measurement-noise covariance and, for delayed
    strategies, an effective two-step transition matrix and process-noise term. (4)
    Solve the DARE to obtain exact steady-state prediction covariances and hence exact
    LQ costs.

    '
  invariant_exploited: 'The characteristic-function condition on the dither ensures
    that the quantization error is statistically independent of the signal and uniformly
    distributed, preserving the Gaussian-plus-independent-noise structure that makes
    the Kalman filter and DARE machinery exact; the period-two structure preserves
    a two-step-invariant subspace allowing a reduced DARE on A^2.

    '
  cost_paid: '(1) Dither adds entropy to the transmitted signal (information-theoretic
    overhead). (2) Period-two strategies introduce a one-step delay in information
    freshness, inflating the prediction covariance. (3) The MSB-only half of Strategy
    II is undithered, so its error is not white—a residual approximation not fully
    accounted for. (4) The analysis assumes no saturation; when saturation occurs,
    a separate escape-time bound is needed and the exact covariance is lost.

    '
  preconditions:
  - Linear time-invariant dynamics with additive Gaussian noise
  - Subtractive dither satisfying the characteristic-function condition (e.g., uniform
    on one quantization bin width)
  - Fixed bitrate b per channel use with a known saturation bound zeta
  - Closed-loop stability under the chosen coding strategy (or bitrate sufficient
    for stabilization)
  failure_modes:
  - Quantizer saturation occurs, invalidating the white-noise decomposition and requiring
    escape-time analysis instead of exact covariance
  - Plant is unstable and the chosen bitrate/saturation bound does not satisfy data-rate
    stabilization conditions
  - Strategy II/III undithered MSB transmission introduces non-white signal-dependent
    error, making the Kalman covariance an approximation rather than exact
  - Period-two restriction limits the strategy space; optimal coding may require longer
    or aperiodic patterns not captured by these schemes
sources:
- id: ARXIV-2004.03648
  title: LQG Control Performance with Low Bitrate Periodic Coding
  url: https://arxiv.org/abs/2004.03648
solves:
- P-lqg-control-performance-with-low-bitrate-periodic-coding
uses:
- subtractive-dithered-quantization
- discrete-algebraic-riccati-equation
- kalman-filter-separation
- period-two-bit-allocation
breaks_obstacle:
- signal-dependent-quantization-error-intractability
- fixed-bitrate-coding-to-lq-cost-disconnection
depends_on: []
combines_with:
- ARXIV-2301.11379
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 55.71
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By decomposing a saturating quantizer into an infinite linear staircase and a saturation, and applying period-two bit-allocation strategies to the quantized output, one can compute exact steady-state Kalman covariances and LQ control costs for each coding scheme under a fixed low-bitrate channel [s:002][s:005].
- **The Trick:** The authors use subtractive dithered quantization to render the quantization error as additive white noise independent of the signal, allowing standard Kalman filter machinery to compute exact covariances for each strategy, while a separate "escape time" analysis handles the saturation nonlinearity [s:005][s:020].
- **Counterfactual:** Without the dithered-quantizer decomposition, the quantization error would be signal-dependent and non-white, making the Kalman filter suboptimal and the covariance recursion intractable, leaving only conservative bounds on LQ performance [s:020][s:021].

## 1. What Was the Problem?
A linear plant with Gaussian process and measurement noise communicates its output to a controller over a noise-free fixed-bitrate-$b$ memoryless channel [s:013][s:014]. The measured output must be quantized and coded before transmission, and the controller computes a linear state-feedback control from the decoded signal [s:017]. The core question is: how do specific low-bitrate coding strategies—allocating a fixed number of bits per transmission across time—affect the LQ control performance, measured by the steady-state quadratic cost $J_{LQ}$ [s:002][s:014]? The problem is significant because at low bitrates, coding choices become critical, yet few tangible results existed connecting coding structure to closed-loop control cost [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work either focused on stabilization without addressing controlled performance [s:009], or considered optimal coding over all causal encoders where the solution requires memory and look-ahead, making it intractable in practice [s:008]. Borkar and Mitter studied vector quantization with coding delay but limited discussion to stable systems [s:007]. Kostina and Hassibi explored minimal channel capacity for a given LQ cost bound but required a side channel conveying the controller's state prediction back to the encoder, obviating stability concerns through a different communication structure [s:012]. The bottleneck was that existing methods could not simultaneously handle quantization, fixed bitrate constraints, and exact LQ performance evaluation without either sidestepping stability or requiring intractable optimization over all possible codes [s:006][s:008].

## 3. What Solution Worked
The authors restrict attention to three specific period-two bit-allocation strategies on a uniform subtractive dithered quantizer with saturation bound $\zeta$ [s:004][s:022]. Strategy I sends $b$ bits every time step; Strategy II alternates between sending the most-significant $b$ bits and least-significant $b$ bits of a $2b$-bit quantization of even-time samples; Strategy III is an intermediate scheme mixing $b+r$ and $b-r$ bit quantizations [s:024][s:025][s:026][s:027]. The quantizer is decomposed into an infinite linear staircase (handled by dithered-quantizer theory yielding white uniform noise) and a saturation (handled by escape-time analysis) [s:005]. For each strategy, the Kalman filter is derived with the quantization noise covariance $S_b = \zeta^2/(3 \times 2^{2b})$ entering the measurement noise term, and steady-state covariances are computed via discrete algebraic Riccati equations [s:021][s:040][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model the plant and cost:** Linear system $x_{t+1} = Ax_t + Bu_t + w_t$, $y_t = Cx_t + v_t$ with Gaussian white noises, and infinite-horizon LQ cost $J_{LQ}$ [s:013][s:014].
2. **Apply Curry's separation theorem:** The optimal control is $u_t^* = -K_t \text{E}(x_t | \mathbf{P}^t, \mathbf{U}^{t-1})$, where $K_t$ is the standard LQ gain from `dare(A,B,Q_c,R_c)`, decoupling estimation from control [s:015][s:016][s:017].
3. **Use subtractive dithered quantization:** With dither satisfying the characteristic-function condition, the quantization error $q_{b,t}$ is white, zero-mean, independent of $y_t$, and uniform on $[-\Delta/2, \Delta/2]$ with covariance $S_b = \zeta^2/(3 \times 2^{2b})$ [s:020][s:021].
4. **Define period-two strategies:** Strategy I uses $b$-bit quantization every step; Strategy II uses $2b$-bit quantization at even times, transmitting MSB then LSB on alternate steps; Strategy III mixes $b+r$ and $b-r$ bit quantizations [s:024][s:025][s:026][s:027].
5. **Derive strategy-specific Kalman filters:** For Strategy I, the standard Riccati recursion uses $R + S_b$ as effective measurement noise [s:033]. For Strategy II, the even-time update uses $R + S_b$ and the odd-time update uses $R + S_{2b}$, with the prediction covariance propagating through $A^2$ [s:034][s:035]. For Strategy III, alternating covariances $S_{b+r}$ and $S_{b-r}$ enter at even and odd steps [s:036][s:037][s:038][s:039].
6. **Compute steady-state covariances via DARE:** Strategy I's limiting prediction covariance satisfies $\Sigma_I^{p,\infty} = \texttt{dare}(A^T, C^T, Q, R+S_b)$ [s:040]. Strategy II's satisfies $\Sigma_{II}^{p,\infty} = \texttt{dare}(A^{2T}, C^T, AQA^T+Q, R+S_{2b})$ [s:041]. These feed directly into the LQ cost evaluation [s:040][s:041].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a scalar stable plant $x_{t+1} = 0.5\,x_t + w_t$, $y_t = x_t + v_t$, with $Q_c = 1$, $R_c = 1$, process noise variance $Q = 0.1$, measurement noise variance $R = 0.01$, saturation bound $\zeta = 1$, and bitrate $b = 4$. We verify that the steady-state prediction covariance for Strategy I satisfies the DARE $\Sigma = A^T \Sigma A + Q - A^T \Sigma C^T (C \Sigma C^T + R + S_b)^{-1} C \Sigma A$, where $S_b = \zeta^2 / (3 \cdot 2^{2b})$. We also verify that Strategy II's DARE uses $A^2$ and $AQA^T + Q$ as the process-noise term, with $S_{2b}$ in the measurement noise.

```python
# [d:toy_check]
import numpy as np

# Scalar plant parameters
A = np.array([[0.5]])
B = np.array([[1.0]])
C = np.array([[1.0]])
Q = np.array([[0.1]])
R = np.array([[0.01]])
Qc = np.array([[1.0]])
Rc = np.array([[1.0]])

# Quantization parameters
zeta = 1.0
b = 4
S_b = zeta**2 / (3 * 2**(2*b))   # Strategy I measurement noise addition
S_2b = zeta**2 / (3 * 2**(2*2*b))  # Strategy II measurement noise addition

# Solve DARE for Strategy I: dare(A, C, Q, R + S_b)
# Using scipy or iterative solution
def solve_dare(A, C, Q, R_mat, tol=1e-12, max_iter=10000):
    Sigma = np.copy(Q)
    for _ in range(max_iter):
        Sigma_new = A.T @ Sigma @ A + Q - A.T @ Sigma @ C.T @ np.linalg.inv(C @ Sigma @ C.T + R_mat) @ C @ Sigma @ A
        if np.max(np.abs(Sigma_new - Sigma)) < tol:
            break
        Sigma = Sigma_new
    return Sigma

# Strategy I DARE
R_eff_I = R + S_b
Sigma_I = solve_dare(A, C, Q, R_eff_I)

# Verify DARE residual for Strategy I
residual_I = A.T @ Sigma_I @ A + Q - A.T @ Sigma_I @ C.T @ np.linalg.inv(C @ Sigma_I @ C.T + R_eff_I) @ C @ Sigma_I @ A - Sigma_I
assert np.max(np.abs(residual_I)) < 1e-10, f"Strategy I DARE residual too large: {residual_I}"

# Strategy II DARE: dare(A^2, C, AQA^T + Q, R + S_2b)
A2 = A @ A
Q_eff_II = A @ Q @ A.T + Q
R_eff_II = R + S_2b
Sigma_II = solve_dare(A2, C, Q_eff_II, R_eff_II)

# Verify DARE residual for Strategy II
residual_II = A2.T @ Sigma_II @ A2 + Q_eff_II - A2.T @ Sigma_II @ C.T @ np.linalg.inv(C @ Sigma_II @ C.T + R_eff_II) @ C @ Sigma_II @ A2 - Sigma_II
assert np.max(np.abs(residual_II)) < 1e-10, f"Strategy II DARE residual too large: {residual_II}"

# Verify Strategy II covariance is larger (worse estimation due to delay)
assert Sigma_II[0,0] > Sigma_I[0,0], "Strategy II should have larger prediction covariance due to one-step delay"

print(f"S_b = {S_b:.6e}, S_2b = {S_2b:.6e}")
print(f"Sigma_I steady-state prediction covariance = {Sigma_I[0,0]:.6f}")
print(f"Sigma_II steady-state prediction covariance = {Sigma_II[0,0]:.6f}")
print("All assertions passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The analysis assumes the quantizer never saturates, i.e., $y_t + d_t \in [-\zeta, \zeta]$ [s:031]. When saturation occurs, the quantization error is no longer white or independent of the signal, and the Kalman filter covariance recursions become invalid. The paper addresses this through an "escape time" analysis that computes the expected time before saturation occurs, tying the control performance back to the choice of saturation bound $\zeta$ [s:002][s:005]. For Strategies II and III, the even-time quantization error (from undithered MSB transmission) is not white, not uniform, and not independent of $y_{2k}$, but the authors proceed without fully accounting for this, which introduces an approximation [s:029]. The approach also assumes the closed-loop system is stable; unstable plants would require the saturation bound and bitrate to satisfy stabilization conditions before performance analysis applies [s:009]. The period-two restriction limits the strategy space, though the authors argue that studying these specific schemes reveals principles underlying coding for control [s:002][s:006].
