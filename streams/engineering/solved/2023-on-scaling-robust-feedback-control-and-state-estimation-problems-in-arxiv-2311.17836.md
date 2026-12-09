---
schema_version: '2.1'
id: ARXIV-2311.17836
kind: solved_problem
title: On Scaling Robust Feedback Control and State Estimation Problems in Power Networks
year: 2023
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: dde1c1ab62c67123425e04429be7dd7f3c057f87ac3dc71ab691df1a0a4c408f
one_sentence_insight: Replacing Lyapunov-based SDP/LMI formulations with a non-Lyapunov
  structured optimization approach eliminates the scalability bottleneck and epsilon-shifting
  sensitivity for robust control in power networks.
the_trick: Eliminate the algebraic states from the nonlinear DAE model by inverting
  the closed-loop algebraic block A_aa(F) to obtain an equivalent ODE state-space
  model, then apply a non-smooth optimization solver (hinfstruct) that directly minimizes
  the H-infinity norm over structured controller parameters without ever forming LMIs
  or requiring a Lyapunov function.
counterfactual: Without the ENODE reduction, CARE-based approaches fail because the
  state-space matrices depend non-affinely on the controller gain F, and GARE-based
  approaches face numerical intractability from an indefinite matrix coefficient in
  the algebraic quadratic equation.
enabling_conditions:
- The closed-loop algebraic block A_aa(F) must be invertible (less restrictive than
  requiring the open-loop A_aa to be invertible)
- The linearization error h(x,u,w) must remain L2-norm bounded so the NDAE can be
  collapsed to a linear form
- The number of inputs (control) or outputs (estimation) must stay below a threshold
  where non-smooth optimization remains faster than SDP solvers
problem_structure:
  objects: A nonlinear differential-algebraic equation (NDAE) system modeling a power
    network with fourth-order synchronous generator dynamics coupled to algebraic
    power-flow equations, plus a structured static output feedback gain matrix F with
    prescribed sparsity pattern S encoding communication topology.
  unknown: The structured controller gain matrix F (and symmetrically, the estimator
    gain) that minimizes the H-infinity norm of the closed-loop transfer from disturbances
    to performance outputs.
  constraints: F must respect a prescribed sparsity pattern S (decentralized or distributed
    topology); the H-infinity performance bound ||z||_2^2 < mu^2 ||w||_2^2 must hold
    for all bounded-energy disturbances; the closed-loop algebraic block A_aa(F) must
    remain invertible.
  objective: Minimize the H-infinity norm (worst-case gain from disturbance to performance
    output) over the free entries of the structured controller gain matrix F.
  regime: Medium-to-large-scale power network systems (tens to hundreds of buses)
    where dense SDP solvers become computationally intractable, operating in a regime
    where the number of inputs/outputs is moderate enough for non-smooth optimization
    to outperform convex methods.
  invariants: The sparsity structure S of F is fixed throughout optimization; the
    algebraic constraint manifold defined by the DAE is preserved through the ENODE
    reduction; the H-infinity performance level achieved matches the Lyapunov-based
    optimum.
failed_attempts:
- approach: Lyapunov-based SDP/LMI formulation via Kalman-Popov-Yakubovich Lemma
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Large-scale LMIs are extremely expensive to solve—computing a dense
    H-infinity controller via MOSEK in YALMIP can take more than 4 hours on a personal
    computer, and even the faster SDPNAL+ solver cannot find a feasible solution for
    a medium-size power system.
  span: s:007
- approach: Strict LMI feasibility with epsilon I-shifting
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Strict LMI feasibility requires epsilon I-shifting with a bounding
    scalar epsilon that has no systematic tuning procedure; a poor choice of epsilon
    degrades both feasibility and sub-optimality, while careful tuning adds excessive
    computation time.
  span: s:010
- approach: Generalized algebraic Riccati equations (GAREs)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: For DAE-modeled power systems the algebraic quadratic equation has
    an indefinite matrix coefficient, making GARE solving numerically impractical.
  span: s:011
