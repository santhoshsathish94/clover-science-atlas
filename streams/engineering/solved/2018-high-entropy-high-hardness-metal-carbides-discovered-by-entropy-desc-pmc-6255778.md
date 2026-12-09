---
schema_version: '2.1'
id: PMC-6255778
kind: solved_problem
title: High-entropy high-hardness metal carbides discovered by entropy descriptors
year: 2018
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0f2f0d2a2ea24f98c5b77c4d4b7c9323814a32f0860a19366ec92b4603223f6b
one_sentence_insight: The inverse standard deviation of zero-temperature DFT formation
  enthalpies across random supercell configurations predicts which five-metal carbide
  compositions form single-phase high-entropy solids.
the_trick: Instead of computing full finite-temperature free energies, the authors
  generate 49 random 10-atom-cell configurations per composition, compute only their
  zero-temperature DFT formation enthalpies, and take the standard deviation σ of
  that energy spectrum. The descriptor EFA = 1/σ captures configurational entropy
  propensity because a narrow energy spread means many metastable configurations are
  thermally accessible, promoting single-phase disorder at synthesis temperature.
counterfactual: Without EFA, screening 56 five-metal carbide compositions would require
  prohibitively expensive Monte Carlo or nested-sampling entropy calculations, or
  depend on CALPHAD databases that lack experimental thermodynamic data for these
  novel systems.
