---
schema_version: '2.1'
id: ARXIV-1908.10407
kind: solved_problem
title: 'An energy approach to the solution of partial differential equations in computational mechanics
  via machine learning: Concepts, implementation and applications'
year: 2020
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 942286571de48e43c397c024e96218fd49cd5d86aba7a70039b064983a263f3f
raw_observation:
  what_was_getting_in_the_way: Prior DNN-based PDE solvers tackled the strong form via collocation, building
    a loss from pointwise residuals of the differential operator, and the problems they addressed were
    generally not directly related to engineering applications [s:006].
  what_changed: The authors replaced the collocation loss with the variational (energetic) functional
    of the system as the DNN loss function, naming it the Deep Energy Method (DEM), so that training becomes
    direct minimization of total energy without ever deriving the weak form explicitly [s:007][s:014][s:021].
  what_moved: The method was demonstrated on linear elasticity, hyperelasticity, phase-field fracture,
    piezoelectricity, and Kirchhoff plate bending, with accuracy measured by L2 error for displacement
    and strain energy against analytical solutions [s:030][s:038].
one_sentence_insight: The energy functional of a mechanical system is already a natural loss function
  for gradient-based optimization, making DNN training identical to energy minimization.
the_trick: Use automatic differentiation through the DNN to compute strain energy at integration points,
  sum with quadrature weights, and minimize—bypassing weak-form derivation entirely [s:014][s:021][s:029].
  Dirichlet boundary conditions are enforced exactly by modifying the network output before training,
  eliminating boundary loss terms from the objective [s:028][s:041]. The optimization then proceeds via
  Adam followed by L-BFGS on a purely scalar energy loss [s:029][s:037].
counterfactual: Without the energy reformulation, one would still need to derive and enforce the weak
  form (or strong-form collocation residuals), adding complexity and limiting applicability to engineering-grade
  problems [s:014][s:006]. The awkwardness of enforcing Dirichlet conditions through residual penalties—since
  DNNs lack the Kronecker delta property of finite element shape functions—would remain unresolved [s:022].
enabling_conditions:
- A variational (energetic) formulation of the PDE exists with a unique minimum, so the Euler-Lagrange
  equation recovers the strong form [s:013][s:014]
- Automatic differentiation frameworks (e.g., TensorFlow) can compute displacement gradients and energy
  density at arbitrary collocation points without symbolic derivation [s:026][s:029]
- Dirichlet boundary conditions can be imposed exactly by modifying the network output architecture, removing
  them from the loss [s:028][s:041]
- Homogeneous Neumann (natural) boundary conditions are satisfied automatically by the variational principle,
  requiring no explicit enforcement [s:022]
problem_structure:
  objects: A displacement field u(x) mapping spatial coordinates to mechanical displacements in a continuum
    body, a strain energy density functional Psi(epsilon), and a set of integration (collocation) points
    sampling the domain and boundary.
  unknown: The network parameters p (weights and biases) that define the displacement field u_p(x) minimizing
    total variational energy over the domain.
  constraints: Dirichlet boundary conditions must be satisfied exactly at boundary points; the governing
    PDE and natural boundary conditions are encoded implicitly in the stationarity of the energy functional;
    the network must be sufficiently expressive to represent the displacement field.
  objective: Minimize the total variational energy E(u_p) over network parameters p, which is a non-convex
    finite-sum optimization problem [s:023][s:024].
  regime: Finite-dimensional parameterized approximation of continuum mechanics boundary value problems
    in 2D and 3D, with moderate network sizes (e.g., 3 hidden layers of 30 neurons) and uniform collocation
    grids (e.g., 80×80 interior points) [s:042].
  invariants: The total energy functional is the invariant scalar that encapsulates both the governing
    PDE and natural boundary conditions; its stationary point (first variation equals zero) is the unique
    physical solution [s:013][s:014].
failed_attempts:
- approach: Strong-form collocation with pointwise PDE residual loss
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Building the empirical loss from pointwise evaluations of the differential operator at
    scattered points and driving residuals to zero simultaneously with boundary conditions is awkward
    because DNN approximation functions do not satisfy the Kronecker delta property, making Dirichlet
    boundary condition enforcement non-trivial [s:006][s:020][s:022].
  span: s:006
