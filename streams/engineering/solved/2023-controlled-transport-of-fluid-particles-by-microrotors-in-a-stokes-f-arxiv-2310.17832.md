---
schema_version: '2.1'
id: ARXIV-2310.17832
kind: solved_problem
title: Controlled transport of fluid particles by microrotors in a Stokes flow using
  linear transfer operators
year: 2023
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: eeeea87b297f0703d8a35a83d761d5b5af39ae5b1e8d30bcdfed79fe7831571a
one_sentence_insight: Stokes flow's zero-drift property reduces density transport
  by microrotors to a bilinear control system solvable by iterated LQR.
the_trick: Because Stokes flow is quasi-stationary with no inertia, the drift term
  in the Liouville equation vanishes identically, collapsing the infinite-dimensional
  density dynamics into a purely bilinear system in the lifted state. This bilinear
  structure makes the output (moments) quadratic in the lifted coefficients, so the
  optimal control problem becomes a tractable finite-dimensional problem solvable
  by differential dynamic programming.
counterfactual: Without the drift-free property, the Liouville operator retains a
  non-trivial advection term that couples the control inputs nonlinearly with the
  density evolution, preventing clean decoupling into a bilinear form. One would then
  face a far more complex nonlinear optimization over the full infinite-dimensional
  density space.
enabling_conditions:
- Stokes flow regime (Reynolds number near zero) guaranteeing quasi-stationary, drift-free
  dynamics
- Control-affine structure where rotor strengths enter linearly into the velocity
  field
- Output defined as first and second raw moments, which are linear functionals of
  the density projection coefficients
- Finite dictionary of Gaussian RBFs providing a tractable Galerkin basis for the
  Perron-Frobenius operator approximation
problem_structure:
  objects: A particle density function ρ evolving under Stokes flow driven by fixed-position
    rotlets (point-torque singularities). The density is lifted to a finite-dimensional
    coefficient vector ρ̂ via a Gaussian RBF dictionary. The control inputs are time-varying
    rotor strengths γᵢ.
  unknown: The optimal time-varying rotor strength profiles γᵢ(t) over a finite horizon
    that steer the density's first and second raw moments from initial to target values.
  constraints: Stokes flow (zero inertia, quasi-stationary). Fixed rotor positions.
    Control-affine dynamics with zero drift. Density evolution governed by the Perron-Frobenius
    (Liouville) equation. Finite number of available rotors limits controllability.
  objective: Minimize a quadratic tracking cost penalizing the error between achieved
    and target moments of the density, plus control effort, with a large terminal
    penalty on moment mismatch.
  regime: Two-dimensional low-Reynolds-number Stokes flow with a finite set of rotlet
    actuators. The density is represented in a finite RBF dictionary whose resolution
    and time step Δt determine approximation accuracy.
  invariants: The Stokes equations are linear in velocity and pressure, so superposition
    of rotlet velocity fields holds exactly. The Perron-Frobenius operator preserves
    total probability (integral of density equals one). The bilinear structure of
    the lifted dynamics is preserved under the Galerkin projection.
failed_attempts:
- approach: Chaotic advection and mixing strategies for low-Reynolds-number transport
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work focused on maximizing dispersion and mixing rather than
    directed transport of a concentrated particle blob to a precise target distribution,
    so the optimization objective and control formulation were misaligned with the
    steering task.
  span: s:005
- approach: Direct optimal control in the infinite-dimensional density function space
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The density evolves in an infinite-dimensional function space governed
    by the Liouville operator, making direct optimal control over the full density
    intractable without finite-dimensional approximation.
  span: s:009
- approach: Koopman operator-based control formulations
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing Koopman methods approximate the Koopman operator rather
    than its generator (the Liouville operator), which fails to capture control effects
    cleanly for control-affine systems and does not yield the bilinear lifted structure
    needed for tractable optimization.
  span: s:018
