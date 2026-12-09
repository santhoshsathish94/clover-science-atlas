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
one_sentence_insight: The inverse standard deviation of zero-temperature formation energies across randomized
  supercell configurations reliably predicts which multi-metal carbide compositions form single-phase
  crystals.
the_trick: Instead of computing full thermodynamic entropy via expensive Monte Carlo or CALPHAD, generate
  49 random 10-atom supercell configurations per composition, compute their DFT formation enthalpies,
  and take the inverse of the standard deviation σ as a synthesizability proxy. A narrow energy spectrum
  means low cost to access metastable configurations, which promotes configurational disorder at finite
  temperature and single-phase stability.
counterfactual: Without the EFA descriptor, screening 56 five-metal carbide compositions would have required
  prohibitively expensive full free-energy calculations (Wang-Landau Monte Carlo or nested sampling) for
  each candidate, or CALPHAD parameterizations that depend on existing experimental data—circular for
  discovering entirely new compositions.
enabling_conditions:
- AFLOW-POCC algorithm can systematically enumerate unique symmetry-distinct configurations on a known
  parent lattice (rock-salt Fm3̄m)
- DFT with PBE functional and dense k-point meshes (≥8000 k-points per reciprocal atom) provides accurate
  zero-temperature formation enthalpies for small supercells
- The parent crystal structure (rock-salt) is known a priori, allowing configuration generation on a fixed
  lattice
- Spark-plasma sintering at 2200 °C under 30 MPa provides sufficient thermal activation for entropy-stabilized
  phase formation during synthesis
problem_structure:
  objects: N-metal carbide compositions drawn from a pool of 8 refractory metals (Hf, Nb, Mo, Ta, Ti,
    V, W, Zr) plus carbon, each candidate represented as a set of 49 configurationally randomized 10-atom
    supercells on the rock-salt lattice with DFT-computed formation enthalpies.
  unknown: A binary classification map from each 56-member composition set to {single-phase, multi-phase},
    or equivalently a continuous ranking of synthesizability.
  constraints: 'All candidates share the same rock-salt parent structure (spacegroup Fm3̄m, #225) with
    metal occupancy 0.2 and carbon occupancy 1.0; configurations must be symmetry-distinct; DFT energies
    are zero-temperature only (no explicit vibrational or electronic entropy).'
  objective: Maximize predictive accuracy of single-phase formation using a descriptor computable from
    zero-temperature DFT energies alone, avoiding full free-energy integration.
  regime: Zero-temperature DFT regime on small (10-atom) supercells; finite-temperature entropy effects
    are inferred indirectly from the energy spectrum spread rather than computed explicitly.
  invariants: The parent lattice symmetry (Fm3̄m) and stoichiometric constraint (5 metals at 0.2 occupancy,
    C at 1.0) are fixed across all candidates; the EFA descriptor depends only on the distribution of
    formation enthalpies, not on any single configuration's absolute energy.
failed_attempts:
- approach: Wang-Landau Monte Carlo or nested sampling for full free-energy computation
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Entropy is described as "a very difficult quantity to parameterize when searching through
    the immense space of candidates" even with these efficient computational methods, making per-candidate
    screening prohibitively expensive across 56 compositions.
  span: s:005
- approach: CALPHAD (CALculation of PHAse Diagrams) thermodynamic modeling
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: CALPHAD approaches are "dependent on the availability of sufficient experimental data,"
    which is circular when the goal is discovering entirely new compositions with no prior experimental
    measurements.
  span: s:005