- approach: Prior DNN-based PDE solvers targeting non-engineering problems
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work generally addressed problems not directly related to engineering applications,
    leaving a gap for practical computational mechanics where realistic boundary conditions, material
    nonlinearities, and complex geometries must be handled [s:006].
  span: s:006
operator_interface:
  requires:
  - A variational (energy) functional whose stationary point recovers the governing equations and natural
    boundary conditions (Euler-Lagrange equation exists)
  - A differentiable parametric approximator (e.g., neural network) supporting automatic differentiation
    of the trial field
  - A quadrature scheme over the domain to evaluate the energy density at integration points
  produces:
  - A mesh-free parametric approximation of the field variable, optimized by minimizing total energy,
    with accuracy measurable in L2 norm against reference solutions
  conflicts_with:
  - PDE types lacking a variational (energy) formulation or whose energy functional lacks a unique minimum
  - Problems where Dirichlet boundary conditions cannot be exactly enforced by modifying the approximator
    output
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Replace a pointwise residual loss on a differential operator with the system''s total
    energy functional as the scalar objective for a parametric approximator, so that training reduces
    to minimizing a quadrature-summed energy density over network parameters via gradient descent.

    '
  before_state: 'A PDE boundary-value problem whose governing equations and boundary conditions are encoded
    in a differential operator; a parametric approximator (neural network) is available but must be trained
    by minimizing pointwise residuals of the strong-form operator at collocation points, with separate
    loss terms for boundary conditions.

    '
  obstacle: 'Pointwise collocation residuals of the strong-form differential operator are awkward to optimize
    simultaneously with boundary conditions, and the approximator lacks the Kronecker delta property needed
    for straightforward Dirichlet BC enforcement, making the loss landscape complex and limiting applicability
    to engineering-grade problems.

    '
  transformation: 'Identify the total variational energy functional E(u) of the system, represent the
    trial field u_p(x) as a differentiable parametric map, enforce Dirichlet BCs by modifying the network
    output so they are exactly satisfied, evaluate the strain energy density at integration points via
    automatic differentiation, form a weighted quadrature sum as the scalar loss, and minimize over network
    parameters using gradient-based optimization (Adam then L-BFGS).

    '
  invariant_exploited: 'The stationarity condition of the energy functional (first variation equals zero)
    is equivalent to the strong-form PDE plus natural boundary conditions (Euler-Lagrange equation), so
    minimizing the energy automatically satisfies the governing equations without explicit residual evaluation.

    '
  cost_paid: 'Requires existence of a variational energy formulation with a unique minimum; the optimization
    landscape of the parametric approximator remains non-convex; quadrature accuracy depends on integration-point
    density; mesh-free collocation points lack direct physical mesh-node interpretation.

    '
  preconditions:
  - A variational (energy) functional exists for the problem whose stationary point recovers the governing
    PDE and natural BCs
  - The parametric approximator supports automatic differentiation to compute field gradients at arbitrary
    points
  - Dirichlet boundary conditions can be exactly imposed by modifying the approximator output (e.g., additive
    or multiplicative correction)
  failure_modes:
  - No variational energy formulation exists (e.g., certain non-self-adjoint or advective PDEs)
  - Energy functional lacks a unique minimum, leading to ambiguous or unstable solutions
  - Non-convex optimization landscape traps gradient descent in poor local minima for highly nonlinear
    problems
  - Insufficient integration points lead to inaccurate quadrature of the energy density
sources:
- id: ARXIV-1908.10407
  title: 'An energy approach to the solution of partial differential equations in computational mechanics
    via machine learning: Concepts, implementation and applications'
  url: https://doi.org/10.1016/j.cma.2019.112790