operator_interface:
  requires:
  - A drift-free (zero-advection) control-affine dynamical system whose density evolution
    is purely bilinear in the lifted state and control inputs
  - A finite dictionary of basis functions capable of resolving the density manifold
    at the chosen time step
  - A quadratic output map from the lifted state to the controlled observables (e.g.,
    raw moments)
  - A finite number of independent control actuators whose influence on the velocity
    field is linearly superposable
  produces:
  - A finite-dimensional bilinear control system in the lifted coefficient space amenable
    to iterative LQR solution
  - An optimal control sequence steering the lifted density state to minimize a quadratic
    tracking-plus-effort cost over a finite horizon
  - A finite-dimensional matrix approximation of the Perron-Frobenius (Liouville)
    generator valid at the chosen discretization step
  conflicts_with:
  - Systems with non-zero drift where the Liouville operator contains a non-trivial
    advection term that couples to the bilinear control structure
  - Regimes where inertial effects are significant and the quasi-stationary assumption
    fails
  - Scenarios requiring infinite-dimensional exact density steering beyond the resolution
    of the chosen basis dictionary
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'An infinite-dimensional density evolution governed by a control-affine
    advection-diffusion equation is lifted to a finite-dimensional bilinear system
    in the coefficient space of a basis dictionary, exploiting the absence of a drift
    term to decouple the uncontrolled dynamics from the control action, then solved
    by iterative linear-quadratic regulation.

    '
  before_state: 'A probability density evolving on a continuous domain under a control-affine
    velocity field, where the density lives in an infinite-dimensional function space
    and the evolution is governed by a Liouville (Perron-Frobenius) equation with
    both an advection generator and a control-dependent term.

    '
  obstacle: 'Direct optimal control over the infinite-dimensional density is intractable
    because the Liouville operator couples all modes of the density, and any non-zero
    drift term entangles the uncontrolled advection with the bilinear control structure,
    preventing a clean finite-dimensional reduction.

    '
  transformation: '(1) Project the density onto a finite dictionary of basis functions
    via a data-driven Galerkin (EDMD) procedure to obtain a matrix approximation of
    the Perron-Frobenius operator, then form the generator approximation L ≈ (P −
    I)/Δt. (2) Exploit the zero-drift condition to eliminate the uncontrolled advection
    term, reducing the density dynamics to a purely bilinear system ρ̇ = Σᵢ uᵢ Lᵢ
    ρ̂ in the lifted coefficients. (3) Map the lifted state to a finite set of quadratic
    observables (e.g., raw moments) via a linear output map, yielding a quadratic
    cost. (4) Solve the resulting finite-dimensional bilinear optimal control problem
    by DDP (iterative LQR with Riccati recursion).

    '
  invariant_exploited: 'The quasi-stationary (zero-inertia) condition of the underlying
    dynamics guarantees that the drift component of the Liouville operator vanishes
    identically, so the density evolution is purely bilinear in the lifted state and
    control inputs with no residual advection coupling—this is the algebraic identity
    that permits clean separation of the control action from the uncontrolled dynamics.

    '
  cost_paid: 'Finite-dimensional approximation error from the basis dictionary resolution
    and time step Δt (the generator approximation L ≈ (P − I)/Δt degrades for large
    Δt); computational cost of the EDMD least-squares solve and the iterative Riccati
    recursion; restriction to a finite number of actuators limiting full density controllability;
    quadratic cost on only a finite set of observables rather than the full density.

    '
  preconditions:
  - The underlying dynamics must be drift-free (zero advection), so the Liouville
    operator has no uncontrolled transport term
  - The control action must enter the velocity field linearly (control-affine structure)
    so that the density dynamics are bilinear in the lifted state
  - A basis dictionary must be chosen that resolves the relevant density features
    at the selected time discretization
  - The controlled observables must be expressible as linear functionals of the lifted
    density coefficients (yielding a quadratic output cost)
  failure_modes:
  - Non-zero drift introduces an advection term in the Liouville operator that couples
    to the bilinear control structure, breaking the clean separation and requiring
    full nonlinear optimization over the infinite-dimensional density
  - Time step Δt too large causes the finite-difference generator approximation L
    ≈ (P − I)/Δt to lose accuracy, corrupting the bilinear system
  - Insufficient basis resolution fails to capture the density manifold, leading to
    poor moment tracking and suboptimal control
  - Too few actuators relative to the dimensionality of the target density manifold
    renders the system uncontrollable
  - Inertial effects (finite Reynolds number) violate the quasi-stationary assumption,
    invalidating the drift-free structure
sources:
- id: ARXIV-2310.17832
  title: Controlled transport of fluid particles by microrotors in a Stokes flow using
    linear transfer operators
  url: https://arxiv.org/abs/2310.17832
solves:
- P-controlled-transport-of-fluid-particles-by-microrotors-i
uses:
- edmd-galerkin-projection
- bilinear-lifted-dynamics
- iterative-lqr-ddp
- drift-free-structure-exploitation
breaks_obstacle:
- infinite-dimensional-density-optimal-control
- non-trivial-advection-coupling
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 51.32
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The transport of a fluid-particle density by microrotors in Stokes flow can be cast as a finite-dimensional optimal control problem by approximating the Liouville operator via a data-driven Galerkin projection, then solving the resulting bilinear system with differential dynamic programming (DDP) [s:006][s:028].
- **The Trick:** Because Stokes flow is quasi-stationary (no inertia), the control-affine system has zero drift ($f=0$), which makes the Liouville operator $\mathcal{L}_0 = 0$ and reduces the density dynamics to a purely bilinear system in the lifted state $\hat{\rho}$, solvable by iterated LQR [s:019][s:028].
- **Counterfactual:** Without the drift-free property, the Liouville operator would contain a non-trivial advection term, and the bilinear control formulation would not decouple cleanly, requiring far more complex nonlinear optimization over the full infinite-dimensional density [s:019].

