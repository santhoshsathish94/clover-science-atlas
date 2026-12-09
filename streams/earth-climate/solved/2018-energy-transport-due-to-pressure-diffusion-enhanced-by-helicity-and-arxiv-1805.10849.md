---
schema_version: '2.1'
id: ARXIV-1805.10849
kind: solved_problem
title: Energy transport due to pressure diffusion enhanced by helicity and system
  rotation in inhomogeneous turbulence
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: e3dfb210ef6486639c478bfd1a0309e2a453d7664e32902b935e38957bb0a574
one_sentence_insight: In rotating turbulence, turbulent energy is rapidly transported
  along the rotation axis through a pressure-diffusion flux proportional to helicity
  and rotation rate, a mechanism absent from conventional gradient-diffusion models.
the_trick: Split the pressure field into a non-rotational part and a rotational part
  driven by the Coriolis force, then model the rotational pressure–velocity correlation
  as proportional to the turbulent helicity, the turbulent kinetic energy cubed over
  dissipation squared, and the system rotation rate. This connects the otherwise invisible
  Coriolis effect—mediated entirely through pressure—to a closed algebraic expression
  that can be inserted into any RANS energy-transport equation.
counterfactual: Without the helicity-based rotational pressure model, the conventional
  gradient-diffusion closure with eddy viscosity cannot reproduce the observed linear
  growth of the turbulent region width under rotation, predicting only the non-rotating
  diffusive scaling. No single eddy-viscosity constant can capture both rotating and
  non-rotating energy transport simultaneously.
enabling_conditions:
- System rotation aligned with the inhomogeneity axis so that helicity segregation
  along the axis is well-defined
- Low-to-moderate Rossby number regime where rotational effects dominate but the flow
  remains in a near-equilibrium cascade state
- Turbulent helicity is nonzero and spatially segregated (negative on one side, positive
  on the other) relative to the rotation axis
- Access to DNS data at sufficient resolution (512^3) to validate the closure against
  first-principles simulations
problem_structure:
  objects: Turbulent velocity field u', vorticity ω', pressure p decomposed into non-rotational
    p^N and rotational p^Ω parts, turbulent kinetic energy K, dissipation rate ε,
    turbulent helicity H = ⟨u'_i ω'_i⟩, system rotation rate Ω^F, and mean absolute
    vorticity Ω^A.
  unknown: The rotational pressure–velocity correlation ⟨u'_i p^Ω'⟩ as a closed algebraic
    function of K, ε, H, and Ω^F, suitable for insertion into a RANS energy-transport
    equation.
  constraints: The Coriolis force performs no work on the fluid and therefore never
    enters the turbulent kinetic energy budget directly; its influence is mediated
    entirely through the pressure field. The Poisson equation ∇²p^Ω = 2ω_i Ω^F_i governs
    the rotational pressure component. One-dimensional inhomogeneity along z with
    rotation aligned along z.
  objective: Construct a RANS-compatible closure for the rotational energy flux that
    reproduces the observed linear growth d ~ t of the turbulent region width under
    rotation, validated against DNS at moderate Rossby numbers.
  regime: Freely decaying inhomogeneous turbulence at Re = 400 with Rossby numbers
    from infinity (non-rotating) down to 0.176, where neither gradient diffusion nor
    linear inviscid theory is adequate.
  invariants: Total turbulent kinetic energy decays monotonically; helicity segregates
    antisymmetrically about z = 0 under rotation (negative for z > 0, positive for
    z < 0); the ratio K³/ε² provides the turbulent length scale in equilibrium cascade
    conditions.
failed_attempts:
- approach: Conventional gradient-diffusion RANS closure with eddy viscosity for all
    turbulent energy flux terms
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The gradient-diffusion approximation models all energy flux as proportional
    to the local gradient of K, which works for non-rotating inhomogeneous turbulence
    but fundamentally fails under rotation because the energy flux profile departs
    from a simple gradient-diffusion shape and no single eddy-viscosity constant can
    capture both rotating and non-rotating transport.
  span: s:015
- approach: Prior RANS studies focusing on rotation effects in the Reynolds stress
    via nonlinear eddy-viscosity models
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These studies modified the Reynolds stress transport equations but
    left the turbulent energy transport equation untouched, missing the critical insight
    that the Coriolis force's effect on energy transport is mediated entirely through
    the rotational pressure component, which no existing model connected to turbulent
    helicity.
  span: s:004
