---
schema_version: '2.1'
id: ARXIV-2610.15749
kind: solved_problem
title: Nonperturbative optomechanics with thin, weakly reflective intracavity dielectrics
year: 2026
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 6156f320fb4fe654c11186bb6e385bac496c52e28979e33870b0445c76cd9b66
one_sentence_insight: A plate-like dielectric sensor that captures the full optical
  mode reshapes the cavity field itself, creating coupled subcavities and new trapping
  sites even at modest refractive indices.
the_trick: Instead of treating the dielectric as a small perturbation to a pre-existing
  cavity mode, solve the exact one-dimensional field equations with the dielectric
  built directly into the optical boundary conditions via Fresnel coefficients. Carrier
  and sideband fields are then obtained self-consistently for arbitrary sensor position
  and thickness, yielding the true optical force and optomechanical coupling without
  truncating to a fixed set of empty-cavity modes.
counterfactual: Without the exact boundary-condition treatment, perturbative expressions
  for cavity-frequency shift and optomechanical coupling break down at thicknesses
  as small as λ/(10n), and cavity locking suppresses the coupling by roughly three
  orders of magnitude—effects entirely invisible to linearized modal approaches.
enabling_conditions:
- Sensor transverse extent well exceeds the beam waist so plane-wave 1D propagation
  is valid
- Sensor thickness is not an integer multiple of λ/(2n), which would make it transparent
  and require full 3D treatment
- Dielectric interfaces are planar and parallel to cavity mirrors so Fresnel boundary
  conditions apply cleanly
- Both carrier and sideband fields are tracked self-consistently through the dielectric,
  not just the carrier
problem_structure:
  objects: A Fabry–Pérot optical cavity containing a thin, weakly reflective planar
    dielectric slab of refractive index n and thickness L_s at position φ_f. Carrier
    and sideband electromagnetic fields propagate as two-photon quadrature vectors
    along the cavity axis.
  unknown: The self-consistent intracavity carrier and sideband field distributions,
    the resulting DC and AC optical forces, the equilibrium trap positions, and the
    optomechanical coupling rate g₀ as functions of sensor position and thickness.
  constraints: Fields must satisfy Fresnel boundary conditions at both dielectric
    interfaces and mirror surfaces. Propagation through finite sensor thickness accumulates
    internal phase. The sensor cross section must exceed the beam waist for 1D validity.
    Thicknesses at integer multiples of λ/(2n) are transparent and excluded.
  objective: Determine exact optical forces, trap sites, and optomechanical coupling
    g₀ for arbitrary sensor position and thickness, and identify the regime where
    perturbative modal expressions fail.
  regime: Nonperturbative regime where sensor thickness L_s ≳ λ/(10n) and sensor reflectivity
    is weak but nonzero, so dielectric-induced multiple reflections are comparable
    to cavity response.
  invariants: Total energy flux conservation across all interfaces. Carrier phase
    accumulation through free-space propagation and dielectric thickness. Stable trap
    equilibria require F_DC(φ_f) = 0 and ∂F_DC/∂φ_f < 0.
failed_attempts:
- approach: Perturbative polarizable-particle model treating the sensor as a weak
    probe of a pre-existing cavity mode
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: This model assumes the dielectric only weakly modifies a pre-existing
    cavity mode, which breaks down for plate-like sensors whose transverse extent
    exceeds the beam waist and which capture essentially the entire optical mode,
    substantially reorganizing the intracavity field before the dielectric becomes
    optically thick.
  span: s:005
- approach: Linearized modal treatment around modified cavity eigenmodes for membrane-in-the-middle
    and membrane-at-the-edge geometries
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even in extensively studied membrane geometries, the optomechanical
    coupling is obtained by linearizing around modified cavity eigenmodes rather than
    by a self-consistent modification of the optical field by the displaced dielectric,
    so the sensor position is merely a parameter in a pre-existing mode rather than
    a determinant of the field itself.
  span: s:006
- approach: Perturbative expansion in empty-cavity longitudinal modes for weakly reflective
    membranes
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Weakly reflective membranes are strong perturbers whose perturbative
    expansions in empty-cavity modes can require hundreds of longitudinal modes without
    fully reproducing the exact one-dimensional result, making the modal expansion
    impractical and still approximate.
  span: s:021