operator_interface:
  requires:
  - A discrete combinatorial configuration space over a fixed lattice template with N >= 5 principal species
    at known sublattice occupancies
  - A fast scalar energy evaluator (e.g., DFT or surrogate) that can score individual configurations without
    computing full free-energy surfaces
  - Ability to enumerate or sample a representative set of randomized configurations on the target lattice
  produces:
  - A scalar ranking score (inverse spectral spread) that orders candidate compositions by predicted single-phase
    synthesizability
  - A continuous descriptor in physical units (eV/atom)^-1 enabling threshold-based binary classification
  conflicts_with:
  - Systems where the ground-state energy is degenerate or ill-defined (e.g., competing polymorphs with
    near-zero energy difference)
  - Composition spaces where the number of distinct species is below the entropy-stabilization threshold
    (N < 5), where configurational entropy is insufficient to stabilize a single phase regardless of spectral
    spread
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: inverse_spectral_spread_screening
  abstract_form: 'Sample a finite ensemble of randomized configurations on a fixed lattice, compute a
    scalar energy for each, and use the inverse of the ensemble''s standard deviation as a ranking score
    that predicts which members of a combinatorial candidate space will form a homogeneous single-phase
    outcome.

    '
  before_state: 'A large combinatorial space of N-component compositions on a shared lattice template,
    with no fast way to determine which compositions will yield a single homogeneous phase versus multiphase
    decomposition; full thermodynamic entropy computation is intractable for each candidate.

    '
  obstacle: 'The free-energy difference driving phase homogeneity depends on the full density of states
    of a high-dimensional configuration space, which is exponentially expensive to compute exactly (via
    Monte Carlo, nested sampling, or CALPHAD) and requires experimental calibration data that does not
    exist for novel compositions.

    '
  transformation: 'For each candidate composition, generate M random configurations on the lattice, compute
    their zero-temperature formation energies, and take EFA = 1/σ where σ is the standard deviation of
    the energy spectrum. Rank all candidates by EFA; high EFA (narrow spectrum) predicts single-phase
    stability.

    '
  invariant_exploited: 'A narrow energy spread across random configurations implies that many metastable
    states are thermally accessible at low energy cost, which promotes configurational disorder and single-phase
    stabilization at finite temperature—linking a zero-temperature spectral statistic to a finite-temperature
    phase-stability outcome.

    '
  cost_paid: 'M full energy evaluations per candidate (M = 49 in the source, each requiring DFT relaxation
    with dense k-point grids); the 10-atom supercell is the minimum stoichiometric cell and may under-resolve
    the true thermodynamic density of states, introducing a systematic finite-size approximation error.

    '
  preconditions:
  - All candidate compositions share a common lattice template and sublattice structure so that random
    configurations are comparable
  - The scalar energy evaluator is deterministic and reproducible across configurations of the same composition
  - The number of principal species N is large enough that configurational entropy can compete with enthalpic
    ordering tendencies
  failure_modes:
  - Compositions with off-stoichiometry or vacancy-driven stabilization (e.g., sub-stoichiometric carbon)
    are not captured because the descriptor assumes fixed sublattice occupancies
  - Finite supercell size underestimates the true spectral spread, potentially mis-ranking compositions
    whose energy distributions have long tails only visible at larger cell sizes
  - The descriptor is a zero-temperature proxy; systems where vibrational or magnetic entropy dominates
    phase stability will be mis-ranked
  - Williamson-Hall lattice-distortion validation is only reliable for similarly processed samples, limiting
    cross-lab reproducibility of the correlation
sources:
- id: PMC-6255778
  title: High-entropy high-hardness metal carbides discovered by entropy descriptors
  url: https://doi.org/10.1038/s41467-018-07160-7
solves:
- P-high-entropy-high-hardness-metal-carbides-discovered-by-
uses:
- random-configuration-spectral-sampling
- inverse-standard-deviation-as-synthesizability-proxy
- combinatorial-space-ranking-via-cheap-descriptor
breaks_obstacle:
- intractable-entropy-computation-in-large-composition-space
- circular-dependency-on-experimental-data-for-novel-candidates
depends_on: []
combines_with:
- PMC-5988827
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 49.25
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The standard deviation of the energy spectrum of configurationally randomized structures—termed the Entropy-Forming-Ability (EFA) descriptor—reliably predicts which five-metal carbide compositions will form homogeneous single-phase crystals versus multi-phase mixtures [s:006][s:008].
- **The Trick:** Rather than computing full thermodynamic entropy via expensive Monte Carlo or CALPHAD, the authors compute only the zero-temperature energy spread σ of 49 randomly generated 10-atom supercell configurations per composition and take its inverse as a synthesizability proxy: narrow spectrum → high EFA → single phase likely [s:007][s:008][s:010].
- **Counterfactual:** Without the EFA descriptor, screening 56 five-metal carbide compositions would have required brute-force Monte Carlo or nested-sampling entropy calculations, which are "a very difficult quantity to parameterize when searching through the immense space of candidates" [s:005].

## 1. What Was the Problem?

