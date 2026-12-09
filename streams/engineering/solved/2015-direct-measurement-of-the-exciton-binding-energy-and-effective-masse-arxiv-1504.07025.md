---
schema_version: '2.1'
id: ARXIV-1504.07025
kind: solved_problem
title: Direct measurement of the exciton binding energy and effective masses for charge
  carriers in organic–inorganic tri-halide perovskites
year: 2015
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e257f4ddf1606f5e1b76a609cc73254680e9b11db402a6bdd949ebc99ed089bd
one_sentence_insight: Ultra-high magnetic fields reconstruct hydrogenic exciton levels,
  making the 2p transition observable and enabling a global fit that independently
  pins binding energy and effective mass.
the_trick: Apply magnetic fields up to 150 T so the cyclotron energy exceeds the exciton
  binding energy, which reconstructs the hydrogenic level structure and makes the
  otherwise forbidden 2p transition allowed. Then perform a global fit using full
  numerical scaling of excitonic levels via γ = ħω_c / 2R*, simultaneously fitting
  both excitonic and free-carrier Landau transitions across the full field range,
  so that R* is constrained by the 2s transition and m* by the high-field Landau level
  slopes—two parameters dominated by very different parts of the data.
counterfactual: Without high-field access, only the 1s state is observable at low
  field, providing a single constraint for two unknowns (R* and m*), which yields
  inflated binding energies of 37–50 meV because the two parameters cannot be independently
  separated. The low-field approximation and poor resolution compound this identifiability
  failure.
enabling_conditions:
- Access to pulsed magnetic fields up to 65 T (long-pulse) and 150 T (fast-pulse)
  in Faraday configuration
- High-quality ~300-nm polycrystalline CH₃NH₃PbI₃ film measured at 2 K to minimize
  thermal broadening
- Availability of full numerical scaling calculations (Makado–Magill) for hydrogenic
  levels in high magnetic fields
- Simultaneous observability of both excitonic transitions (1s, 2s, 2p) and free-carrier
  Landau level transitions across the field range
problem_structure:
  objects: Hydrogen-like exciton states (1s, 2s, 2p) bound to a band edge in a direct-gap
    semiconductor, free-carrier inter-band Landau level transitions between van Hove
    singularities, and the dimensionless scaling parameter γ = ħω_c / 2R* governing
    the magnetic-field reconstruction of the exciton spectrum.
  unknown: 'Two coupled scalar parameters: the exciton binding energy R* and the reduced
    effective mass m* (from which individual electron and hole effective masses follow).'
  constraints: No analytical solution exists for the hydrogen atom in a high magnetic
    field, requiring full numerical calculations. At low fields the 2p transition
    is forbidden by selection rules, leaving only the 1s state as a single observable
    for two unknowns. The reduced mass enters via 1/m* = 1/m*_e + 1/m*_h, coupling
    the two carrier masses.
  objective: Simultaneously identify R* and m* by fitting a global numerical model
    to all observed excitonic and free-carrier transition energies across the full
    magnetic field range (0–150 T), exploiting the fact that different transitions
    constrain different parameters.
  regime: Low-temperature (2 K) orthorhombic phase of a direct-gap organic–inorganic
    perovskite in ultra-high magnetic fields (0–150 T), where the cyclotron energy
    ħω_c becomes comparable to or exceeds R*, entering the regime where hydrogenic
    levels are strongly reconstructed.
  invariants: The band gap E_g, the reduced effective mass m*, and the exciton binding
    energy R* are temperature- and field-independent material constants (within a
    given crystallographic phase). The Landau level separation scales linearly with
    B/m*, providing a field-independent constraint on m*.
failed_attempts:
- approach: Photoluminescence-based measurements of exciton binding energy
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Previous photoluminescence-based measurements could not make an accurate
    direct spectroscopic determination of R* because the technique lacked the resolution
    and independent constraints needed to separate the binding energy from other spectral
    features.
  span: s:005
- approach: Low-field magneto-absorption fitting of only the 1s exciton state
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Earlier spectroscopic values of 30–50 meV were deduced by fitting
    only the 1s state without an independent measurement of the effective mass, using
    only a low magnetic field approximation and with much poorer experimental resolution,
    leaving two unknowns underdetermined by a single observable.
  span: s:014