solves:
- P-an-energy-approach-to-the-solution-of-partial-differenti
uses:
- variational-energy-as-loss
breaks_obstacle:
- collocation-residual-pde-training
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 996c2d852bcd
  domain_engineer:
    role: eng-04
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 64.88
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior DNN-based PDE solvers tackled the strong form of the PDE via collocation, building a loss from pointwise residuals of the differential operator, and the problems they addressed were generally not directly related to engineering applications [s:006].
- **What Changed:** The authors replaced the collocation loss with the variational (energetic) functional of the system as the DNN loss function, naming it the Deep Energy Method (DEM), so that training becomes direct minimization of total energy without ever deriving the weak form explicitly [s:007][s:014][s:021].
- **What Moved:** The method was demonstrated on linear elasticity, hyperelasticity, phase-field fracture, piezoelectricity, and Kirchhoff plate bending, with accuracy measured by $\mathcal{L}_2$ error for displacement and strain energy against analytical solutions [s:030][s:038].
- **One-Sentence Insight:** The energy functional of a mechanical system is already a natural loss function for gradient-based optimization, making the DNN training process identical to energy minimization [s:007].
- **The Trick:** Use automatic differentiation through the DNN to compute strain energy at integration points, sum with quadrature weights, and minimize—bypassing weak-form derivation entirely [s:014][s:021][s:029].
- **Counterfactual:** Without the energy reformulation, one would still need to derive and enforce the weak form (or strong-form collocation residuals), adding complexity and limiting applicability to engineering-grade problems [s:014][s:006].

## 1. What Was the Problem?
Partial differential equations are fundamental to modeling phenomena in science and engineering, but analytical methods are generally insufficient for realistic systems, forcing reliance on discretization methods like the finite element method (FEM), mesh-free methods, or isogeometric analysis [s:002][s:003]. The core challenge is to find an approximate solution in a finite-dimensional space, reducing the problem to determining a finite set of parameters [s:003]. Deep neural networks, proven as universal function approximators in areas like visual recognition, offered a potential alternative approximation space for PDE solutions [s:002][s:004]. However, existing attempts to use DNNs for PDEs focused on the strong form via collocation, constructing loss functions from pointwise PDE residuals, and generally did not address problems directly relevant to engineering applications [s:006]. The problem was therefore twofold: find a better approximation space (DNNs) and a better loss function (energy instead of collocation residuals) that works for real engineering mechanics problems [s:007][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior DNN-based PDE solvers dealt with the strong form of the PDE, leading to a collocation-based approach where the empirical loss function was built from pointwise evaluations of the differential operator $\mathcal{N}[\boldsymbol{u}_p]$ at scattered points, aiming to drive these residuals to zero [s:006][s:020]. This meant the training process had to simultaneously satisfy the governing PDE and boundary conditions through residual minimization, which is awkward because DNN approximation functions do not satisfy the Kronecker delta property—unlike finite element shape functions—making Dirichlet boundary condition enforcement non-trivial [s:022]. Furthermore, prior work generally addressed problems not directly related to engineering applications, leaving a gap for practical computational mechanics [s:006]. The collocation approach also required careful handling of the differential operator evaluation at each point, whereas the variational structure of mechanical problems already provides a natural scalar objective—the total energy—that encapsulates both the governing equations and boundary conditions [s:007][s:014].

## 3. What Solution Worked
The authors proposed the Deep Energy Method (DEM), which exploits the variational (energetic) structure of boundary value problems in mechanics [s:021]. Instead of collocation on the strong form, the total variational energy $\mathcal{E}$ of the system is used directly as the DNN loss function [s:007][s:021]. The energy is approximated as a weighted sum of the energy density evaluated at integration points, giving $\mathcal{L}(\boldsymbol{p})$ as a finite-sum optimization problem over the network parameters $\boldsymbol{p}$ (weights and biases) [s:021][s:023]. Homogeneous Neumann boundary conditions are satisfied naturally in the variational formulation, while Dirichlet conditions are imposed by modifying the network output so that boundary conditions are exactly satisfied before training begins [s:022][s:028][s:037]. The optimization uses a combination of Adam (adaptive momentum) optimizer followed by a quasi-Newton method (L-BFGS) [s:029][s:037]. The approach was implemented in TensorFlow, leveraging automatic differentiation to compute displacement gradients and energy at arbitrary points [s:026][s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the variational energy** of the system as a functional $\mathcal{E}(\boldsymbol{u})$ whose stationary point (first variation equals zero) recovers the strong-form PDE and natural boundary conditions—the Euler-Lagrange equation [s:013][s:014].
2. **Represent the displacement field** $\boldsymbol{u}_p(\boldsymbol{x})$ as a feed-forward DNN mapping spatial coordinates to displacement, with parameters $\boldsymbol{p}$ (weights and biases) to be learned [s:016][s:018][s:019].
3. **Enforce Dirichlet boundary conditions** by modifying the network output so that prescribed displacements are exactly satisfied at boundary points before training, eliminating boundary loss terms from the objective [s:028][s:041].
4. **Compute the energy loss** by evaluating the strain energy density $\Psi(\boldsymbol{\epsilon})$ at integration points using automatic differentiation to obtain displacement gradients, then forming a weighted sum over the domain [s:021][s:022][s:029].
5. **Minimize the energy loss** over network parameters using Adam optimizer followed by L-BFGS, solving a non-convex finite-sum optimization problem [s:023][s:024][s:029].
6. **Predict field variables** at arbitrary points once the network is optimized, with accuracy measured by $\mathcal{L}_2$ error against analytical solutions [s:029][s:038].
7. **Demonstrate on benchmarks** including a pressurized thick cylinder (3 hidden layers of 30 neurons, $N_x = N_y = 80$ interior points, $N_{\text{Bound}} = 80$ boundary points, ReLU² activation) with $E = 1 \times 10^5$ and $\nu = 0.3$ [s:039][s:042].

## 5. Concrete Walkthrough / Core Equation
We verify the key identity from Section 6.1: a piecewise linear finite element hat function $N_i(x)$ can be expressed exactly as a difference of two ReLU functions, which is the bridge connecting FE approximation spaces to DNN representations [s:032][s:033]. For a uniform mesh on $[0, l]$ with spacing $h$, the hat function centered at node $x_i$ is $N_i(x) = \text{ReLU}\!\left(\frac{x - x_{i-1}}{h}\right) - \text{ReLU}\!\left(\frac{x - x_i}{h}\right)$, which equals 1 at $x_i$, 0 at $x_{i-1}$ and $x_i + h$, and is piecewise linear between [s:032]. We verify this identity numerically with a fixed small array. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def relu(x):
    return np.maximum(0, x)

# Uniform mesh on [0, 4] with spacing h = 1
h = 1.0
x = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0])

