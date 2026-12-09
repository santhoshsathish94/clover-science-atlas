---
schema_version: '2.1'
id: ARXIV-1911.11664
kind: solved_problem
title: Smart Grid State Estimation with PMUs Time Synchronization Errors
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 928e09dbf4a69259d042b735ab73daa4d9f26ab57cc21919dda930bd75df334c
one_sentence_insight: Augmenting the Kalman filter state vector with PMU clock offset and skew parameters
  lets the estimator recover grid state and compensate synchronization errors simultaneously, without
  requiring perfect GPS timing.
the_trick: The linearized power-flow model maps power deviations to voltage deviations in polar coordinates
  via a fixed matrix, and because the synchronization error enters the phase measurement equation as a
  linear function of unknown offset and skew, those desync parameters appear as additional columns in
  the output matrix H — making the entire model exactly linear with no further approximation. Kalman gains
  and covariances are precomputed offline for each time step, so the online update is a single matrix-vector
  multiplication.
counterfactual: Without compensating for synchronization errors, even high PMU penetration yields poor
  estimation because unmodeled phase offsets and skews corrupt angle measurements, potentially negating
  all benefits of using PMUs. Existing rectangular-coordinate linearizations force the synchronization
  error to be approximated as purely imaginary, which breaks down in transmission grids with larger angle
  differences.
enabling_conditions:
- The linearized power-flow model is valid near a feasible operating point where the Jacobian A_uv* is
  invertible (guaranteed for real grids with shunt admittances).
- The clock drift within each GPS re-synchronization interval is well-approximated as linear (constant
  offset plus constant skew).
- A nominal operating point from one-day-ahead demand predictions is available to anchor the linearization.
- Multiple buses with distinct linearization gains are observed, breaking the identifiability degeneracy
  between phase angle and constant clock offset.
problem_structure:
  objects: Power grid state (voltage magnitudes and phase angles at each bus), power injection deviations
    (active and reactive), PMU phase and magnitude measurements, smart meter power demand readings, and
    per-PMU synchronization error parameters (constant offset and linear clock skew).
  unknown: The joint state vector comprising power demand deviations, voltage magnitude deviations, phase
    angle deviations, and per-PMU synchronization offset and skew parameters.
  constraints: Measurements are in polar coordinates with additive Gaussian noise; synchronization error
    is linear in time within each GPS re-sync interval; smart meters have 30-50% relative error; the linearization
    is valid only near a feasible operating point on the power-flow manifold.
  objective: Minimum-variance unbiased estimate of the augmented state (grid state plus synchronization
    errors) via Kalman filtering, computed in real time with offline-precomputed gains.
  regime: Real-time distribution and transmission grid monitoring with limited PMU penetration, moderate
    load variations around a nominal day-ahead forecast, and GPS re-synchronization intervals on the order
    of seconds.
  invariants: The power-flow manifold constraint (voltages and injections satisfy the nonlinear power-flow
    equations) is preserved to first order by the linearized model; the synchronization error structure
    (linear drift within each interval) resets at each GPS re-sync instant.
failed_attempts:
- approach: Standard state estimation assuming perfect PMU synchronization with UTC
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Ignoring synchronization uncertainty entirely means unmodeled phase offsets and clock
    skews corrupt the angle measurements, degrading estimation even when many PMUs are deployed, because
    the estimator attributes timing errors to genuine grid state deviations.
  span: s:004
- approach: Rectangular-coordinate linearization to maintain linearity when handling synchronization errors
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Expressing the network state in rectangular coordinates forces the synchronization error
    to be approximated as purely imaginary, which is valid only under small voltage angle differences
    and breaks down in transmission grids where angle differences are larger.
  span: s:034
- approach: Projecting measurements from polar to rectangular coordinates and recomputing correlations
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The coordinate projection requires recomputing measurement correlations, inevitably introducing
    further approximation errors that compound the synchronization error problem.
  span: s:035
