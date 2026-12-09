---
schema_version: '2.1'
id: ARXIV-1506.05309
kind: solved_problem
title: Non-equilibrium interfacial tension during relaxation
year: 2015
streams:
- chemistry
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 833bc1f4225cb78d277cb00496e7b068fa94370646f85bcfa6e41e7a59777375
one_sentence_insight: A relaxing colloidal interface can exhibit negative interfacial tension, impossible
  at equilibrium, with its sign set by the curvature coefficient of the direct correlation function's
  Fourier transform.
the_trick: Exploit the enormous separation between colloidal relaxation times (milliseconds) and solvent
  Stokes-flow propagation times (nanoseconds) so that container-wall deformations are transmitted through
  the incompressible molecular solvent to the colloidal fluid faster than the colloids can relax. This
  enables a quasi-static, reversible isochoric deformation measurement of interfacial tension during non-equilibrium
  relaxation, a protocol impossible in simple fluids where wall deformations propagate at the speed of
  particle interactions.
counterfactual: Without the time-scale separation, container-wall deformations propagate through the colloidal
  fluid itself at the speed of particle interactions, making reversible isochoric deformation impossible
  on any time scale faster than colloidal relaxation. The non-equilibrium interfacial tension then cannot
  be operationally defined via the work of deformation.
enabling_conditions:
- Wide separation of colloidal and solvent time scales (Stokes flow in nanoseconds vs colloidal relaxation
  in milliseconds)
- Incompressible molecular solvent acts as a fast intermediary transmitting isochoric deformation
- System is deep inside a one-phase region so the equilibrium state is uniform with no equilibrium interface
- Interaction potential decays faster than r^-5 to ensure Fourier-expansion convergence
- Dynamic density functional theory with overdamped conserved (Model B) dynamics is applicable
problem_structure:
  objects: A monodisperse colloidal suspension with isotropic pair interaction U(r), described by a density
    field rho(r,t) evolving under dynamic density functional theory. The key objects are the equilibrium
    direct correlation function c-bar(r), its Fourier transform c-bar-hat(q), the density deviation phi
    = rho - rho-bar, and the displacement field w(r) induced by container deformation.
  unknown: The time-dependent non-equilibrium interfacial tension gamma(t), expressed as a Fourier integral
    over the derivative of the direct correlation function weighted by decaying density-profile modes.
  constraints: The system must remain in a one-phase region (no equilibrium interface). The excess free
    energy is expanded to second order in density deviation using the random-phase approximation. The
    deformation must be reversible and isochoric (volume- and particle-number-conserving). The interaction
    potential must decay faster than r^-5.
  objective: Compute a closed-form expression for beta*gamma(t) from microscopic theory, determine its
    sign, and establish its long-time asymptotic scaling behavior.
  regime: Long-time asymptotic regime (t >> d^2/D, beyond the Brownian time scale) of a colloidal suspension
    deep inside a one-phase region, where small-q modes dominate the Fourier integral.
  invariants: Local volume and particle number are conserved during the isochoric deformation. The equilibrium
    density rho-bar is uniform and fixed. The initial density profile phi(q_z, 0) is set before the external
    field is switched off and serves as the sole input to the relaxation dynamics.
failed_attempts:
- approach: Time-resolved measurements of interfacial tension during relaxation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These measurements assumed a sufficiently weakly perturbed equilibrium interface as their
    starting point, which breaks down for purely non-equilibrium interfaces that have no equilibrium counterpart,
    such as a step-like density perturbation inside a uniform one-phase fluid.
  span: s:004
- approach: Integration of the Gibbs equation to extract interfacial tension
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The Gibbs equation approach presupposes an equilibrium interface to perturb, making it
    inapplicable when the interface itself is a purely non-equilibrium structure with no equilibrium reference
    state.
  span: s:004
- approach: Capillary-wave analysis of interfacial fluctuations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Capillary-wave analysis requires a pre-existing equilibrium interface whose fluctuations
    can be tracked, but a purely non-equilibrium interface formed deep inside a one-phase region has no
    equilibrium interface to serve as a reference.
  span: s:004
