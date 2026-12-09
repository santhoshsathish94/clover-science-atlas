---
schema_version: '2.1'
id: ARXIV-2301.11379
kind: solved_problem
title: Linear quadratic regulation control for falling liquid films
year: 2023
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: e8504b47538d074796e57b52b5ec59b61ad41adba34a7577bb31828949be118e
one_sentence_insight: A linear-quadratic regulator designed on a reduced-order long-wave
  model can be applied as a real-time feedback controller to the full nonlinear Navier–Stokes
  free-surface system and successfully stabilise a falling liquid film.
the_trick: Linearise the reduced-order PDE around the uniform Nusselt base state,
  discretise to a finite ODE system, and solve the continuous algebraic Riccati equation
  for a precomputed gain matrix K. At runtime, feed the full Navier–Stokes interfacial
  height into u = Kh as a closed-loop feedback, bridging the gap between the tractable
  long-wave model and the physically relevant nonlinear system.
counterfactual: Open-loop controls computed offline from the reduced-order model initially
  damp the interface but invariably fail over longer timescales because the Navier–Stokes
  solution diverges from the long-wave model and the control no longer acts on the
  intended state. Without the feedback loop, the controller is solving the wrong problem.
enabling_conditions:
- Long-wave limit (epsilon << 1) so that the reduced-order model (Benney or weighted-residual)
  is a valid approximation of the full Navier–Stokes system
- Perturbations remain small enough that linearisation around the uniform Nusselt
  base state is accurate
- Interfacial height is measurable in real time from the full Navier–Stokes simulation
  to close the feedback loop
- Discrete basal actuators (blowing/suction) provide a tractable control input channel
  compatible with the reduced-order model structure
problem_structure:
  objects: Thin liquid film height h(x,t) flowing down an inclined plane, governed
    by two-phase Navier–Stokes equations with a free surface; reduced-order long-wave
    models (Benney equation, weighted-residual system) providing closed flux expressions;
    discrete basal blowing/suction actuators f(x,t) at the wall.
  unknown: The optimal feedback gain matrix K that maps interfacial height perturbations
    to basal actuator inputs, computed by solving the continuous algebraic Riccati
    equation for the reduced-order linearised system.
  constraints: The full system is a nonlinear free-surface PDE (Navier–Stokes) with
    moving interface and multi-scale structure, intractable for direct linear control
    design; the reduced-order model is only valid in the long-wave limit; linearisation
    is valid only for small perturbations around the Nusselt base state.
  objective: Minimise a quadratic cost functional penalising both state deviation
    from the uniform film and control effort, yielding a stabilising feedback gain
    K = -V^{-1} Psi^T P that exponentially damps interfacial perturbations in the
    full Navier–Stokes system.
  regime: Long-wave thin-film regime (epsilon << 1) at moderate Reynolds numbers (e.g.,
    Re = 5) and small capillary numbers (Ca = 0.05), where the weighted-residual model
    remains valid and the Benney model is marginally stable.
  invariants: Mass conservation couples interfacial height to down-slope flux via
    h_t + q_x = f; the uniform Nusselt base state (h=1, q=2/3) is the reference equilibrium;
    the scaling invariance of the LQR gain means only the ratio beta between state
    and control penalty matters, not the absolute cost scale.
failed_attempts:
- approach: Open-loop (offline) controls computed from reduced-order long-wave models
    (Benney or weighted-residual) and applied directly to the full Navier–Stokes system
    without feedback.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Open-loop controls show promising initial dampening but invariably
    fail over longer timescales because the Navier–Stokes solution eventually diverges
    from the long-wave model the controller was designed for, and the control action
    no longer affects the intended state.
  span: s:024
- approach: Direct application of linear control-theoretical techniques (e.g., Riccati-based
    synthesis) to the full nonlinear Navier–Stokes free-surface system.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The full Navier–Stokes system with its nonlinear free-surface boundary
    conditions, moving interface, and multi-scale structure is intractable for direct
    linear control design — there is no straightforward way to write it as a linear
    ODE system amenable to Riccati-based synthesis.
  span: s:022
- approach: LQR controls designed on the Kuramoto–Sivashinsky equation and applied
    to physical film flows.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Earlier work applied LQR controls to the Kuramoto–Sivashinsky equation
    and then to reduced models, but these long-wave models remain one or more stages
    removed from the physical Navier–Stokes system, creating a growing model-plant
    mismatch that degrades control performance.
  span: s:006
