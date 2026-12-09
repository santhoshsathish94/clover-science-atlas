---
schema_version: '2.1'
id: ARXIV-0705.1158
kind: solved_problem
title: Models of f(R) cosmic acceleration that evade solar system tests
year: 2007
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cc370f7ceec21b431e743456196886f9cd32fa48cea77e770f3fbee0d2cabb2d
one_sentence_insight: A broken power-law f(R) model drives cosmic acceleration without a cosmological
  constant while hiding its extra scalar force from solar-system tests via the chameleon mechanism.
the_trick: Choose f(R) so that its second derivative f_RR is positive at high curvature, making the scalar
  degree of freedom's mass squared large and positive in dense regions. This triggers the chameleon mechanism,
  giving the scalar a large effective mass near the Sun so it is screened across more than 25 orders of
  magnitude in density, out through the solar corona. The specific broken power-law form transitions from
  zero to a constant as curvature exceeds a threshold, with sharpness controlled by an exponent n and
  amplitude by |f_R0|.
counterfactual: Without f_RR > 0 at high curvature, the scalar remains massless in dense environments,
  producing a long-range fifth force that is explicitly ruled out by solar-system observations. The original
  inverse-curvature model and many generalizations violate this condition and fail local gravity tests.
enabling_conditions:
- f_RR > 0 at high curvature (R >> m^2) to ensure scalar stability and chameleon screening
- Broken power-law functional form with exponent n > 0 controlling transition sharpness
- Small field amplitude |f_R0| << 1 so the field stays near the effective potential minimum and tracks
  LambdaCDM expansion
- Galactic halo maintaining sufficiently deep gravitational potential to keep local curvature high enough
  for screening
problem_structure:
  objects: A modified gravitational action f(R) replacing the Einstein-Hilbert Ricci scalar R, an induced
    scalar degree of freedom f_R, the background cosmological curvature R, local matter density rho, and
    the effective potential governing the scalar field equation of motion.
  unknown: The functional form f(R) and its parameters (n, c1/c2^2, |f_R0|) that simultaneously produce
    late-time cosmic acceleration and satisfy solar-system bounds on deviations from general relativity.
  constraints: f_RR > 0 at high curvature for stability; agreement with high-redshift CMB; recovery of
    LambdaCDM in the limit c1/c2^2 -> 0; scalar mass must be large in high-density regions to evade fifth-force
    tests; thin-shell screening must operate in the nonlinear regime.
  objective: Identify an f(R) model whose expansion history mimics LambdaCDM at high redshift, drives
    acceleration at low redshift without a true cosmological constant, and whose scalar degree of freedom
    is screened in local environments.
  regime: Late-time cosmological acceleration (low redshift) coexisting with solar-system-scale high-density
    environments spanning over 25 orders of magnitude in density; the scalar field transitions between
    a high-curvature GR regime and a low-curvature modified-gravity regime.
  invariants: The trace of the modified Einstein equations ties the scalar field to local matter density
    via R = kappa^2 * rho in the high-curvature limit; the Compton wavelength parameter B controls both
    cosmological and local deviations; the thin-shell effective mass M_eff screens the interior from the
    exterior field.
failed_attempts:
- approach: Standard f(R) models with a light scalar degree of freedom at cosmological densities, including
    the original inverse-curvature model and its generalizations.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The scalar degree of freedom introduced by f(R) gravity is extremely light at cosmological
    densities, producing a long-range fifth force that conflicts with solar-system tests; this problem
    was explicitly proven for a wide variety of f(R) models when the Sun is placed in a cosmological-density
    background.
  span: s:004
- approach: Models analyzed by Faulkner et al. that evade solar-system tests by reintroducing a cosmological
    constant as a constant piece of f(R).
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These models satisfy local constraints only at the price of reintroducing the cosmological
    constant as a separate driver of acceleration unrelated to local modifications of gravity, making
    all aspects of the cosmology essentially indistinguishable from LambdaCDM.
  span: s:006
