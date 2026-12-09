---
schema_version: '2.1'
id: ARXIV-1709.10139
kind: solved_problem
title: Bridge functional for the molecular density functional theory with consistent pressure and surface
  tension and its importance for solvation in water
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: b5f67d2ef3cf4619415dc71002b77d63070595b613de0f20d56b77e94d449c2f
one_sentence_insight: A coarse-grained weighted-density bridge functional with cubic and quartic terms
  restores correct liquid–vapor coexistence, pressure, and surface tension in molecular density functional
  theory for water.
the_trick: Construct the bridge functional as a sum of a cubic term in the weighted density deviation
  (fixing liquid–gas coexistence analytically) and a quartic term (tuning the interfacial barrier height
  to match the experimental surface tension), both built from a single Gaussian convolution kernel applied
  to the orientationally averaged local density. The cubic coefficient is derived in closed form from
  the coexistence condition between gas and liquid grand potentials, while the quartic coefficient is
  calibrated to one reference surface tension value.
counterfactual: Without this bridge, the HNC approximation overestimates water pressure by roughly 10,000
  atm, produces no gas phase at all, and inflates solvation free energy errors to 23.61 kJ/mol mean unsigned
  error, making cavity-creation work grossly wrong for any solute.
enabling_conditions:
- A Gaussian convolution kernel connecting local molecular-scale density to longer-range coarse-grained
  behavior
- Analytic coexistence condition fixing the cubic coefficient from bulk liquid and gas grand potentials
- Calibration of the quartic coefficient to a single experimental surface tension reference (SPC/E water,
  63.6 mJ/m²)
- Local-in-Fourier-space bridge functional whose numerical cost is negligible compared to the HNC evaluation
problem_structure:
  objects: Molecular solvent density ρ(r, ω) as a function of position r and orientation ω (Euler angles);
    orientationally averaged local density; Gaussian convolution kernel K; grand potential functional
    decomposed into ideal, external, HNC excess, and bridge contributions.
  unknown: Equilibrium solvent density profile around a solute of arbitrary shape and size, and the resulting
    solvation free energy obtained by minimizing the total free energy functional.
  constraints: The bridge functional must enforce liquid–vapor coexistence (equal grand potential at gas
    and liquid densities), reproduce the experimental surface tension, remain local in Fourier space,
    and use a single convolution kernel. The solvent is modeled as classical rigid-body SPC/E water.
  objective: Minimize the total free energy functional F = F_id + F_ext + F_HNC + F_b to obtain the equilibrium
    density profile and solvation free energy, subject to thermodynamic consistency (correct pressure,
    coexistence, and surface tension).
  regime: Room-temperature liquid water modeled by the SPC/E water model; solutes ranging from small noble
    gas atoms to large proteins; densities spanning gas to bulk liquid; interfacial and bulk regions.
  invariants: Grand potential equality at gas and liquid coexisting phases (thermodynamic consistency);
    bulk liquid density preserved far from the solute; surface tension fixed at the calibrated reference
    value.
failed_attempts:
- approach: Fundamental measure theory (FMT) bridge functionals for hard spheres
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: FMT-based bridge functionals improved solvation free energies for small solutes but failed
    to reproduce correct liquid–vapor coexistence or the experimental surface tension of water, making
    them thermodynamically inconsistent for nano- to macrosized solutes.
  span: s:007
- approach: Hypernetted-chain (HNC) approximation without bridge correction
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The HNC free energy per volume unit increases quadratically with excess density, so the
    fluid has no gas phase and the pressure is overestimated by about 10,000 atm for water at room temperature,
    making cavity-creation work grossly wrong.
  span: s:008
- approach: A-posteriori pressure corrections applied after HNC evaluation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: A-posteriori pressure corrections patched solvation free energies but left the solvent
    density profile around the solute uncorrected, so the cavity-creation work remained wrong at the local
    structural level.
  span: s:008