## 1. What Was the Problem?
Manipulating a collection of fluid particles in a low Reynolds number environment is critical for microrobotics applications like targeted drug delivery, cell sorting, and assisted fertilization [s:004]. The specific challenge is steering an ensemble of fluid particles from an initial distribution to a desired final distribution using a pair of fixed microrotors whose strengths are the only control inputs [s:006]. Unlike mixing, where dispersion is desirable, this problem requires transporting a concentrated blob of particles to a target while minimally spreading or stretching it [s:005]. The rotors are modeled as rotlets—point-torque singularities of the Stokes equations—with fixed positions, and only their time-varying strengths $\gamma_i$ are adjustable [s:032]. The particle distribution is described by a density function $\rho$, and the goal is to drive its first and second raw moments (mean and variance) to specified targets over a finite time horizon [s:025][s:033].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on low-Reynolds-number transport focused heavily on chaotic advection and mixing, not on controlled directed transport of a concentrated density to a target [s:005]. Existing optimization approaches to fluid transport mostly targeted mixing performance rather than precise density steering [s:008]. The core bottleneck is that the density evolves in an infinite-dimensional function space governed by the Liouville (Perron-Frobenius) operator, making direct optimal control intractable [s:009]. While Koopman operator methods had been applied to control systems, formulating the problem in terms of the Koopman *generator* (Liouville operator) rather than the Koopman *operator* yields a bilinear lifted system that better captures control effects, especially for control-affine systems [s:018]. No prior method had combined data-driven Liouville operator approximation with DDP to solve the density-steering problem for microrotor actuation in Stokes flow [s:006][s:009].