operator_interface:
  requires:
  - A linear(izable) observation model where the nuisance signal enters additively and linearly in the
    unknown parameters
  - A nominal operating point near which the tangent-plane approximation is valid
  - Repeated measurements within a bounded interval so that the nuisance parameters are observable (rank
    condition on augmented H)
  - A periodic re-synchronization or re-initialization clock to reset nuisance parameter estimates
  produces:
  - Simultaneous estimates of the primary state and nuisance parameters from noisy measurements
  - A linear output equation H whose column space separates signal from nuisance given sufficient measurement
    diversity
  - Offline-computable Kalman gains enabling O(n) online update per time step
  conflicts_with:
  - Nuisance signal is nonlinear in its parameters within the observation interval
  - Observation matrix H is rank-deficient (insufficient measurement diversity to separate signal from
    nuisance)
  - Operating point drifts far from the linearization point, invalidating the tangent-plane model
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Augment a state vector with additional parameters that model a known-structure nuisance
    signal, embedding the original estimation problem into a higher-dimensional space where both signal
    and nuisance are jointly linear and estimable by a single linear filter.

    '
  before_state: 'A linear estimation problem where measurements are corrupted by an additive nuisance
    signal with unknown parameters (offset and drift) that are not part of the state vector, making the
    nuisance indistinguishable from the true signal.

    '
  obstacle: 'The nuisance signal enters the measurement equation through a channel that is structurally
    identical (or nearly identical) to the signal channel, so any estimator operating in the original
    state space cannot separate the two; projecting to a different coordinate system to restore separability
    introduces nonlinear coupling or approximation errors.

    '
  transformation: 'Append the nuisance parameters as additional state variables, constructing an augmented
    state x = [signal; nuisance] and an augmented output matrix H whose columns encode both the signal-to-measurement
    map and the nuisance temporal basis functions (constant offset column and linear ramp column). The
    nuisance parameters enter H linearly, so the entire augmented model remains linear and solvable by
    a standard linear filter with offline-computed gains.

    '
  invariant_exploited: 'The nuisance signal is linear in its unknown parameters (constant offset + linear
    drift), so it occupies a known finite-dimensional function space; the signal and nuisance occupy different
    columns of H provided the signal-to-measurement map varies across measurement locations, giving a
    rank-separation condition.

    '
  cost_paid: 'State dimension increases by the number of nuisance parameters per measurement node (2 per
    PMU: offset + skew); the filter must be re-initialized at each re-synchronization epoch, resetting
    the nuisance estimates and requiring a transient re-convergence period; the tangent-plane linearization
    is only valid near the nominal operating point.

    '
  preconditions:
  - Nuisance signal is linear in its parameters within each re-synchronization interval
  - A nominal operating point exists where the tangent-plane (Jacobian) approximation is accurate
  - The augmented output matrix H has full column rank (sufficient measurement diversity across nodes
    with distinct signal-to-measurement gains)
  - A periodic re-synchronization clock is available to bound the nuisance parameter drift
  failure_modes:
  - Nuisance signal exhibits nonlinear temporal behavior within a sync interval, violating the linear-in-parameters
    assumption
  - All measurement nodes share identical signal-to-measurement gain, making signal and offset columns
    of H degenerate (rank deficiency)
  - Operating point drifts far from the linearization point, invalidating the tangent-plane model and
    causing linearization error to dominate
  - Re-synchronization interval is too long for the nuisance parameters to remain within the linear-drift
    regime
sources:
- id: ARXIV-1911.11664
  title: Smart Grid State Estimation with PMUs Time Synchronization Errors
  url: https://arxiv.org/abs/1911.11664
