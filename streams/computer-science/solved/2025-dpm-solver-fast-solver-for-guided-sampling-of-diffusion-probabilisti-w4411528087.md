---
schema_version: '2.1'
id: W4411528087
kind: solved_problem
title: 'DPM-Solver++: Fast Solver for Guided Sampling of Diffusion Probabilistic Models'
year: 2025
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 275151da8fa159d1d8d41645174d9f366c031ca259dc9e42c9dfc78eaa1ba557
raw_observation:
  what_was_getting_in_the_way: Previous high-order ODE solvers (DPM-Solver, DEIS, PNDM) were built on
    the noise-prediction parameterization, which becomes unstable at large guidance scales because the
    large guidance scale narrows the convergence radius and the converged solution falls outside the original
    data range [s:005].
  what_changed: The authors switched the solver's Taylor expansion from the noise-prediction model to
    the data-prediction model x_theta, deriving a new exact solution formula for the diffusion ODE in
    terms of x_theta [s:008], [s:012].
  what_moved: DPM-Solver++ achieves FID 9.46 at 15 NFE and 9.10 at 20 NFE at guidance scale 8.0 on ImageNet
    256×256, beating DDIM (11.27 at 15 NFE) and all previous high-order solvers, with second-order convergence
    O(h_max^2) proven [s:039], [s:029].
one_sentence_insight: Rewriting the diffusion ODE in terms of the bounded data-prediction model instead
  of the guidance-amplified noise-prediction model tames high-order solver instability under large guidance
  scales.
the_trick: The diffusion ODE is reparameterized so that the Taylor expansion operates on x_theta (which
  predicts clean data and stays bounded) rather than epsilon_theta (which is amplified by the guidance
  scale factor s). A new exact solution formula (Proposition 1) is derived for this parameterization,
  and dynamic thresholding clips outputs back into the valid data range to prevent train-test mismatch.