- approach: Analytical extraction of exciton parameters from magnetic field dependence
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: No analytical solution exists for the hydrogen atom in a high magnetic
    field, so extracting accurate values from the magnetic field dependence of transition
    energies requires full numerical calculations that were not previously applied
    to this problem.
  span: s:011
operator_interface:
  requires:
  - A two-parameter spectral model (binding energy R* and reduced effective mass m*)
    whose low-field observables depend on only one combined parameter, making the
    system underdetermined at low coupling strength.
  - A tunable external control parameter (field, strain, pressure) that can be driven
    far enough to break the degeneracy and reveal a second independent spectral feature.
  - A numerical scaling function (no closed-form solution) that maps the dimensionless
    coupling ratio γ to the full spectrum of transition energies.
  - Access to both bound-state and continuum (free-carrier) transitions in the same
    spectral window for simultaneous fitting.
  produces:
  - Two independently constrained physical parameters (R* and m*) from a single global
    fit, each dominated by a distinct region of the data.
  - A validated hydrogenic (or non-hydrogenic) energy-level assignment across the
    full coupling range.
  conflicts_with:
  - Systems where spectral lines are too broadened (e.g., across a structural phase
    transition) to resolve individual transitions, collapsing the independent constraints
    back into one.
  - Systems where the binding energy is so large that the cyclotron energy never exceeds
    it within the accessible parameter range, leaving the second transition permanently
    forbidden.
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: external_field_degeneracy_breaking_global_fit
  abstract_form: 'Drive a two-parameter spectral system into a regime where a previously
    forbidden or degenerate transition becomes observable, then perform a global fit
    across the full parameter range using a numerical scaling function to independently
    resolve both parameters from spectrally distinct regions of the data.

    '
  before_state: 'A two-parameter physical system (binding energy R* and reduced mass
    m*) whose spectral observables at low external field depend on only a single combined
    combination of the two parameters, rendering the system underdetermined from spectroscopy
    alone.

    '
  obstacle: 'At low external field strength, a key transition is symmetry-forbidden
    (selection-rule suppressed), leaving only one observable constraint for two unknowns;
    no analytical solution exists for the full field-dependent spectrum, and low-field
    approximations cannot separate the two parameters, yielding inflated or degenerate
    estimates.

    '
  transformation: 'Apply an external control parameter (magnetic field) far beyond
    the regime where the forbidden transition becomes allowed (cyclotron energy exceeds
    binding energy, ħω_c > R*), reconstructing the full level structure. Then perform
    a simultaneous global fit of all observed transitions—both bound-state and continuum—using
    a dimensionless scaling function γ = ħω_c / 2R* evaluated numerically, so that
    each parameter is constrained by a distinct, non-overlapping region of the data.

    '
  invariant_exploited: 'The hydrogenic scaling structure: all transition energies
    are universal functions of the single dimensionless parameter γ, meaning that
    once γ is scanned over a wide range, the spectral positions of different transitions
    (1s, 2s, 2p, Landau levels) become sensitive to R* and m* in orthogonal ways—the
    2s/1s separation constrains R* while the Landau-level slope constrains m*—breaking
    the degeneracy without requiring additional independent measurements.

    '
  cost_paid: 'Requires access to extreme external field strengths (up to 150 T pulsed),
    cryogenic temperatures (~2 K), and full numerical (non-analytical) computation
    of the energy-level scaling function; the fit is sensitive to spectral broadening
    and phase transitions that can obscure individual transition assignments.

    '
  preconditions:
  - The system must exhibit hydrogen-like bound states whose energy levels follow
    a known scaling function of a dimensionless coupling parameter.
  - An external control parameter must exist that can be tuned to make previously
    forbidden transitions observable within experimentally accessible ranges.
  - Both bound-state and continuum transitions must be spectrally resolvable in the
    same measurement window.
  - The spectral linewidth must be narrow enough (low temperature, high crystalline
    quality) to resolve individual transitions across the full field range.
  failure_modes:
  - If spectral broadening (from phase transitions, disorder, or temperature) exceeds
    the transition spacing, individual lines merge and the independent constraints
    collapse.
  - If the binding energy is so large that the accessible field range never satisfies
    ħω_c > R*, the forbidden transition remains unobservable and the system stays
    underdetermined.
  - If the system is non-hydrogenic (e.g., due to dielectric screening or effective-dimensionality
    changes), the assumed scaling function is wrong and the global fit yields biased
    parameters.
  - If the two parameters are not sufficiently decoupled across the data range (e.g.,
    narrow field window), the fit becomes ill-conditioned and parameter uncertainties
    blow up.
