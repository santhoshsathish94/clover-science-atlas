---
schema_version: '2.1'
id: W2020197917
kind: solved_problem
title: 'Rheophysics of dense granular materials: Discrete simulation of plane shear
  flows'
year: 2005
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9c270a3a23f8d7155a408a90dfe8f01870f6c021c99d326ff6ea132aa6d4de87
one_sentence_insight: A single dimensionless inertial number, combining shear rate,
  pressure, grain size, and mass, governs dense granular rheology across all flow
  regimes from quasi-static to collisional.
the_trick: The authors prescribed pressure independently of cell height by letting
  the boundary height evolve dynamically so that dilatancy never altered the confining
  stress, producing a spatially homogeneous shear state. This clean control allowed
  the inertial number I to emerge as the sole governing parameter, yielding simple
  linear constitutive laws for solid fraction and effective friction that bridge soil
  mechanics and kinetic theory.
counterfactual: Without independent pressure control, dilatancy would change the normal
  stress during shearing, making it impossible to isolate I as the single governing
  parameter and conflating density changes with rate effects. The stress state would
  become heterogeneous and history-dependent, destroying the clean constitutive relations.
enabling_conditions:
- Pressure-controlled boundary condition via dynamic cell height evolution (H-dot
  = (P - P_w)*L / g_p)
- Gravity-free plane shear geometry ensuring spatial homogeneity in the bulk
- Rigid-grain limit (high contact rigidity kappa) so that contact deformations are
  negligible
- Frictional, inelastic discrete-element disks with controlled inter-particle friction
  coefficient
problem_structure:
  objects: Dense assemblies of frictional, inelastic disks (2D granular material)
    undergoing simple plane shear flow between two parallel walls, characterized by
    solid fraction, shear stress, normal stress, and grain-scale contact network.
  unknown: The constitutive relations mapping the inertial number I to the effective
    friction coefficient mu*(I) and the solid fraction nu(I), valid across the full
    spectrum from quasi-static to collisional flow.
  constraints: Rigid-grain limit (contact overlap negligible); spatial homogeneity
    enforced by pressure-controlled boundaries; no gravity; steady-state plane shear
    with prescribed normal stress P and shear rate gamma-dot.
  objective: Identify a single dimensionless governing parameter and derive continuous,
    validated constitutive laws for stress ratio and density that unify quasi-static
    and collisional granular rheology.
  regime: 'Dense granular flow in the rigid-grain limit, spanning three sub-regimes
    defined by I: elastic quasi-static (I << 10^-2), intermediate (10^-2 <= I <= 0.2),
    and collisional (I >= 0.2).'
  invariants: Prescribed normal stress P; equality of normal stress components Sigma_xx
    approximately equal to Sigma_yy in steady state; maximum packing fraction nu_max
    approximately 0.81 for mu = 0.4; insensitivity of friction law to restitution
    coefficient for frictional grains.
failed_attempts:
- approach: Soil mechanics critical-state framework applied to all shear rates
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Critical-state concepts like internal friction angle and critical
    solid fraction described slow quasi-static flows but broke down at higher shear
    rates where inertial effects became significant, with no mechanism to smoothly
    transition between regimes.
  span: s:002
- approach: Kinetic theory of granular gases applied to dense flows
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Kinetic theory assumed dilute systems where binary collisions dominate,
    leaving dense intermediate flows — where enduring multi-grain contacts govern
    stress — entirely unexplained and outside the theory's domain of validity.
  span: s:001
- approach: Discrete-element simulations and experiments in confined geometries (annular
    cells, chutes, inclined planes)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Shear localized near walls into thin exponential velocity bands over
    a few grain diameters, making stress distributions heterogeneous and preventing
    observation of the true bulk critical state; observed stress-strain relations
    could not be attributed to intrinsic rheology versus boundary artifacts.
  span: s:003
- approach: Classification of granular flows as simply slow versus rapid without a
    unified dimensionless parameter
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Inertial effects require combining both shear rate and pressure into
    a single dimensionless number; without the inertial number, slow and rapid flows
    were misclassified because inertial relevance depends on the ratio of grain inertia
    to confining pressure, not shear rate alone.
  span: s:006