enabling_conditions:
- Rock-salt parent lattice (Fm-3m,
- AFLOW-POCC Hermite normal form superlattice generation enables systematic enumeration
  of distinct 10-atom-cell configurations
- VASP DFT with PBE-GGA and dense k-point meshes yields reliable zero-temperature
  formation enthalpies at tractable cost
- Eight candidate refractory metals (Hf, Nb, Mo, Ta, Ti, V, W, Zr) span a chemically
  coherent set with compatible atomic radii and electronic structure
- Ball milling and spark plasma sintering at 2200 °C provide a uniform experimental
  protocol enabling fair XRD comparison across compositions
problem_structure:
  objects: Five-metal carbide compositions drawn from eight candidate transition metals
    on a rock-salt lattice, each represented by an ensemble of 49 random 10-atom-cell
    supercell configurations with associated zero-temperature DFT formation enthalpies.
  unknown: A scalar ranking (EFA = 1/σ) for each of 56 five-metal compositions that
    predicts whether the composition will form a homogeneous single-phase high-entropy
    carbide at synthesis temperature.
  constraints: 'Each configuration must be a distinct symmetry-inequivalent arrangement
    of five cations on the rock-salt cation sublattice with carbon at full occupancy;
    formation enthalpies are zero-temperature values; the parent lattice is fixed
    as rock-salt (Fm-3m, #225).'
  objective: Maximize predictive accuracy of single-phase formation by finding a cheap,
    computable descriptor that correlates with experimental phase homogeneity (measured
    via lattice distortion ε from Williamson–Hall XRD analysis).
  regime: Finite-temperature configurational disorder in equimolar or near-equimolar
    five-component refractory metal carbides at synthesis temperatures near 2200 °C,
    screened computationally at T = 0 K.
  invariants: 'The rock-salt parent lattice symmetry (Fm-3m, #225) and the number
    of configurations per composition (49) are held fixed; the DFT functional (PBE-GGA)
    and computational parameters are uniform across all compositions, ensuring EFA
    values are directly comparable.'
failed_attempts:
- approach: Monte Carlo with Wang-Landau sampling or nested sampling for full free-energy
    computation
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Configurational entropy requires sampling the full density of states
    above the ground state, which scales exponentially with system size and composition
    complexity, making it computationally infeasible for screening 56 distinct five-metal
    compositions.
  span: s:005
- approach: CALPHAD thermodynamic modeling
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: CALPHAD depends critically on the availability of sufficient experimental
    thermodynamic data, which does not exist for novel high-entropy carbide compositions
    that have never been synthesized or characterized.
  span: s:005
operator_interface:
  requires:
  - A discrete set of candidate configurations sampled from a known parent lattice
    with known site-occupancy probabilities
  - A scalar energy functional (formation enthalpy or equivalent) computable per configuration
    at zero temperature
  - A combinatorial candidate space large enough that exhaustive entropy evaluation
    is infeasible
  produces:
  - A scalar ranking descriptor (inverse spectral width) that orders candidates by
    propensity to form homogeneous single-phase disordered structures at finite temperature
  - A cheap surrogate for full free-energy or density-of-states computation, requiring
    only zero-temperature energies
  conflicts_with:
  - Systems where the parent lattice assumption is invalid or where sublattice disorder
    on non-primary sites dominates phase stability
  - Systems where the energy landscape is multi-modal with distinct basins not captured
    by a single parent lattice sampling
  - Compositions where configurational entropy is not the dominant stabilizing mechanism
    (e.g., electronic or magnetic ordering drives phase selection)
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Sample N random configurations from a combinatorial candidate space,
    compute a scalar energy for each, and use the inverse of the energy distribution''s
    standard deviation as a cheap surrogate for the propensity of the system to remain
    disordered at finite temperature.

    '
  before_state: 'A large combinatorial space of M candidate compositions, each admitting
    exponentially many microstates on a known parent lattice, with no tractable method
    to compute finite-temperature free energies or configurational entropies.

    '
  obstacle: 'Exact configurational entropy requires sampling the full density of states
    above the ground state, which scales exponentially with system size and composition
    complexity; experimental thermodynamic databases are absent for novel compositions,
    blocking CALPHAD-style approaches.

    '
  transformation: 'For each candidate composition, generate N random configurations
    on the parent lattice, compute zero-temperature formation energies {H_i}, calculate
    σ = std({H_i}), and rank by EFA = 1/σ. Narrow spectral width (high EFA) implies
    low energy cost to access metastable configurations, promoting configurational
    randomness at synthesis temperature.

    '
  invariant_exploited: 'The width of the zero-temperature energy spectrum of random
    configurations serves as a proxy for the density of accessible states near the
    ground state; a narrow spectrum implies a high density of low-energy metastable
    states, which at finite temperature maps to entropic stabilization of disorder—a
    concentration-of-measure argument linking spectral dispersion to configurational
    accessibility.

    '
  cost_paid: 'N DFT single-point calculations per candidate composition (N = 49 in
    the source), plus combinatorial enumeration of random supercell configurations;
    the descriptor is a zero-temperature proxy and does not capture vibrational, electronic,
    or finite-temperature entropic contributions beyond the spectral-width heuristic.

    '
  preconditions:
  - A single parent lattice structure with known site symmetries and occupancy constraints
    must be identifiable for all candidate compositions
  - The scalar energy functional must be computable at zero temperature with controlled
    numerical error (e.g., DFT with consistent settings)
  - The number of sampled configurations N must be large enough for the standard deviation
    to converge as a stable statistic
  - Configurational entropy must be the dominant or a significant stabilizing mechanism
    for single-phase formation
  failure_modes:
  - If the parent lattice assumption is wrong (e.g., multiple competing parent structures
    exist), the sampled configurations miss the true low-energy manifold and σ becomes
    uninformative
  - If phase stability is driven by non-configurational mechanisms (electronic, magnetic,
    covalent bonding order), the spectral width of random configurations does not
    capture the relevant physics
  - The descriptor is a relative ranking tool, not an absolute predictor; it cannot
    distinguish between compositions that are both marginally stable without experimental
    calibration
  - Carbon or interstitial sublattice disorder, if significant, is not captured when
    only primary-site occupancies are randomized
sources:
- id: PMC-6255778
  title: High-entropy high-hardness metal carbides discovered by entropy descriptors
  url: https://doi.org/10.1038/s41467-018-07160-7
solves:
- P-high-entropy-high-hardness-metal-carbides-discovered-by-
uses:
- random-configuration-spectral-sampling
- inverse-dispersion-as-stability-rank
breaks_obstacle:
- exponential-scaling-of-entropy-computation
- missing-experimental-thermodynamic-database
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d8965b8fe6b7
  domain_engineer:
    role: eng-06
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 52.51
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
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The standard deviation σ of the energy spectrum of configurationally randomized carbide supercells, inverted as EFA = σ⁻¹, quantitatively predicts which five-metal compositions will form homogeneous high-entropy single phases at synthesis temperature [s:008][s:020].
- **The Trick:** Rather than computing full free energies via Monte Carlo or CALPHAD, the authors compute only zero-temperature DFT formation enthalpies for 49 random 10-atom-cell configurations per composition and use their spectral width as a proxy for configurational entropy propensity [s:006][s:007].
- **Counterfactual:** Without EFA, screening 56 five-metal carbide compositions would require prohibitively expensive Monte Carlo or nested-sampling entropy calculations, or depend on CALPHAD databases that lack sufficient experimental data for these novel systems [s:005].

## 1. What Was the Problem?

The combinatorial explosion of possible high-entropy materials makes it extremely difficult to predict which multi-component compositions will actually form a single-phase disordered crystal stabilized by configurational entropy [s:002]. For refractory metal carbides specifically, the space of possible five-metal combinations from eight candidate metals (Hf, Nb, Mo, Ta, Ti, V, W, Zr) yields 56 distinct compositions, each requiring expensive ab-initio evaluation to determine synthesizability [s:010]. Super-hard transition metal carbides are known since the 1930s to exhibit solid solution and high melting temperatures, with Ta₄HfC₅ reaching T_m ~ 4263 K, yet systematic computational discovery of new compositions remained blocked [s:004]. The challenge is both fundamental—entropy is difficult to parameterize computationally—and practical: experimental synthesis of wrong candidates wastes resources on multi-phase products [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Entropy is a very difficult quantity to parameterize when searching through immense candidate spaces, even with efficient computational methods like Monte Carlo with Wang-Landau sampling or nested sampling formalisms [s:005]. CALPHAD has been applied successfully to some systems but depends critically on the availability of sufficient experimental thermodynamic data, which does not exist for novel high-entropy carbide compositions [s:005]. The hindrance is that configurational entropy requires sampling the full density of states above the ground state, which scales exponentially with system size and composition complexity [s:007]. Without a cheap, reliable descriptor that captures the underlying mechanism of single-phase formation propensity, high-throughput computational screening of the 56 five-metal carbide compositions was infeasible [s:006].

## 3. What Solution Worked

The authors formulated the Entropy-Forming-Ability (EFA) descriptor, defined as EFA(N) ≡ {σ[spectrum(H_i(N))]_{T=0}}⁻¹, where σ is the standard deviation of formation enthalpies across 49 randomly generated 10-atom-cell configurations for each N-metal composition [s:008]. A narrow energy spectrum implies low energy cost for accessing metastable configurations, promoting randomness at finite temperature (high EFA), while a wide spectrum suggests strong preference for ordered phases (low EFA) [s:006][s:009]. The descriptor is measured in (eV/atom)⁻¹ and was computed for all 56 five-metal compositions using AFLOW-POCC Hermite normal form superlattice generation and VASP DFT with PBE functional [s:010][s:031]. Nine candidates spanning the full EFA range were selected for experimental synthesis via ball milling and spark plasma sintering at 2200 °C [s:010][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Configuration generation:** AFLOW-POCC generates 49 distinct 10-atom-cell configurations per five-metal composition from the rock-salt parent lattice (Fm3̄m, #225), with each cation site having 0.2 occupancy probability for each of five metals and carbon at full occupancy [s:030].
2. **DFT energy evaluation:** Each configuration's formation enthalpy is computed using VASP with PBE-GGA, projector augmented wave potentials, ≥8000 k-points per reciprocal atom, and plane-wave cutoff ≥1.4× constituent pseudopotential values [s:031].
3. **EFA computation:** The standard deviation σ of the 49 formation enthalpies is calculated; EFA = 1/σ ranks compositions by propensity to form single-phase high-entropy carbides [s:008][s:009].
4. **Experimental validation:** Nine compositions (3 highest EFA, 2 lowest EFA, 4 intermediate) are ball-milled and SPS-sintered at 2200 °C; XRD confirms six form single rock-salt phases while three show secondary phases [s:010][s:017].
5. **Correlation quantification:** Williamson–Hall analysis of XRD peak broadening yields lattice distortion ε; the Pearson correlation of EFA⁻¹ with ε is 0.97 and Spearman rank correlation is 0.98, confirming EFA as a reliable synthesizability descriptor [s:020].
6. **Mechanical enhancement:** Disorder-enhanced hardness reaches 32 GPa for HfNbTaTiZrC₅ (~50% above Rule-of-Mixtures prediction) and 33 GPa for HfTaTiWZrC₅, exceeding binary precursor values [s:028][s:022].

## 5. Concrete Walkthrough / Core Equation

Consider a toy system with three configurations having formation enthalpies H₁ = 0.10, H₂ = 0.20, H₃ = 0.30 eV/atom (shifted so ground state is at zero). The EFA descriptor is the inverse of their standard deviation [s:008]. We verify the formula EFA = 1/σ where σ = √(Σ(Hᵢ − H̄)²/n) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy formation enthalpies (eV/atom) for 3 configurations
H = np.array([0.10, 0.20, 0.30])

# Compute mean and standard deviation
H_mean = np.mean(H)
sigma = np.sqrt(np.sum((H - H_mean)**2) / len(H))

# EFA is inverse of sigma
EFA = 1.0 / sigma

# Verify: mean = 0.20, sigma = sqrt(((0.1)^2 + 0 + (0.1)^2)/3) = sqrt(0.02/3)
expected_sigma = np.sqrt(0.02 / 3.0)
expected_EFA = 1.0 / expected_sigma

assert np.isclose(sigma, expected_sigma, rtol=1e-12), f"sigma mismatch: {sigma}"
assert np.isclose(EFA, expected_EFA, rtol=1e-12), f"EFA mismatch: {EFA}"
# EFA ≈ 12.12 (eV/atom)^-1 for this toy system
print(f"Toy EFA = {EFA:.4f} (eV/atom)^-1")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The EFA descriptor was validated experimentally: six of nine synthesized compositions formed single rock-salt phases, with the three lowest-EFA compositions (HfMoVWZrC₅ at 37 (eV/atom)⁻¹, HfMoTiWZrC₅ at 38 (eV/atom)⁻¹, and HfMoTaWZrC₅) showing multiple secondary phases in XRD [s:010][s:017]. The Pearson correlation of 0.97 between EFA⁻¹ and lattice distortion ε confirms quantitative predictive power [s:020]. However, the Williamson–Hall formalism does not provide particularly accurate absolute values of ε, only relative homogeneity comparisons between similarly processed samples [s:020]. The descriptor assumes the rock-salt parent lattice and does not account for carbon sublattice disorder or reciprocal systems like Ta_xHf_{1−x}C_{1−y} [s:014]. Additionally, computational hardness models (Chen, Teter, Tian) do not consider plastic deformation mechanisms in inhomogeneous systems and thus underestimate experimental values, meaning the mechanical enhancement from disorder is not captured by EFA alone [s:024][s:034].