High-entropy materials—crystalline single phases stabilized by configurational entropy with five or more principal elements—exhibit remarkable properties including yield stress >1 GPa, high hardness, and superconductivity [s:003]. However, the combinatorial space of possible compositions is enormous, making it extremely difficult to predict which combinations will actually form a homogeneous single phase versus decomposing into multiple secondary phases [s:002]. For refractory metal carbides specifically, known super-hard transition metal carbides have been studied since the 1930s, and compositions like Ta₄HfC₅ exhibit melting points near 4263 K [s:004]. The challenge was to computationally screen the space of five-metal carbides from eight refractory metals (Hf, Nb, Mo, Ta, Ti, V, W, Zr) plus carbon—yielding 56 possible compositions—and identify which ones would experimentally succeed [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck is entropy itself: it is "a very difficult quantity to parameterize when searching through the immense space of candidates" even with efficient computational methods like Wang-Landau Monte Carlo or nested sampling [s:005]. CALPHAD approaches have been applied successfully but are "dependent on the availability of sufficient experimental data," which is circular for discovering entirely new compositions [s:005]. Without a fast, data-free descriptor that captures whether a given N-metal composition will disorder or order, each candidate would require prohibitively expensive full free-energy calculations. The paper notes that for carbides, the metal carbide precursors have "very strong covalent/ionic bonds" and are enthalpy-stabilized, making the entropic stabilization even harder to predict from first principles alone [s:014].

## 3. What Solution Worked

The authors formulated the Entropy-Forming-Ability (EFA) descriptor, defined as the inverse of the standard deviation σ of the energy spectrum of configurationally randomized structures above the zero-temperature ground state [s:008]. For each of the 56 five-metal compositions, the AFLOW-POCC algorithm generated 49 distinct 10-atom-cell configurations using Hermite normal form superlattices, and DFT (PBE functional, ≥8000 k-points per reciprocal atom) computed each configuration's formation enthalpy [s:010][s:031]. The EFA is then EFA(N) ≡ {σ[spectrum(Hᵢ(N))]_{T=0}}⁻¹, measured in (eV/atom)⁻¹ [s:008]. Nine compositions were selected for experimental synthesis: three highest-EFA, two lowest-EFA, and four intermediate [s:010]. Experiment confirmed that the top six EFA compositions formed single rock-salt phases while the bottom three showed multiple secondary phases [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Generate configurations:** For each five-metal composition, AFLOW-POCC produces 49 unique 10-atom supercell configurations on the rock-salt lattice (spacegroup Fm3̄m, #225), with each metal at 0.2 occupancy and carbon at 1.0 occupancy [s:030].
2. **Compute DFT energies:** Each configuration is fully relaxed using PBE/GGA with projector augmented-wave potentials and ≥8000 k-points per reciprocal atom [s:031].
3. **Calculate EFA:** The standard deviation σ of the 49 formation enthalpies is computed; EFA = 1/σ [s:008]. A narrow energy spread means low cost to access metastable configurations, promoting configurational disorder at finite temperature [s:007].
4. **Screen compositions:** All 56 compositions are ranked by EFA; the top candidates (e.g., MoNbTaVWC₅ at EFA = 125 (eV/atom)⁻¹) are predicted to form single phases [s:010].
5. **Synthesize and validate:** Nine candidates are ball-milled and spark-plasma sintered at 2200 °C under 30 MPa [s:036]. XRD confirms six single-phase and three multi-phase results, matching EFA predictions [s:017].
6. **Quantify homogeneity:** Williamson–Hall analysis of XRD peak broadening extracts lattice distortion ε, which correlates with EFA⁻¹ at Pearson r = 0.97 and Spearman ρ = 0.98 [s:020].
7. **Mechanical enhancement confirmed:** Nanoindentation shows HfNbTaTiZrC₅ achieves 32 GPa hardness—almost 50% above the rule-of-mixtures prediction from binary precursors—demonstrating disorder-enhanced hardening [s:028].

## 5. Concrete Walkthrough / Core Equation

Consider a toy system with 5 configurations whose formation enthalpies (in eV/atom) above the ground state are [0, 0.02, 0.05, 0.03, 0.01]. The EFA is the inverse of their standard deviation [s:008]. A narrow spread (small σ) gives a large EFA, predicting high propensity for single-phase formation [s:009]. We verify the formula EFA = 1/σ where σ = √(Σgᵢ(Hᵢ − H̄)²/Σgᵢ) with all degeneracies gᵢ = 1 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy energy spectrum (5 configurations, degeneracy = 1 each)
H = np.array([0.0, 0.02, 0.05, 0.03, 0.01])
g = np.ones(len(H))  # equal degeneracy

# Compute weighted mean and standard deviation per Eq. 2
H_mean = np.sum(g * H) / np.sum(g)
sigma = np.sqrt(np.sum(g * (H - H_mean)**2) / np.sum(g))

# EFA is inverse of sigma
EFA = 1.0 / sigma

# Verify against exact values computed from the array above
assert abs(sigma - 0.017204650534085254) < 1e-12, f"sigma mismatch: {sigma}"
assert abs(EFA - 58.12381937190964) < 1e-10, f"EFA mismatch: {EFA}"
print(f"Toy EFA = {EFA:.11f} (eV/atom)^-1, sigma = {sigma:.15f} eV/atom")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The EFA descriptor was validated experimentally: six of nine synthesized compositions formed single rock-salt phases, and the three multi-phase failures all had the lowest EFA values (37–38 (eV/atom)⁻¹) [s:010][s:017]. The Pearson correlation of EFA⁻¹ with measured lattice distortion ε is 0.97, confirming the descriptor captures relative synthesizability [s:020]. However, the Williamson–Hall analysis "does not provide particularly accurate absolute values of ε" and is only effective for comparing similarly processed samples [s:020]. The descriptor also does not account for carbon stoichiometry variations—MoNbTaVWC₅ forms as a sub-stoichiometric MoNbTaVWC₅₋ₓ with beneficial carbon vacancies that provide additional entropy stabilization [s:021]. The computational models for Vickers hardness (Chen, Teter, Tian) "do not take into account phenomena such as plastic deformation, slip planes, and lattice defects," so they underestimate experimental hardness in disordered systems [s:034][s:024]. Finally, the 10-atom supercell size is the minimum needed for stoichiometry but may not fully capture the thermodynamic density of states—larger cells would give more accurate spectra [s:007][s:030].