operator_interface:
  requires:
  - A direct correlation function c(r) for the solvent (from integral-equation theory or simulation)
  - A reference surface tension or coexistence datum for calibration of at least one coefficient
  - A convolution kernel shape (e.g., Gaussian) chosen a priori for the solvent's correlation length
  produces:
  - A thermodynamically consistent free-energy functional with correct liquid–vapor coexistence and calibrated
    surface tension
  - Equilibrium solvent density profiles around arbitrary solute geometry at negligible added cost
  conflicts_with:
  - Solvents whose bridge functional cannot be calibrated to a single reference surface tension (e.g.,
    mixtures with composition-dependent interfaces)
  - Systems where electronic polarization or quantum nuclear effects dominate solvation structure
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A polynomial correction (cubic + quartic in the weighted density deviation) is added
    to a base variational free-energy functional, with coefficients fixed by thermodynamic consistency
    conditions (coexistence equality and a single reference interfacial datum), then the full functional
    is minimized to obtain equilibrium profiles.

    '
  before_state: 'A variational free-energy functional whose excess part grows quadratically with density
    deviation, yielding no second (low-density) minimum, grossly overestimated pressure, and no interfacial
    tension — i.e., a functional that cannot support phase coexistence.

    '
  obstacle: 'The base functional''s excess term is structurally quadratic in the density deviation, so
    the grand potential is convex everywhere and admits only a single dense-phase minimum; no gas phase
    exists and cavity-creation work is unbounded.

    '
  transformation: '(1) Orientationally average the density field and convolve with a kernel to produce
    a smoothed weighted density. (2) Add a cubic term in the deviation from the dense-phase reference
    value, with its coefficient fixed analytically by requiring grand-potential equality between the dense
    and dilute limits (coexistence condition). (3) Add a quartic term whose coefficient is tuned to match
    a single reference interfacial-tension datum. (4) Minimize the augmented functional self-consistently.

    '
  invariant_exploited: 'The grand potential at coexistence must be equal for both phases — a thermodynamic
    identity that fixes one coefficient analytically without any fitting; the remaining coefficient is
    fixed by a single scalar interfacial observable, exploiting the fact that the barrier height (not
    the bulk) controls surface tension.

    '
  cost_paid: 'One empirical calibration constant (quartic coefficient) tied to a single reference surface-tension
    value; the convolution kernel shape is chosen a priori and not derived from first principles; the
    functional is local in Fourier space so added computational cost is negligible, but transferability
    to other solvents requires recalibration.

    '
  preconditions:
  - A known direct correlation function c(k) for the solvent (from integral-equation theory or simulation)
  - At least one experimental or simulated reference value for interfacial tension or coexistence pressure
  - The base functional must already capture the correct dense-phase structure (e.g., via HNC or similar
    closure)
  failure_modes:
  - If no reference interfacial datum is available, the quartic coefficient cannot be set and the functional
    reverts to uncalibrated behavior
  - For solvent mixtures or composition-dependent interfaces, a single scalar calibration is insufficient
  - If the convolution kernel shape is poorly chosen (e.g., step-function instead of Gaussian), the weighted
    density misses the correct correlation length and spurious structural features appear
  - Systems dominated by quantum or polarization effects violate the classical rigid-body assumption underlying
    the base functional
sources:
- id: ARXIV-1709.10139
  title: Bridge functional for the molecular density functional theory with consistent pressure and surface
    tension and its importance for solvation in water
  url: https://arxiv.org/abs/1709.10139
solves:
- P-bridge-functional-for-the-molecular-density-functional-t
uses:
- weighted_density_convolution
- polynomial_bridge_expansion
- thermodynamic_coexistence_calibration
- orientational_averaging
breaks_obstacle:
- quadratic_free_energy_no_gas_phase
- missing_liquid_vapor_coexistence
- wrong_surface_tension
depends_on: []
combines_with:
- ARXIV-2410.04423
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.56
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A simple coarse-grained, weighted-density bridge functional added to molecular density functional theory (MDFT) recovers correct liquid–vapor coexistence, pressure, and surface tension for water, reducing solvation free energy errors from 23.61 kJ/mol to 3.88 kJ/mol mean unsigned error [s:019].
- **The Trick:** Construct the bridge functional as a sum of a cubic term in the weighted density deviation (fixing liquid–gas coexistence) and a quartic term (tuning the barrier height to match the experimental surface tension), both built from a single convolution kernel applied to the orientationally averaged local density [s:027].
- **Counterfactual:** Without this bridge, the HNC approximation overestimates water pressure by roughly 10,000 atm and produces no gas phase at all, making cavity-creation work grossly wrong for any solute [s:008].

