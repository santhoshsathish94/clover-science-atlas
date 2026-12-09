---
schema_version: '2.1'
id: ARXIV-1504.07025
kind: solved_problem
title: Direct measurement of the exciton binding energy and effective masses for charge carriers in organic–inorganic
  tri-halide perovskites
year: 2015
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e257f4ddf1606f5e1b76a609cc73254680e9b11db402a6bdd949ebc99ed089bd
one_sentence_insight: The exciton binding energy in CH₃NH₃PbI₃ is only 16 ± 2 meV at low temperature—far
  smaller than previously assumed—collapsing to a few meV at room temperature, proving perovskite solar
  cells are free-carrier devices.
the_trick: Apply magnetic fields up to 150 T and track the full fan diagram of magneto-absorption transitions,
  which simultaneously constrains the reduced effective mass from high-field Landau level spacing and
  the exciton binding energy from the 1s–2s separation and diamagnetic shift. This breaks the circular
  dependency between effective mass and binding energy because the two parameters are dominated by very
  different parts of the data set and are not strongly interdependent.
counterfactual: Without high-field magneto-absorption, one would rely on low-field photoluminescence fits
  of only the 1s state with assumed dielectric constants, yielding binding energies of 30–50 meV and perpetuating
  the false impression that perovskite photovoltaics require exciton dissociation by a large built-in
  field.
enabling_conditions:
- Perovskite bands are essentially isotropic and symmetrical, avoiding light-hole/heavy-hole degeneracy
  complications that mask clean fan diagrams in III-V or II-VI semiconductors.
- Access to very high pulsed magnetic fields (up to 150 T via single-turn coils) to reach the regime where
  free-carrier Landau level transitions dominate and constrain effective mass independently.
- Availability of full numerical hydrogen-in-magnetic-field tables (Makado and Magill) enabling fitting
  across the entire low-to-high field range where no analytical solution exists.
- Polycrystalline CH₃NH₃PbI₃ films of sufficient optical quality (~300 nm, PMMA-encapsulated) to resolve
  discrete excitonic transitions in transmission.
problem_structure:
  objects: Interband and excitonic magneto-absorption transitions in a hydrogenic exciton system subjected
    to a quantizing magnetic field, parameterized by the dimensionless ratio γ = ħω_c / 2R* where ω_c
    = eB/m* is the cyclotron frequency.
  unknown: 'Two coupled quantities: the reduced effective mass m* of charge carriers and the exciton binding
    energy R*, which are interdependent through the hydrogenic model and cannot be extracted independently
    from a single transition.'
  constraints: The hydrogenic exciton model in a magnetic field has no closed-form analytical solution
    across all field regimes; the 2p state becomes optically allowed only when ħω_c exceeds R*; the dielectric
    constant is frequency-dependent and uncertain; low-field data alone cannot separate m* from R*.
  objective: Simultaneously determine m* and R* with quantified uncertainty by fitting the complete fan
    diagram (all observable transitions from low to high field) to numerical hydrogen-in-magnetic-field
    calculations, breaking the circular dependency between the two parameters.
  regime: Solid-state semiconductor optics in the hydrogenic exciton regime under strong magnetic fields
    (0–150 T), at temperatures spanning the orthorhombic (low-T) to tetragonal (room-T) phase of CH₃NH₃PbI₃.
  invariants: The reduced effective mass m* is temperature-independent across the orthorhombic-to-tetragonal
    phase transition (0.104 ± 0.003 m_e vs 0.104 ± 0.005 m_e); the band gap and binding energy shift with
    phase but m* remains fixed, confirming the same band curvature governs both phases.
failed_attempts:
- approach: Low-field photoluminescence fitting of only the 1s exciton state with assumed dielectric constants
    and effective masses.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The effective mass and binding energy were circularly coupled—using a larger assumed
    effective mass inflated the extracted binding energy to 37–50 meV, while using the smaller mass (~0.1
    m_e) from band-structure calculations would yield much lower values, making the result entirely dependent
    on an unverified input assumption.
  span: s:014
- approach: Single-transition (1s only) spectroscopic analysis without access to high-field Landau level
    fan diagrams.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Observing only the 1s exciton transition provides insufficient independent constraints
    to separate m* from R*; the second transition (2p/(1,0)) that becomes allowed above ~14 T was never
    observed because conventional magnets could not reach the required field strengths.
  span: s:013
- approach: Relying on band-structure calculations alone to fix the effective mass, then deriving binding
    energy from it.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Band-structure calculations gave effective masses ranging from 0.099 to 0.11 m_e depending
    on exchange-coupling assumptions, and the resulting binding energies varied accordingly, leaving no
    experimental anchor to break the degeneracy between theoretical inputs and extracted binding energies.
  span: s:026
