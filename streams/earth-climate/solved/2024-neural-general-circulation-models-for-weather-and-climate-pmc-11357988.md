---
schema_version: '2.1'
id: PMC-11357988
kind: solved_problem
title: Neural general circulation models for weather and climate
year: 2024
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e06e1f65eaf5e7c29024d2721a312f677c445e76a2a69203d0789ba22911cd26
raw_observation:
  what_was_getting_in_the_way: Prior hybrid models trained their machine-learning parameterizations "offline,"
    independently of the dynamical core, so the learned physics never saw how it interacted with large-scale
    fluid motion during training, causing instability and climate drift when plugged into a real GCM [s:007].
  what_changed: The authors made the entire dynamical core differentiable in JAX, so the neural-network
    physics module and the solver for atmospheric dynamics are trained end-to-end together via stochastic
    gradient descent over multi-day rollouts [s:008][s:011].
  what_moved: NeuralGCM achieved lower CRPS than ECMWF-ENS across almost all variables and lead times
    for ensemble weather forecasts, and its 40-year AMIP simulations showed smaller spatial temperature
    biases than all 22 CMIP6 AMIP runs [s:017][s:033].
one_sentence_insight: Coupling a differentiable dynamical core with a learned physics module and training
  them together end-to-end produces a hybrid GCM that matches or beats both pure ML and pure physics methods
  across weather and climate.
the_trick: Backpropagate through hundreds of simulation time steps so the neural parameterization learns
  to compensate for errors in the dynamical core in context, rather than in isolation [s:011]. Rollout
  length is gradually increased from 6 hours to 5 days during training, which was critical because early
  in training the models are not accurate enough for multi-day prediction or stable for long rollouts
  [s:011]. This curriculum lets the learned physics module discover how its tendencies interact with advection
  and large-scale fluid motion, producing physically consistent forecasts that remain stable over decades.
counterfactual: Without end-to-end differentiable coupling, the ML component would still be trained offline,
  likely reproducing the instability and climate drift that plagued earlier hybrid attempts [s:007]. The
  learned physics would never account for its interaction with the dynamical core, leaving the hybrid
  worse than state-of-the-art under realistic conditions.
enabling_conditions:
- Fully differentiable dynamical core implemented in JAX with automatic differentiation through all solver
  steps [s:041]
- Curriculum training strategy that gradually increases rollout length from 6 hours to 5 days [s:011]
- Separation of advection (dynamical core) from local column physics (learned module) enabling interpretable
  and stable decomposition [s:010][s:021]
- Stochastic ensemble variant with noise injection achieving calibrated spread-skill ratio of approximately
  one [s:017]
problem_structure:
  objects: Seven prognostic atmospheric state variables (vorticity, divergence, temperature, surface pressure,
    specific humidity, ice water, liquid water) on a horizontal pseudo-spectral grid with vertical sigma
    coordinates [s:041].
  unknown: The tendency function for unresolved subgrid processes (clouds, radiation, precipitation, subgrid
    dynamics) that, when combined with the resolved dynamical core, produces accurate and stable forecasts
    across weather and climate timescales [s:010].
  constraints: The learned physics module must act independently on each vertical column with shared weights,
    must be compatible with an implicit-explicit ODE solver, and must remain stable under multi-decade
    integration at coarse resolution (2.8° and 1.4°) [s:042][s:009][s:026].
  objective: Minimize CRPS for ensemble weather forecasts and minimize spatial temperature bias for climate
    simulations, while maintaining numerical stability over 40-year rollouts [s:017][s:033].
  regime: Global-scale atmospheric dynamics at coarse horizontal resolution (2.8°–1.4°), spanning lead
    times from hours to decades, with training on reanalysis data (ERA5) and prescribed SST boundary conditions
    [s:026][s:032].
  invariants: The additive decomposition of tendencies (total tendency = dynamical core tendency + learned
    physics tendency) is preserved by the ODE solver structure, and the dynamical core conserves mass
    and energy through its pseudo-spectral discretization of the hydrostatic primitive equations [s:009][s:041].
failed_attempts:
- approach: Pure ML weather models (GraphCast, Pangu) trained with mean-squared-error loss on reanalysis
    data
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: MSE loss rewards averaging over uncertainty, producing unrealistically blurry predictions
    at multi-day lead times, degrading power spectra, and misrepresenting derived diagnostic variables
    like geostrophic wind [s:006][s:020].
  span: s:006