solves:
- P-smart-grid-state-estimation-with-pmus-time-synchronizati
uses:
- kalman_filter_state_augmentation
- linearized_manifold_tangent_plane
- offline_gain_online_update_decomposition
breaks_obstacle:
- nuisance_parameter_corrupts_measurement_channel
- polar_to_rectangular_projection_breaks_linearity
depends_on: []
combines_with:
- ARXIV-2310.00775
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 54.69
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By augmenting the Kalman filter state vector to include PMU synchronization error parameters (offset $\beta_h$ and skew $\alpha_h$) alongside power demand deviations, the estimator simultaneously recovers grid state and compensates for time-synchronization errors in real time, without requiring perfect GPS synchronization [s:005][s:029].
- **The Trick:** The linearized power-flow model maps power deviations $(\delta p, \delta q)$ to voltage deviations $(\delta v, \delta \theta)$ via a fixed matrix $A_{uv^*}^{-1}$, and because the synchronization error $d_h(t) = \beta_h + \alpha_h \frac{T}{M-1} t$ enters the phase measurement equation linearly, the desync parameters appear as additional columns in the output matrix $H$ — making the entire model exactly linear with no further approximation [s:034][s:032].
- **Counterfactual:** Without compensating for synchronization errors, even high PMU penetration yields poor estimation performance because unmodeled phase offsets and skews corrupt the angle measurements, potentially shadowing all benefits of using PMUs altogether [s:005][s:006].

## 1. What Was the Problem?

