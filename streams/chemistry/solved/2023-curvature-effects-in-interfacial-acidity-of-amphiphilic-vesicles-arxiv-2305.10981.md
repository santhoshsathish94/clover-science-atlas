---
schema_version: '2.1'
id: ARXIV-2305.10981
kind: solved_problem
title: Curvature effects in interfacial acidity of amphiphilic vesicles
year: 2023
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: b76ab95b9f18692a5ba446d59431ed8b38490ac275238c82cfe9d12c292b1692
one_sentence_insight: Membrane curvature shifts local pH at amphiphilic vesicle surfaces
  because surface charge-regulation equilibria couple self-consistently to the electrostatic
  potential, and this coupling depends on vesicle radius, salt concentration, and
  adsorption parameters.
the_trick: Couple a Frumkin-Fowler-Guggenheim adsorption isotherm for surface protonation/deprotonation
  to the Poisson-Boltzmann (or linearized Debye-Hückel) electrostatic free energy,
  then minimize the total free energy to obtain self-consistent boundary conditions
  that determine both the surface charge density and the local electrostatic potential
  simultaneously. This keeps the charge-regulation response fully non-linear while
  solving the electrostatic problem for a curved, finite-thickness vesicle with permeable,
  solvent-accessible surfaces.
counterfactual: Without charge regulation—i.e., fixing surface charge density a priori—the
  electrostatic free energy shows only a trivial quadratic curvature dependence and
  cannot capture how curvature reshapes the local pH profile or how surface charging
  responds to the local potential it creates. Prior linearized treatments miss the
  non-linear coupling between surface charging and electrostatics entirely.
enabling_conditions:
- Spherical vesicle geometry with well-defined inner and outer radii (R and R+w) allowing
  radial symmetry
- Proton concentration much lower than salt concentration so protons do not contribute
  to the electrostatic potential profile
- Continuum macroscopic electrostatics valid (PB or DH regime) with membrane dielectric
  constant ε_p ≈ 5
- Surface charge-regulation sites describable by a two-parameter Frumkin-Fowler-Guggenheim
  isotherm (adsorption energy α, inter-site interaction χ)
- Membrane surfaces permeable to solvent and mobile ions, with no mobile charges inside
  the hydrophobic core
problem_structure:
  objects: Spherical amphiphilic vesicle with inner radius R, outer radius R+w, and
    two monolayer surfaces carrying charge densities σ₁ and σ₂ governed by protonation/deprotonation
    equilibria; radially varying mean-field electrostatic potential ψ(r); bulk salt
    concentration setting Debye screening length κ_D⁻¹; surface charge-regulation
    parameters (adsorption energy α, inter-site interaction χ, site density n₀, saturation
    charge σ₀).
  unknown: The self-consistent local pH profile pH(r) at and around the curved membrane,
    specifically the pH shifts ΔpH_out, ΔpH_in, and ΔpH_m at the outer surface, inner
    surface, and membrane interior relative to bulk pH⁰, as functions of curvature
    (R), Debye length (κ_D), and charge-regulation parameters (α, χ).
  constraints: Surface charge density σ_i is not fixed but determined by a non-linear
    adsorption isotherm coupled to the local potential ψ(R_i); the electrostatic potential
    must satisfy the PB (or DH) equation in bulk regions and Laplace equation inside
    the membrane; boundary conditions at each surface link σ_i to ∂ψ/∂r via Gauss's
    law and to η_i via the FFG isotherm; charge-symmetric model restricts σ ∈ [−σ₀,
    +σ₀], charge-asymmetric model restricts σ ∈ [−σ₀, 0].
  objective: Minimize the total free energy (electrostatic + charge-regulation) with
    respect to both the electrostatic field ψ(r) and the surface site occupancies
    η_i, yielding self-consistent surface charge densities and the full spatial pH
    profile.
  regime: Spherical geometry with arbitrary curvature (not restricted to small-curvature
    expansion); Debye-Hückel limit valid for βe₀ψ ≪ 1 but full PB used for quantitative
    accuracy; physiological salt concentrations (κ_D⁻¹ ~ 1 nm); pH shifts can be large
    (several units) when α and χ are large.
  invariants: Total system electroneutrality (bulk salt concentration sets the screening);
    the Boltzmann relation pH(r) = pH⁰ + βe₀ψ(r)log₁₀e holds everywhere protons can
    exist; the membrane interior has no mobile charges so only the dielectric gradient
    term contributes to free energy there; the FFG isotherm parameters (α, χ) are
    intensive material properties independent of curvature.