- approach: Offline-trained hybrid GCMs with ML parameterizations trained independently of the dynamical
    core
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The ML components never saw how they interacted with large-scale fluid motion during
    training, causing serious instability and climate drift when inserted into a real GCM, and performance
    remained considerably worse than state-of-the-art under realistic conditions [s:007].
  span: s:007
- approach: Offline hybrid models limited to idealized aquaplanet scenarios
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These models had mostly been limited to idealized aquaplanet configurations and did not
    generalize to realistic conditions, where their performance remained considerably worse than state-of-the-art
    models [s:007].
  span: s:007
operator_interface:
  requires:
  - A dynamical core expressible as a differentiable ODE/PDE solver with automatic differentiation through
    all time steps
  - A separable decomposition of the total tendency into a known-physics component and an unknown-physics
    component learnable by a neural module
  - A curriculum or progressive schedule for rollout length during training (short rollouts first, longer
    later)
  - Sufficient training data (reanalysis or observations) to supervise multi-step rollouts
  produces:
  - A hybrid simulator whose learned-physics component is co-adapted to the dynamical core, yielding stable
    multi-decade rollouts without climate drift
  - Calibrated ensemble forecasts with spread-skill ratio ≈ 1 via stochastic perturbation of the learned
    module
  - '{''Physically interpretable decomposition'': ''advection handled by the core, local column processes
    handled by the learned module''}'
  conflicts_with:
  - Training regimes where the learned-physics component cannot be backpropagated through (non-differentiable
    solvers or discrete look-up tables)
  - Target climates or forcings outside the training distribution, where the learned module extrapolates
    poorly and drift emerges
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: differentiable_physics_dynamics_coupling
  abstract_form: 'Replace a hand-tuned sub-module of a differentiable iterative solver with a learned
    neural component, then train both jointly end-to-end by backpropagating through the full multi-step
    solver trajectory so the learned component co-adapts to the solver''s error structure in context.

    '
  before_state: 'A composite iterative system where a known-physics solver and an empirical sub-module
    are each developed and tuned independently; the sub-module never observes the solver''s error landscape
    during its own optimization, so when combined the two components interact destructively.

    '
  obstacle: 'Offline (independent) training of the learned sub-module means it never sees how its outputs
    interact with the solver''s dynamics during optimization, producing compounding errors, instability,
    and systematic drift when the sub-module is plugged into the live solver.

    '
  transformation: '(1) Make the entire solver differentiable via automatic differentiation. (2) Decompose
    the total tendency into a known-physics part and a learned part (neural network acting on local sub-domains
    with shared weights). (3) Train end-to-end: roll the coupled system forward N steps, compute loss
    on the final state, and backpropagate gradients through the solver into the learned module. (4) Progressively
    increase N from short to long rollouts (curriculum) to stabilize early training.

    '
  invariant_exploited: 'Additive decomposition of tendencies: the total rate-of-change is the sum of a
    known component and an unknown component, so gradients through the known component''s solver steps
    are well-defined and can be attributed back to the learned component''s parameters.

    '
  cost_paid: '(1) Memory cost of storing the full solver trajectory for backpropagation through N time
    steps (scales linearly with rollout length). (2) Compute cost of differentiating through a pseudo-spectral
    solver at every training step. (3) Curriculum scheduling overhead — early training uses short rollouts,
    so convergence to long-rollout accuracy requires a multi-phase schedule. (4) The learned module is
    restricted to column-local operations, so it cannot represent horizontal sub-grid transport directly.

    '
  preconditions:
  - The dynamical core must be expressible as a differentiable ODE/PDE integrator (automatic differentiation
    must flow through every time step).
  - The total tendency must admit an additive split into a known-physics part and a learnable part.
  - Training data must cover enough temporal span for multi-step rollouts to be supervised.
  - A curriculum or progressive rollout-length schedule must be available to stabilize early training.
  failure_modes:
  - If the solver is non-differentiable (e.g., discrete look-up tables, hard branching), gradients cannot
    flow and the learned module reverts to offline training, reproducing the original instability.
  - If the target regime lies outside the training distribution (e.g., +4 K warming), the learned module
    extrapolates poorly and climate drift re-emerges.
  - If the additive tendency decomposition is a poor approximation (strongly coupled sub-grid processes),
    the learned module cannot compensate for the misattribution.
  - If the curriculum rollout schedule is too aggressive, early training diverges before the learned module
    can stabilize.
sources:
- id: PMC-11357988
  title: Neural general circulation models for weather and climate
  url: https://doi.org/10.1038/s41586-024-07744-y