- approach: Standard eddy-viscosity model with tuned constant (C_ν/σ_K = 0.22) for
    rotating cases
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Even with a tuned constant more than twice the standard value, the
    conventional gradient-diffusion model fails for rotating cases because the underlying
    physics—helicity-driven directional energy transport along the rotation axis—is
    qualitatively different from gradient diffusion, confirming that no single eddy-viscosity
    closure can bridge both regimes.
  span: s:030
operator_interface:
  requires:
  - A decomposable field whose source term splits into a non-rotational part and a
    symmetry-driven part via a linear (Poisson-type) equation
  - A measurable scalar chirality/helicity invariant of the fluctuation field
  - A characteristic timescale ratio (energy-to-dissipation) providing a turbulent
    length scale
  - A symmetry axis (rotation or mean-vorticity direction) along which anomalous transport
    is sought
  produces:
  - A directional flux term proportional to the product of helicity and symmetry-axis
    vector, scaled by the turbulent length-scale ratio
  - A dimensionless diagnostic number (helical Rossby number) quantifying the relative
    importance of the new flux versus conventional gradient diffusion
  conflicts_with:
  - Systems where the fluctuation field has negligible helicity (H ≈ 0), reducing
    the new flux to zero and leaving only conventional diffusion
  - Non-equilibrium regimes where the dissipation rate deviates from the cascade rate,
    invalidating the length-scale ratio K³/ε²
  - Very strong rotation (very low Rossby number) where linear inviscid theory supersedes
    the turbulent-closure approach
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Decompose a coupled field into a symmetry-driven component and a
    residual component via a linear source-splitting equation, then model the cross-correlation
    of fluctuations with the symmetry-driven component as proportional to a chirality
    invariant of the fluctuations times the symmetry-axis vector, scaled by a characteristic
    timescale ratio.

    '
  before_state: 'A fluctuating field in a system with a broken symmetry (e.g., rotation),
    where the energy transport equation contains an unclosed flux term driven by the
    symmetry-induced component of a coupled auxiliary field, and where conventional
    gradient-diffusion closure assumes flux is proportional to the local gradient
    of energy density.

    '
  obstacle: 'The symmetry-breaking force performs no work on the system and therefore
    does not appear in the energy budget equation; its entire effect is mediated through
    a coupled auxiliary field whose source term is proportional to the symmetry parameter.
    Standard closure models that tie all fluxes to gradients of the energy density
    cannot capture this indirect, chirality-dependent transport channel.

    '
  transformation: '(1) Split the auxiliary field''s source into a non-symmetry part
    and a symmetry-driven part via linearity of the governing Poisson-type equation.
    (2) Compute the cross-correlation of fluctuations with the symmetry-driven component
    using a closure proportional to C · (K³/ε²) · H · 2Ω, where K³/ε² is the turbulent
    timescale ratio, H is the scalar helicity (chirality) of the fluctuation field,
    and Ω is the symmetry-axis vector. (3) Replace the bare symmetry vector with the
    absolute vorticity to achieve covariance under frame changes. (4) Define a dimensionless
    ratio (helical Rossby number) comparing the new flux to conventional gradient
    diffusion.

    '
  invariant_exploited: 'The linear superposition of sources in the Poisson-type equation
    for the auxiliary field allows clean separation of the symmetry-driven component;
    the helicity H = ⟨u·ω⟩ is a pseudoscalar invariant of the fluctuation field that
    encodes the handedness of turbulent eddies and determines the group velocity direction
    of symmetry-restoring waves, making it the correct coupling coefficient for directional
    flux along the symmetry axis.

    '
  cost_paid: 'Requires computation of the helicity field H (a third-order moment of
    the fluctuation field) in addition to the standard second-order Reynolds stresses;
    the closure assumes statistical equilibrium between energy cascade rate and dissipation
    rate, which breaks down in strongly non-equilibrium or very-long-time regimes;
    the model constant C_Ω must be calibrated against high-fidelity simulations.

    '
  preconditions:
  - The governing equation for the auxiliary field is linear (or approximately linear)
    in its source terms, enabling additive decomposition
  - The fluctuation field possesses non-zero helicity (broken mirror symmetry at the
    fluctuation level)
  - The system is in a regime where the dissipation rate approximately equals the
    energy cascade rate (moderate Rossby number, not too far from equilibrium)
  - A well-defined symmetry axis exists along which the anomalous flux is sought
  failure_modes:
  - When helicity H → 0 (non-chiral fluctuations), the new flux vanishes and the model
    reverts to conventional gradient diffusion, providing no improvement
  - At very long times or very strong rotation, the dissipation rate ε deviates from
    the cascade rate, corrupting the K³/ε² length-scale estimate and causing overprediction
    of the flux
  - In regimes where the flow is dominated by linear inviscid wave dynamics (very
    low Rossby number), the turbulent-closure framework itself is inapplicable and
    a wave-kinetic description is needed instead
  - If the auxiliary field's governing equation becomes nonlinear (e.g., through strong
    mean-field feedback), the additive source decomposition is no longer exact