failed_attempts:
- approach: Debye-Hückel approximation with small-curvature second-order expansion
    yielding quadratic curvature dependence of electrostatic free energy
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The quadratic curvature expansion was designed for electrostatic
    renormalization of mechanical membrane properties like surface tension and bending
    rigidity, but it breaks down for charge-regulated membranes because the surface
    charge itself responds to the local potential it generates, making the quadratic
    form invalid.
  span: s:018
- approach: Constant-regulation boundary condition expanding charge-potential relationships
    around the infinite-separation potential
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior treatments that linearized both the electrostatics and the
    charge-regulation response miss the non-linear coupling between surface charging
    and electrostatics, so they cannot capture how curvature reshapes the local pH
    profile or how surface charging responds self-consistently to the potential it
    creates.
  span: s:035
operator_interface:
  requires:
  - A curved (or planar) interface separating a charged surface from an ionic solution
    with known bulk salt concentration and Debye screening length
  - Thermodynamic parameters (adsorption energy, inter-site interaction) governing
    surface protonation/deprotonation equilibria
  - A mean-field electrostatic model (PB or DH) applicable at the given potential
    scale
  produces:
  - Self-consistent surface charge density and local electrostatic potential profile
    as coupled functions of geometry, screening, and adsorption parameters
  - Spatially resolved local pH (or analogous intensive variable) as a Boltzmann-transformed
    readout of the potential profile
  conflicts_with:
  - When the potential scale violates the linearization condition (βe₀ψ ≫ 1) and full
    nonlinear PB is not solved, the DH approximation yields quantitatively wrong charge
    densities
  - When the minority-ion concentration is comparable to the majority-ion concentration,
    the Boltzmann pH readout becomes invalid because the minority species contributes
    to the potential profile
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Couple a nonlinear adsorption isotherm for a discrete surface degree
    of freedom to a mean-field continuum free energy, then jointly minimize the total
    free energy to obtain self-consistent boundary conditions where the surface state
    and the field it generates are determined simultaneously.

    '
  before_state: 'A surface with dissociable sites whose charge state is either fixed
    a priori or linearized around a reference potential, decoupled from the electrostatic
    field it produces; the field equation is solved with these fixed or linearized
    boundary conditions, yielding a potential profile that cannot feed back onto the
    surface charging equilibrium.

    '
  obstacle: 'The surface charge depends nonlinearly on the local potential, and the
    local potential depends on the surface charge, creating a self-consistency loop
    that a fixed-charge or linearized-regulation boundary condition cannot close;
    curvature adds a geometric modulation to the coupling that a flat-surface second-order
    expansion misses.

    '
  transformation: 'Write the total free energy as the sum of a mean-field electrostatic
    functional (field gradient + mobile-ion bulk terms + surface-potential-weighted
    charge terms) and a lattice-gas adsorption free energy (enthalpic adsorption +
    inter-site interaction + mixing entropy) per unit area. Minimize with respect
    to both the surface occupation variable and the field, using the identity ∂F_ES/∂σ
    = ψ(R) at each surface, to derive implicit self-consistent boundary conditions
    η(ψ) that close the system. Solve the resulting field equation with these boundary
    conditions to obtain the coupled (σ, ψ) profile, then map ψ to an intensive observable
    via a Boltzmann factor.

    '
  invariant_exploited: 'The variational identity ∂F_ES/∂σ_i = ψ(R_i) at each boundary
    surface, which links the thermodynamic conjugate of surface charge to the local
    electrostatic potential, allows the adsorption isotherm equilibrium condition
    to be imposed as a stationarity condition of the total free energy rather than
    as an ad hoc boundary rule.

    '
  cost_paid: 'The self-consistent boundary conditions are implicit and nonlinear,
    requiring numerical solution of the coupled field equation with iterative boundary-condition
    updates; the Debye-Hückel linearization of the field equation is an additional
    approximation valid only for small potentials; protons are treated as test particles
    that do not contribute to the ionic strength, restricting validity to regimes
    where minority-ion concentration is negligible.

    '
  preconditions:
  - A well-defined interface geometry (spherical, cylindrical, or planar) with known
    radii and a dielectric discontinuity at the interface
  - Surface sites with identifiable adsorption energy and inter-site interaction parameters
    that can be mapped to a lattice-gas model
  - Bulk ionic screening characterized by a Debye length much smaller than the system
    size but resolvable at the interface
  - Minority charged species (e.g., protons) at concentrations low enough not to contribute
    to the mean-field potential
  failure_modes:
  - When the surface potential exceeds the thermal voltage scale, the linearized Debye-Hückel
    equation fails and the full nonlinear Poisson-Boltzmann equation must be solved,
    which may lack closed-form solutions for arbitrary geometry
  - When minority ions (e.g., protons) are present at concentrations comparable to
    salt ions, they contribute to the potential profile and the Boltzmann pH readout
    becomes inconsistent
  - Inside a low-dielectric membrane core where mobile charges cannot penetrate, the
    mean-field potential is defined but the intensive observable (pH) is physically
    undefined, creating a domain boundary for the output
  - At extreme adsorption energies or interaction parameters, the lattice-gas occupation
    variable saturates at 0 or 1, collapsing the self-consistency loop to a trivial
    fixed charge and recovering the fixed-charge limit