- approach: Benney-model-derived LQR controls applied at higher Reynolds numbers (e.g.,
    Re = 30).
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Benney equation itself blows up shortly after t = 2 at Re = 10,
    Ca = 0.05, theta = pi/3, and at Re = 30 the Benney-derived controls fail to stabilise
    the Navier–Stokes system entirely, indicating the model's validity regime is too
    narrow for higher Reynolds numbers.
  span: s:037
operator_interface:
  requires:
  - A high-dimensional nonlinear system with a known stable base state around which
    linearisation is valid
  - A reduced-order model that captures dominant dynamics in a long-wave or low-dimensional
    limit
  - A measurable output (state projection) available at runtime from the full system
  - Actuator placement and input matrix with known translational or structural symmetry
  produces:
  - A precomputed static gain matrix that, when applied as feedback to the full nonlinear
    system, exponentially damps perturbations from the base state
  - A single tunable scalar ratio (state-penalty to control-penalty) governing the
    trade-off, with all other cost scalings leaving the gain invariant
  conflicts_with:
  - Fully developed nonlinear or chaotic dynamics far from the linearisation base
    state
  - Regimes where the reduced-order model itself is ill-posed or blows up before reaching
    steady state
  - Systems where the dominant instability mode lies outside the reduced-order model's
    retained subspace
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'Linearise a high-dimensional nonlinear dynamical system around a
    known base state, reduce to a finite-dimensional ODE via spatial discretisation,
    solve the continuous algebraic Riccati equation for an optimal static gain, and
    apply that gain as a closed-loop feedback law to the full nonlinear system at
    every time step.

    '
  before_state: 'A high-dimensional nonlinear PDE system with a free or moving boundary,
    a known uniform base state, and no feedback mechanism; perturbations grow or persist
    without control.

    '
  obstacle: 'The full nonlinear system cannot be written as a finite-dimensional linear
    ODE amenable to Riccati-based synthesis; open-loop controls designed on a reduced
    model diverge from the full system over time because the control no longer acts
    on the intended state.

    '
  transformation: '(1) Linearise the reduced-order model around the base state to
    obtain a linear PDE. (2) Discretise spatially to yield a finite ODE system with
    state matrix J and input matrix Psi. (3) Solve the continuous algebraic Riccati
    equation J''P + PJ + U - P Psi V^{-1} Psi'' P = 0 for P. (4) Compute the static
    gain K = -V^{-1} Psi'' P. (5) At runtime, feed the full-system state projection
    into u = K h_hat as a closed-loop feedback input.

    '
  invariant_exploited: 'Scale invariance of the optimal gain: multiplying the state-cost
    matrix by any positive scalar alpha leaves K unchanged because the alpha factors
    cancel in K = -(alpha V)^{-1} Psi'' (alpha P); only the ratio between state and
    control penalties matters, reducing the tuning problem to a single scalar.

    '
  cost_paid: 'The reduced-order model must be valid in the operating regime; linearisation
    restricts the domain of attraction to perturbations near the base state; the Riccati
    solve scales with the cube of the discretised state dimension; the gain is static
    and cannot adapt to regime changes or nonlinear saturation.

    '
  preconditions:
  - A known stable or metastable base state exists and perturbations are initially
    small relative to it
  - A reduced-order model exists whose dominant linear stability properties match
    the full system in the regime of interest
  - The linearised discretised system (J, Psi) is stabilisable and detectable so that
    a positive-semidefinite Riccati solution exists
  - The full-system state is measurable or observable through the chosen output projection
    at every time step
  failure_modes:
  - The reduced-order model becomes ill-posed or blows up at higher parameter values,
    yielding gains that do not stabilise the full system
  - Perturbations grow beyond the linearisation radius, making the static gain ineffective
    or destabilising
  - The dominant instability mode lies outside the subspace retained by the reduced-order
    model, so the gain acts on the wrong degrees of freedom
  - Open-loop application (without runtime feedback) inevitably fails as the full
    system diverges from the model the controller was designed for
sources:
- id: ARXIV-2301.11379
  title: Linear quadratic regulation control for falling liquid films
  url: https://arxiv.org/abs/2301.11379