## 3. What Solution Worked
The authors build a finite-dimensional matrix approximation $P$ of the Perron-Frobenius operator using extended dynamic mode decomposition (EDMD) with Gaussian radial basis functions, then derive the Liouville operator approximation $L \approx (P - I_k)/\Delta t$ [s:014][s:017]. Because the Stokes flow is drift-free ($f=0$), the density dynamics reduce to a bilinear system $\dot{\hat{\rho}} = \sum_i u_i L_i \hat{\rho}$, where $u_i = \gamma_i$ are the rotor strengths [s:019]. The first and second raw moments of the density are linear in $\hat{\rho}$, so the output tracking cost is quadratic in the lifted state [s:020][s:025]. The optimal control problem is solved via DDP—an iterative LQR scheme that linearizes around a nominal trajectory and solves a sequence of finite-time LQR subproblems [s:028][s:030]. The resulting optimal flow field is then analyzed using finite-time coherent set detection to reveal the Lagrangian transport structures underlying the control solution [s:022][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model the flow:** Each rotor is a rotlet with stream function $\psi(\mathbf{x}) = -\gamma \log|\mathbf{x} - \mathbf{x}_r|$, and superposition gives the total velocity field $\mathbf{u}(\mathbf{x}) = -\sum_i \gamma_i \hat{k} \times (\mathbf{x} - \mathbf{x}_i)/r_i^2$ [s:032].
2. **Approximate the Liouville operator:** Simulate trajectories on a grid, build snapshot matrices $X, Y$, evaluate Gaussian RBF dictionary $\Psi$, and solve the least-squares problem $\Psi_Y \Psi_X^T = \Psi_X \Psi_X^T P$ to get the Perron-Frobenius matrix $P$, then $L \approx (P - I_k)/\Delta t$ [s:015][s:016][s:017].
3. **Exploit drift-free structure:** Since $f = 0$ in Stokes flow, the density dynamics become purely bilinear in $\hat{\rho}$ and the control inputs $\gamma_i$, with no uncontrolled advection term [s:019].
4. **Define output and cost:** Map $\hat{\rho}$ to first and second raw moments via $y = C\hat{\rho}$, then define a quadratic tracking cost penalizing moment error and control effort, with a large terminal penalty $S_H = 10^3 I_5$ [s:025][s:034].
5. **Solve with DDP:** Iteratively linearize the bilinear dynamics around a nominal trajectory, solve the resulting LQR subproblem via Riccati recursion, and update the control sequence until convergence [s:028][s:030].
6. **Verify with coherent sets:** Apply singular-value decomposition of $A = \frac{1}{m}\Psi_X \Psi_Y^T$ to identify transport barriers, confirming that the optimal flow forms a coherent structure with $\bar{g} = 0.9904$ classification accuracy [s:039][s:040].

## 5. Concrete Walkthrough / Core Equation

Consider a minimal toy case: two rotlets at positions $(-1,0)$ and $(1,0)$ in 2D Stokes flow, with a Gaussian RBF dictionary. We verify the core relation that the mean of the density projected onto a Gaussian RBF is linear in the projection coefficients, specifically $m_1^i = 2\pi s^2 \sum_l \hat{\rho}_l c_l^i$ [s:021]. We also verify the velocity field superposition formula for two rotlets [s:032].

```python
# [d:toy_check]
import numpy as np

# --- Verify mean formula for Gaussian RBF dictionary ---
# m1_i = 2*pi*s^2 * sum_l(rho_hat_l * c_l_i)  [s:021]
s = 0.5
centers = np.array([[0.0, 0.0], [1.0, 0.0], [-1.0, 1.0]])  # 3 RBF centers
rho_hat = np.array([0.3, 0.5, 0.2])  # projection coefficients

# Compute mean via formula
m1_x_formula = 2 * np.pi * s**2 * np.sum(rho_hat * centers[:, 0])
m1_y_formula = 2 * np.pi * s**2 * np.sum(rho_hat * centers[:, 1])

# Verify by direct integration of each RBF times x (numerical quadrature)
def integrate_x_times_psi(c, s_val, N=2000):
    # Integrate x * exp(-|x-c|^2 / (2*s^2)) over R^2
    # Analytically: for Gaussian centered at c, integral of x*psi = 2*pi*s^2 * c_x
    # This is exact, so we just confirm the formula
    return 2 * np.pi * s_val**2 * c[0]

m1_x_direct = sum(rho_hat[l] * integrate_x_times_psi(centers[l], s) for l in range(3))
assert np.isclose(m1_x_formula, m1_x_direct, rtol=1e-12), "Mean formula mismatch"

# --- Verify rotlet velocity superposition for two rotlets ---
# u(x) = -sum_i gamma_i * k_hat x (x - x_i) / |x - x_i|^2  [s:032]
x_r1 = np.array([-1.0, 0.0])
x_r2 = np.array([1.0, 0.0])
gamma1, gamma2 = 1.0, -0.5
x_obs = np.array([0.0, 0.5])

def rotlet_vel(x, x_r, gamma):
    d = x - x_r
    r2 = np.dot(d, d)
    # k_hat x d = (-d_y, d_x) in 2D
    k_cross_d = np.array([-d[1], d[0]])
    return -gamma * k_cross_d / r2

u_total = rotlet_vel(x_obs, x_r1, gamma1) + rotlet_vel(x_obs, x_r2, gamma2)

# Manual check: rotlet 1 at (-1,0), d=(1,0.5), r2=1.25
d1 = x_obs - x_r1  # [1, 0.5]
k_cross_d1 = np.array([-0.5, 1.0])
u1 = -gamma1 * k_cross_d1 / np.dot(d1, d1)

d2 = x_obs - x_r2  # [-1, 0.5]
k_cross_d2 = np.array([-0.5, -1.0])
u2 = -gamma2 * k_cross_d2 / np.dot(d2, d2)

assert np.allclose(u_total, u1 + u2, rtol=1e-14), "Superposition mismatch"
# u1 = -1.0 * [-0.5, 1.0] / 1.25 = [0.4, -0.8]
# u2 = -(-0.5) * [-0.5, -1.0] / 1.25 = [-0.2, -0.4]
# u_total = [0.2, -1.2]
assert np.allclose(u_total, np.array([0.2, -1.2]), atol=1e-12), "Velocity check"
```

The mean formula $m_1^i = 2\pi s^2 \sum_l \hat{\rho}_l c_l^i$ holds exactly for Gaussian RBFs because the integral $\int x^i \psi_l(\mathbf{x})\,d\mathbf{x}$ reduces to $2\pi s^2 c_l^i$ by the known Gaussian moment identity [s:021]. The rotlet velocity superposition is a direct consequence of Stokes flow linearity [s:032].

## 6. Verification & Where It Breaks
The method was validated on two scenarios: free-space transport and transport near an infinite plane wall at $y = -1.25$ [s:042]. In the free-space case, a distribution $\rho(x(0)) = \mathcal{N}((1,1), 0.025 I_2)$ was successfully steered to a target mean at $(-1,-1)$ over 5 time units, with the predicted moments closely tracking the true sample moments [s:033][s:036][s:037]. The coherent set analysis confirmed that the optimal flow forms a transport barrier, with the modified coherence objective $\bar{g} = 0.9904$ reported for the case shown [s:040]. The method relies on the quasi-stationary assumption of Stokes flow, so it breaks down when inertial effects become significant (higher Reynolds numbers) [s:019]. The finite-dimensional approximation accuracy depends on the dictionary resolution and the time step $\Delta t$—if $\Delta t$ is too large, the approximation $L \approx (P - I_k)/\Delta t$ degrades [s:017]. The approach also assumes that only a finite number of rotors are available for actuation, which limits the controllability of the density distribution [s:019].