sources:
- id: ARXIV-2305.10981
  title: Curvature effects in interfacial acidity of amphiphilic vesicles
  url: https://arxiv.org/abs/2305.10981
solves:
- P-curvature-effects-in-interfacial-acidity-of-amphiphilic-
uses:
- mean-field-electrostatic-free-energy
- adsorption-isotherm-thermodynamics
- boltzmann-potential-conversion
breaks_obstacle:
- nonlinear-surface-bulk-electrostatic-decoupling
- curvature-linearization-breakdown
depends_on: []
combines_with:
- ARXIV-1503.04365
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 51.46
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The local pH at a curved amphiphilic vesicle membrane deviates from the bulk pH because surface charge-regulation equilibria couple self-consistently to the electrostatic potential, and membrane curvature modulates that coupling, shifting interfacial acidity in a way that depends on vesicle radius, salt concentration, and adsorption parameters [s:004][s:009].
- **The Trick:** Couple a Frumkin-Fowler-Guggenheim adsorption isotherm for surface protonation/deprotonation to the Poisson-Boltzmann (or linearized Debye-Hückel) electrostatic free energy, then minimize the total free energy to obtain self-consistent charge-regulation boundary conditions that determine both the surface charge density and the local electrostatic potential simultaneously [s:021][s:028].
- **Counterfactual:** Without charge regulation—i.e., fixing surface charge density a priori—the electrostatic free energy would show only a trivial quadratic curvature dependence and could not capture how curvature reshapes the local pH profile or how surface charging responds to the local potential it creates [s:019][s:009].

## 1. What Was the Problem?