sources:
- id: ARXIV-1504.07025
  title: Direct measurement of the exciton binding energy and effective masses for
    charge carriers in organic–inorganic tri-halide perovskites
  url: https://doi.org/10.1038/nphys3357
solves:
- P-direct-measurement-of-the-exciton-binding-energy-and-eff
uses:
- high-field-spectral-degeneracy-lifting
- global-multi-transition-parameter-fitting
breaks_obstacle:
- underdetermined-two-parameter-spectral-fit
- forbidden-transition-opacity-at-low-coupling
depends_on: []
combines_with:
- ARXIV-1403.4270
- ARXIV-1404.2331
provenance:
  memory_snapshot_sha: e8cdefd0ce12
  domain_engineer:
    role: eng-06
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 63.46
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The exciton binding energy in CH₃NH₃PbI₃ is only 16 ± 2 meV at low temperature—over three times smaller than previously assumed—because high magnetic fields resolve the full hydrogenic exciton fan and free-carrier Landau level transitions simultaneously, enabling a global fit that independently constrains both binding energy and reduced effective mass [s:002][s:009].
- **The Trick:** Apply magnetic fields up to 150 T so that the cyclotron energy exceeds the exciton binding energy (ħω_c > R*), which reconstructs the hydrogenic levels and makes the otherwise forbidden 2p transition observable, providing a strong independent constraint on R* [s:007][s:011].
- **Counterfactual:** Without high-field access, fitting only the 1s state at low field with no independent effective-mass measurement yields inflated binding energies of 37–50 meV, because the low-field approximation and poor resolution cannot separate the two parameters [s:014].

## 1. What Was the Problem?

The exciton binding energy (R*) of the archetypal perovskite CH₃NH₃PbI₃ was both difficult to measure directly and deeply controversial, with literature values spanning 2 to 55 meV [s:005]. This parameter is fundamental because it determines whether photovoltaic devices operate via bound excitons or spontaneous free-carrier generation following light absorption [s:002]. The effective masses of electrons and holes also remained unmeasured directly, despite being crucial for interpreting spectroscopic measurements and time-resolved experiments [s:005]. Without accurate values for both R* and the reduced effective mass m*, the photophysics governing device performance could not be understood, and the apparent contradiction between reports of sizeable exciton binding energies and recent observations of free-carrier behavior remained unresolved [s:025].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous photoluminescence-based measurements could not make an accurate direct spectroscopic determination of R* [s:005]. Earlier spectroscopic values of 30–50 meV were deduced by fitting only the 1s state without an independent measurement of the effective mass, using only a low magnetic field approximation and with much poorer experimental resolution [s:014]. The fundamental bottleneck is that no analytical solution exists for the hydrogen atom in a high magnetic field, so extracting accurate values from the magnetic field dependence of transition energies requires full numerical calculations [s:011]. At low fields the 2p exciton transition is forbidden and cannot be observed, leaving only the 1s state as a constraint—insufficient to independently determine both R* and m* [s:007].

## 3. What Solution Worked

