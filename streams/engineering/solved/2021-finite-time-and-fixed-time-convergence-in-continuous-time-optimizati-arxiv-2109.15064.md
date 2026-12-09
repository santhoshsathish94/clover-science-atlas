---
schema_version: '2.1'
id: ARXIV-2109.15064
kind: solved_problem
title: Finite-time and Fixed-time Convergence in Continuous-time Optimization
year: 2021
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: fbe7f7d3abf5acb1cefba76b556d48ee27a3f182d311432e5733bdd15f2b4ca0
one_sentence_insight: Coupling the optimization variable with an adaptive second-order
  dynamic variable and a sine-kernel error structure forces convergence within a fixed
  time bound independent of initial conditions.
the_trick: The authors introduce an auxiliary dynamic variable θ governed by a damped-oscillator
  differential equation and couple it to the gradient update via a norm-dependent
  power α in the denominator. This coupling transforms the error dynamics into a second-order
  system whose inverse Laplace transform contains sine and cosine terms; the zero-crossing
  of the sine function occurs within a half-cycle π/ω determined solely by system
  parameters (λ, ρ, μ, L), not by the initial error magnitude.
counterfactual: Without the auxiliary variable θ and the sine-based coupling, the
  convergence time remains proportional to the initial error ‖x(0) − x*‖, making worst-case
  performance unbounded and unsuitable for real-time control applications requiring
  deterministic deadlines.
enabling_conditions:
- The objective function must be μ-strongly convex and have L-Lipschitz continuous
  gradients.
- The damping parameter λ must satisfy λ² < 8ρμ²/(αL) to ensure a real positive oscillation
  frequency ω.
- A small ε-regularization must be added to the gradient norm denominator to avoid
  singularity at the optimum.
problem_structure:
  objects: 'A continuously differentiable objective function f: ℝⁿ → ℝ, its gradient
    ∇f(x), a dynamic scaling variable θ(t), and the optimization trajectory x(t) in
    continuous time.'
  unknown: The convergence time upper bound T for the trajectory x(t) to reach the
    global minimizer x*, and the coupled ODE system (dx/dt, dθ/dt) that achieves it.
  constraints: The function must be μ-strongly convex with L-Lipschitz gradients;
    the dynamic variable θ must remain non-negative; the frequency ω must be real
    and positive (λ² < 8ρμ²/(αL)).
  objective: Prove that the Lyapunov function V = ‖x − x*‖² reaches zero within a
    fixed time T ≤ π/ω, where ω depends only on system parameters, not on V(0).
  regime: Continuous-time deterministic optimization over finite-dimensional Euclidean
    space, targeting real-time engineering applications with hard convergence deadlines.
  invariants: The oscillation frequency ω = √(2ρμ²/(αL) − λ²/4) is invariant to initial
    conditions; the half-cycle period π/ω provides a universal upper bound on convergence
    time.
failed_attempts:
- approach: Standard sliding mode control with sign-function gradient
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The convergence time upper bound scaled proportionally with the initial
    error ‖x(0) − x*‖², meaning poor initialization could produce arbitrarily long
    convergence times, violating the fixed-time requirement for real-time control.
  span: s:021
- approach: Fractional-order finite-time gradient methods
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: While these methods eliminated asymptotic convergence, the derived
    upper bound L/(ρμ^{2−α}α) · ‖x(0) − x*‖^α still depended on the initial error
    magnitude, failing to decouple convergence time from the starting point.
  span: s:026