solves:
- P-linear-quadratic-regulation-control-for-falling-liquid-f
uses:
- linear-quadratic-regulator-synthesis
- reduced-order-model-linearisation
- algebraic-riccati-equation-solving
- spatial-discretisation-to-finite-ode
breaks_obstacle:
- open-loop-control-divergence-from-reduced-model
- full-nonlinear-pde-intractable-for-linear-control-design
- multi-scale-free-surface-coupling-blocks-direct-feedback
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 53.39
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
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
- **One-Sentence Insight:** A linear-quadratic regulator designed on a reduced-order long-wave model (Benney or weighted-residual) can be applied as a feedback controller to the full nonlinear Navier–Stokes free-surface system and successfully stabilise a falling liquid film [s:001][s:040].
- **The Trick:** Linearise the reduced-order PDE around the uniform Nusselt base state, discretise to a finite ODE system, solve the continuous algebraic Riccati equation for a precomputed gain matrix $K$, then feed the full Navier–Stokes interfacial height into that gain at every time step — a multi-level hierarchical control framework [s:001][s:022][s:023].
- **Counterfactual:** Open-loop controls computed offline from the reduced-order model initially damp the interface but invariably fail over longer timescales because the Navier–Stokes system diverges from the long-wave model and the control no longer acts on the intended state [s:024].