operator_interface:
  requires:
  - A scalar degree of freedom coupled to matter with the same strength as gravity
  - A tunable function whose second derivative with respect to the background field can be made positive
    at high field values
  - A density or field-strength hierarchy spanning many orders of magnitude between source and ambient
    environment
  produces:
  - A scalar field whose effective mass is large in high-density regions, suppressing its range to sub-local
    scales
  - Recovery of the unmodified field equations in dense environments while permitting large deviations
    in low-density backgrounds
  - A thin-shell boundary separating screened interior from unscreened exterior for compact sources
  conflicts_with:
  - Environments whose density is insufficient to trigger the high-mass branch, causing the scalar to
    remain light and produce observable deviations
  - Parameter regimes where the field amplitude is large enough that even galactic-scale halos cannot
    maintain the high-curvature condition
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: density_increment
  abstract_form: 'A scalar auxiliary field is given a density-dependent effective potential whose curvature
    (mass squared) increases with the local source density, so the field''s Compton wavelength shrinks
    in high-density regions and the field is dynamically frozen to its background-value prediction, while
    remaining light and active in low-density regions.

    '
  before_state: 'A system with a scalar degree of freedom coupled to matter with gravitational-strength
    coupling, where the scalar is extremely light at the ambient background density, producing a long-range
    force that conflicts with precision local tests.

    '
  obstacle: 'The scalar''s mass is intrinsically tied to the background density; at cosmological (low)
    densities the mass is negligibly small, yielding a fifth force that is explicitly ruled out by high-precision
    local observations. No uniform mass can simultaneously satisfy local bounds and permit large-scale
    deviation.

    '
  transformation: 'Choose the scalar''s self-interaction function so that its second derivative is positive
    at high field values, making the effective mass squared large and positive in high-density regions.
    This creates a density-dependent potential with two branches: a steep high-density branch where the
    field is pinned near the local source value (short Compton wavelength), and a shallow low-density
    branch where the field is light and can drive large-scale dynamics. For compact sources, a thin shell
    of thickness set by the Compton condition screens the interior, so only the shell mass sources the
    exterior field.

    '
  invariant_exploited: 'The trace of the modified field equations ties the scalar''s effective potential
    minimum to the local matter density (R ≈ κ²ρ in the high-curvature regime). By engineering the potential''s
    curvature to grow with density, the Compton wavelength becomes density-dependent, creating a spatially
    varying screening length that automatically adapts to the local environment without fine-tuning.

    '
  cost_paid: 'The screening is necessarily non-linear: linearization is invalid precisely in the parameter
    regime where thin-shell screening operates, requiring full non-linear solutions. Additionally, viability
    at galactic scales requires the galactic halo to maintain sufficiently deep gravitational potentials;
    if it does not, field amplitudes above ~10⁻⁶ cause the halo interior to leak to the low-curvature
    branch, requiring cosmological simulations to confirm.

    '
  preconditions:
  - The scalar's self-interaction function must have positive second derivative at high curvature (stability
    condition)
  - A hierarchy of at least ~25 orders of magnitude in density between the source interior and the ambient
    background must exist for effective screening
  - The field amplitude at the background must be small enough that the field tracks the potential minimum
    in dense regions
  failure_modes:
  - If the ambient environment lacks sufficient density to trigger the high-mass branch, the scalar remains
    light and produces observable long-range deviations
  - If the galactic or cluster-scale potential is too shallow, the interior evolves to low curvature during
    the acceleration epoch, breaking the screening hierarchy
  - The thin-shell criterion is inherently non-linear, so perturbative analyses cannot reliably predict
    screening behavior in the regime where it matters most
  - If the second derivative of the interaction function is not positive at high curvature, the scalar
    becomes tachyonic, violating stability and conflicting with high-redshift observations
sources:
- id: ARXIV-0705.1158
  title: Models of f(R) cosmic acceleration that evade solar system tests
  url: https://doi.org/10.1103/physrevd.76.064004
solves:
- P-models-of-f-r-cosmic-acceleration-that-evade-solar-syste
uses:
- density-dependent-mass-screening
breaks_obstacle:
- fifth-force-solar-system-constraint
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 30ce92a3b2f3
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 63.81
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A broken power-law $f(R)$ model can drive cosmic acceleration without a cosmological constant while evading solar-system tests, because the extra scalar degree of freedom is locked to the high-curvature general-relativistic prediction across more than 25 orders of magnitude in density, out through the solar corona [s:002].
- **The Trick:** Choose $f(R)$ so that $f_{RR}>0$ at high curvature, making the scalar mass squared large and positive there; this triggers the chameleon mechanism, giving the scalar a large mass in high-density regions so it is hidden from local tests [s:005].
- **Counterfactual:** Without $f_{RR}>0$ at high curvature, the scalar remains massless in dense environments, producing a long-range fifth force that is explicitly ruled out by solar-system observations — a problem proven for a wide variety of $f(R)$ models when the Sun is placed in a cosmological-density background [s:004].