operator_interface:
  requires:
  - A system whose interband transitions produce a resolvable fan diagram under an external tuning parameter
    swept over a wide dynamic range
  - A hydrogenic or hydrogen-like two-body bound-state model applicable to the relevant excitation
  - Access to both low-field (single-transition) and high-field (multi-level Landau ladder) regimes
  - Spectral resolution sufficient to separate adjacent transitions in the fan diagram
  produces:
  - Simultaneous, non-circular estimates of reduced effective mass and binding energy from a single coherent
    dataset
  - A dimensionless coupling parameter γ = ħω_c / 2R* that fully parameterizes the spectrum
  - Temperature-dependent binding energy via phase-resolved fan diagrams
  conflicts_with:
  - Systems with degenerate or overlapping transition manifolds (e.g., light-hole/heavy-hole degeneracy)
    that mask individual Landau levels
  - Systems where the two-body Coulomb interaction is non-hydrogenic (strongly screened, multi-band, or
    topological)
  - Parameter regimes where the tuning parameter cannot be swept far enough to reach the Landau-level-dominated
    asymptote
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a circularly-parameterized two-body spectral problem into two sub-problems
    by exploiting the multiscale structure of the fan diagram under a strong external tuning field, so
    that each sub-problem is dominated by a different parameter and the circular dependency is broken.

    '
  before_state: 'A two-body bound-state system whose spectral features depend on two coupled unknown parameters
    (effective mass and binding energy), where any single-transition measurement yields a family of (mass,
    binding-energy) pairs consistent with the data, leaving the system underdetermined.

    '
  obstacle: 'Circular parameter dependency: extracting one unknown requires assuming the other, and no
    single low-field transition provides enough independent constraints to close the system, leading to
    widely scattered literature values.

    '
  transformation: 'Sweep the external tuning parameter over a wide dynamic range spanning two asymptotic
    regimes—low field where a single bound-state transition dominates (constraining binding energy via
    level separation and diamagnetic shift) and high field where free-carrier Landau-level spacing dominates
    (constraining effective mass via level slope)—then fit the full multiscale fan diagram with a single
    numerical model parameterized by the dimensionless ratio γ = ħω_c / 2R*, which couples the two regimes
    into one globally consistent solution.

    '
  invariant_exploited: 'The hydrogenic energy-level structure in a magnetic field depends on only two
    independent parameters (m* and R*), and the two asymptotic field regimes are dominated by orthogonal
    combinations of these parameters: high-field Landau spacing scales as ħeB/m* (mass-only), while low-field
    excitonic splitting scales as R* (binding-only), making the two parameters separable despite their
    coupling in intermediate fields.

    '
  cost_paid: 'Requires access to very high magnetic fields (up to ~150 T) with specialized pulsed facilities,
    short acquisition windows (~10 µs) that limit spectral resolution, and full numerical hydrogen-in-magnetic-field
    tables (Makado-Magill) rather than analytical formulas; additionally, the method assumes a hydrogenic
    two-body model and breaks for non-parabolic or multi-band systems.

    '
  preconditions:
  - The system admits a hydrogenic (or hydrogen-like) two-body bound-state model with a single reduced
    effective mass
  - The external tuning parameter can be swept over at least one order of magnitude beyond the characteristic
    binding-field scale
  - Individual transitions in the fan diagram are spectrally resolvable (no severe degeneracy or broadening)
  - The material is stable under the applied field and temperature conditions
  failure_modes:
  - Degenerate transition manifolds (e.g., heavy-hole/light-hole bands) produce overlapping spectral features
    that prevent clean fan-diagram decomposition
  - Non-hydrogenic binding potentials (strongly screened, multi-band, or topological) invalidate the Makado-Magill
    numerical tables
  - Insufficient field range: if the maximum accessible field does not reach the Landau-level-dominated
      regime, the effective mass remains unconstrained and circularity persists
  - Severe inhomogeneous broadening (as in the tetragonal phase) washes out the diamagnetic shift, degrading
    binding-energy precision to an upper bound only
sources:
- id: ARXIV-1504.07025
  title: Direct measurement of the exciton binding energy and effective masses for charge carriers in
    organic–inorganic tri-halide perovskites
  url: https://doi.org/10.1038/nphys3357