- approach: CARE-based approaches on the ENODE model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: CARE-based approaches cannot be applied to the ENODE model because
    the state-space matrices depend non-affinely on the controller gain F, so the
    standard form A + BK does not hold.
  span: s:012
operator_interface:
  requires:
  - A DAE system whose algebraic-state block matrix A_aa(F) is invertible at the operating
    point
  - Linearization residual h(x,u,w) bounded in L2 norm so the NDAE collapses to a
    linear form
  - Controller/estimator gain F with a known sparsity pattern S encoding the communication
    or measurement topology
  produces:
  - A reduced-order ODE state-space model whose matrices depend on F, ready for direct
    H-infinity norm minimization
  - A structured (sparse) controller or estimator gain F achieving a certified H-infinity
    performance bound without any Lyapunov certificate
  conflicts_with:
  - Systems where A_aa(F) becomes singular over the operating envelope (loss of ENODE
    invertibility)
  - Regimes where nonlinearities exceed L2-bounded residual assumption (linearization
    invalid)
  - Problems with very large numbers of inputs or outputs where non-smooth optimization
    scalability reverses
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Eliminate a set of algebraically constrained variables from a differential-algebraic
    system by inverting the constrained-state block, reducing the problem to a lower-dimensional
    ODE whose parameter-dependent matrices can be optimized directly by non-smooth
    methods, bypassing Lyapunov-based convex formulations entirely.

    '
  before_state: 'A differential-algebraic system with coupled dynamic and algebraic
    state blocks, where the algebraic block matrix depends on the controller/estimator
    gain F, and the design objective is a structured H-infinity performance criterion
    over F.

    '
  obstacle: 'Convex SDP/LMI formulations scale poorly with system dimension and require
    an ad-hoc epsilon-shifting scalar with no systematic tuning rule; Riccati-based
    alternatives fail because the closed-loop state-space matrices depend non-affinely
    on F, and the algebraic quadratic equation carries an indefinite coefficient matrix.

    '
  transformation: '(1) Partition the DAE into dynamic and algebraic blocks; (2) algebraically
    solve the algebraic equation by inverting A_aa(F) to express algebraic states
    as a function of dynamic states, inputs, and residuals; (3) substitute back to
    obtain a reduced ENODE/LODE model whose system matrices are explicit functions
    of F; (4) feed the reduced model into a non-smooth direct H-infinity optimizer
    that minimizes the H-infinity norm over the free entries of F subject to the sparsity
    mask S, without constructing any Lyapunov function or LMI.

    '
  invariant_exploited: 'The algebraic constraint is an implicit linear equation in
    the algebraic states parameterized by F; its solvability (invertibility of A_aa(F))
    is a strictly weaker condition than invertibility of the open-loop algebraic block
    A_aa, and the Schur-complement structure of the elimination preserves the input-output
    transfer function exactly, so the H-infinity norm of the reduced model equals
    that of the full DAE.

    '
  cost_paid: 'The non-smooth optimization is non-convex and may converge to local
    minima; scalability degrades with a large number of inputs or outputs; the linearization
    residual must remain L2-bounded, limiting the operating envelope; the ENODE reduction
    requires A_aa(F) to stay invertible across the operating range.

    '
  preconditions:
  - The algebraic-state block A_aa(F) must be invertible at the operating point and
    along the solution trajectory
  - The nonlinear residual h(x,u,w) must be L2-norm bounded so the NDAE can be linearized
    to LDAE form
  - The sparsity pattern S of the controller/estimator gain must be specified a priori
  failure_modes:
  - A_aa(F) becomes singular or near-singular, making the algebraic elimination ill-conditioned
    or impossible
  - Nonlinearities grow beyond the L2-bounded residual regime, invalidating the linear
    DAE reduction
  - Very high-dimensional input/output channels cause the non-smooth optimizer to
    lose its speed advantage over SDP methods or fail to converge
  - The non-convex landscape of the direct H-infinity optimization yields a suboptimal
    local minimum with no global optimality guarantee