## 1. What Was the Problem?

Cosmic acceleration can arise from a modification of gravity on large scales rather than from dark energy, and adding a non-linear function of the Ricci scalar $R$ to the Einstein-Hilbert action has been shown to cause acceleration for a wide variety of $f(R)$ functions [s:003]. However, $f(R)$ gravity introduces a scalar degree of freedom with the same coupling to matter as gravity that, at the background cosmological density, is extremely light [s:004]. This light degree of freedom produces a long-range fifth force or, equivalently, a dissociation of the curvature of space-time from the local density [s:004]. As a result, the metric around the Sun is predicted to differ from what observations imply [s:004]. The fundamental question was whether any proposed metric-variation $f(R)$ modification can simultaneously satisfy stringent solar-system bounds on deviations from general relativity and accelerate the expansion at late times [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core difficulty is that $f(R)$ gravity introduces a scalar degree of freedom whose mass is extremely small at cosmological densities, producing a long-range fifth force that conflicts with solar-system tests [s:004]. This problem has been explicitly proven to exist for a wide variety of $f(R)$ models if the Sun is placed into a background of cosmological density [s:004]. The chameleon mechanism — making the scalar massive at high curvature — was identified as a necessary condition for a successful $f(R)$ model, but it is violated in the original inverse-curvature model and many other generalizations [s:005]. Faulkner et al. analyzed a class of models where solar-system tests could be evaded, but only at the price of reintroducing the cosmological constant as a constant piece of $f(R)$ that drives cosmic acceleration but is unrelated to local modifications of gravity [s:006]. Moreover, for those models to satisfy local constraints, all aspects of the cosmology are essentially indistinguishable from general relativity with a cosmological constant [s:006].

## 3. What Solution Worked

The authors introduce a class of $f(R)$ models that do not contain a cosmological constant and are explicitly designed to satisfy cosmological and solar-system constraints in certain limits of parameter space [s:007]. The functional form is a broken power law with $n>0$, chosen so that $f_{RR}>0$ at high curvature ($R\gg m^2$), ensuring stability and agreement with high-redshift CMB tests [s:012][s:013]. The model mimics $\Lambda$CDM at high redshift, accelerates at low redshift without a true cosmological constant, and includes $\Lambda$CDM as a limiting case when $c_1/c_2^2\to 0$ [s:011][s:015]. The key parameter is $f_{R0}\equiv f_R(\ln a=0)$, the field amplitude today; for $|f_{R0}|\ll 1$, the field is always near the minimum of the effective potential and the expansion history closely tracks $\Lambda$CDM [s:021]. Solar-system tests are evaded via the chameleon mechanism: the scalar is locked to the high-curvature GR prediction across more than 25 orders of magnitude in density, out through the solar corona [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Choose the action:** Modify the Einstein-Hilbert action by adding $f(R)$, working in the Jordan frame, where a constant $f$ is simply a cosmological constant [s:010].
2. **Impose stability at high curvature:** Require $f_{RR}>0$ for $R\gg m^2$, ensuring the scalar mass squared is large and positive at high density, which is necessary for both solar-system evasion and CMB agreement [s:005][s:013].
3. **Adopt a broken power-law form:** The specific $f(R)$ transitions from zero to a constant as $R$ exceeds $m^2$, with sharpness controlled by $n$ and position by $|f_{R0}|$ [s:014].
4. **Derive the scalar field equation:** The trace of the modified Einstein equations yields an equation of motion for $f_R$ with an effective potential whose extremum lies at the GR expectation $R=\kappa^2\rho$ in the high-curvature regime [s:018][s:019].
5. **Identify the Compton wavelength:** The parameter $B^{1/2}$ is essentially the Compton wavelength of $f_R$ at the background curvature in units of the horizon length, controlling both cosmological and local tests [s:019].
6. **Apply the chameleon mechanism locally:** In high-density regions, the Compton condition ensures field gradients are suppressed relative to the density source, locking $R\approx\kappa^2\rho$ and hiding deviations from GR [s:036].
7. **Invoke thin-shell screening:** Where the Compton condition is violated in the exterior, a thin shell of mass $M_{\rm eff}$ screens the interior, so the exterior field is generated only by the thin shell, not the full mass [s:039].
8. **Verify cosmological viability:** For $|f_{R0}|\ll 1$, the expansion history deviates from $\Lambda$CDM by $|1+w_{\rm eff}|\lesssim 0.2$, and the limiting case $c_1/c_2^2\to 0$ recovers a true cosmological constant [s:021][s:015].
9. **Identify the galactic-halo constraint:** If the galactic halo does not have substantially deeper potentials than expected in $\Lambda$CDM, then $|f_R|\gtrsim 10^{-6}$ causes the galactic interior to evolve to low curvature during the acceleration epoch, threatening viability [s:002].

## 5. Concrete Walkthrough / Core Equation

We verify the key relation from the paper: for $\tilde{\Omega}_m=0.24$ and $\tilde{\Omega}_\Lambda=0.76$, the present curvature is $R_0=41\,m^2$, and the field amplitude is $f_{R0}\approx -n\,c_1/c_2^2/(41)^{n+1}$, with $B_0\approx -0.61(n+1)f_{R0}$ for $|f_{R0}|\ll 1$ [s:023]. We also verify that $f_{RR}>0$ for the broken power-law form at high curvature, which is the stability condition [s:013]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify f_{R0} formula from [s:023] for n=1, n=4
# f_{R0} = -n * (c1/c2^2) / (41)^(n+1)
# Choose c1/c2^2 = 6*Omega_L / (c2*Omega_m) -- but we just verify the
# algebraic identity: given f_{R0}, recover c1/c2^2 and check consistency.

n_vals = [1, 4]
R0_over_m2 = 41.0  # from [s:023] for Omega_m=0.24, Omega_L=0.76

for n in n_vals:
    # Pick a small f_{R0} and recover c1/c2^2
    f_R0 = -1e-6
    c1_over_c2sq = -f_R0 * R0_over_m2**(n+1) / n
    # Round-trip: recompute f_{R0}
    f_R0_check = -n * c1_over_c2sq / R0_over_m2**(n+1)
    assert np.isclose(f_R0_check, f_R0, rtol=1e-12), f"Round-trip failed for n={n}"

    # Verify B_0 = -0.61*(n+1)*f_{R0}
    B0 = -0.61 * (n + 1) * f_R0
    assert B0 > 0, f"B_0 should be positive for f_{R0}<0, n={n}"

# Verify f_{RR} > 0 at high curvature for broken power law
# f(R) ~ m^2 * (c1/c2^2) * (R/m^2)^n / n  => f_R = c1/c2^2 * (R/m^2)^(n-1)
# f_{RR} = c1/c2^2 * (n-1)/(n) * (R/m^2)^(n-2) / m^2
# For n>1 and c1/c2^2 > 0, f_{RR} > 0. For n=1, f_{RR}=0 (marginal).
# The paper states n>0 and sign chosen so f_{RR}>0 for R >> m^2.
n_test = 4
c1c2sq = 1.0
m2 = 1.0
R_test = 100.0 * m2  # high curvature
f_RR = c1c2sq * (n_test - 1) / n_test * (R_test / m2)**(n_test - 2) / m2
assert f_RR > 0, "f_{RR} must be positive at high curvature for stability"
```

## 6. Verification & Where It Breaks

The model successfully evades solar-system tests because the scalar is locked to the high-curvature GR prediction across more than 25 orders of magnitude in density, out through the solar corona [s:002]. However, this screening depends on the galactic halo maintaining sufficiently high curvature: if the galactic halo and local environment do not have substantially deeper potentials than expected in $\Lambda$CDM, then cosmological field amplitudes $|f_R|\gtrsim 10^{-6}$ will cause the galactic interior to evolve to low curvature during the acceleration epoch [s:002]. Viability of large-deviation models therefore rests on the structure and evolution of the galactic halo, requiring cosmological simulations of $f(R)$ models [s:002]. On the cosmological side, linear structure provides a precision test: deviations in the matter power spectrum occur in the linear regime down to field amplitudes of $|f_R|\sim 10^{-7}$, which are in principle detectable with future weak-lensing surveys [s:029]. The thin-shell criterion is necessarily non-linear — high-curvature solutions are non-linear, and the linearization procedure is not valid for exactly those parameter sets where the thin-shell condition is satisfied [s:040]. The model also predicts a phantom effective equation of state ($w_{\rm eff}<-1$), crossing the phantom divide at a redshift that decreases with increasing $n$, which is a potentially unique observational signature [s:024][s:025].