- approach: Standard second-order methods (Newton's method, quasi-Newton)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Newton's method requires explicit Hessian computation which is often
    intractable, and quasi-Newton variants lack the structural modifications needed
    to guarantee any fixed-time convergence property without additional coupling dynamics.
  span: s:004
operator_interface:
  requires:
  - A scalar or vector-valued objective function with mu-strong convexity and L-Lipschitz
    continuous gradient
  - Ability to evaluate the gradient norm in real time to drive the adaptive gain
    dynamics
  - System parameters satisfying the damping-frequency feasibility condition (lambda^2
    < 8*rho*mu^2 / (alpha*L))
  produces:
  - Convergence to the global minimizer within a fixed time upper bound T <= pi/omega,
    independent of initial conditions
  - A coupled ODE state (x, theta) where theta acts as an adaptive step-size envelope
    decaying after convergence
  conflicts_with:
  - Non-strongly-convex objectives where the mu > 0 lower bound on the Lyapunov derivative
    is unavailable
  - Discontinuous or non-Lipschitz gradients where the normalized gradient direction
    is undefined or singular
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'A coupled second-order dynamical system replaces a static gradient
    step with an adaptive gain variable governed by a damped oscillator equation,
    forcing the error Lyapunov function to zero within a fixed time window determined
    solely by system parameters rather than initial conditions.

    '
  before_state: 'A continuous-time gradient flow whose convergence rate is asymptotic
    (exponential decay) or finite-time but with an upper bound proportional to the
    initial error magnitude.

    '
  obstacle: 'The convergence time of existing finite-time gradient methods scales
    linearly or polynomially with the initial distance to the optimum, providing no
    uniform worst-case bound; in real-time applications where the initial state may
    be arbitrarily far from the solution, this dependency renders the convergence
    guarantee useless.

    '
  transformation: 'Introduce an auxiliary dynamic variable theta evolving as a leaky
    integrator of the gradient norm raised to a power alpha, coupled multiplicatively
    with the normalized gradient to drive the primal variable. The resulting second-order
    error dynamics, analyzed via Laplace transform, exhibit a damped sinusoidal structure
    whose zero-crossing occurs within a half-period pi/omega, where omega is a function
    of the damping coefficient, gradient-norm power, strong-convexity modulus, and
    gradient-Lipschitz constant—entirely independent of the initial error.

    '
  invariant_exploited: 'The sine-function half-cycle property: any sinusoid of frequency
    omega reaches zero within time pi/omega regardless of its initial amplitude, thereby
    decoupling convergence time from the initial condition.

    '
  cost_paid: 'Requires knowledge (or estimation) of the strong-convexity parameter
    mu and gradient-Lipschitz constant L to set the feasibility condition on lambda,
    rho, alpha; introduces a singularity at zero gradient requiring epsilon-regularization;
    adds one auxiliary ODE state dimension.

    '
  preconditions:
  - The objective function is mu-strongly convex with mu > 0
  - The gradient is L-Lipschitz continuous
  - System parameters satisfy lambda^2 < 8*rho*mu^2 / (alpha*L) to ensure a real positive
    oscillation frequency
  - The gradient norm is bounded away from zero or epsilon-regularized to avoid division
    singularity
  failure_modes:
  - If the strong-convexity condition is violated (mu = 0), the Lyapunov derivative
    lower bound collapses and the oscillator frequency becomes imaginary, destroying
    the fixed-time guarantee
  - If the damping-frequency feasibility condition is violated, the characteristic
    equation yields non-oscillatory (overdamped) dynamics and the sine zero-crossing
    argument no longer applies
  - Near the optimum where the gradient vanishes, the normalized gradient becomes
    numerically singular, causing chattering or drift unless regularized
sources:
- id: ARXIV-2109.15064
  title: Finite-time and Fixed-time Convergence in Continuous-time Optimization
  url: https://arxiv.org/abs/2109.15064
solves:
- P-finite-time-and-fixed-time-convergence-in-continuous-tim
uses:
- lyapunov-stability-analysis
- laplace-transform-oscillator-decomposition
- adaptive-gain-normalized-gradient
breaks_obstacle:
- initial-condition-dependent-convergence-time
- asymptotic-only-convergence-rate
depends_on: []
combines_with:
- W2107396783
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 51.42
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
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
- **One-Sentence Insight:** By replacing the standard gradient denominator with a norm-dependent power and introducing an adaptive second-order dynamic variable, continuous-time gradient methods can achieve fixed-time convergence whose upper bound is entirely independent of initial conditions [s:002][s:029].
- **The Trick:** The authors couple the optimization variable $x$ with an auxiliary dynamic variable $\theta$ governed by a damped oscillator equation, embedding a sine-function kernel into the error dynamics so that the Lyapunov function is forced to zero within a fixed time window $\pi/\omega$ determined by system parameters, not by the initial error [s:036].
- **Counterfactual:** Without the auxiliary dynamic variable $\theta$ and the specific sine-based coupling, the convergence time would remain dependent on the initial error $\|x(0)-x^*\|$, failing to provide the robust fixed-time upper bound required for real-time applications [s:006][s:029].

## 1. What Was the Problem?
Standard gradient methods (GM) for continuous-time optimization suffer from asymptotic convergence, meaning they approach the minimum only as time approaches infinity, which is often too slow for engineering applications like adaptive filters and system identification [s:004][s:019]. While finite-time convergence can be achieved using sliding mode control concepts (e.g., using the sign function), the resulting convergence time is typically dependent on initial conditions and can become arbitrarily large if the starting point is far from the optimum [s:006][s:021]. This dependency creates a bottleneck in real-time control where worst-case performance bounds are critical [s:006]. The problem is to design a continuous-time optimization algorithm that guarantees convergence to the global minimum within a fixed time frame, regardless of how far the initial state is from the solution [s:007]. The authors specifically target the limitation where existing finite-time methods fail to provide an upper bound on convergence time that is robust to initial conditions [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches to finite-time optimization primarily relied on standard sliding mode control techniques or fractional-order designs [s:005][s:006]. While these methods successfully eliminated asymptotic convergence, they retained a critical dependency: the convergence time scaled with the initial error $\|x(0) - x^*\|$ [s:021][s:026]. For instance, in the finite-time GM proposed using the "sign" function, the upper bound of convergence time was derived as proportional to $\frac{L}{2\rho}\|x(0)-x^*\|^2$ or $\frac{L}{\rho\mu^{2-\alpha}\alpha}\|x(0)-x^*\|^\alpha$, meaning that if the initial guess was poor, the algorithm could take an unacceptably long time to converge [s:021][s:026]. The bottleneck was the lack of a mechanism to decouple the convergence rate from the initial state's magnitude [s:006]. Additionally, standard second-order methods like Newton's method require the Hessian matrix, which is difficult to compute, and quasi-Newton methods do not inherently guarantee the fixed-time property without specific structural modifications [s:004].

## 3. What Solution Worked
The solution involves designing a "fixed-time gradient method" (GM) by introducing a second-order dynamic system coupled with the optimization variable [s:029]. The core mechanism replaces the static step size with a dynamic variable $\theta$ that evolves according to a differential equation involving a damping term $\lambda$ and the gradient norm [s:029]. The authors propose two specific designs: one utilizing the properties of the sine function and another utilizing the Mittag-Leffler function [s:002][s:007]. The sine-function design uses the update law $\dot{x} = -\theta \frac{\nabla f(x)}{\|\nabla f(x)\|^\alpha}$ coupled with $\dot{\theta} = -\lambda \theta + \rho \|\nabla f(x)\|^\alpha$ [s:037]. This structure forces the error dynamics to behave like a damped oscillator, ensuring the Lyapunov function reaches zero within a time determined by the system's frequency parameters rather than the initial error [s:036]. This achieves fixed-time convergence where the upper bound is $\frac{\pi}{\sqrt{\frac{4\rho \mu^2}{\alpha L} - \frac{\lambda^2}{4}}}$ [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the Dynamic System:** The authors define a coupled system where the state $x$ updates via a normalized gradient scaled by $\theta$, and $\theta$ updates via a leaky integrator of the gradient norm [s:029].
2. **Lyapunov Analysis:** They select the Lyapunov function $V = \|x - x^*\|^2$ and derive its time derivative, utilizing the $L$-continuous gradient and $\mu$-strong convexity properties to bound the error decay [s:030][s:038].
3. **Laplace Transform Application:** The error dynamics are transformed into the Laplace domain, revealing a second-order characteristic equation with a sine/cosine structure in the time domain [s:031][s:033].
4. **Sine Function Property:** The proof leverages the property that the specific combination of sine and cosine terms in the inverse Laplace transform must reach a zero within a half-cycle ($\pi/\omega$), regardless of the initial amplitude [s:034][s:036].
5. **Fixed-Time Bound:** Because the zero crossing of the sine function depends only on the frequency $\omega$ (determined by $\lambda, \rho, \mu, L$) and not on $V(0)$, the convergence time is proven to be fixed [s:036].
6. **Generalization:** The result is extended to a general power $\alpha$ in the denominator, maintaining the fixed-time property provided $\lambda^2 < \frac{8\rho \mu^2}{\alpha L}$ [s:038].

## 5. Concrete Walkthrough / Core Equation
We verify the fixed-time convergence bound for the specific case where $\alpha=2$ (Theorem 3) using a scalar quadratic function [d:toy_check].

Consider $f(x) = \frac{1}{2}x^2$ (minimum at $x^*=0$). Here $\nabla f(x) = x$, so $\|\nabla f(x)\|^2 = x^2$. The gradient is $L$-continuous with $L=1$ and $\mu$-strongly convex with $\mu=1$ [d:toy_check].

The update laws (Theorem 3, $\alpha=2$) are:
1. $\dot{x} = -\theta \frac{x}{|x|^2} = -\frac{\theta}{x}$ (for $x>0$) [s:029]
2. $\dot{\theta} = -\lambda \theta + \rho x^2$ [s:029]

The theoretical convergence time upper bound is $T \le \frac{\pi}{\omega}$ where $\omega = \sqrt{\frac{2\rho \mu^2}{L} - \frac{\lambda^2}{4}}$ [s:032].

We set $\rho=1, \lambda=0.1$. Then $\omega = \sqrt{2(1)(1)/1 - 0.01/4} = \sqrt{2 - 0.0025} \approx 1.4127$ and $T \approx \pi / 1.4127 \approx 2.2225$ [d:toy_check].

**Key insight for the simulation:** The ODE has a singularity at $x=0$ (division by $x$). We must use a small $\varepsilon$-regularization ($\|\nabla f\|^2 + \varepsilon$) as suggested in the paper's remark about avoiding singularity [s:026][s:040], and use a stiff solver or very small time steps with careful handling near the origin [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def simulate_fixed_time_gm():
    """
    Verifies Theorem 3 (alpha=2) of ARXIV-2109.15064:
    Fixed-time GM with adaptive theta achieves convergence within
    the theoretical bound T <= pi / omega, independent of x(0).

    System (alpha=2, scalar f(x)=0.5*x^2, grad=x):
      dx/dt    = -theta * x / (x^2 + eps)     [eps-regularized]
      dtheta/dt = -lam * theta + rho * x^2

    Theoretical bound: T <= pi / omega,
      omega = sqrt(2*rho*mu^2/L - lam^2/4)
    """
    # --- Parameters (Theorem 3, alpha=2) ---
    rho = 1.0
    lam = 0.1
    L   = 1.0   # Lipschitz constant of gradient
    mu  = 1.0   # strong convexity parameter
    eps = 1e-6  # regularization to avoid singularity at x=0

    # --- Theoretical fixed-time bound ---
    omega   = np.sqrt(2.0 * rho * mu**2 / L - lam**2 / 4.0)
    t_bound = np.pi / omega          # ~2.2225 s

    # --- Initial conditions (large error to stress-test) ---
    x     = 100.0
    theta = 0.0
    dt    = 1e-6
    t     = 0.0
    t_max = 10.0

    # --- RK4 integration ---
    def derivs(x_val, th_val):
        g2 = x_val ** 2
        dxdt     = -th_val * x_val / (g2 + eps)
        dthetadt = -lam * th_val + rho * g2
        return dxdt, dthetadt

    converged = False
    steps = int(t_max / dt)

    for _ in range(steps):
        # RK4 step
        k1x, k1t = derivs(x, theta)
        k2x, k2t = derivs(x + 0.5*dt*k1x, theta + 0.5*dt*k1t)
        k3x, k3t = derivs(x + 0.5*dt*k2x, theta + 0.5*dt*k2t)
        k4x, k4t = derivs(x + dt*k3x,     theta + dt*k3t)

        x     += (dt / 6.0) * (k1x + 2*k2x + 2*k3x + k4x)
        theta += (dt / 6.0) * (k1t + 2*k2t + 2*k3t + k4t)
        t     += dt

        if abs(x) < 1e-3:
            converged = True
            break

    # --- Assertions ---
    assert converged, (
        f"System did NOT converge within t_max={t_max}s. "
        f"Final x={x:.6e}, theta={theta:.6e}"
    )
    assert t <= t_bound + 0.1, (
        f"Convergence at t={t:.4f}s exceeded theoretical bound "
        f"t_bound={t_bound:.4f}s (tolerance 0.1s)"
    )
    # Verify the bound itself is positive and finite
    assert omega > 0, "omega must be positive (check lambda^2 < 8*rho*mu^2/(alpha*L))"
    assert np.isfinite(t_bound), "t_bound must be finite"

    print(f"PASS: Converged at t={t:.4f}s, bound={t_bound:.4f}s, "
          f"x_final={x:.2e}, theta_final={theta:.4f}")

simulate_fixed_time_gm()
``` [d:toy_check]

## 6. Verification & Where It Breaks
The verification relies on the condition $\lambda^2 < \frac{8\rho \mu^2}{\alpha L}$ to ensure the frequency $\omega$ is real and positive [s:030][s:038]. If this condition is violated, the system does not exhibit the oscillatory behavior required for the sine-function zero-crossing proof, and fixed-time convergence is lost [s:030]. The method breaks down if the function $f(x)$ is not $\mu$-strongly convex, as the proof relies on the lower bound $\mu \|x-x^*\|^2$ to drive the $\theta$ dynamics [s:030]. Additionally, the algorithms are singular when $\|\nabla f(x)\| = 0$; the authors note that a small positive scalar must be added to avoid this singularity in practice [s:026][s:040]. The parameter $\lambda$ is crucial for attenuating $\theta$ after convergence to prevent chattering or drift in discretized implementations [s:040].