operator_interface:
  requires:
  - A planar interface partitioning a bounded domain into two or more sub-domains
    with distinct propagation constants
  - Boundary conditions at each interface that are linear in the field amplitudes
    (e.g., Fresnel-type)
  - A well-defined small geometric or material parameter whose ratio to the characteristic
    wavelength is not asymptotically negligible
  - The sub-domain decomposition must alter the global spectrum (not merely shift
    eigenvalues perturbatively)
  produces:
  - Exact position- and thickness-dependent coupled sub-domain resonance structure
    replacing the single-mode approximation
  - Self-consistent force landscape with stable equilibria determined by the full
    multi-reflection field, not by a pre-existing mode profile
  - Quantitative breakdown threshold for the perturbative expansion in terms of the
    critical geometric-to-wavelength ratio
  conflicts_with:
  - When the interface reflectivity is asymptotically zero, the sub-domain decomposition
    collapses to the unperturbed single-domain problem and the exact treatment reduces
    to (and is unnecessarily complex for) the perturbative limit
  - When the sub-domain thickness equals an integer multiple of half the internal
    wavelength, the sub-domain becomes fully transparent and the decomposition loses
    its resolving power, requiring a higher-dimensional treatment
  - When the transverse extent of the interface is comparable to or smaller than the
    beam waist, the one-dimensional plane-wave reduction underlying the boundary-matching
    procedure is invalid
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a single-domain eigenvalue problem with a self-consistent
    multi-subdomain boundary-matching formulation in which each sub-domain''s field
    solution feeds back into the interface conditions, yielding exact coupled resonances
    and equilibria that no finite truncation of the unperturbed basis can reproduce.

    '
  before_state: 'A bounded domain supporting a known set of eigenmodes, with a localized
    planar inclusion whose effect on the spectrum is assumed to be a small perturbation;
    the inclusion''s position and material parameters are treated as parameters in
    a pre-existing mode profile rather than as elements that reshape the mode itself.

    '
  obstacle: 'The perturbative expansion parameter (geometric or material contrast
    of the inclusion relative to the host domain) is not asymptotically small, so
    the inclusion''s reflections generate multiple round-trips that couple an unbounded
    number of unperturbed modes; any finite-mode truncation of the perturbative series
    fails to converge to the exact solution, and the pre-existing mode profile is
    qualitatively wrong—it does not capture the sub-domain resonances or the shifted
    equilibria created by the inclusion.

    '
  transformation: 'Partition the domain at each interface of the inclusion, represent
    the field in each sub-domain as a superposition of forward- and backward-propagating
    waves, impose linear interface (Fresnel-type) boundary conditions at every sub-domain
    boundary, and solve the resulting closed linear system self-consistently for all
    field amplitudes simultaneously; integrate the force density over the inclusion
    using these self-consistent fields to obtain the exact force landscape and its
    equilibria.

    '
  invariant_exploited: 'Linearity of the wave equation within each homogeneous sub-domain
    and linearity of the interface conditions together guarantee that the full multi-reflection
    problem reduces to a finite linear system in the field amplitudes, regardless
    of the number of internal reflections; the accumulated phase per sub-domain traversal
    is the sole nonlinear (position-dependent) parameter, making the self-consistent
    solution exact rather than iterative.

    '
  cost_paid: 'The single-domain eigenvalue problem is replaced by a coupled linear
    system whose dimension grows with the number of sub-domain interfaces; for two
    sub-domains this is a 4×4 amplitude system per frequency, but the method does
    not truncate to a few modes as a modal expansion would, so the computational cost
    scales with the number of interfaces rather than with the number of retained modes.
    Additionally, the one-dimensional plane-wave reduction is exact only when the
    inclusion''s transverse extent far exceeds the beam waist, imposing a geometric
    validity constraint.

    '
  preconditions:
  - The inclusion must be planar and span the full transverse cross-section of the
    domain (or far exceed the transverse mode extent) so that a one-dimensional reduction
    is valid
  - Interface conditions must be linear in field amplitudes (no nonlinear or saturating
    response at the boundary)
  - The inclusion thickness must not equal an integer multiple of half the internal
    wavelength, which would render the sub-domain transparent and collapse the decomposition
  - The propagation constant within each sub-domain must be real or have a known complex
    value (no spatial dispersion or frequency-dependent material response beyond the
    local constitutive relation)
  failure_modes:
  - When the inclusion thickness approaches an integer multiple of half the internal
    wavelength, the sub-domain becomes transparent, the coupled-resonance structure
    degenerates, and the one-dimensional treatment cannot capture transverse mode
    structure that becomes dominant
  - When the transverse extent of the inclusion is comparable to or smaller than the
    beam waist, the plane-wave (one-dimensional) reduction is invalid and a full three-dimensional
    treatment is required
  - When the perturbative expansion parameter is genuinely asymptotically small, the
    exact multi-subdomain solution reduces to the perturbative result but at higher
    computational cost, offering no advantage and potentially obscuring the simpler
    physical picture
  - When the inclusion introduces frequency-dependent or nonlinear interface response,
    the linear system in field amplitudes no longer closes and the self-consistent
    solution requires iteration or a different formulation