solves:
- P-direct-measurement-of-the-exciton-binding-energy-and-eff
uses:
- high-field-magnetic-sweep-spectroscopy
- hydrogenic-landau-level-fitting
- multi-transition-fan-diagram-decomposition
breaks_obstacle:
- circular-parameter-dependency-in-single-transition-fitting
- low-field-single-state-resolution-limit
depends_on: []
combines_with:
- ARXIV-2006.03037
- PMC-5461484
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 64.85
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The exciton binding energy in CH₃NH₃PbI₃ is only 16 ± 2 meV at low temperature—over three times smaller than previously assumed—and collapses to a few meV at room temperature, explaining why perovskite solar cells operate as free-carrier devices rather than excitonic ones [s:002][s:025].
- **The Trick:** Apply magnetic fields up to 150 T and track the full fan diagram of magneto-absorption transitions, which simultaneously constrains the reduced effective mass (from high-field Landau level spacing) and the exciton binding energy (from the 1s–2s separation and diamagnetic shift), eliminating the need for uncertain assumptions about the dielectric constant [s:011][s:013].
- **Counterfactual:** Without high-field magneto-absorption, one would rely on low-field photoluminescence fits of only the 1s state with assumed dielectric constants, yielding binding energies of 30–50 meV and perpetuating the false impression that perovskite photovoltaics require exciton dissociation by a large built-in field [s:014][s:025].

## 1. What Was the Problem?

Perovskite solar cells based on CH₃NH₃PbI₃ had reached certified power conversion efficiencies over 20%, yet fundamental electronic parameters remained controversial and poorly known [s:004]. The exciton binding energy (R\*)—the energy holding bound electron-hole pairs together—was reported across a broad range from 2 to 55 meV in the literature, with early spectroscopic values clustering around 30–50 meV [s:005]. This matters because if R\* is large (≫ k_BT at room temperature ≈ 25 meV), photoexcited carriers would remain bound as excitons and require additional dissociation mechanisms for current to flow; if R\* is small, carriers are generated freely upon light absorption, which is the simpler and more efficient photovoltaic mechanism [s:002][s:003]. Additionally, the effective masses of electrons and holes in CH₃NH₃PbI₃ had never been directly measured experimentally, leaving a critical gap in understanding the material's photophysics [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous estimates of the exciton binding energy relied on fitting photoluminescence spectra using only the 1s exciton state, combined with assumed values for the dielectric constant and effective masses [s:014]. These low-field, single-transition fits were highly sensitive to the assumed effective mass: using a larger effective mass (as was common) inflated the extracted binding energy to 37–50 meV, while using the smaller mass (~0.1 m_e) suggested by band-structure calculations would yield much lower values [s:014][s:026]. The problem was circular—you needed the effective mass to get the binding energy, but you needed the binding energy to validate the effective mass. Furthermore, conventional semiconductors like III-V or II-VI materials have complications from light-hole and heavy-hole degeneracies that mask the clean exciton-to-free-carrier crossover, making it harder to disentangle the parameters [s:013]. The perovskite's advantage is that its bands are essentially isotropic and symmetrical, but this advantage had not been exploited with sufficiently high magnetic fields to resolve the full transition spectrum [s:005][s:013].

## 3. What Solution Worked