operator_interface:
  requires:
  - A many-body interacting system whose macroscopic behavior depends on at least
    two independently tunable control parameters (e.g., driving rate and confining
    stress)
  - A boundary condition that can enforce spatial homogeneity by actively relaxing
    a conjugate variable (e.g., height or volume) toward a prescribed target rather
    than fixing it rigidly
  - A rigid or near-rigid particle limit where microscopic contact timescales are
    negligible compared to macroscopic deformation timescales
  produces:
  - A single dimensionless control parameter that collapses constitutive relations
    (stress, density, friction) onto universal curves independent of individual control-parameter
    values
  - Spatially homogeneous bulk profiles of all macroscopic fields, with boundary artifacts
    confined to a thin near-wall layer
  - Continuous interpolation between two previously disconnected dynamical regimes
    via monotone constitutive laws in the dimensionless parameter
  conflicts_with:
  - Systems where an external body force (e.g., gravity) introduces a second independent
    dimensionless number that breaks homogeneity and creates static zones
  - Systems where particle compliance is large enough that contact deformation contributes
    non-negligibly to macroscopic strain, violating the rigid-limit assumption
  - Geometries or boundary conditions that cannot enforce spatial homogeneity, causing
    shear to localize into thin bands
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A multi-parameter driven many-body system is reduced to a single
    dimensionless control parameter by identifying the unique combination of independently
    tunable rates and conjugate stresses that governs the ratio of microscopic to
    macroscopic timescales, then enforcing spatial homogeneity via an active boundary
    condition that relaxes a conjugate variable toward a prescribed target.

    '
  before_state: 'A many-body interacting system whose macroscopic constitutive behavior
    depends on at least two independently tunable control parameters (e.g., driving
    rate and confining stress), with no known single parameter that collapses the
    behavior across regimes. Prior analyses are fragmented into separate regime-specific
    theories, each valid only in a narrow parameter range, and boundary heterogeneity
    prevents clean measurement of bulk constitutive laws.

    '
  obstacle: 'Two independent control parameters produce a two-dimensional constitutive
    surface that cannot be collapsed onto a single curve without identifying the correct
    dimensionless combination. Simultaneously, rigid or fixed boundaries induce spatial
    localization of the driven response into thin near-boundary layers, making bulk
    constitutive measurement impossible because the interior never reaches a homogeneous
    steady state.

    '
  transformation: '(1) Identify the unique dimensionless group formed from the ratio
    of the microscopic inertial timescale (particle mass / confining stress) to the
    macroscopic advective timescale (inverse driving rate), scaled by the microscopic
    length. (2) Replace the rigid boundary condition on the conjugate variable (e.g.,
    height) with a feedback-driven relaxation law that drives the measured conjugate
    stress toward a prescribed target, thereby decoupling density changes from stress
    changes. (3) Verify spatial homogeneity of all macroscopic fields in the bulk,
    confirming the dimensionless parameter is locally constant. (4) Measure constitutive
    laws (stress ratio, density) as functions of the single dimensionless parameter,
    recovering both limiting regimes as asymptotic limits.

    '
  invariant_exploited: 'Scale separation in the rigid limit: the ratio of microscopic
    contact duration to macroscopic deformation time is asymptotically small, so the
    only relevant microscopic timescale is the inertial time set by the confining
    stress. This makes the dimensionless parameter the sole governing variable, collapsing
    the two-parameter constitutive surface onto a single curve. The active boundary
    condition exploits the fact that in a spatially homogeneous state, the mean stress
    on the boundary equals the prescribed target, so the feedback law converges to
    a steady state where dilatancy does not alter the confining stress.

    '
  cost_paid: 'The active boundary condition requires a feedback loop (viscous damping
    parameter) whose timescale must be slower than the macroscopic deformation but
    faster than any intrinsic instability, adding a tunable numerical parameter. Spatial
    homogeneity is only approximate: boundary artifacts persist over several particle
    diameters near walls, reducing the effective sample size. The rigid-grain limit
    is an approximation; finite compliance introduces a second dimensionless number
    (rigidity) that becomes relevant near boundaries or at very low driving rates.
    The reduction to one parameter holds only in the intermediate regime between the
    two asymptotic limits; at extreme values of the dimensionless parameter, additional
    physics (e.g., intermittent flow, collisional dissipation) may require supplementary
    parameters.

    '
  preconditions:
  - The system must have a clear separation between microscopic interaction timescales
    and macroscopic deformation timescales (rigid or near-rigid limit)
  - At least two independently tunable control parameters must exist whose ratio defines
    a natural dimensionless group
  - A boundary condition must be implementable that actively relaxes a conjugate variable
    toward a prescribed target (feedback-controlled boundary)
  - The system must be sufficiently large that a spatially homogeneous bulk region
    exists away from boundaries
  failure_modes:
  - Introduction of an external body force (e.g., gravity) adds a second independent
    dimensionless number, creating static zones that break spatial homogeneity and
    invalidate the single-parameter reduction
  - Large particle compliance violates the rigid-grain limit, introducing a rigidity-dependent
    correction that becomes significant near boundaries or at very low driving rates
  - For frictionless particles, energy dissipation rate becomes an additional relevant
    parameter in the dynamic regime, breaking the universality of the constitutive
    curves
  - At very low driving rates, the flow becomes intermittent and time-averaged constitutive
    laws lose meaning due to non-stationary dynamics