solves:
- P-neural-general-circulation-models-for-weather-and-climat
uses:
- differentiable-physics-dynamics-coupling
- curriculum-rollout-training
breaks_obstacle:
- offline-physics-dynamics-decoupling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ff24e1b7eb0
  domain_engineer:
    role: eng-07
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 60.05
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-08
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior hybrid models trained their machine-learning parameterizations "offline," independently of the dynamical core, so the learned physics never saw how it interacted with large-scale fluid motion during training, causing instability and climate drift when plugged into a real GCM [s:007].
- **What Changed:** The authors made the entire dynamical core differentiable in JAX, so the neural-network physics module and the solver for atmospheric dynamics are trained end-to-end together via stochastic gradient descent over multi-day rollouts [s:008][s:011].
- **What Moved:** NeuralGCM achieved lower CRPS than ECMWF-ENS across almost all variables and lead times for ensemble weather forecasts, and its 40-year AMIP simulations showed smaller spatial temperature biases than all 22 CMIP6 AMIP runs [s:017][s:033].
- **One-Sentence Insight:** Coupling a differentiable dynamical core with a learned physics module and training them together end-to-end produces a hybrid GCM that matches or beats both pure machine-learning and pure physics-based methods across weather and climate timescales [s:003][s:036].
- **The Trick:** Backpropagate through hundreds of simulation time steps so the neural parameterization learns to compensate for errors in the dynamical core in context, rather than in isolation [s:011].
- **Counterfactual:** Without end-to-end differentiable coupling, the ML component would still be trained offline, likely reproducing the instability and climate drift that plagued earlier hybrid attempts [s:007].

## 1. What Was the Problem?