# Hat function N_2 centered at node x_2 = 2.0 (neighbours at 1.0 and 3.0)
# N_i(x) = relu((x - x_{i-1})/h) - 2*relu((x - x_i)/h) + relu((x - x_{i+1})/h)
x_im1, x_i, x_ip1 = 1.0, 2.0, 3.0
N_hat = relu((x - x_im1) / h) - 2.0 * relu((x - x_i) / h) + relu((x - x_ip1) / h)

# Expected piecewise-linear hat: 0 outside [1,3], ramps to 1.0 at x=2.0
expected = np.array([0.0, 0.0, 0.0, 0.5, 1.0, 0.5, 0.0, 0.0, 0.0])

assert np.allclose(N_hat, expected), f"Got {N_hat}, expected {expected}"
```

## 6. Verification & Where It Breaks
The method was verified on multiple benchmark problems in continuum mechanics: linear elasticity (2D and 3D), hyperelasticity, phase-field fracture, piezoelectricity, and Kirchhoff plate bending [s:030]. For the thick cylinder under internal pressure, accuracy was measured by computing the $\mathcal{L}_2$ error for both the displacement field and the strain energy against the known analytical solution [s:038][s:039]. The network used 3 hidden layers of 30 neurons each with ReLU² activation, $N_x = N_y = 80$ uniformly spaced interior points, and $N_{\text{Bound}} = 80$ boundary points [s:042]. Dirichlet boundary conditions were enforced exactly by modifying the network output, which significantly simplified the objective function by eliminating boundary loss terms [s:041]. However, the optimization landscape of DNN parameter spaces has highly unfavorable topological properties that can cause difficulties for optimization algorithms, though gradient-descent-based methods seem to overcome these in practice for some applications [s:025]. The mesh-free character of DNN approximations means that collocation points cannot be interpreted as mesh nodes, and assigning physical meaning to network parameters becomes very difficult in general situations [s:035]. The approach requires that a variational energy formulation exists with a unique minimum, which may not hold for all PDE types [s:013].