counterfactual: Without switching to x_theta, high-order solvers at guidance scale 8.0 produce FID scores
  far worse than first-order DDIM (e.g., DPM-Solver-2 at 15 NFE yields FID 44.05 vs DDIM's 11.27), making
  them slower than the first-order baseline they were meant to beat [s:039].
enabling_conditions:
- The data-prediction model x_theta is bounded (it predicts clean data), unlike epsilon_theta which is
  amplified by the guidance scale factor s.
- Dynamic thresholding is applied to clip predicted x_0 values back into the valid data range, mitigating
  train-test mismatch.
- The exact solution formula (Proposition 1) cleanly separates the linear term from an exponentially-weighted
  integral of x_theta, enabling stable Taylor expansion.
problem_structure:
  objects: A diffusion probabilistic model parameterized by a neural network (noise-prediction epsilon_theta
    or data-prediction x_theta), a diffusion ODE with time-dependent coefficients alpha_t and sigma_t,
    and a log-SNR variable lambda that reparameterizes the ODE timeline.
  unknown: The ODE solution trajectory from pure noise to clean data in as few function evaluations as
    possible, while maintaining sample quality under large guidance scales.
  constraints: The guidance scale s amplifies epsilon_theta, narrowing the convergence radius of Taylor
    expansions. The predicted data must fall within the original training data range (train-test consistency).
    The solver must satisfy standard Lipschitz assumptions for convergence order guarantees.
  objective: Minimize the number of neural function evaluations (NFE) needed to achieve a target FID score
    on ImageNet or MSE on MS-COCO, subject to stability under large guidance scales.
  regime: Guided sampling regime with large guidance scale (s >= 7.5) on high-resolution image generation
    (256×256 ImageNet, MS-COCO), where prior high-order solvers break down and first-order DDIM requires
    100–250 steps.
  invariants: The identity x_theta = (x_t - sigma_t * epsilon_theta) / alpha_t holds exactly, linking
    the two parameterizations. The first-order DPM-Solver++ update is exactly equivalent to DDIM with
    eta=0, preserving the baseline as a special case.
failed_attempts:
- approach: DPM-Solver (exponential integrator on epsilon_theta)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Taylor-expanding epsilon_theta with respect to lambda amplifies errors when the guidance
    scale is large, because epsilon_theta itself is amplified by the guidance scale factor s, narrowing
    the convergence radius and producing FID 44.05 at 15 NFE versus DDIM's 11.27 [s:039].
  span: s:018
- approach: DEIS (high-order solver on epsilon_theta)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: DEIS uses exponential integrators built on the noise-prediction model epsilon_theta,
    which becomes unstable at large guidance scales and converges slower than first-order DDIM [s:019].
  span: s:018
- approach: PNDM (multistep predictor on epsilon_theta)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: PNDM Taylor-expands epsilon_theta with respect to lambda, inheriting the same instability
    under large guidance scales where the noise-prediction model is amplified by the guidance factor s
    [s:018].
  span: s:018
- approach: First-order DDIM as high-order replacement
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: DDIM is only first-order accurate and typically needs 100 to 250 steps for high-quality
    samples, making it too slow for practical fast sampling despite being stable at large guidance scales
    [s:002].
  span: s:002
operator_interface:
  requires:
  - A semi-linear ODE whose drift decomposes into an exactly solvable linear part plus a nonlinear remainder
    expressible in two interchangeable parameterizations (one amplified by a control parameter, one bounded)
  - A bijective reparameterization identity linking the amplified and bounded representations of the nonlinear
    remainder
  - The bounded representation must have controlled magnitude (e.g., predicts a quantity in a known finite
    range)
  produces:
  - A high-order ODE integrator whose Taylor expansion operates on the bounded representation, yielding
    O(h^p) local accuracy with stability radius independent of the amplification parameter
  - A first-order degeneration that exactly recovers the base first-order solver (sanity check)
  conflicts_with:
  - When the bounded representation itself becomes unbounded or ill-conditioned (e.g., extreme guidance
    scales beyond tested regime)
  - When the Lipschitz constant of the bounded representation grows superlinearly with the amplification
    parameter, collapsing the convergence radius
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Rewrite a semi-linear ODE integrator''s Taylor expansion in a bijectively equivalent
    but bounded parameterization of the nonlinear remainder, so that higher-order accuracy is achieved
    without inheriting the amplification instability of the original parameterization.

    '
  before_state: 'A semi-linear ODE whose exact solution is known in closed form for the linear part, with
    a nonlinear remainder expressed in a parameterization that is amplified by a control parameter (e.g.,
    a guidance scale factor s multiplying the nonlinear term). High-order Taylor expansion of this amplified
    quantity has a convergence radius that shrinks as the amplification grows.

    '
  obstacle: 'The amplified parameterization causes the convergence radius of high-order Taylor expansions
    to shrink inversely with the amplification factor, making higher-order solvers diverge or converge
    slower than first-order baselines. Additionally, the converged solution may fall outside the valid
    data range (train-test mismatch).

    '
  transformation: 'Apply a bijective reparameterization identity (x_theta = (x_t - sigma_t * eps_theta)
    / alpha_t) to express the nonlinear remainder in a bounded form (data-prediction), then derive a new
    exact solution formula for the ODE in this bounded parameterization, and perform Taylor expansion
    on the bounded quantity instead of the amplified one. Optionally clip outputs to the valid range via
    dynamic thresholding.

    '
  invariant_exploited: 'The bijective linear relationship between the two parameterizations preserves
    all information (dimension-preserving, invertible), but the bounded parameterization has magnitude
    controlled by the data range rather than by the amplification factor, so its derivatives with respect
    to the integration variable remain bounded regardless of the amplification scale.

    '
  cost_paid: 'One additional algebraic reparameterization step per function evaluation (negligible). Dynamic
    thresholding introduces a non-smooth clipping operation that slightly biases samples. The theoretical
    convergence guarantee still requires the step size to be sufficiently small relative to the number
    of steps (h_max = O(1/M)).

    '
  preconditions:
  - A bijective identity exists linking an amplified parameterization to a bounded one (linear and dimension-preserving)
  - The bounded parameterization predicts a quantity whose range is known or estimable (enabling thresholding)
  - The nonlinear remainder in the bounded form satisfies a Lipschitz condition with constant independent
    of the amplification parameter
  failure_modes:
  - At amplification scales far beyond the tested regime, the bounded representation may itself become
    ill-conditioned, shrinking the convergence radius again
  - If the bijective identity is not exactly invertible (e.g., approximate or learned), the reparameterization
    introduces compounding errors
  - Dynamic thresholding clips information, which can degrade quality when the true solution genuinely
    lies outside the threshold range