The team used very high magnetic fields (up to 65 T long-pulse and 150 T fast-pulse) in the Faraday configuration to perform inter-band magneto-absorption spectroscopy on a ~300-nm thick polycrystalline CH₃NH₃PbI₃ film at 2 K [s:006][s:028]. At high fields the cyclotron energy exceeds R*, reconstructing the hydrogenic levels and making the 2p transition allowed [s:007]. They then performed a global fit using the Makado and Magill numerical scaling of excitonic energy levels via the dimensionless parameter γ = ħω_c / 2R*, simultaneously fitting both excitonic and free-carrier interband transitions across the full field range [s:011]. The two parameters are dominated by very different parts of the data set: the 2s transition strongly constrains R*, while the slope and separation of high-field Landau levels strongly constrain m* [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. A ~300-nm polycrystalline CH₃NH₃PbI₃ film was deposited on glass and measured at 2 K in magnetic fields up to 65 T using a long (500 ms) pulsed field magnet in the Faraday configuration [s:006][s:027].
2. At the band edge (~1.6 eV), hydrogen-like exciton states dominate; at higher energies, free-carrier interband transitions between van Hove singularities at the bottom of Landau levels appear with energies determined by E_g, Landau quantum number N, and reduced effective mass m* [s:006].
3. Above 20 T, a second absorption grows rapidly, attributed to the 2p exciton and the first free-electron inter-band Landau level transition, because the 2p state becomes allowed once ħω_c > R* [s:007].
4. The separation between Landau levels at 65 T immediately estimates m* ≈ 0.1 m_e to within a few per cent, while the 1s–2s separation at 10 T (15 meV) gives R* of order 20 meV [s:009].
5. A full global fit using Makado and Magill numerical calculations with γ = ħω_c / 2R* was applied to data spanning 0–150 T, adjusting m* and R* to fit all excitonic and free-carrier transitions simultaneously [s:011].
6. The fit yields m* = 0.104 ± 0.003 m_e and R* = 16 ± 2 meV, with the two parameters constrained by very different parts of the data and not strongly interdependent [s:014][s:013].
7. In the tetragonal (room-temperature) phase, the same analysis gives m* = 0.104 ± 0.005 m_e with a binding energy of only a few meV, confirming a critical collapse of R* at higher temperatures [s:018][s:021].

## 5. Concrete Walkthrough / Core Equation

The core relation is the reduced effective mass formula: 1/m* = 1/m*_e + 1/m*_h, where m*_e and m*_h are the electron and hole effective masses [s:006]. The paper reports m* = 0.104 m_e [s:014]. If we assume a symmetric band structure (as suggested by calculations [s:006]), then m*_e = m*_h = m*, giving 1/m* = 2/m*_single, so each carrier mass is 2 × 0.104 = 0.208 m_e. We verify this algebraic identity below. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Reduced effective mass from paper: m* = 0.104 m_e [s:014]
m_star_reduced = 0.104  # in units of m_e

# Symmetric band assumption: m*_e = m*_h = m_single [s:006]
# 1/m* = 1/m_e_single + 1/m_h_single = 2/m_single
m_single = 2.0 * m_star_reduced  # = 0.208 m_e

# Verify the reduced mass formula identity
m_e_val = 1.0
m_e_single = m_single * m_e_val
m_h_single = m_single * m_e_val
m_star_check = 1.0 / (1.0 / m_e_single + 1.0 / m_h_single)

assert np.isclose(m_star_check, m_star_reduced, atol=1e-12), \
    f"Reduced mass identity failed: {m_star_check} != {m_star_reduced}"
```

## 6. Verification & Where It Breaks

The measured m* = 0.104 ± 0.003 m_e is in good agreement with recent calculations predicting 0.099 m_e (Menendez et al.) and 0.11 m_e (Umari et al.) [s:014]. The binding energy R* = 16 ± 2 meV is strongly supported by extrapolation of free electron transitions to zero magnetic field, which fixes the excitonic continuum [s:014]. The sudden shift in resonance position of 63 T at the phase transition corresponds to a band gap change of 105 meV from the N=1 resonance slope (1.67 meV/T), consistent with the ~100 meV change deduced from absorption, confirming the magneto-spectroscopy measures the same fundamental band structure [s:024]. The approach breaks down in the tetragonal phase where the 1s exciton is considerably more broadened, making accurate analysis of the diamagnetic shift difficult, and the binding energy becomes harder to fit precisely because the absolute energy of the 1s state is less certain and requires knowledge of scattering processes and the dielectric function [s:020].