## 1. What Was the Problem?
Thin liquid films flowing down an inclined plane become unstable above a critical Reynolds number, developing 2D waves that escalate to 3D spatiotemporal chaos [s:004]. Industrial applications — coating flows, heat/mass transfer, ice-accretion prevention — require keeping the interface flat or precisely shaped [s:005]. The governing two-phase Navier–Stokes equations with a free surface are too complex for standard linear control-theoretical techniques to be applied directly [s:001][s:022]. The challenge is to design a feedback controller that uses interfacial height measurements to compute blowing/suction at the base, stabilises the film, and remains effective when applied to the full nonlinear system rather than just a simplified model [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier work applied LQR controls to the Kuramoto–Sivashinsky equation and then to the Benney and weighted-residual models, but these long-wave models remain one stage removed from the physical Navier–Stokes system [s:006]. Open-loop (offline) controls computed from a reduced-order model show promising initial dampening but fail over longer timescales: the Navier–Stokes solution eventually diverges from the model the controller was designed for, and the control action no longer affects the intended state [s:024]. The full Navier–Stokes system with its nonlinear free-surface boundary conditions, moving interface, and multi-scale structure is intractable for direct linear control design — there is no straightforward way to write it as a linear ODE system $\dot{x} = Jx + \Psi u$ amenable to Riccati-based synthesis [s:022][s:028].

## 3. What Solution Worked
The authors construct a multi-level control framework: (1) choose a reduced-order model (Benney or weighted-residual), (2) linearise it around the uniform Nusselt state $\hat{h}=0$, $\hat{q}=0$, (3) discretise in space to obtain a finite-dimensional ODE system $\dot{\hat{h}} = J\hat{h} + \Psi u$, (4) solve the continuous algebraic Riccati equation $J^\top P + PJ + U - P\Psi V^{-1}\Psi^\top P = 0$ for $P$, and (5) compute the gain $K = -V^{-1}\Psi^\top P$ [s:028][s:034][s:035]. The gain is precomputed once. At runtime, the full Navier–Stokes interfacial height $\hat{h}$ is fed into $u = K\hat{h}$ as a feedback control applied through discrete basal actuators modelled as smooth periodic bumps [s:022][s:025]. This closes the gap between robust controls designed for long-wave models and the physically relevant Navier–Stokes system [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the physical setup.** A thin film of height $h(x,t)$ flows down an inclined plane at angle $\theta$; blowing/suction $f(x,t)$ is applied at the wall $y=0$ through discrete actuators [s:009][s:025].
2. **Write the mass conservation equation.** Integrating continuity across the film height gives $h_t + q_x = f$, coupling interfacial height to down-slope flux [s:016].
3. **Select a reduced-order flux model.** The Benney equation [s:018] or weighted-residual system [s:019] provides a closed expression for $q$ in terms of $h$ (and $q$), valid in the long-wave limit $\epsilon \ll 1$ [s:017].
4. **Linearise around the Nusselt state.** Setting $\hat{h} = h - 1$, $\hat{q} = q - 2/3$, $\hat{f} = 0$ and dropping nonlinear terms yields a linear PDE — e.g., for Benney: $\hat{h}_t = [-2\partial_x + (\frac{2\cot\theta}{3} - \frac{8\Rey}{15})\partial_{xx} - \frac{1}{3\Ca}\partial_{xxxx}]\hat{h} + [1 + \frac{2\Rey}{3}\partial_x]\hat{f}$ [s:028].
5. **Discretise to ODEs.** Spatial discretisation converts the linear PDE into $\dot{\hat{h}} = J\hat{h} + \Psi u$ where $J$ is periodic banded, $\Psi$ has translational symmetries, and the observation matrix $\Phi = I$ [s:029].
6. **Solve the CARE.** The continuous algebraic Riccati equation $J^\top P + PJ + U - P\Psi V^{-1}\Psi^\top P = 0$ is solved for $P$ using eigenvector, Schur, or generalised eigenvector methods; the gain follows as $K = -V^{-1}\Psi^\top P$ [s:034][s:035].
7. **Apply to Navier–Stokes.** At each time step, the full Navier–Stokes interfacial height is passed to $u = K\hat{h}$, and the resulting basal forcing is applied in the DNS simulation [s:022][s:023].
8. **Single tuning parameter.** Because $K' = -(\alpha V)^{-1}\Psi^\top \alpha P = K$, scaling the cost by any factor $\alpha$ leaves the optimal gain unchanged; only the ratio $\beta$ between state penalty and control penalty matters [s:036].

## 5. Concrete Walkthrough / Core Equation
We verify the core LQR gain formula $K = -V^{-1}\Psi^\top P$ by constructing a tiny 2-state, 1-input discrete system and checking that the CARE is satisfied. [d:toy_check]

Consider a scalar system $\dot{x} = jx + \psi u$ with $j = -1$, $\psi = 1$, state weight $U = 2$, control weight $V = 1$. The CARE is $2jP + U - P\psi V^{-1}\psi^\top P = 0$, i.e., $-2P + 2 - P^2 = 0$, giving $P^2 + 2P - 2 = 0$, so $P = -1 + \sqrt{3}$ (positive root). The gain is $K = -V^{-1}\psi^\top P = -P = 1 - \sqrt{3}$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

j = np.array([-1.0])
psi = np.array([[1.0]])
U = np.array([[2.0]])
V = np.array([[1.0]])

# Solve CARE: J'P + PJ + U - P psi V^{-1} psi' P = 0
# For scalar: 2*j*P + U - P^2 * psi^2 / V = 0
# => -2P + 2 - P^2 = 0 => P^2 + 2P - 2 = 0
P = -1.0 + np.sqrt(3.0)  # positive root

# Verify CARE
lhs = 2 * j * P + U - P**2 * psi**2 / V
assert np.allclose(lhs, 0.0), f"CARE residual: {lhs}"

# Compute gain
K = -np.linalg.inv(V) @ psi.T @ np.array([[P]])
K_expected = np.array([[1.0 - np.sqrt(3.0)]])
assert np.allclose(K, K_expected), f"Gain mismatch: {K} vs {K_expected}"

# Verify closed-loop stability: A = J + Psi K should have negative eigenvalue
A = j + psi @ K
assert A.item() < 0, f"Closed-loop eigenvalue not stable: {A}"
```

The CARE residual is zero, the gain matches the analytic value $1 - \sqrt{3} \approx -0.732$, and the closed-loop eigenvalue $j + \psi K = -1 + (1-\sqrt{3}) = -\sqrt{3} < 0$ confirms asymptotic stability [d:toy_check].

## 6. Verification & Where It Breaks
The controls derived from both the Benney and weighted-residual models successfully damp interfacial perturbations in full Navier–Stokes DNS at $\Rey = 5$, $\Ca = 0.05$, with the 2-norm of the deviation from the target state decaying exponentially [s:040][s:041]. The weighted-residual gains remain tightly clustered around the actuator location across a wide range of Reynolds numbers, while Benney gains are much broader and more sensitive to $\Rey$ [s:037]. The Benney equation itself blows up shortly after $t = 2$ at $\Rey = 10$, $\Ca = 0.05$, $\theta = \pi/3$, whereas the weighted-residual model tracks the Navier–Stokes interface closely [s:020]. At $\Rey = 30$, the Benney-derived controls fail to stabilise the Navier–Stokes system entirely [s:037]. The linearisation assumption — that perturbations away from the Nusselt state are small — is the fundamental limitation: the framework works for early-stage wave development and moderate amplitudes but cannot handle fully developed nonlinear or 3D spatiotemporal chaos [s:028][s:004]. Open-loop controls, by contrast, invariably fail over longer timescales regardless of the model used [s:024].