sources:
- id: ARXIV-1805.10849
  title: Energy transport due to pressure diffusion enhanced by helicity and system
    rotation in inhomogeneous turbulence
  url: https://arxiv.org/abs/1805.10849
solves:
- P-energy-transport-due-to-pressure-diffusion-enhanced-by-h
uses:
- pressure-velocity-poisson-decomposition
- helicity-flux-coupling
- turbulent-length-scale-ratio
breaks_obstacle:
- coriolis-force-no-work-blindspot
- gradient-diffusion-fails-under-rotation
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 57.64
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-08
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

- **One-Sentence Insight:** In rotating inhomogeneous turbulence, turbulent energy is rapidly transported along the rotation axis through a pressure-diffusion flux proportional to the turbulent helicity $H = \langle u_i' \omega_i' \rangle$ and the system rotation rate $\Omega^\mathrm{F}_i$, a mechanism entirely absent from conventional gradient-diffusion RANS models [s:002][s:017].
- **The Trick:** Decompose the pressure into a non-rotational part $p^\mathrm{N}$ and a rotational part $p^\Omega$, then model the rotational pressure–velocity correlation $\langle u_i' p^{\Omega\prime} \rangle$ as proportional to $C_\Omega\, K^3 / \varepsilon^2 \cdot H \cdot 2\Omega^\mathrm{F}_i$, where $K$ is turbulent kinetic energy, $\varepsilon$ is dissipation rate, and $H$ is turbulent helicity [s:017].
- **Counterfactual:** Without this helicity-based model, the conventional gradient-diffusion approximation with eddy viscosity cannot reproduce the observed linear growth $d \sim t$ of the turbulence region width under rotation, instead predicting only the non-rotating diffusive scaling $d \sim t^{1/2}$ [s:006][s:030].

## 1. What Was the Problem?