sources:
- id: ARXIV-2311.17836
  title: On Scaling Robust Feedback Control and State Estimation Problems in Power
    Networks
  url: https://arxiv.org/abs/2311.17836
solves:
- P-on-scaling-robust-feedback-control-and-state-estimation-
uses:
- algebraic-state-elimination
- nonsmooth-direct-hinf-synthesis
breaks_obstacle:
- sdp-lmi-scalability-bottleneck
- epsilon-shifting-sensitivity
- non-affine-parameter-blocks
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 56.72
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Replacing Lyapunov-based SDP/LMI formulations with a non-Lyapunov approach (NLA) for structured $\mathcal{H}_\infty$ controller and estimator design in DAE-modeled power networks eliminates both the computational scalability bottleneck and the $\epsilon I$-shifting sensitivity problem, achieving nearly fifty times faster computation than standard SDP solvers while matching the same $\mathcal{H}_\infty$ performance [s:003][s:015].
- **The Trick:** Eliminate the algebraic states from the nonlinear DAE model by inverting $\mathcal{A}_{aa}(F)$ to obtain an equivalent nonlinear ODE (ENODE) state-space model, then apply the MATLAB `hinfstruct` solver—built on non-smooth optimization via Clarke sub-differentials—to directly minimize the $\mathcal{H}_\infty$ norm over structured controller parameters without ever forming LMIs or a Lyapunov function [s:034][s:037].
- **Counterfactual:** Without the ENODE reduction, CARE-based approaches fail because the state-space matrices depend non-affinely on the controller gain $F$ (e.g., not of the form $A + BK$), and GARE-based approaches face numerical intractability from an indefinite matrix coefficient in the algebraic quadratic equation [s:011][s:012].