- approach: Reversible isochoric deformation applied directly to simple fluids
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: For simple fluids, wall-induced deformations propagate through the fluid at the speed
    of particle interactions, which is not faster than the relaxation itself, making it impossible to
    perform the deformation quasi-statically faster than the system relaxes.
  span: s:007
operator_interface:
  requires:
  - A system in a one-phase region with a purely non-equilibrium density or order-parameter profile (no
    equilibrium interface reference)
  - Sufficient time-scale separation between a fast incompressible mediator and slow collective degrees
    of freedom
  - Pair interaction whose Fourier transform exists and whose second moment is finite (decay faster than
    r^-5)
  - Validity of a second-order (random-phase-level) expansion of the excess free energy in density deviation
  produces:
  - A time-dependent scalar interfacial tension gamma(t) that may be negative (impossible at equilibrium)
  - Long-time asymptotic scaling gamma ~ C * t^(-1/2) with sign and prefactor determined by the second
    moment of the interaction kernel's Fourier transform
  - A closed-form Fourier integral expression for gamma(t) parameterized by the decaying density-profile
    modes
  conflicts_with:
  - System is outside the one-phase region (equilibrium interface exists, framework inapplicable)
  - Interaction potential decays slower than r^-5 (Fourier expansion condition violated)
  - Second-order expansion of excess free energy is invalid (strong-coupling regime)
  - Time-scale separation between fast mediator and slow degrees of freedom is insufficient for reversible-deformation
    protocol
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'A non-equilibrium interfacial tension is defined operationally via the work of a reversible
    isochoric deformation applied to a relaxing profile, then computed as a Fourier-space integral over
    exponentially decaying eigenmodes of the linearized dynamics, yielding a time-dependent tension whose
    asymptotic sign is governed by the second moment of the interaction kernel''s Fourier transform.

    '
  before_state: 'A spatially non-uniform profile (density, concentration, or order parameter) prepared
    deep inside a one-phase region, relaxing toward uniformity under conserved gradient dynamics, with
    no equilibrium interface counterpart to reference.

    '
  obstacle: 'No operational definition of interfacial tension exists for purely non-equilibrium interfaces
    because (a) prior definitions presuppose a weakly perturbed equilibrium interface as reference, and
    (b) the thermodynamic definition via reversible isochoric deformation requires performing the deformation
    faster than the system relaxes, which is impossible when the probe couples to the slow degrees of
    freedom directly.

    '
  transformation: '(1) Exploit a fast incompressible mediator field to transmit a quasi-static isochoric
    deformation to the slow degrees of freedom on a time scale much shorter than their relaxation. (2)
    Expand the excess free energy to second order in the density deviation using the equilibrium direct
    correlation function. (3) Decompose the relaxing profile into Fourier eigenmodes of the linearized
    dynamics, each decaying exponentially with a mode-dependent rate. (4) Integrate the mode-weighted
    second derivative of the correlation function to obtain gamma(t) as a closed-form Fourier integral.

    '
  invariant_exploited: 'The exponential eigenmode decay of the linearized conserved dynamics preserves
    the Fourier decomposition structure, allowing the time-dependent tension to factorize into mode amplitudes
    squared times mode decay exponentials; the long-time asymptotics are then controlled entirely by the
    small-wavenumber (second-moment) behavior of the interaction kernel.

    '
  cost_paid: '(1) Restriction to the random-phase / second-order approximation for the excess free energy.
    (2) Requirement of a fast-mediator field with sufficient time-scale separation (Stokes-flow regime,
    low Reynolds number). (3) Interaction potential must decay faster than r^-5 for the Fourier expansion
    to converge. (4) Only linearized (small-deviation) dynamics are captured; nonlinear mode coupling
    is neglected.

    '
  preconditions:
  - System is in a one-phase region with a purely non-equilibrium profile (no equilibrium interface exists)
  - A fast incompressible mediator couples to the slow degrees of freedom and transmits deformation on
    a time scale much shorter than their relaxation
  - Pair interaction potential decays faster than r^-5 so its Fourier transform and second moment are
    well-defined
  - Second-order (random-phase-level) expansion of excess free energy in density deviation is valid
  failure_modes:
  - System is outside the one-phase region, so an equilibrium interface exists and the non-equilibrium
    definition is inapplicable
  - Interaction potential decays slower than r^-5, violating the Fourier-expansion convergence condition
  - Strong-coupling regime invalidates the second-order expansion of the excess free energy
  - Time-scale separation between fast mediator and slow degrees of freedom is insufficient, making reversible
    isochoric deformation impossible