Turbulent flows in rotating systems—relevant to geophysics, astrophysics, meteorology, and engineering—exhibit anomalously fast energy transport along the rotation axis compared to non-rotating cases [s:003]. Experiments with oscillating-grid turbulence under system rotation showed that the width $d$ of the turbulent region grows linearly as $d \sim t$, whereas without rotation it grows diffusively as $d \sim t^{1/2}$ [s:005][s:006]. This super-diffusive spreading cannot be captured by standard RANS models that rely on the gradient-diffusion approximation with an eddy viscosity, because the Coriolis force does no work on the fluid and therefore does not appear in the conventional turbulent energy transport equation [s:004][s:006]. The problem is to construct a RANS-compatible model for the energy flux that accounts for this rotation-enhanced transport in inhomogeneous turbulence, validated against direct numerical simulation (DNS) at low-to-moderate Rossby numbers where neither gradient diffusion nor linear inviscid theory is adequate [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The conventional RANS framework models all turbulent energy flux terms—turbulent diffusion, pressure diffusion, and viscous diffusion—via a single gradient-diffusion closure: $\langle u_i' \frac{1}{2} u_j' u_j' \rangle + \langle u_i' p' \rangle = -(\nu^\mathrm{T}/\sigma_K)\, \partial K / \partial x_i$ [s:015]. This works for non-rotating inhomogeneous turbulence like oscillating-grid flows without rotation, where the energy flux is indeed proportional to the local gradient of $K$ [s:005][s:030]. However, under rotation the energy flux is dramatically enhanced and its spatial profile departs fundamentally from a simple gradient-diffusion shape [s:006][s:030]. The bottleneck arises because the Coriolis force performs no work, so it never enters the turbulent energy budget directly; its effect is mediated entirely through the pressure field, specifically the rotational component $p^\Omega$ determined by the Poisson equation $\nabla^2 p^\Omega = 2\omega_i \Omega^\mathrm{F}_i$ [s:013]. Prior RANS studies focused on rotation effects in the Reynolds stress via nonlinear eddy-viscosity models but left the energy transport equation untouched [s:004]. No existing model connected the rotational pressure flux to the turbulent helicity, which is the physical quantity governing inertial-wave group velocity and hence the directional energy transport along the rotation axis [s:008].

## 3. What Solution Worked

The solution builds on the analytical result from Inagaki et al. (2017) using TSDIA theory, which yields a closed model for the rotational pressure–velocity correlation: $\langle u_i' p^{\Omega\prime} \rangle = -C_\Omega\, (K^3/\varepsilon^2)\, H\, 2\Omega^\mathrm{F}_i$ [s:017]. This expression is covariant under changes of reference frame when the system rotation $2\Omega^\mathrm{F}_i$ is replaced by the mean absolute vorticity $\Omega^\mathrm{A}_i = \Omega_i + 2\Omega^\mathrm{F}_i$, extending applicability to helical flows with mean vorticity such as swirling pipes, swirling jets, and supercells [s:018]. The model is validated against DNS of freely decaying inhomogeneous turbulence with and without system rotation, using a $512^3$ pseudo-spectral solver with initial conditions confined around $z=0$ and rotation aligned with the inhomogeneity axis [s:019][s:021]. The DNS confirms that the rotational pressure diffusion term dominates energy transport at the turbulence front for rotating cases, and the proposed model accurately predicts the rotational energy flux at moderate times ($2\Omega^\mathrm{F}t = 2$) [s:028][s:036]. A new dimensionless criterion—the helical Rossby number $\mathrm{Ro}^H = |\varepsilon \nabla_\parallel K / (K H \Omega^\mathrm{A})|$—is introduced to determine when this helicity-driven flux matters relative to gradient diffusion [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Decompose the pressure** into non-rotational $p^\mathrm{N}$ and rotational $p^\Omega$ parts via the Poisson equation $\nabla^2 p = -s_{ij}s_{ij} + \frac{1}{2}\omega_i\omega_i + 2\omega_i\Omega^\mathrm{F}_i$, isolating the Coriolis-driven pressure component [s:013].
2. **Write the RANS energy equation** for the one-dimensional inhomogeneous geometry (inhomogeneity along $z$, rotation along $z$), identifying the rotational pressure diffusion $\Pi^\Omega = \partial/\partial z \langle u_z' p^{\Omega\prime} \rangle$ as the key unclosed term [s:014][s:015].
3. **Apply TSDIA theory** to analytically derive $\langle u_i' p^{\Omega\prime} \rangle = -C_\Omega\, (K^3/\varepsilon^2)\, H\, 2\Omega^\mathrm{F}_i$, where $K^3/\varepsilon^2$ sets the turbulent length scale and $H = \langle u_i'\omega_i'\rangle$ encodes the helical asymmetry of turbulent eddies [s:017].
4. **Run DNS** at $\mathrm{Re}=400$ with rotation rates $\Omega^\mathrm{F} \in \{0, 0.8, 1, 2, 5\}$ (Rossby numbers from $\infty$ to $0.176$), initializing from spatially confined homogeneous isotropic turbulence with $g(z) = \exp[-(z/\sigma)^4]$ weighting [s:019][s:020][s:021].
5. **Verify helicity segregation:** DNS confirms negative helicity at $z>0$ and positive helicity at $z<0$ for rotating runs, consistent with inertial-wave group velocity directed along the rotation axis; non-rotating runs show only decaying helicity with no segregation [s:033].
6. **Validate the model:** Compare DNS-measured rotational pressure flux against the model prediction at $2\Omega^\mathrm{F}t=2$; agreement is good, though accuracy degrades at $2\Omega^\mathrm{F}t=4$ because $\varepsilon$ deviates from the cascade rate in non-equilibrium conditions [s:036].
7. **Generalize via covariance:** Replace $2\Omega^\mathrm{F}_i$ with absolute vorticity $\Omega^\mathrm{A}_i$ and define the helical Rossby number $\mathrm{Ro}^H$ as the ratio of gradient-diffusion flux to helicity-driven flux, providing a practical criterion for when the new model is needed [s:018][s:040].

## 5. Concrete Walkthrough / Core Equation

Consider a toy scenario with uniform values to verify the core model relation and the helical Rossby number definition [d:toy_check]. Suppose at a point in rotating turbulence we have: $K = 2.0$, $\varepsilon = 0.5$, $H = -0.3$, $\Omega^\mathrm{F}_z = 1.0$, $\nabla_\parallel K = -0.4$, and model constant $C_\Omega = 0.1$. The rotational pressure flux is $\langle u_z' p^{\Omega\prime} \rangle = -C_\Omega\, (K^3/\varepsilon^2)\, H\, 2\Omega^\mathrm{F}_z$. Substituting: $K^3/\varepsilon^2 = 8.0/0.25 = 32.0$, so the flux equals $-0.1 \times 32.0 \times (-0.3) \times 2.0 = +1.92$. The positive sign means energy flux is directed along $+z$, consistent with negative helicity at $z>0$ driving energy outward [s:017][s:033]. The helical Rossby number is $\mathrm{Ro}^H = |\varepsilon\,\nabla_\parallel K / (K\,H\,\Omega^\mathrm{A})| = |0.5 \times (-0.4) / (2.0 \times (-0.3) \times 2.0)| = |-0.2 / (-1.2)| = 1/6 \approx 0.167$, indicating the helicity-driven flux dominates over gradient diffusion since $\mathrm{Ro}^H < 1$ [s:040].

```python
# [d:toy_check]
import numpy as np

# Toy parameters
K = 2.0
eps = 0.5
H = -0.3
Omega_F_z = 1.0
grad_K = -0.4
C_omega = 0.1

# Core model: rotational pressure flux
K3_over_eps2 = K**3 / eps**2  # = 32.0
rot_pressure_flux = -C_omega * K3_over_eps2 * H * 2 * Omega_F_z
assert np.isclose(rot_pressure_flux, 1.92), f"Flux = {rot_pressure_flux}, expected 1.92"

# Helical Rossby number
Ro_H = abs(eps * grad_K / (K * H * 2 * Omega_F_z))
assert np.isclose(Ro_H, 1.0/6.0), f"Ro^H = {Ro_H}, expected {1.0/6.0}"

# Verify K^3/eps^2 = 32.0
assert np.isclose(K3_over_eps2, 32.0), f"K^3/eps^2 = {K3_over_eps2}, expected 32.0"

# Verify sign: negative H at z>0 gives positive flux along +z
assert rot_pressure_flux > 0, "Flux should be positive (outward) for negative helicity"
```

## 6. Verification & Where It Breaks

The model is validated against $512^3$ DNS of freely decaying inhomogeneous rotating turbulence across five rotation rates ($\mathrm{Ro}$ from $\infty$ to $0.176$) [s:019][s:020]. At $2\Omega^\mathrm{F}t = 2$, the predicted rotational pressure flux matches DNS data well for runs 08 and 1 [s:036]. However, at $2\Omega^\mathrm{F}t = 4$, the model overestimates the DNS flux especially in the region $1 < |z| < 2$, because the dissipation rate $\varepsilon$ no longer equals the energy cascade rate from large to small scales—the flow is not in a statistically equilibrium state, so $K^3/\varepsilon^2$ misrepresents the turbulent length scale [s:036]. The authors address this by deriving a corrected theoretical expression via Fourier analysis in the homogeneous $x$-$y$ directions, solving the Poisson equation for $p^\Omega$ in spectral space and integrating over wavenumbers to obtain a more accurate flux formula (Eq. 28) [s:037][s:038]. The conventional gradient-diffusion model fails for rotating cases even with a tuned constant ($C_\nu/\sigma_K = 0.22$, more than twice the standard value $0.09$), confirming that no single eddy-viscosity closure can capture both rotating and non-rotating energy transport [s:030]. The helical Rossby number $\mathrm{Ro}^H$ provides a practical diagnostic: when $\mathrm{Ro}^H \ll 1$, the helicity-driven flux dominates and the new model is essential; when $\mathrm{Ro}^H \gg 1$ or $H \approx 0$ (non-helical turbulence), conventional gradient diffusion suffices [s:040][s:042].