sources:
- id: W4411528087
  title: 'DPM-Solver++: Fast Solver for Guided Sampling of Diffusion Probabilistic Models'
  url: https://doi.org/10.1007/s11633-025-1562-4
solves:
- P-dpm-solver-fast-solver-for-guided-sampling-of-diffusion-
uses:
- exponential-integrator-exact-linear-flow
breaks_obstacle:
- high-order-solver-instability-under-amplified-guidance
- train-test-range-mismatch-under-guidance
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ab13d21289e
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 50.19
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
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

- **What Was Getting In The Way:** Previous high-order ODE solvers (DPM-Solver, DEIS, PNDM) were built on the noise-prediction parameterization $\epsilon_\theta$, which becomes unstable at large guidance scales because the large guidance scale narrows the convergence radius of high-order solvers, and the converged solution falls outside the original data range (train-test mismatch) [s:005].
- **What Changed:** The authors switched the solver's Taylor expansion from the noise-prediction model $\epsilon_\theta$ to the data-prediction model $x_\theta(x_t, t) := (x_t - \sigma_t \epsilon_\theta(x_t, t))/\alpha_t$, and derived a new exact solution formula for the diffusion ODE in terms of $x_\theta$ [s:008], [s:012].
- **What Moved:** DPM-Solver++ achieves stable, high-quality samples in only 15 NFE at guidance scale 8.0 on ImageNet 256×256, where previous high-order solvers (DEIS, PNDM, DPM-Solver) actually converge slower than first-order DDIM [s:007], [s:019].
- **One-Sentence Insight:** The parameterization of the diffusion model critically impacts solver stability under guidance; solving the ODE via the data-prediction model $x_\theta$ instead of $\epsilon_\theta$ tames the instability [s:005].
- **The Trick:** Rewrite the diffusion ODE in terms of $x_\theta$, apply Taylor expansion to $x_\theta$ (not $\epsilon_\theta$), and use dynamic thresholding to clip outputs back into the valid data range [s:005], [s:012].
- **Counterfactual:** Without switching to $x_\theta$, high-order solvers at guidance scale 8.0 produce FID scores worse than first-order DDIM (e.g., DPM-Solver-2 at 15 NFE yields FID 44.05 vs DDIM's 11.27), making them slower than the first-order baseline they were meant to beat [s:039].

## 1. What Was the Problem?

Diffusion probabilistic models (DPMs) generate high-quality images by gradually denoising from pure Gaussian noise, but achieving best sample quality requires guided sampling with a large guidance scale $s$ [s:003]. Guided sampling modifies the noise prediction model using either a classifier or classifier-free guidance, where a large $s$ is usually preferred for improving condition-sample alignment [s:011]. The standard fast sampler for guided sampling is DDIM, a first-order ODE solver that typically needs 100 to 250 steps for high-quality samples [s:002]. Prior work proposed high-order solvers (PNDM, DEIS, DPM-Solver) that speed up sampling without guidance, but their effectiveness for guided sampling had not been well-tested [s:002]. When tested at large guidance scales, these high-order solvers suffer from instability issues and even become slower than DDIM [s:002]. The core problem is: can we design a high-order solver that remains stable and fast under large guidance scales, enabling high-quality generation in as few as 15 steps? [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous high-order solvers (DPM-Solver, DEIS, PNDM) all use exponential integrators built on the noise-prediction model $\epsilon_\theta$ [s:018]. They Taylor-expand $\epsilon_\theta$ with respect to the log-SNR variable $\lambda$ to derive higher-order update rules [s:018]. The bottleneck is twofold. First, the large guidance scale narrows the convergence radius of high-order solvers, making them unstable — at guidance scale 8.0 on ImageNet 256×256, DPM-Solver-2 at 15 NFE produces FID 44.05 and DPM-Solver-3 at 15 NFE produces FID 91.59, both far worse than DDIM's 11.27 [s:039]. Second, even when these solvers converge, the solution does not fall into the same range as the original training data, a problem called "train-test mismatch" [s:005]. The authors demonstrate that at large guidance scales, previous high-order samplers converge slower than first-order DDIM, which shows they are fundamentally unstable in this regime [s:019]. The root cause is that Taylor-expanding $\epsilon_\theta$ amplifies errors when the guidance scale is large, because $\epsilon_\theta$ itself is amplified by the guidance scale factor $s$ in both classifier and classifier-free guidance formulations [s:011].

## 3. What Solution Worked

The authors propose DPM-Solver++, which solves the diffusion ODE using the data-prediction parameterization $x_\theta$ instead of $\epsilon_\theta$ [s:005]. They derive a new exact solution formula (Proposition 1) for the diffusion ODE in terms of $x_\theta$: $x_t = \frac{\sigma_t}{\sigma_s} x_s + \sigma_t \int_{\lambda_s}^{\lambda_t} e^{\lambda} \hat{x}_\theta(\hat{x}_\lambda, \lambda) d\lambda$ [s:012]. They then apply Taylor expansion to $x_\theta$ with respect to $\lambda$ to derive second-order single-step (DPM-Solver++(2S)) and multistep (DPM-Solver++(2M)) solvers [s:014]. They also adopt dynamic thresholding to clip outputs back into the valid data range, mitigating train-test mismatch [s:005]. The multistep variant DPM-Solver++(2M) reuses previous model evaluations as a buffer, avoiding redundant function evaluations [s:014]. They further derive SDE variants (SDE-DPM-Solver++1 and SDE-DPM-Solver++(2M)) for stochastic sampling [s:015]. Both second-order variants are proven to have convergence order $O(h_{\max}^2)$ under standard Lipschitz assumptions [s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Reparameterize the ODE.** The diffusion ODE in terms of $x_\theta$ is derived from the standard $\epsilon_\theta$ form via the identity $x_\theta(x_t, t) = (x_t - \sigma_t \epsilon_\theta(x_t, t))/\alpha_t$, yielding a new ODE with coefficient structure $(f(t) + g^2(t)/(2\sigma_t^2)) x_t / \sigma_t - \alpha_t g^2(t)/(2\sigma_t^2) x_\theta(x_t, t)$ [s:008], [s:010].
2. **Derive exact solution.** Proposition 1 gives the closed-form solution $x_t = \frac{\sigma_t}{\sigma_s} x_s + \sigma_t \int_{\lambda_s}^{\lambda_t} e^{\lambda} \hat{x}_\theta(\hat{x}_\lambda, \lambda) d\lambda$, which exactly computes the linear term and leaves only an exponentially-weighted integral of $x_\theta$ [s:012].
3. **Taylor-expand $x_\theta$ instead of $\epsilon_\theta$.** The key insight is that $x_\theta$ is bounded (it predicts clean data), while $\epsilon_\theta$ is amplified by the guidance scale $s$. Taylor-expanding $x_\theta$ in $\lambda$ avoids the instability [s:005], [s:019].
4. **Build single-step solver (2S).** At each step, evaluate $x_\theta$ at the current point and at a midpoint $s_i$, then combine with coefficients $(1 + \frac{1}{2r_i})$ and $-\frac{1}{2r_i}$ to achieve second-order accuracy [s:013], [s:014].
5. **Build multistep solver (2M).** Reuse the previous $x_\theta$ evaluation as a buffer, replacing the midpoint evaluation with a linear extrapolation from the two most recent outputs, reducing to one function evaluation per step [s:014].
6. **Apply dynamic thresholding.** Clip the predicted $x_0$ values to a dynamic range to prevent train-test mismatch, which further improves sample quality [s:005], [s:023].
7. **Result:** DPM-Solver++(2M) achieves FID 9.46 at 15 NFE and 9.10 at 20 NFE (without thresholding) at guidance scale 8.0, beating DDIM (11.27 at 15 NFE) and all previous high-order solvers [s:039].

## 5. Concrete Walkthrough / Core Equation

Let's verify the core algebraic identity from Proposition 1: the exact solution formula for the data-prediction ODE. The key relationship is that the data-prediction model $x_\theta$ relates to the noise-prediction model $\epsilon_\theta$ via $x_\theta = (x_t - \sigma_t \epsilon_\theta) / \alpha_t$ [s:008]. We verify that the first-order solver (which reduces to DDIM) correctly recovers the exact solution when $x_\theta$ is constant over the step. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify the first-order DPM-Solver++ update reduces to DDIM (eta=0)
# Exact solution (Prop 1, first-order approx): x_t = (sigma_t/sigma_s)*x_s + sigma_t * (e^{lam_t} - e^{lam_s}) * x_theta
# DDIM (eta=0): x_t = alpha_t * x_theta + sqrt(sigma_t^2) * epsilon_theta
# These should be equivalent via x_theta = (x_s - sigma_s * eps) / alpha_s

# Fixed test values
alpha_s, sigma_s = 0.8, 0.6   # alpha_s^2 + sigma_s^2 = 1
alpha_t, sigma_t = 0.6, 0.8   # alpha_t^2 + sigma_t^2 = 1
lam_s = np.log(alpha_s / sigma_s)
lam_t = np.log(alpha_t / sigma_t)

x_s = np.array([1.0, 2.0, 3.0])
eps_theta = np.array([0.5, -0.3, 0.1])
x_theta = (x_s - sigma_s * eps_theta) / alpha_s  # data prediction

# First-order DPM-Solver++ (exact linear + constant x_theta integral)
x_t_dpmpp = (sigma_t / sigma_s) * x_s + sigma_t * (np.exp(lam_t) - np.exp(lam_s)) * x_theta

# DDIM with eta=0
x_t_ddim = alpha_t * x_theta + sigma_t * eps_theta

# They should match exactly
assert np.allclose(x_t_dpmpp, x_t_ddim, atol=1e-12), "First-order DPM-Solver++ must equal DDIM(eta=0)"
```

This confirms the equivalence shown in Section 6.1: the first-order case of DPM-Solver++ is exactly DDIM with $\eta = 0$ [s:016]. The second-order correction then adds a Taylor term in $x_\theta$ that captures the curvature of the ODE solution, giving $O(h^2)$ local accuracy [s:029].

## 6. Verification & Where It Breaks

**Empirical verification.** On ImageNet 256×256 at guidance scale 8.0, DPM-Solver++(2M) achieves FID 9.46 at 15 NFE and 9.10 at 20 NFE without thresholding, compared to DDIM's 11.27 at 15 NFE [s:039]. With dynamic thresholding, DPM-Solver++(2M) reaches FID 8.64 at 15 NFE vs DDIM's 9.53 [s:039]. On MS-COCO 2014 with Stable Diffusion at guidance scale 7.5, DPM-Solver++(2M) achieves MSE 0.40 at 15 NFE, matching DEIS-2 (0.40) and beating DDIM (0.42) [s:041]. The ablation confirms that switching from $\epsilon_\theta$ to $x_\theta$ is the critical change: DPM-Solver-2 (using $\epsilon_\theta$) gets FID 44.05 at 15 NFE while DPM-Solver++(2S) (using $x_\theta$) gets 9.85 [s:039]. The multistep variant converges slightly faster than single-step, almost converging in 15 NFE [s:023].

**Where it breaks.** The solver assumes $x_\theta$ is Lipschitz and has bounded derivatives [s:029]. At very large guidance scales beyond what was tested, the convergence radius could still shrink. The theoretical guarantee requires $h_{\max} = O(1/M)$ to be sufficiently small [s:029]. The solver is designed for ODE sampling; SDE variants are provided but SDE-based samplers generally need more steps to converge than ODE-based ones [s:017]. The method does not address training-based accelerations like model distillation, which can achieve fewer steps but are harder to scale to large pre-trained DPMs [s:017].