## 1. What Was the Problem?
Modern power systems require real-time robust feedback control to stabilize frequency oscillations and state estimation to track unmeasurable dynamic and algebraic states, all under unknown uncertainties and abrupt changes [s:005]. The power network is modeled as a nonlinear differential-algebraic equation (NDAE) system with fourth-order synchronous generator dynamics coupled to algebraic power-flow equations across generator, renewable, and load buses [s:021][s:022]. The design goal is to find structured $\mathcal{H}_\infty$ controllers and estimators—static output feedback (SOF) matrices $F$ with prescribed sparsity patterns—that guarantee $\|z\|_{\mathcal{L}_2}^2 < \mu^2 \|\tilde{w}\|_{\mathcal{L}_2}^2$ for all bounded disturbances [s:025][s:026]. The controller must handle partially-accessed noisy measurements, and the estimator must tolerate load demand fluctuations, renewable disturbances, non-Gaussian noise, and unknown control inputs [s:014]. The sparsity structure $S$ of $F$ encodes communication topology: decentralized (each generator uses only its own state) or distributed (each generator accesses a few neighbors) [s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant approach cast $\mathcal{H}_\infty$ control/estimation as convex SDPs via the Kalman-Popov-Yakubovich (KYP) Lemma and Lyapunov theory, producing LMIs that must be solved numerically [s:006]. This approach suffers two critical failures. First, **computational scalability**: large-scale LMIs are extremely expensive—computing a dense $\mathcal{H}_\infty$ controller via MOSEK in YALMIP can take more than 4 hours on a personal computer, and even the faster SDPNAL+ solver cannot find a feasible solution for a medium-size power system [s:007][s:009]. Second, **computational sensitivity**: strict LMI feasibility requires $\epsilon I$-shifting with a bounding scalar $\epsilon$ that has no systematic tuning procedure; a poor choice of $\epsilon$ degrades both feasibility and sub-optimality, while careful tuning adds excessive computation time [s:010]. One might try generalized algebraic Riccati equations (GAREs) to bypass these issues, but for DAE-modeled power systems the algebraic quadratic equation has an indefinite matrix coefficient, making GARE solving numerically impractical [s:011].

## 3. What Solution Worked
The paper employs a non-Lyapunov approach (NLA) centered on the MATLAB `hinfstruct` function, which implements structured $\mathcal{H}_\infty$ synthesis via non-convex non-smooth optimization using Clarke sub-differential computation of the $\mathcal{H}_\infty$ norm [s:037]. The key pipeline is: (1) start from the NDAE model $E\dot{x} = Ax + Bu + B_w w + h(x,u,w)$ with $u = Fy$, $y = C_y x + D_y w$ [s:023]; (2) algebraically eliminate the algebraic states $x_a$ by inverting $\mathcal{A}_{aa}(F)$ to obtain an ENODE (and then LODE) reduced model $\dot{x}_d = \tilde{A}(F)x_d + \tilde{B}_w(F)\tilde{w}$ with performance output $z = \tilde{C}(F)x_d + \tilde{D}_w(F)\tilde{w}$ [s:034][s:035]; (3) encode the sparsity structure $S$ by fixing free parameters in `hinfstruct` to zero; (4) run `hinfstruct` to directly minimize $\|T_{z\tilde{w}}(s)\|_{\mathcal{H}_\infty}$ over the free controller parameters [s:037][s:038]. This bypasses Lyapunov functions, LMIs, and $\epsilon$-shifting entirely. The same procedure applies symmetrically to estimator design via a Luenberger-type observer [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model the power system as NDAE.** Fourth-order synchronous generator dynamics (rotor angle $\delta_i$, frequency $\omega_i$, transient EMF $E'_i$, turbine torque $T_{Mi}$) are coupled with algebraic power-flow equations, yielding $E\dot{x} = Ax + Bu + B_w w + h(x,u,w)$ where $E$ is singular [s:022][s:023].
2. **Linearize while retaining nonlinearities.** The linearization error $h(x,u,w)$ is assumed $\mathcal{L}_2$-norm bounded and absorbed as $B_h w_h$, reducing the model to a linear DAE (LDAE) form [s:025].
3. **Eliminate algebraic states.** Assuming $\mathcal{A}_{aa}(F)$ is invertible (less restrictive than requiring $A_{aa}$ invertible), solve the algebraic equation $\mathcal{A}_{aa}(F)x_a = -(\mathcal{A}_{ad}(F)x_d + B_w^a(F)w + h_a)$ and substitute back to obtain the ENODE model $\dot{x}_d = \tilde{A}(F)x_d + \bar{B}_w(F)w + \tilde{h}(F)$ [s:033][s:034].
4. **Form the LODE and performance output.** The ENODE reduces to $\dot{x}_d = \tilde{A}(F)x_d + \tilde{B}_w(F)\tilde{w}$ with $z = \tilde{C}(F)x_d + \tilde{D}_w(F)\tilde{w}$, where all matrices depend on $F$ through $\mathcal{A}_{ij}(F) = A_{ij} + B_i F C_{yj}$ [s:035].
5. **Apply NLA via `hinfstruct`.** Encode sparsity $S$ by setting `F.Free(i,j) = false` for zero entries, then minimize $\min_\kappa \max_{\omega} \bar{\sigma}[T_{z\tilde{w}}(j\omega)]$ using non-smooth optimization—no Lyapunov function, no LMI, no $\epsilon$-shifting [s:037][s:038][s:041].
6. **Result:** NLA achieves the same $\mathcal{H}_\infty$ performance as Lyapunov-based SDP methods but is nearly fifty times faster for some power systems, and supports structured (sparse) controllers natively [s:003][s:015].

## 5. Concrete Walkthrough / Core Equation
Consider a toy 2-state DAE system with one dynamic state $x_d$ and one algebraic state $x_a$, modeling a simplified generator-algebraic coupling [d:toy_check]. Let $F = [f]$ be a scalar controller gain, and set:

$$A_{dd} = -1,\; A_{da} = 2,\; A_{ad} = 1,\; A_{aa} = -3,\; B_d = 1,\; B_a = 0,\; C_y = [1\; 0],\; D_y = 0$$

The closed-loop blocks are $\mathcal{A}_{dd}(F) = A_{dd} + B_d f C_{yd} = -1 + f$, $\mathcal{A}_{da}(F) = A_{da} = 2$, $\mathcal{A}_{ad}(F) = A_{ad} = 1$, $\mathcal{A}_{aa}(F) = A_{aa} = -3$ [d:toy_check]. The ENODE reduction gives $\tilde{A}(F) = \mathcal{A}_{dd}(F) - \mathcal{A}_{da}(F)\mathcal{A}_{aa}(F)^{-1}\mathcal{A}_{ad}(F) = (-1+f) - 2 \cdot (-1/3) \cdot 1 = -1 + f + 2/3 = f - 1/3$ [d:toy_check].

For stability we need $\tilde{A}(F) < 0$, i.e., $f < 1/3$ [d:toy_check]. The Lyapunov-based approach would require solving an LMI with $\epsilon$-shifting; NLA instead directly optimizes $f$ to minimize $\|T_{z\tilde{w}}\|_{\mathcal{H}_\infty}$ without any LMI [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy 2-state DAE: 1 dynamic, 1 algebraic
A_dd, A_da, A_ad, A_aa = -1.0, 2.0, 1.0, -3.0
B_d, B_a = 1.0, 0.0
C_yd, C_ya = 1.0, 0.0

# Controller gain
f = 0.2  # chosen f < 1/3 for stability

# Closed-loop blocks
Acl_dd = A_dd + B_d * f * C_yd   # -1 + 0.2 = -0.8
Acl_da = A_da                      # 2
Acl_ad = A_ad                      # 1
Acl_aa = A_aa                      # -3

# ENODE reduction: A_tilde = Acl_dd - Acl_da * inv(Acl_aa) * Acl_ad
A_tilde = Acl_dd - Acl_da * (1.0 / Acl_aa) * Acl_ad
# Expected: -0.8 - 2*(-1/3)*1 = -0.8 + 2/3 = -0.8 + 0.6667 = -0.1333

expected = f - 1.0/3.0  # = 0.2 - 0.3333 = -0.1333
assert np.isclose(A_tilde, expected), f"ENODE reduction failed: {A_tilde} vs {expected}"
assert A_tilde < 0, "Closed-loop dynamic state must be stable"
print(f"A_tilde = {A_tilde:.6f}, expected = {expected:.6f} — ENODE reduction verified.")
```

## 6. Verification & Where It Breaks
The paper validates NLA against Lyapunov-based SDP/LMI methods on multiple power system benchmarks, demonstrating that NLA achieves the same $\mathcal{H}_\infty$ performance level while being nearly fifty times faster for some systems [s:003][s:015]. The approach natively supports structured (sparse) controllers via the Hadamard-product sparsity encoding $F = F \odot S$, which the Lyapunov-based dense approach cannot easily accommodate [s:013][s:026]. However, the superiority of NLA is not unconditional: having a relatively large number of inputs (for control) or outputs (for estimation) can negatively affect computational scalability, and beyond a specific threshold the speed advantage can even reverse [s:016]. The ENODE reduction requires invertibility of $\mathcal{A}_{aa}(F)$, which is less restrictive than the $A_{aa}$ invertibility assumed in prior work but still a necessary condition [s:034]. The linearization error $h(x,u,w)$ must remain $\mathcal{L}_2$-norm bounded to collapse the NDAE to a linear form; if nonlinearities become too severe, this assumption breaks down [s:025]. Additionally, CARE-based approaches cannot be applied to the ENODE model because the state-space matrices depend non-affinely on $F$ [s:012].