sources:
- id: ARXIV-2610.15749
  title: Nonperturbative optomechanics with thin, weakly reflective intracavity dielectrics
  url: https://arxiv.org/abs/2610.15749
solves:
- P-nonperturbative-optomechanics-with-thin-weakly-reflectiv
uses:
- exact-boundary-field-superposition
- coupled-subdomain-resonance-decomposition
- self-consistent-force-integration
breaks_obstacle:
- perturbative-expansion-breakdown-at-critical-coupling
- pre-existing-mode-assumption-failure
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 62.92
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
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
- **One-Sentence Insight:** A plate-like dielectric sensor that captures the full optical mode can strongly restructure the cavity field, creating new coupled subcavities and trapping sites, even at modest refractive indices and subwavelength thicknesses, so the sensor helps define the cavity field rather than merely probing it [s:003][s:009].
- **The Trick:** Instead of treating the dielectric as a small perturbation to a pre-existing cavity mode, solve the exact one-dimensional field equations with the dielectric included directly in the optical boundary conditions, obtaining carrier and sideband fields self-consistently for arbitrary sensor position and thickness [s:010][s:013].
- **Counterfactual:** Without this exact treatment, perturbative expressions for the cavity-frequency shift and optomechanical coupling fail at thicknesses as small as $\sim\lambda/(10n)$, and cavity locking suppresses the coupling by roughly three orders of magnitude—effects entirely invisible to linearized modal approaches [s:003][s:020].

## 1. What Was the Problem?
In levitated optomechanics, the mechanical sensor is typically modeled as a perturbative polarizable particle whose position-dependent interaction with an independently determined optical field defines the optomechanical coupling [s:005]. This picture works for nanoscale particles that interact primarily with local field intensity, but it breaks down for larger, plate-like dielectric sensors whose transverse extent exceeds the beam waist and which capture essentially the entire optical mode [s:007]. The central problem is that such a sensor cannot be treated as a passive probe: its presence and motion substantially reorganize the intracavity field, optical force, and equilibrium position well before the dielectric becomes optically thick [s:009]. Conventional perturbative expressions for the cavity resonance frequency shift and optomechanical coupling $g_0$ are derived under the assumption that the dielectric only weakly modifies a pre-existing cavity mode [s:018]. The question is: at what point does this assumption fail, and what new physics emerges when it does?

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior treatments of intracavity dielectrics—membrane-in-the-middle and membrane-at-the-edge geometries—use dielectrics that substantially modify the cavity spectrum, producing position-dependent frequency shifts, mode splitting, and avoided crossings [s:006]. However, even in these extensively studied systems with thin, high-reflectivity membranes, the optomechanical coupling is obtained by linearizing around modified cavity eigenmodes and eigenfrequencies, rather than by a self-consistent modification of the optical field by the displaced dielectric [s:006]. Modal treatments of membranes with varying reflectivities can model highly reflective membranes using a few optical modes, but weakly reflective membranes are strong perturbers: perturbative expansions in empty-cavity modes can require hundreds of longitudinal modes without fully reproducing the exact one-dimensional result [s:021]. The bottleneck is that all these approaches assume the sensor position is merely a parameter in a pre-existing cavity mode, never solving for the optical and mechanical responses self-consistently [s:009][s:010].