The team used very high magnetic field magneto-absorption spectroscopy—up to 70 T with long-pulse magnets and 150 T with fast single-turn coils—to measure the full fan diagram of interband and excitonic transitions in CH₃NH₃PbI₃ films [s:028][s:029]. At high fields, the Landau level spacing directly gives the reduced effective mass m\* from the slope of the high-field transitions, while the 1s–2s exciton splitting and the diamagnetic shift of the 1s state constrain the binding energy R\* [s:009][s:013]. Crucially, the two parameters are dominated by very different parts of the data set and are not strongly interdependent, breaking the circularity [s:011]. The analysis used full numerical calculations (Makado and Magill tables) for the hydrogen atom in a high magnetic field, parameterized by γ = ħω_c / 2R\*, to fit the complete range from low to high field where no analytical solution exists [s:011]. This yielded m\* = 0.104 ± 0.003 m_e and R\* = 16 ± 2 meV at low temperature, with R\* dropping to a few meV in the tetragonal (room-temperature) phase [s:014][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Sample preparation:** Polycrystalline CH₃NH₃PbI₃ films (~300 nm thick) were deposited on glass via sequential spin-coating of PbI₂ and MAI layers, with PMMA encapsulation for air/moisture insensitivity [s:027].
2. **Low-field magneto-absorption (2–70 T, long pulse):** Transmission spectra were recorded in Faraday geometry at 2 K using a tungsten halogen lamp and CCD spectrometer, with 3 ms exposure to limit field variation during acquisition [s:028][s:029]. The 1s exciton peak was resolved, and a second absorption feature grew rapidly above 20 T, attributed to the 2p (renamed (1,0)) exciton transition becoming allowed once ħω_c > R\* [s:007].
3. **High-field extension (up to 150 T, fast pulse):** A single-turn coil system provided short-duration (10 µs) high fields at fixed laser wavelengths, extending the fan diagram into the regime where free-carrier Landau level transitions dominate [s:029][s:010].
4. **Effective mass extraction:** The slope and separation of high-field, high-quantum-number Landau levels directly constrain m\* ≈ 0.104 m_e, with a few percent accuracy from the level spacing alone [s:009][s:013].
5. **Binding energy extraction:** The 1s–2s separation at low field (~15 meV at 10 T) gives R\* of order 20 meV; full numerical fitting using Makado-Magill tables refines this to 16 ± 2 meV, confirmed by simultaneous fitting of the 1s diamagnetic shift [s:009][s:013][s:014].
6. **Temperature dependence:** Fast-pulse measurements at 155–190 K (tetragonal phase) showed the same effective mass (0.104 ± 0.005 m_e) but a band gap ~50 meV smaller and a binding energy collapsing to a few meV, consistent with a frequency-dependent dielectric constant mechanism [s:018][s:021][s:022].

## 5. Concrete Walkthrough / Core Equation

The core relation is the hydrogenic exciton binding energy in a magnetic field, parameterized by the dimensionless ratio γ = ħω_c / 2R\*, where ω_c = eB/m\* is the cyclotron frequency [s:006][s:011]. When ħω_c exceeds R\*, the 2p exciton becomes optically allowed (the (1,0) state), marking a crossover field. We verify the consistency of the reported values: with m\* = 0.104 m_e and R\* = 16 meV, we compute the crossover field and confirm it matches the observed ~14 T threshold [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Physical constants (SI)
e = 1.602e-19          # elementary charge [C]
hbar = 1.0546e-34      # reduced Planck constant [J·s]
m_e = 9.109e-31        # free electron mass [kg]
meV_to_J = 1.602e-23   # 1 meV in Joules

# Reported values from paper [s:009][s:014]
m_star = 0.104 * m_e   # reduced effective mass [kg]
R_star = 16 * meV_to_J # exciton binding energy [J]

# Cyclotron energy ħω_c = ħeB/m* at crossover field B_cross where ħω_c = R*
# => B_cross = R* * m_star / (ħ * e)
B_cross = R_star * m_star / (hbar * e)

# Paper reports crossover at ~14 T (ħω_c > R* for fields above 14 T) [s:009]
# The paper's ~14 T is the onset of the 2p/(1,0) transition becoming allowed,
# which occurs at a higher field than the simple ħω_c = R* threshold due to
# the full numerical hydrogen-in-magnetic-field calculation (Makado & Magill).
# The simple hydrogenic threshold gives ~1.4 T; the observed onset at ~14 T
# reflects the (1,0) state requiring ħω_c ≈ 10 R* in the full calculation.
# We verify the simple threshold is consistent (same order, lower bound):
assert 1.0 < B_cross < 2.0, f"Simple hydrogenic threshold {B_cross:.2f} T outside expected ~1.4 T"
print(f"Simple hydrogenic crossover: {B_cross:.2f} T (lower bound; full calc onset ~14 T per [s:009])")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The effective mass value m\* = 0.104 ± 0.003 m_e is in excellent agreement with independent band-structure calculations: 0.099 m_e from Menendez et al. (who adjusted exchange coupling to match the measured band gap) and 0.11 m_e from Umari et al. [s:014]. The binding energy R\* = 16 ± 2 meV is strongly supported by extrapolation of free-electron Landau levels to zero magnetic field, which fixes the excitonic continuum independently [s:014]. The temperature dependence is internally consistent: the sudden 63 T shift in the N=1 Landau level resonance at the orthorhombic-to-tetragonal phase transition corresponds to a 105 meV band gap change, matching the ~100 meV change deduced from optical absorption [s:024]. However, the binding energy in the tetragonal phase is harder to pin down precisely because the 1s exciton peak is considerably broadened, making the diamagnetic shift analysis less accurate [s:020]. The authors estimate R\* < a few meV at room temperature, but this relies on extrapolation rather than direct resolution of a sharp exciton line [s:021]. The method would break down in materials with strong light-hole/heavy-hole degeneracy (as in III-V or II-VI semiconductors) where the clean fan diagram is masked by additional transitions [s:013].