The charging state of phospholipid and amphiphilic membranes is governed by protonation/deprotonation equilibria of dissociable surface groups, and these equilibria depend on the *local* pH and ion concentrations near the membrane, which generally differ from bulk conditions [s:005][s:007]. For non-planar geometries such as spherical vesicles, curvature adds another layer of complexity: the local acidity at the inner and outer membrane surfaces can shift relative to the bulk pH, but the quantitative relationship between curvature, surface charge regulation, and the spatial pH profile was not systematically captured [s:009]. The problem is to determine how the local pH at a curved amphiphilic membrane depends on vesicle geometry, bulk salt concentration, bulk pH, and the thermodynamic parameters governing surface protonation/deprotonation equilibria [s:004]. This matters because local pH governs electrostatic interactions between membranes, ion transport, membrane protein insertion, and processes in viral capsids [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard approach to electrostatics in charged membrane vesicles invokes the Debye-Hückel approximation coupled with a small-curvature, second-order expansion, which yields a quadratic dependence of electrostatic free energy on curvature [s:018][s:019]. This quadratic form was traditionally used for electrostatic renormalization of mechanical membrane properties like surface tension and bending rigidity, but it breaks down for charge-regulated membranes because the surface charge itself responds to the local potential it generates [s:019]. Prior treatments that linearized both the electrostatics *and* the charge-regulation response—such as the constant-regulation boundary condition expanding charge-potential relationships around the infinite-separation potential—miss the non-linear coupling between surface charging and electrostatics [s:035]. The bottleneck was therefore the lack of a framework that keeps the charge-regulation equilibrium fully non-linear while solving the electrostatic problem for a curved, finite-thickness vesicle with permeable, solvent-accessible surfaces [s:016][s:035].

## 3. What Solution Worked

The authors couple a full macroscopic continuum electrostatic description—either the non-linear Poisson-Boltzmann equation or its linearized Debye-Hückel limit—with a Frumkin-Fowler-Guggenheim adsorption isotherm for the surface charge-regulation process [s:009][s:010]. The electrostatic free energy is written in a field formulation with the radially varying mean-field potential ψ(r) as the sole variable, covering both the outer solution, the membrane interior (no mobile charges, dielectric constant ε_p = 5), and the inner solution [s:017][s:014]. The charge-regulation free energy uses two parameters: adsorption energy α and inter-site interaction energy χ, with lattice-gas mixing entropy [s:021][s:022]. Minimizing the total free energy yields self-consistent boundary conditions linking surface charge density σ_i to the local electrostatic potential ψ(R_i), which are then solved together with the PB or DH equation for the spherical geometry [s:028][s:033]. The local pH follows from the Boltzmann relation pH(r) = pH⁰ + βe₀ψ(r)log₁₀e [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the geometry and charge-regulation models.** A spherical vesicle has inner radius R and outer radius R+w, with charge densities σ₁ and σ₂ on the two monolayers. Two CR models are used: model (1) allows σ to range from −σ₀ to +σ₀ (charge-symmetric), and model (2) restricts σ from −σ₀ to 0 (charge-asymmetric) [s:011][s:013].
2. **Write the electrostatic free energy.** The PB free energy includes the field gradient term, the mobile-ion cosh term in the bulk solutions, and surface-potential-weighted charge terms; inside the membrane only the dielectric gradient term survives because there are no mobile charges [s:017].
3. **Write the charge-regulation free energy.** The Frumkin-Fowler-Guggenheim form includes enthalpic terms (−αη − χη²/2) and lattice-gas mixing entropy (η ln η + (1−η) ln(1−η)), all scaled by n₀k_BT per unit area [s:022].
4. **Derive self-consistent boundary conditions.** Minimize the total free energy with respect to η_i, using ∂F_ES/∂σ_i = 4πR_i²ψ(R_i), to obtain the implicit equation η_i = η_i(ψ) that couples surface charging to the local potential [s:028].
5. **Solve for ψ(r) and compute pH(r).** Solve the PB or DH equation with the CR boundary conditions to get ψ(r) everywhere, then convert to local pH via pH(r) = pH⁰ + βe₀ψ(r)log₁₀e [s:038][s:033].
6. **Extract curvature-dependent pH shifts.** Define ΔpH_out, ΔpH_in, and ΔpH_m as the pH differences between surfaces and bulk, and tabulate them as functions of (α, χ), κ_D, and R [s:040][s:030][s:032].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified DH scenario to verify the Boltzmann relation between local pH and electrostatic potential. The core equation is pH(r) = pH⁰ + βe₀ψ(r)log₁₀e, where β = 1/(k_BT) [s:038]. At room temperature (k_BT/e ≈ 25.7 mV), βe₀ = 1/0.0257 V⁻¹ ≈ 38.9 V⁻¹. If the surface potential at the outer membrane is ψ = −0.06 V (negative, attracting protons), then the local pH should be lower than bulk. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Boltzmann relation: pH(r) = pH0 + beta*e0*psi(r)*log10(e)
# At room temperature, beta*e0 = 1 / (kT/e) where kT/e ~ 0.025693 V
kT_over_e = 0.025693  # Volts at ~298 K
beta_e0 = 1.0 / kT_over_e  # ~38.92 V^-1

pH0 = 7.0  # bulk pH
psi_outer = -0.06  # negative surface potential (V)

# Compute local pH at outer surface
pH_local = pH0 + beta_e0 * psi_outer * np.log10(np.e)

# Negative potential should lower pH (more acidic near surface)
assert pH_local < pH0, f"Expected pH_local < pH0, got {pH_local}"

# Verify the magnitude: beta_e0 * log10(e) ~ 38.92 * 0.4343 ~ 16.90
# So pH shift = 16.90 * (-0.06) ~ -1.014
pH_shift = beta_e0 * psi_outer * np.log10(np.e)
assert abs(pH_shift - (-1.014)) < 0.01, f"pH shift mismatch: {pH_shift}"

# Verify consistency: pH_local should be ~5.986
assert abs(pH_local - 5.986) < 0.01, f"pH_local mismatch: {pH_local}"
print(f"pH at outer surface: {pH_local:.3f} (bulk pH = {pH0})")
```

The negative surface potential attracts protons, lowering the local pH by about 1 unit—a shift of roughly one pH unit for a 60 mV surface potential, consistent with the Nernstian factor [d:toy_check].

## 6. Verification & Where It Breaks

The authors validate their model by comparing PB and DH results quantitatively, finding that the two approaches agree qualitatively and often quantitatively, though differences appear in certain parameter regions; they recommend DH for qualitative features and full PB for quantitative comparisons [s:036]. Numerical results show that for parameters like (α, χ) = (−10, 10) with κ_D = 0.5 nm⁻¹, the inner surface pH drops to 4.190 and the outer surface pH to 3.979 from a bulk pH⁰ of 5.2, demonstrating substantial acidification at the membrane [s:030]. For strongly positive α values like (α, χ) = (20, 20), the pH rises dramatically to 11.961 at the inner surface, reflecting strong deprotonation [s:030]. The model assumes that proton concentration is much lower than salt concentration so protons do not contribute to the electrostatic potential profile—an assumption that holds for many physiological conditions but breaks down in general, requiring a more detailed implementation of pH effects [s:037]. The pH is also undefined inside the hydrophobic membrane core since protons cannot move freely there [s:039]. The DH approximation itself is strictly valid only for βe₀ψ(r) ≪ 1, though it yields qualitatively similar results to full PB even outside this limit [s:018].