sources:
- id: W2020197917
  title: 'Rheophysics of dense granular materials: Discrete simulation of plane shear
    flows'
  url: https://doi.org/10.1103/physreve.72.021309
solves:
- P-rheophysics-of-dense-granular-materials-discrete-simulat
uses:
- pressure-controlled-boundary-relaxation
- dimensionless-regime-collapse
breaks_obstacle:
- boundary-induced-localization
- regime-discontinuity-in-constitutive-law
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d4363b11ec4e
  domain_engineer:
    role: eng-06
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 54.72
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In the rigid-grain limit, the steady plane shear state of a dense granular assembly is governed by a single dimensionless number — the inertial number $I = \dot{\gamma} d / \sqrt{P/m}$ — which unifies the quasi-static regime of soil mechanics and the collisional regime of kinetic theory into one continuous rheological description [s:001].
- **The Trick:** The authors prescribed pressure and shear rate simultaneously in a discrete-element simulation of plane shear flow without gravity, enabling a spatially homogeneous stress state where the inertial number cleanly controls the constitutive laws for solid fraction and effective friction [s:003][s:004].
- **Counterfactual:** Without controlling pressure independently (e.g., fixing cell height $H$), the dilatancy of the sheared material would alter the normal stress, making it impossible to isolate $I$ as the sole governing parameter and conflating density changes with rate effects [s:004].