sources:
- id: ARXIV-1506.05309
  title: Non-equilibrium interfacial tension during relaxation
  url: https://arxiv.org/abs/1506.05309
solves:
- P-non-equilibrium-interfacial-tension-during-relaxation
uses:
- fourier_mode_decomposition
- reversible_isochoric_deformation_probe
- second_order_free_energy_expansion
breaks_obstacle:
- no_operational_definition_for_non_equilibrium_interface_tension
- reversible_deformation_impossible_without_time_scale_separation
depends_on: []
combines_with:
- ARXIV-1503.04365
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 51.76
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The non-equilibrium interfacial tension of a relaxing colloidal fluid, defined via the work of a reversible isochoric area-deformation, can be negative — a phenomenon impossible for equilibrium interfaces — and its sign is governed by the curvature coefficient $\widehat{\bar{c}}_2$ of the direct correlation function's Fourier transform [s:002][s:041].
- **The Trick:** Exploit the wide separation of colloidal and solvent time scales so that the incompressible molecular solvent transmits a reversible isochoric deformation to the colloidal fluid faster than the colloids relax, enabling a quasi-static measurement of interfacial tension during non-equilibrium relaxation [s:008][s:s:017].
- **Counterfactual:** Without the time-scale separation, container-wall deformations propagate through the colloidal fluid itself, making reversible isochoric deformation impossible on time scales faster than colloidal relaxation, and the non-equilibrium interfacial tension could not be operationally defined [s:007].