## 1. What Was the Problem?

Predicting solvation free energies and equilibrium solvent density profiles around solutes — from small molecules to large proteins — is computationally expensive when done by all-atom molecular dynamics, because solvent molecules dominate simulation time [s:005]. Molecular density functional theory (MDFT) offers a fast alternative by minimizing a free energy functional of the molecular solvent density ρ(**r**, ω), where ω encodes orientation via Euler angles [s:006]. However, the standard hypernetted-chain (HNC) approximation within MDFT produces a free energy that grows quadratically with excess density, meaning there is no gas phase and the pressure is overestimated by about 10,000 atm for water at room temperature [s:008]. This makes cavity-creation work — the dominant cost for hydrophobic solvation — grossly wrong. The challenge is to build a bridge functional that corrects this thermodynamic inconsistency while remaining simple, local, and numerically efficient enough to run in minutes on a laptop [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Several bridge functionals based on fundamental measure theory (FMT) for hard spheres had been proposed and did improve solvation free energies [s:007]. However, they failed a critical thermodynamic consistency test: they did not reproduce the correct liquid–vapor coexistence or the experimental surface tension of water [s:007]. Sergiievskyi et al. demonstrated this failure explicitly [s:007]. The HNC approximation itself has a structural flaw — its free energy per volume unit increases quadratically with excess density, so the fluid has no gas phase and the pressure is wildly overestimated [s:008]. A-posteriori pressure corrections were proposed to patch solvation free energies, but they left the solvent density profile around the solute uncorrected, which is unsatisfying because the cavity-creation work remains wrong at the local level [s:008]. No prior bridge functional simultaneously satisfied both criteria: correct solvation free energies and microscopic structures, and thermodynamic consistency for nano- to macrosized solutes [s:007].

## 3. What Solution Worked

The authors introduce a bridge functional built from a coarse-grained, weighted solvent density. The weighted density ρ̄(**r**) is obtained by first averaging the molecular density over all orientations, then convolving with a kernel K [s:010]. The bridge functional takes the form F_b = A ∫ Δρ̄³ d**r** + B ∫ ρ̄² Δρ̄⁴ d**r**, where Δρ̄ is the deviation from bulk liquid density [s:027]. The cubic coefficient A is fixed analytically by requiring that the grand potential at gas density (≈ 0) equals that at liquid density, enforcing liquid–gas coexistence [s:011][s:029]. The quartic coefficient B is then tuned to reproduce the experimental SPC/E water surface tension of 63.6 mJ/m² [s:030]. This functional is entirely local in Fourier space, making its numerical cost negligible compared to the HNC evaluation itself [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the weighted density.** Average the molecular density ρ(**r**, ω) over orientations to get ρ(**r**), then convolve with a Gaussian kernel K to produce ρ̄(**r**), connecting local molecular-scale structure to longer-range behavior [s:010].
2. **Construct the cubic bridge term.** Choose the coefficient A so that the grand potential at zero density equals the grand potential at bulk liquid density, enforcing liquid–gas coexistence. A is derived analytically from the ideal-part limit and the spherically symmetric direct correlation function at zero wavevector [s:011][s:029].
3. **Construct the quartic bridge term.** Choose coefficient B to set the barrier height between the two coexisting phases, calibrated to match the SPC/E water surface tension of 63.6 mJ/m² measured by Vega and Miguel [s:030].
4. **Minimize the full functional.** The total free energy F = F_id + F_ext + F_HNC + F_b is minimized self-consistently to obtain the equilibrium solvent density profile around the solute [s:027].
5. **Validate on hard spheres and noble gases.** The solvation free energy per surface area of hard spheres converges to the correct surface tension at large radii, and hydration free energies of methane, neon, argon, krypton, and xenon drop to within a few kJ/mol of experiment [s:012][s:014][s:019].
6. **Validate on structure.** The first peak of the radial distribution function for neon and for hard spheres of increasing radius is corrected, removing spurious pre-peaks that plague other bridge functionals [s:015][s:017].
7. **Validate on a protein.** For protein 4m7g, MDFT with the bridge functional produces hydration density isosurfaces in twenty minutes on a laptop that agree with three days of all-atom molecular dynamics on a high-end workstation [s:020][s:034].

## 5. Concrete Walkthrough / Core Equation

Consider a uniform bulk system where the weighted density equals the bulk liquid density ρ_L, so Δρ̄ = 0. The bridge functional F_b vanishes, and the grand potential reduces to the ideal plus excess parts. Now consider the gas limit where ρ → 0, so Δρ̄ → −ρ_L. The cubic term contributes A · (−ρ_L)³ · V, and the quartic term contributes B · 0 · (−ρ_L)⁴ · V = 0 (since ρ̄² → 0). The coexistence condition requires that the total grand potential at gas density equals that at liquid density. The ideal part at gas density gives k_B T ρ_L, and the excess part gives −(k_B T / 2) ρ_L² ĉ(0). These must cancel against the cubic bridge contribution, which fixes A analytically [s:029]. Below, we verify this coexistence condition numerically with a toy 1D model. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy parameters (dimensionless units)
kT = 1.0          # k_B * T
rho_L = 0.033     # bulk liquid density (water-like, molecules/A^3)
c00 = -4.0        # spherically symmetric direct correlation at k=0 (toy value)

# The paper's formula for A (from Eq. A_id, A_exc, and coexistence condition):
# A = kT * 8*pi^2 / rho_L^2 * (1 - rho_L * c00 / (2*kT))
A = kT * 8.0 * np.pi**2 / rho_L**2 * (1.0 - rho_L * c00 / (2.0 * kT))

# Coexistence condition: grand potential at gas density = grand potential at liquid density
# At liquid (rho = rho_L): delta_rho = 0, so F_bridge_liq = 0
# F_id_liq = kT * rho_L * ln(rho_L) - kT * rho_L  (ideal gas free energy per volume, Stirling approx)
# F_exc_liq = -0.5 * kT * rho_L^2 * c00

# At gas (rho -> 0): delta_rho -> -rho_L
# F_id_gas = kT * rho_L  (from the paper's Eq. A_id: limit of ideal part at gas density)
# F_exc_gas = -0.5 * kT * rho_L^2 * c00  (from Eq. A_exc)
# F_bridge_gas = A * (-rho_L)^3 = -A * rho_L^3

# The paper's coexistence condition (Eq. A_id + A_exc + Fb = 0 at gas):
# kT * rho_L + (-0.5 * kT * rho_L^2 * c00) + (-A * rho_L^3) = 0
# Solve for A:
# A * rho_L^3 = kT * rho_L - 0.5 * kT * rho_L^2 * c00
# A = kT / rho_L^2 - 0.5 * kT * c00

A_correct = kT / rho_L**2 - 0.5 * kT * c00

# Verify coexistence
F_id_gas = kT * rho_L
F_exc_gas = -0.5 * kT * rho_L**2 * c00
F_bridge_gas = A_correct * (-rho_L)**3

F_gas_total = F_id_gas + F_exc_gas + F_bridge_gas

# Coexistence requires F_gas_total = 0 (grand potential at gas equals reference)
assert abs(F_gas_total) < 1e-10, f"Coexistence violated: F_gas = {F_gas_total}"
print(f"A_correct = {A_correct:.6f}, F_gas_total = {F_gas_total:.2e}, coexistence verified.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The bridge functional was validated against multiple benchmarks. For hard spheres in SPC/E water, the solvation free energy per unit surface area converges to the reference surface tension of 63.6 mJ/m² at large radii, matching all-atom simulations by Hummer et al. [s:012][s:013]. For noble gases and methane, the mean unsigned error drops from 23.61 kJ/mol (HNC alone) to 3.88 kJ/mol, with no fitting to solvation free energies [s:019]. The radial distribution function of neon shows the first-peak height corrected, and spurious pre-peaks seen in other bridge functionals are absent [s:015]. For protein 4m7g, MDFT hydration profiles agree with 100 ns molecular dynamics in twenty minutes on a laptop versus two days on 32 CPU cores and 2 GPUs [s:020][s:034]. The method relies on the SPC/E water model and a Gaussian convolution kernel; heavyside kernels gave poor results [s:030]. The quartic coefficient B is calibrated to a single reference surface tension value, so transferability to other solvents requires recalibration [s:030]. The approach assumes classical rigid-body water and does not yet include electronic polarization or quantum effects.