General circulation models (GCMs) are the foundation of weather and climate prediction, but they carry persistent errors and biases from their semi-empirical parameterizations of unresolved processes like clouds, radiation, and precipitation [s:004]. Tuning these parameterizations to match historical data remains a manual process, and reducing uncertainty in long-term climate projections is a major challenge [s:004]. Pure machine-learning models trained on reanalysis data have matched or beaten GCMs for deterministic short-range forecasts, but they fail to produce calibrated uncertainty estimates, they blur predictions when optimized with mean-squared-error loss, and they have not demonstrated stability for long-term climate simulations [s:006]. The core problem is that no existing approach simultaneously delivers accurate deterministic forecasts, calibrated ensemble forecasts, and stable multi-decade climate simulations [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Pure machine-learning weather models (GraphCast, Pangu) are trained with mean-squared-error loss, which rewards averaging over uncertainty and produces unrealistically blurry predictions at multi-day lead times [s:006]. They also misrepresent derived diagnostic variables like geostrophic wind, and their power spectra degrade with lead time [s:006][s:020]. Prior hybrid models that combined GCMs with ML parameterizations trained those ML components "offline" — learning parameterizations independently of their interaction with dynamics — which caused serious problems like instability and climate drift when the components were inserted into a real GCM [s:007]. These offline-trained hybrids had mostly been limited to idealized aquaplanet scenarios; under realistic conditions, their performance remained considerably worse than state-of-the-art models [s:007]. The bottleneck was the lack of coupling between the learned physics and the governing equations during training.

## 3. What Solution Worked

NeuralGCM combines a differentiable dynamical core — implemented in JAX, solving the hydrostatic primitive equations with moisture using horizontal pseudo-spectral discretization and vertical sigma coordinates — with a learned physics module that uses a fully connected neural network with residual connections acting on individual vertical atmospheric columns [s:041][s:042]. The key innovation is end-to-end "online" training: the model is rolled forward multiple time steps, and gradients flow back through the dynamical core into the neural parameterization via automatic differentiation [s:008][s:011]. Rollout length is gradually increased from 6 hours to 5 days during training, which was critical because early in training the models are not accurate enough for multi-day prediction or stable for long rollouts [s:011]. The dynamical core handles advection and large-scale fluid motion under gravity and the Coriolis force, while the learned physics module predicts tendencies from unresolved processes like cloud formation, radiative transport, and subgrid-scale dynamics [s:010]. This architecture produces physically consistent forecasts: advection is separated from local column physics, making results more interpretable and enabling diagnosis of quantities like precipitation minus evaporation [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Differentiable dynamical core in JAX.** The core solves seven prognostic variables (vorticity, divergence, temperature, surface pressure, specific humidity, ice water, liquid water) using pseudo-spectral horizontal discretization and sigma vertical coordinates, all implemented with automatic differentiation [s:041].
2. **Learned physics as a single-column neural network.** A fully connected network with residual connections predicts the effect of unresolved processes (clouds, radiation, precipitation, subgrid dynamics) on each vertical atmospheric column independently, with weights shared across all columns [s:042][s:010].
3. **End-to-end online training with curriculum.** The model is advanced multiple time steps before computing the loss, and rollout length is gradually increased from 6 hours to 5 days, enabling the neural network to account for interactions between learned physics and the dynamical core [s:011].
4. **Stochastic ensemble training.** A stochastic variant adds noise to produce calibrated ensemble forecasts; the resulting NeuralGCM-ENS achieves a spread-skill ratio of approximately one, a necessary condition for calibrated forecasts, and lower CRPS than ECMWF-ENS across almost all variables and lead times [s:017].
5. **Physical consistency emerges from architecture.** Because advection is handled by the dynamical core and only local column processes are learned, NeuralGCM accurately depicts the vertical structure of geostrophic and ageostrophic winds, with only slight degradation over the initial few days and no noticeable changes beyond day 5 [s:022].
6. **Climate stability via coarse resolution and parameter search.** At 2.8° and 1.4° resolution, 35 out of 37 initial conditions completed full 2-year simulations without instability, and 22 out of 37 completed full 40-year AMIP-like simulations [s:026][s:032].
7. **Accurate climate trends.** All 40-year NeuralGCM simulations accurately capture global warming trends observed in ERA5, with a strong year-to-year correlation, and all 22 stable runs have smaller spatial temperature biases than all 22 CMIP6 AMIP runs [s:033].

## 5. Concrete Walkthrough / Core Equation

The core idea is that the time tendency of the atmospheric state is the sum of a dynamical-core tendency and a learned-physics tendency, and the model state is advanced by an implicit–explicit ODE solver [s:009]. We can verify a simple algebraic identity that mirrors this structure: if the total tendency is the sum of two components, then advancing the state by a fixed time step and checking that the components add up correctly is a deterministic sanity check. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy tendency decomposition: total = dynamics + physics
# State: temperature at a single grid point (scalar)
T0 = 300.0  # initial temperature (K)

# Toy dynamical core tendency (e.g., adiabatic cooling from divergence)
dyn_tendency = -0.5  # K per timestep

# Toy learned physics tendency (e.g., radiative heating)
phys_tendency = 1.2  # K per timestep

# Total tendency
total_tendency = dyn_tendency + phys_tendency

# Advance state by one timestep (dt=1 for simplicity)
dt = 1.0
T1 = T0 + total_tendency * dt

# Verify: the advanced state equals initial + dynamics + physics
assert np.isclose(T1, T0 + dyn_tendency * dt + phys_tendency * dt), \
    "Tendency decomposition failed"

# Verify: total tendency is the sum of components
assert np.isclose(total_tendency, dyn_tendency + phys_tendency), \
    "Component sum mismatch"

# Verify: linearity — two sequential steps equal one double-length step
T2 = T1 + total_tendency * dt
T_direct = T0 + total_tendency * (2 * dt)
assert np.isclose(T2, T_direct), "Sequential vs direct step mismatch"

print("All checks passed. Tendency decomposition is consistent.")
```

This checks that the additive decomposition of tendencies — the structural principle behind NeuralGCM's architecture where dynamics and learned physics each contribute a tendency that the ODE solver combines — is algebraically self-consistent [s:009][s:010]. [d:toy_check]

## 6. Verification & Where It Breaks

NeuralGCM's ensemble forecasts achieve lower CRPS than ECMWF-ENS across almost all variables, lead times, and vertical levels, with a spread-skill ratio of approximately one, confirming calibrated uncertainty [s:017]. For climate simulations, the ensemble-mean global mean temperature RMSE against ERA5 is 0.16 K, a significant improvement over the climatology benchmark of 0.45 K [s:029]. The model captures the Hadley circulation, zonal-mean zonal wind, monsoon circulation, and produces realistic tropical cyclone tracks and counts (83 versus 86 in ERA5) even at coarse 1.4° resolution [s:029][s:031]. However, several limitations are documented. The precipitation-minus-evaporation distribution underestimates extreme events in the tropics [s:021]. Power spectra remain blurrier than ECMWF's physical forecasts, though closer to ERA5 than other ML methods [s:020]. When tested on warmer climates with +4 K SST increases, NeuralGCM's response diverges from expectations and shows climate drift, underscoring limitations in generalizing to unprecedented climates [s:035]. The model also shows a wider spread in tropical warming trend predictions than AMIP runs, even near the surface where temperatures are typically more constrained by prescribed SST [s:034]. Finally, processes with subtle impacts on weather timescales — such as cloud feedback — may require alternative training strategies beyond short-term weather forecasting [s:038].