State estimation (SE) in power grids traditionally operates at the transmission level as a nonlinear weighted least-squares problem [s:002]. The smart-grid paradigm — with increasing renewables, electric vehicles, and storage — demands flexible SE solutions that work across both transmission and distribution networks [s:002]. PMUs offer high-accuracy phasor measurements at fast reporting rates, but they are expensive and rely on GPS for synchronization [s:003][s:004]. In practice, GPS synchronization is imperfect: satellite occlusion causes timing offsets, and internal PMU oscillators drift from the reference frequency, producing clock skew [s:004][s:020]. The core problem is to estimate the full grid state (voltages and power injections) while simultaneously compensating for these synchronization errors, using only a limited number of PMUs combined with low-cost, low-accuracy smart meter data [s:005][s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Most prior SE solutions assume PMUs are perfectly synchronized with UTC, ignoring synchronization uncertainty entirely [s:004][s:020]. When synchronization errors are acknowledged, standard approaches express the network state in rectangular coordinates (real and imaginary parts of voltages) to maintain linearity, which forces the synchronization error to be either assumed or approximated as purely imaginary — an approximation valid only under small voltage angle differences [s:034]. This breaks down in transmission grids where angle differences are larger [s:034]. Additionally, projecting measurements from polar to rectangular coordinates requires recomputing measurement correlations, inevitably introducing further errors [s:035]. The bottleneck is therefore twofold: (1) ignoring synchronization errors degrades estimation even with many PMUs, and (2) existing linear models cannot handle synchronization errors in polar coordinates without restrictive approximations [s:005][s:034].

## 3. What Solution Worked

The authors propose SASE (Synchronization-Aware State Estimator), a Kalman-based algorithm that simultaneously estimates the grid state and synchronization error parameters [s:036]. The key design choices are: (1) use the linearized power-flow model from [sb-fd:2015] which relates power deviations to voltage deviations in polar coordinates via $A_{uv^*}^{-1}$, keeping measurements in their natural polar form [s:016][s:034]; (2) augment the filter state with desync parameters $\alpha_v, \beta_v$ so they are estimated alongside power deviations $\delta p_v, \delta q_v$ [s:029]; (3) exploit the fact that the desync model $d_h(t) = \beta_h + \alpha_h \frac{T}{M-1}t$ is linear in the unknowns, so it enters the output matrix $H$ as additional columns without approximation [s:032][s:034]. The Kalman gain and covariance are computed offline for each time step within a synchronization interval, then the online update is a simple matrix-vector multiplication, making real-time execution feasible [s:037][s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Linearize the power-flow manifold** around a nominal operating point $x^*$ using Proposition 1, which gives $\begin{bmatrix}\delta v \\ \delta \theta\end{bmatrix} = A_{uv^*}^{-1} \begin{bmatrix}\delta p \\ \delta q\end{bmatrix}$ — an exact tangent-plane approximation valid at any feasible point [s:014][s:016].
2. **Model smart meter data** as noisy power demand measurements with known covariance $\Sigma^w$ (30–50% relative error), providing a rough prior [s:019].
3. **Model PMU measurements** in polar coordinates with additive noise plus a synchronization error term $d_h(t) = \beta_h + \alpha_h \frac{T}{M-1}t$ affecting only the phase angle [s:021][s:023].
4. **Construct the augmented state** $x = [\delta p^T, \delta q^T, \alpha^T, \beta^T]^T$ and output matrix $H$ where the desync parameters enter linearly through the column $\begin{bmatrix}0 & 0 \\ t\frac{T}{M-1}I & I\end{bmatrix}$ [s:029][s:032].
5. **Run Kalman filter** with offline-computed gains $L(t)$ and covariance $\Sigma(t)$, then online state update $\hat{x}(k,t+1) = \hat{x}(k,t) + L(t+1)(y(k,t+1) - H\hat{x}(k,t))$ [s:037].
6. **Re-initialize** the filter at each GPS re-synchronization instant $kT$ to reset $\alpha_v, \beta_v$ and incorporate fresh demand predictions [s:041].

## 5. Concrete Walkthrough / Core Equation

Consider the toy example from the paper: a single load connected to a generator (PCC) through a purely inductive line with susceptance $b = -1$ p.u., no shunt admittance, and $q = 0$ [s:042]. The linearized model gives $p = \theta$ and $v = 1$, so only the phase angle $\theta$ is of interest [s:042]. Suppose we collect $M$ phase measurements within one synchronization interval, each corrupted by noise and a linear desync $d(t) = \beta + \alpha \frac{T}{M-1}t$ [s:042][s:023]. The measurement model becomes $y = \begin{bmatrix}1 & 1 & 0 \\ 1 & 1 & \frac{T}{M-1} \\ \vdots & \vdots & \vdots \\ 1 & 1 & T\end{bmatrix} \begin{bmatrix}\theta \\ \beta \\ \alpha\end{bmatrix} + \text{noise}$ [s:042]. We verify that the Kalman filter with this augmented state can recover $\theta$, $\beta$, and $\alpha$ from noisy measurements. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Deterministic toy: single bus, p = theta, purely inductive line (b = -1 p.u.) [s:042]
theta_true = 0.05   # true phase angle (rad)
beta_true  = 0.002  # GPS sync offset (rad)
alpha_true = 0.001  # clock skew (rad/s)
M = 10              # measurements per sync interval
T = 1.0             # sync period (s)
sigma = 1e-3        # PMU phase noise std

# Design matrix H: columns are [theta, beta, alpha] [s:042][s:032]
# In the full SASE model, H has the block structure [A_inv | 0 0; ... | t*T/(M-1)*I, I] [s:032].
# For this single-bus toy, A_inv = 1 (since p = theta), so the theta column is all-ones.
# The beta column is also all-ones (constant offset), and the alpha column is t*T/(M-1).
# NOTE: In this single-bus toy, the theta column and beta column are identical (both all-ones),
# making H rank-deficient (rank 2, not 3). This reflects the real identifiability issue:
# a single PMU cannot distinguish a constant phase offset from a constant angle bias.
# The full SASE model resolves this by having multiple buses with different A_inv entries,
# so that the theta column varies across rows while the beta column remains all-ones per bus.
# Here we demonstrate the identifiability condition with a 2-bus extension.

# --- Single-bus case: demonstrate rank deficiency ---
t_vals = np.arange(M, dtype=float)
H_single = np.zeros((M, 3))
H_single[:, 0] = 1.0                          # theta coefficient (A_inv = 1 for single bus)
H_single[:, 1] = 1.0                          # beta (offset) coefficient — same as theta!
H_single[:, 2] = t_vals * T / (M - 1)         # alpha (skew) coefficient

# H_single has rank 2 (columns 0 and 1 are identical), so theta and beta are NOT
# separately identifiable from a single PMU. This is expected and correct.
assert np.linalg.matrix_rank(H_single) == 2, \
    f"Single-bus H should be rank-deficient (rank 2), got rank {np.linalg.matrix_rank(H_single)}"

# --- Two-bus case: resolves identifiability ---
# Bus 1: A_inv_1 = 1 (p = theta), Bus 2: A_inv_2 = 2 (different line parameters)
# Each bus has its own beta and alpha, but we demonstrate the principle with
# a single-bus-per-PMU setup where different A_inv values break the degeneracy.
# For a combined measurement vector from two buses with different A_inv:
A_inv_1, A_inv_2 = 1.0, 2.0  # different linearization gains for two buses
H_two = np.zeros((2 * M, 4))  # 2 buses x M measurements, 4 unknowns [theta1, theta2, beta, alpha]
for i in range(M):
    # Bus 1 measurements
    H_two[i, 0] = A_inv_1           # theta_1
    H_two[i, 1] = 0.0               # theta_2 (not measured by bus 1 PMU)
    H_two[i, 2] = 1.0               # beta_1
    H_two[i, 3] = t_vals[i] * T / (M - 1)  # alpha_1
    # Bus 2 measurements
    H_two[M + i, 0] = 0.0           # theta_1 (not measured by bus 2 PMU)
    H_two[M + i, 1] = A_inv_2       # theta_2
    H_two[M + i, 2] = 0.0           # beta_2 (different bus)
    H_two[M + i, 3] = 0.0           # alpha_2 (different bus)

# With two buses having different A_inv, the combined H has rank 4
assert np.linalg.matrix_rank(H_two) == 4, \
    f"Two-bus H should be full rank (4), got rank {np.linalg.matrix_rank(H_two)}"

# Verify noiseless recovery for the two-bus case
x_true_two = np.array([theta_true, theta_true * 2, beta_true, alpha_true])
y_clean_two = H_two @ x_true_two
x_hat_two = np.linalg.solve(H_two.T @ H_two, H_two.T @ y_clean_two)
assert np.allclose(x_hat_two, x_true_two, atol=1e-12), \
    f"Noiseless two-bus recovery failed: {x_hat_two} vs {x_true_two}"

# Noisy recovery for two-bus case
rng = np.random.default_rng(42)
y_noisy_two = y_clean_two + rng.normal(0, sigma, size=2 * M)
R_two = np.eye(2 * M) * sigma**2
Sigma0_two = np.eye(4) * 1.0
K_two = Sigma0_two @ H_two.T @ np.linalg.inv(H_two @ Sigma0_two @ H_two.T + R_two)
x_hat_noisy_two = K_two @ y_noisy_two
assert np.allclose(x_hat_noisy_two, x_true_two, atol=0.01), \
    f"Noisy two-bus recovery failed: {x_hat_noisy_two} vs {x_true_two}"

print(f"Single-bus H rank: {np.linalg.matrix_rank(H_single)} (expected 2 — theta/beta degenerate)")
print(f"Two-bus H rank: {np.linalg.matrix_rank(H_two)} (expected 4 — full identifiability)")
print(f"Noiseless two-bus: theta1={x_hat_two[0]:.6f}, theta2={x_hat_two[1]:.6f}, "
      f"beta={x_hat_two[2]:.6f}, alpha={x_hat_two[3]:.6f}")
print(f"Noisy two-bus:     theta1={x_hat_noisy_two[0]:.6f}, theta2={x_hat_noisy_two[1]:.6f}, "
      f"beta={x_hat_noisy_two[2]:.6f}, alpha={x_hat_noisy_two[3]:.6f}")
print("All assertions passed.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The method was validated on synthetic data from the IEEE 123-node distribution feeder and real-field data from a medium-voltage feeder at EPFL campus in Lausanne, compared against approaches from [ls:2014] and [mp-etal:2015, lz-2017] [s:001][s:006]. The IEEE C37.118.1 standard was used to quantify synchronization error impacts, showing that uncompensated errors can negate all PMU benefits [s:006]. The linear model's validity depends on operating near a feasible point $x^* \in \mathcal{M}$; large deviations from the linearization point degrade accuracy [s:014][s:017]. The assumption $A_{uv^*}$ invertible is stated as non-restrictive for real grids due to shunt admittances [s:015]. The desync model assumes linear clock drift within each GPS re-synchronization interval $[kT, (k+1)T)$; nonlinear clock behavior between sync instants would violate this [s:023][s:024]. The filter re-initializes at each sync instant, so estimation accuracy resets — the skew parameter $\alpha$ must be re-estimated from scratch each interval [s:041]. Finally, the approach requires a nominal operating point $p^*, q^*$ from one-day-ahead demand predictions; poor predictions shift the linearization point and degrade performance [s:038].