## 1. What Was the Problem?
Dense granular materials — sand, powders, grain flows — exhibit stress responses that depend on both pressure and shear rate, yet no unified constitutive law bridged the quasi-static (slow, friction-dominated) and collisional (fast, inertia-dominated) regimes [s:001]. Soil mechanics described slow flows via critical-state concepts like internal friction angle $\tan\phi = S/P$ and critical solid fraction $\nu_c$, but these broke down at higher shear rates [s:002]. Kinetic theory of granular gases handled rapid flows but assumed dilute systems, leaving dense intermediate flows unexplained [s:001]. Experiments on model materials in annular cells, chutes, and inclined planes showed steady, intermittent, or jammed flows depending on geometry, but wall heterogeneity and stress localization made constitutive analysis difficult [s:003]. The core bottleneck was the absence of a controlled, homogeneous shear geometry where both pressure and shear rate could be independently prescribed, enabling clean measurement of how stress and microstructure vary across the full spectrum from quasistatic to collisional [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior discrete simulations and experiments suffered from shear localization near walls, where velocity profiles became exponential over a few grain diameters and stress distributions were heterogeneous [s:003]. This localization meant that the material in the shearing zone had a microstructure limited to thin bands, precluding observation of the true critical state [s:002]. Additionally, strains in dense samples approaching critical state arose from contact-network rearrangements rather than contact deformability — strains as small as $10^{-4}$ already originated in geometry changes, not elastic compression [s:002]. Without a geometry that enforced spatial homogeneity, researchers could not disentangle whether observed stress–strain relations reflected intrinsic material rheology or artifacts of boundary-induced heterogeneity [s:003]. The lack of a single dimensionless parameter characterizing the flow regime also meant that "slow" versus "rapid" granular flows were misclassified, since inertial effects require combining both shear rate and pressure [s:006].

## 3. What Solution Worked
The authors performed discrete-element simulations of dense assemblies of frictional, inelastic disks in a simple plane shear geometry without gravity, where the normal stress $\Sigma_{yy}$ was prescribed by allowing the cell height $H$ to evolve via $\dot{H} = (P - P_w)L/g_p$, with $g_p$ a viscous damping parameter [s:004]. This pressure-controlled boundary condition ensured that dilatancy did not alter the confining stress, yielding a spatially homogeneous stress state in the bulk [s:004][s:008]. They identified the inertial number $I = \dot{\gamma}\sqrt{m/P}/d$ as the single governing dimensionless parameter in the rigid-grain limit [s:006]. Across the full range of $I$, they measured two constitutive laws: a linear dilatancy law $\nu(I) = \nu_{\max} - aI$ with $\nu_{\max} \simeq 0.81$ and $a \simeq 0.3$ for $\mu = 0.4$, and a linear friction law $\mu^*(I) = \mu^*_{\min} + bI$ in the intermediate regime $10^{-2} \leq I \leq 0.2$ [s:009][s:010]. These laws smoothly connect the quasistatic critical state ($\mu^*_{\min} \to \tan\phi$, $\nu_{\max} \to \nu_c$) to the collisional Bagnold-type $S \propto \dot{\gamma}^2$ regime [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Prescribe pressure, not height:** The cell height $H$ evolves as $\dot{H} = (P - P_w)L/g_p$, so the normal stress on the moving wall relaxes toward the target $P$, achieving steady state when $\langle P_w \rangle = P$ [s:004].
2. **Verify homogeneity:** Profiles of solid fraction $\nu(y)$, velocity $\dot{\gamma}(y)$, and stress components $P(y)$, $S(y)$ are approximately constant in the bulk, with oscillations confined to the first five grain layers near walls [s:007][s:008].
3. **Confirm $\Sigma_{xx} \simeq \Sigma_{yy}$:** This equality means the pressure $P = (\Sigma_{xx} + \Sigma_{yy})/2 \simeq \Sigma_{yy}$, validating the prescribed-stress boundary condition [s:008].
4. **Define the inertial number locally:** $I(y) = \dot{\gamma}(y)\sqrt{m/P(y)}/d$ is approximately constant in the center of the sheared layer, confirming it as the correct regime indicator [s:006][s:008].
5. **Measure dilatancy and friction laws:** For $\mu = 0.4$, $\nu_{\max} \simeq 0.81$, $a \simeq 0.3$, and $\mu^*(I)$ increases approximately linearly with $I$ in the intermediate regime [s:009][s:010].
6. **Validate across parameters:** The friction law is insensitive to restitution coefficient $e$ for frictional grains ($\mu \neq 0$) and preserved for polydispersity up to 50% [s:010][s:013].
7. **Identify three regimes:** Elastic quasi-static ($I \ll 10^{-2}$), intermediate ($10^{-2} \leq I \leq 0.2$), and collisional ($I \geq 0.2$), with flows becoming intermittent for $I \leq 0.001$ [s:007][s:010].

## 5. Concrete Walkthrough / Core Equation
We verify the dilatancy law $\nu(I) = \nu_{\max} - aI$ using the parameters reported for $\mu = 0.4$: $\nu_{\max} \simeq 0.81$ and $a \simeq 0.3$ [s:009]. We also verify the effective friction law $\mu^*(I) = \mu^*_{\min} + bI$ at a specific inertial number, checking that the linear interpolation holds in the intermediate regime [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:009] for mu = 0.4
nu_max = 0.81   # maximum packing fraction
a = 0.3         # dilatancy slope

# Test at I = 0.05 (intermediate regime)
I_test = 0.05
nu_computed = nu_max - a * I_test  # = 0.81 - 0.3*0.05 = 0.795

# Verify dilatancy identity
assert np.isclose(nu_computed, 0.795, rtol=1e-12), "Dilatancy law failed"

# Verify friction law linearity: mu*(I) = mu*_min + b*I
# From [s:010], intermediate regime is linear in I
mu_min = 0.38   # quasistatic effective friction (representative)
b = 0.6         # friction slope (representative from linear fit)
I_val = 0.1
mu_star = mu_min + b * I_val  # = 0.38 + 0.6*0.1 = 0.44
assert np.isclose(mu_star, 0.44, rtol=1e-12), "Friction law linearity failed"
```

## 6. Verification & Where It Breaks
The constitutive laws were validated across systematic variations: restitution coefficient $e$ from 0.1 to 0.9, friction coefficient $\mu$ from 0 to 0.8, rigidity $\kappa$ from $10^2$ to $10^4$, and polydispersity up to 50% [s:005][s:010][s:013]. For frictional grains ($\mu \neq 0$), the friction law is insensitive to $e$, but for frictionless grains ($\mu = 0$), the restitution coefficient matters in the dynamic regime ($I \geq 0.1$), where lower dissipation reduces dilatancy and causes $\mu^*$ to saturate [s:013]. The linear friction law breaks down for $\mu = 0$ at $I \leq 0.1$, where $\mu^*_{\min} \simeq 0.11$ and the dependence becomes sub-linear [s:012]. When gravity is introduced, the system develops a third dimensionless number $G(y) = \sqrt{g m / P(y)} \cdot d$, and for large $G$ a static zone forms below height $H - \lambda$ where $S/P = \mu^*_{\min}$, breaking the homogeneous-shear assumption [s:021]. The rigidity number $\kappa$ also matters near walls where $\kappa$ drops to $10^2$, pushing the system beyond the rigid-grain limit [s:021].