## 1. What Was the Problem?
The equilibrium interfacial tension between two coexisting fluid phases is a well-established concept, always strictly positive because a negative value would render the interface unstable to capillary-wave fluctuations [s:003][s:005]. However, no uniquely established concept of interfacial tension existed for non-equilibrium situations — for instance, a purely non-equilibrium interface formed by an initial density perturbation deep inside a one-phase region, which has no equilibrium interface counterpart [s:004][s:005]. The challenge was to define a non-equilibrium interfacial tension operationally, compute it from microscopic theory, and determine whether it could differ in sign or behavior from its equilibrium counterpart [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Several attempts had been made to extend interfacial tension to non-equilibrium systems: time-resolved measurements, integrations of the Gibbs equation, and capillary-wave analyses [s:004]. All of these approaches assumed a sufficiently weakly perturbed equilibrium interface as their starting point [s:004]. This assumption breaks down when the interface itself is a purely non-equilibrium structure with no equilibrium reference — for example, a step-like density perturbation inside a uniform one-phase fluid [s:005]. Furthermore, the thermodynamic definition via reversible isochoric deformation requires performing the deformation faster than the system relaxes, which is impossible for simple fluids because wall-induced deformations propagate through the fluid at the speed of particle interactions, not faster than the relaxation itself [s:007].

## 3. What Solution Worked
The paper defines the non-equilibrium interfacial tension via the work of a reversible isochoric deformation, applied to colloidal suspensions where the molecular solvent acts as a fast intermediary [s:006][s:008]. The container walls deform the solvent, whose Stokes flow propagates on nanosecond time scales — far faster than colloidal relaxation (milliseconds) — dragging colloidal particles along while conserving local volume and particle number [s:008][s:017][s:019]. The colloidal fluid is described by dynamic density functional theory (DDFT) with overdamped conserved (Model B) dynamics [s:013]. The excess free energy is expanded to second order in the density deviation $\phi = \rho - \bar{\rho}$ using the equilibrium direct correlation function $\bar{c}(r)$, and the deformation work is computed by expanding the direct correlation function in the displacement field $\vec{w}(\vec{r})$ [s:014][s:020]. This yields a closed-form expression for $\beta\gamma(t)$ as a Fourier integral over $\widehat{\bar{c}}'(q_z)$ weighted by the decaying density-profile modes [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up the colloidal model.** A monodisperse suspension of particles interacting via an isotropic pair potential $U(r)$ is placed deep inside a one-phase region, so the equilibrium state is uniform with density $\bar{\rho}$ [s:010].
2. **Prepare a non-equilibrium initial state.** At $t<0$ a static external field creates a non-uniform density profile $\rho_0(\vec{r})$; at $t=0$ the field is switched off, leaving a purely non-equilibrium interface that relaxes toward uniformity [s:012].
3. **Describe relaxation via DDFT.** The density evolves under overdamped conserved dynamics, with the equation of motion in Fourier space: $\partial_t \widehat{\phi}(q_z,t) = -Dq_z^2(1-\bar{\rho}\,\widehat{\bar{c}}(|q_z|))\,\widehat{\phi}(q_z,t)$, giving exponential decay with relaxation time $\tau(q_z)$ [s:013][s:016].
4. **Define interfacial tension via reversible isochoric deformation.** The container is slowly deformed (Stokes regime, low Reynolds number), inducing a displacement field $\vec{w}(\vec{r})$ in the incompressible solvent that drags colloids along [s:017][s:019].
5. **Compute the deformation work.** The excess free energy change under deformation is expanded in $\vec{w}$; the linear term in $\vec{w}$ yields the interfacial tension $\gamma$ as an integral involving $\bar{c}'(|\vec{r}-\vec{r'}|)$ and the density profile [s:020].
6. **Obtain the time-dependent result.** Substituting the Fourier-space relaxation solution into the tension integral gives $\beta\gamma(t) = -\frac{1}{2\pi}\int_0^\infty dq_z\, q_z\,\widehat{\bar{c}}'(q_z)\,|\widehat{\phi}(q_z,0)|^2\,\exp(-2t/\tau(q_z))$ [s:021].
7. **Extract the long-time asymptotics.** For a step-like initial profile, the long-time behavior is governed by small $q_z$, yielding $\gamma(t\to\infty) \propto -\widehat{\bar{c}}_2\,\Delta\rho^2\,t^{-1/2}$, so the sign of $\widehat{\bar{c}}_2$ determines the asymptotic sign of $\gamma(t)$ [s:023][s:041].

## 5. Concrete Walkthrough / Core Equation

Consider a Gaussian core model polymer solution where $\widehat{\bar{c}}(q) = -\beta U_0(2\pi)^{3/2}d^3\exp(-(q d)^2/2)$, so $\widehat{\bar{c}}_2 = \sqrt{2\pi^3}\,\beta U_0\,d^5 > 0$ [s:025][s:026]. For a step-like initial profile with density jump $\Delta\rho$, the initial Fourier amplitude is $\widehat{\phi}(q_z,0) = i\Delta\rho/q_z$ [s:022]. The relaxation time is $\tau(q_z) = 1/(Dq_z^2(1-\bar{\rho}\,\widehat{\bar{c}}(q_z)))$ [s:016]. The core equation for the interfacial tension is [s:021][s:022]:

$$\beta\gamma(t) = -\frac{\Delta\rho^2}{2\pi}\int_0^\infty \frac{\widehat{\bar{c}}'(q_z)}{q_z}\,\exp\!\left(-\frac{2t}{\tau(q_z)}\right)dq_z$$

Since $\widehat{\bar{c}}'(q_z) > 0$ for the Gaussian core model (monotonically increasing $\widehat{\bar{c}}$), the integrand is negative everywhere, so $\gamma(t) < 0$ for all $t$ [s:028]. We verify numerically that the integral yields a negative value and that the long-time asymptotic scaling $\gamma \sim -\widehat{\bar{c}}_2\,t^{-1/2}$ holds [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Gaussian core model parameters (dimensionless)
beta_U0 = 1.0
d = 1.0
D = 1.0
rho_bar = 0.1
drho = 0.2

def chat(q):
    return -beta_U0 * (2*np.pi)**1.5 * d**3 * np.exp(-(q*d)**2 / 2)

def chat_prime(q):
    return beta_U0 * (2*np.pi)**1.5 * d**5 * q * np.exp(-(q*d)**2 / 2)

chat_2 = np.sqrt(2*np.pi**3) * beta_U0 * d**5

def tau(q):
    S = 1 - rho_bar * chat(q)
    return 1.0 / (D * q**2 * S)

def gamma_beta(t, q_max=50.0, n=200000):
    q = np.linspace(1e-8, q_max, n)
    integrand = (chat_prime(q) / q) * np.exp(-2.0 * t / tau(q))
    return -(drho**2 / (2*np.pi)) * np.trapezoid(integrand, q)

# Check 1: gamma < 0 at all times (since chat_2 > 0)
for t in [0.1, 1.0, 10.0, 100.0]:
    assert gamma_beta(t) < 0, f"gamma should be negative at t={t}"

# Check 2: long-time asymptotic scaling gamma ~ C * t^{-1/2}
# The prefactor C = -chat_2 * drho^2 / (2*sqrt(pi)) is derived from
# the small-q expansion; verify the t^{-1/2} power law via ratio test.
t1, t2 = 100.0, 400.0
g1, g2 = gamma_beta(t1), gamma_beta(t2)
ratio = g1 / g2
expected_ratio = np.sqrt(t2 / t1)  # = 2.0 for t^{-1/2} scaling
assert abs(ratio - expected_ratio) / expected_ratio < 0.05, \
    f"t^{-1/2} scaling failed: ratio={ratio}, expected={expected_ratio}"

# Check 3: verify the asymptotic prefactor C = -chat_2 * drho^2 / (2*sqrt(pi))
# by fitting C from numerical data at large t
C_fit = g1 * np.sqrt(t1)
C_theory = -chat_2 * drho**2 / (2 * np.sqrt(np.pi))
assert abs(C_fit - C_theory) / abs(C_theory) < 0.05, \
    f"Prefactor mismatch: fitted C={C_fit}, theoretical C={C_theory}"

print("All checks passed: gamma(t) < 0, t^{-1/2} scaling, and asymptotic prefactor verified.")
```

## 6. Verification & Where It Breaks
The formalism is verified across three realistic colloidal models: polymer solutions (Gaussian core model), charge-stabilized colloids (screened Coulomb + hard-sphere), and colloid-polymer mixtures (Asakura-Oosawa-Vrij depletion) [s:024][s:030][s:035]. In all three cases, the long-time asymptotic decay $\gamma(t)\sim t^{-1/2}$ sets in beyond the Brownian time scale $t\gtrsim d^2/D$ [s:028][s:033][s:038]. The sign of $\widehat{\bar{c}}_2$ controls the asymptotic sign: repulsive-dominated potentials give $\widehat{\bar{c}}_2>0$ and $\gamma(t\to\infty)<0$, while attractive-dominated potentials give $\widehat{\bar{c}}_2<0$ and $\gamma(t\to\infty)>0$ [s:042]. The colloid-polymer mixture can even switch sign by varying polymer concentration [s:038][s:042]. The formalism breaks down when: (1) the interaction potential decays slower than $r^{-5}$, violating the Fourier-expansion condition [s:011]; (2) the system is outside the one-phase region, where an equilibrium interface exists and the framework does not apply [s:005]; (3) the random-phase approximation for $\bar{c}(r)$ is invalid, as for charge-stabilized colloids with $\beta U_d \gg 1$ [s:034]; or (4) the time-scale separation between solvent and colloids is insufficient for the reversible-deformation measurement protocol [s:007][s:040].