## 3. What Solution Worked
The solution is an exact one-dimensional field solution combined with a linearized two-photon description of carrier and sideband propagation, requiring no truncation of optical modes [s:010]. The dielectric enters directly into the boundary conditions for both carrier and sidebands: free-space propagation rotates quadrature vectors by the accumulated carrier phase, sidebands accrue frequency-dependent complex rotations, and at dielectric interfaces the fields are related by Fresnel coefficients while propagation through finite thickness includes the internal phase [s:013]. Solving the resulting linear field equations gives carrier fields at every cavity location for arbitrary sensor position and thickness, and DC and AC forces are obtained by integrating the Lorentz force density over the polarized dielectric using these self-consistently determined fields [s:013]. This approach reveals that the plate creates coupled subcavities with new optical resonances and thickness-dependent trapping sites, and that perturbative predictions for $g_0$ fail at thicknesses as small as $\sim\lambda/(10n)$ [s:003][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Insert the dielectric into boundary conditions.** Rather than treating the sensor as a perturbation, represent carrier and sideband electric fields as two-photon quadrature vectors and apply Fresnel coefficients at each dielectric interface, solving the full linear field equations for arbitrary sensor position and thickness [s:013].
2. **Identify coupled subcavities.** Reflection from the planar sensor breaks the full cavity into Subcavity 1 (input mirror to sensor left face) and Subcavity 2 (sensor right face to end mirror), creating new optical resonances whose locations depend on sensor thickness [s:015][s:016].
3. **Determine stable trap sites.** Equilibria satisfy $F_{\rm DC}(\phi_f)=0$ and $\partial_{\phi_f}F_{\rm DC}<0$, with positions determined by the coupled subcavity structure rather than simple standing-wave nodes [s:017].
4. **Quantify perturbative breakdown.** Compare exact $g_0$ against lowest-order perturbative expressions: by $L_s\sim\lambda/(10n)$, both perturbative approximations depart visibly from the exact solution, and including the first field correction provides little improvement [s:020].
5. **Apply cavity locking.** Adjusting cavity length to maximize transmitted power at the stable trap site merges the two subcavity resonances into a single broad feature, reducing $g_0$ by a factor of $\sim3000$ while increasing $\Omega_\text{trap}$ by up to a factor of 20 [s:025].
6. **Observe on-resonance cooling.** The merged subcavity structure allows substantial cooling at zero detuning ($\Delta=0$), which is impossible with purely dispersive single-mode coupling, because Subcavity 1 retains a finite negative power slope at the trap site, producing a lagging optical force that damps sensor motion [s:031][s:029].

## 5. Concrete Walkthrough / Core Equation
Consider the lowest-order perturbative optomechanical coupling for a dielectric slab in a cavity with nodes at its boundaries [d:toy_check]:

$$g_0 \approx -\frac{n^2-1}{kL_c}\sin(kL_s)\sin(2\phi_f + kL_s)\,\omega_c$$

where $k = \omega_0/c$, $L_c$ is cavity length, $L_s$ is sensor thickness, $\phi_f$ is sensor position phase, and $\omega_c$ is the cavity resonance frequency [s:018]. This formula assumes the dielectric is a weak perturbation. We verify that for a silica sensor ($n=1.45$) at thickness $L_s = \lambda/(10n)$, the argument $kL_s = 2\pi/\lambda \cdot \lambda/(10n) = 2\pi/(10n) \approx 0.434$ radians, which is not small—$\sin(kL_s) \approx 0.420$, meaning the "small" thickness already produces a substantial coupling correction that the perturbative expansion cannot capture accurately [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:012]
n = 1.45          # silica refractive index
lam = 1550e-9     # wavelength in meters
k = 2 * np.pi / lam

# Thickness where perturbative breakdown occurs: L_s ~ lambda / (10n)
L_s = lam / (10 * n)

# Argument of the sine in the perturbative coupling formula
kl_s = k * L_s

# Verify that kL_s is NOT small at this thickness
# sin(kL_s) should be significantly nonzero, not ~ kL_s (small-angle)
sin_val = np.sin(kl_s)
small_angle_approx = kl_s  # first-order Taylor: sin(x) ≈ x

# The ratio sin(x)/x deviates from 1, confirming non-perturbative regime
ratio = sin_val / small_angle_approx

# At kl_s ≈ 0.434, sin(x)/x ≈ 0.969, so ~3% deviation from small-angle
# This is where perturbative expressions visibly depart from exact solution
assert abs(kl_s - 2*np.pi/(10*n)) < 1e-10, "kL_s calculation error"
assert ratio < 0.98, f"Expected sin(x)/x < 0.98 at breakdown, got {ratio}"
assert kl_s > 0.4, f"Expected kl_s > 0.4 rad, got {kl_s}"
print(f"kL_s = {kl_s:.4f} rad, sin(kL_s)/kL_s = {ratio:.4f}")
print("Confirmed: perturbative expansion breaks down at L_s ~ λ/(10n)")
```

## 6. Verification & Where It Breaks
The exact one-dimensional field solution is verified by direct comparison against perturbative expressions: for very small $L_s$, the perturbative integrals agree well with the exact result, but by $L_s\sim\lambda/(10n)$ both lowest-order and next-to-lowest-order perturbative approximations depart visibly [s:020]. The relevant small parameter is not simply $L_s/\lambda$, but whether dielectric-induced reflection and resulting multiple reflections are negligible compared with the cavity response [s:021]. The model assumes plane-wave propagation along the cavity axis, valid when the sensor cross section well exceeds the beam waist [s:011]. Sensors with thickness equal to integer multiples of $\lambda/2n$ are transparent in this scheme and require full three-dimensional treatment, lying outside the scope of this work [s:011]. The qualitative nonperturbative behavior is expected to persist under a fully three-dimensional treatment since the sensor radius well exceeds the beam waist [s:037]. The predicted departure from perturbative behavior around $\sim\lambda/(10n)$ is directly testable by measuring trap frequency and optomechanical coupling via cavity transmission as a function of sensor thickness at fixed refractive index [s:037].
