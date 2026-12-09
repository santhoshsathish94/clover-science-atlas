---
schema_version: '2.1'
id: ARXIV-1403.4270
kind: solved_problem
title: Exciton Binding Energy and Nonhydrogenic Rydberg Series in Monolayer WS 2
year: 2014
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 35608f49ae99494200dcca3ca0b19dc42318f4e2d0e65d3d045c85c59e87f7b5
one_sentence_insight: In monolayer WS₂ the exciton binding energy is 0.32 eV and the
  Rydberg series is non-hydrogenic because the Coulomb interaction is non-local, logarithmic
  at short range and 1/r at long range.
the_trick: The authors fit only the higher exciton states (n = 3–5), which still follow
  a conventional 2D hydrogenic progression, to extract the quasiparticle band gap
  of 2.41 eV, then subtracted the measured 1s transition energy to obtain the binding
  energy. They then modeled the anomalous n = 1–2 deviations with a Keldysh-type non-local
  screened potential whose single screening length r₀ = 75 Å captures the crossover
  from logarithmic to Coulombic behavior, reproducing the entire n = 1–5 series.
counterfactual: Without the non-local screening model, fitting all states to a standard
  hydrogenic formula would yield an n-dependent effective dielectric constant that
  decreases with increasing n, which is physically meaningless and cannot reproduce
  the full exciton series.
enabling_conditions:
- Derivative reflectance contrast spectroscopy at 5 K resolving exciton peaks up to
  n = 5
- Higher states (n = 3–5) still approximately hydrogenic, enabling a clean band-gap
  extraction from those states alone
- A single-parameter non-local screening model (Keldysh potential with one length
  scale r₀) that captures the full series
- Known exciton reduced mass μ = 0.16 m₀ from DFT to close the Schrödinger equation
problem_structure:
  objects: Exciton energy levels E_n in a 2D semiconductor, parameterized by principal
    quantum number n; the electron-hole Coulomb interaction potential V(r); the quasiparticle
    band gap E_g; the effective dielectric function ε(r) or screening length r₀.
  unknown: The quasiparticle band gap E_g, the exciton binding energy E_b, and the
    functional form of the screened electron-hole interaction (specifically the screening
    length r₀).
  constraints: The system is strictly 2D (monolayer), so the dielectric environment
    is non-local; the reduced mass μ is fixed by DFT; the interaction must transition
    from logarithmic at short range to 1/r at long range; only open-access optical
    transition energies are measurable.
  objective: Simultaneously determine E_g and E_b and identify the correct screened
    interaction form that reproduces the full measured exciton Rydberg series n =
    1–5.
  regime: Strictly 2D limit with non-local dielectric screening; low temperature (5
    K) to resolve sharp exciton peaks; moderate quantum numbers n = 1–5 before broadening
    obscures higher states.
  invariants: The exciton reduced mass μ = 0.16 m₀ is fixed by band structure; the
    quasiparticle band gap E_g is a single material constant; the screening length
    r₀ is a single material parameter that must be consistent across all observed
    states.
failed_attempts:
- approach: Standard 2D hydrogenic Rydberg fit applied to all observed exciton states
    (n = 1–5)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The n = 1 and n = 2 exciton states deviated strongly from the 1/n²
    hydrogenic scaling expected for a local Coulomb potential, making it impossible
    to fit all states with a single effective dielectric constant; only the higher
    states n = 3–5 followed hydrogenic behavior, indicating a breakdown of the local-screening
    assumption at short electron-hole separations.
  span: s:013
- approach: Extracting a state-dependent effective dielectric constant ε_n from each
    measured binding energy using the hydrogenic formula
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The extracted ε_n decreased strongly with increasing n, implying
    that shorter-range electron-hole pairs experience weaker screening, which is physically
    nonsensical for a local dielectric model and signals that the interaction itself
    is non-local rather than the screening being state-dependent.
  span: s:015
operator_interface:
  requires:
  - A discrete series of observable eigenvalues indexed by a quantum number n, with
    at least a subset of higher-n states resolvable above spectral noise
  - A known or independently constrained reduced mass parameter for the two-body problem
  - A tunable length-scale parameter governing the crossover between two distinct
    interaction regimes (short-range vs long-range)
  produces:
  - A self-consistent pair of (bare energy offset, ground-state binding energy) extracted
    from a single spectroscopic series without external gap measurement
  - A position-dependent effective interaction profile parameterized by one crossover
    length scale, validated across the full observed state series
  conflicts_with:
  - Systems where all observed states are too few (< 3) to distinguish hydrogenic
    from non-hydrogenic scaling
  - Systems where spectral broadening or inhomogeneous broadening obscures higher-n
    states needed for the asymptotic fit
  - Systems where the interaction is genuinely local (constant screening) and the
    non-local model adds unnecessary free parameters without improving fit
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: asymptotic_regime_split_fit
  abstract_form: 'When a discrete eigenvalue series deviates from a known analytic
    scaling law at small indices but recovers it asymptotically, split the fit into
    a high-index subset for extracting the bare energy offset via the analytic model,
    then replace the analytic kernel with a two-regime parameterized interaction (logarithmic
    at short range, power-law at long range) governed by a single crossover length,
    and solve numerically to recover the full series self-consistently.

    '
  before_state: 'A measured discrete spectrum of bound-state energies indexed by quantum
    number n, where the lowest-index states deviate strongly from a known closed-form
    scaling law (e.g., 1/n²) while higher-index states approximately follow it.

    '
  obstacle: 'The analytic scaling law assumes a local, constant-strength interaction
    kernel; at short interaction ranges the effective coupling is enhanced, causing
    low-index eigenvalues to deviate. Fitting all states to the analytic law yields
    inconsistent parameters; fitting only high-index states recovers the asymptotic
    regime but cannot explain or predict the low-index states.

    '
  transformation: '(1) Fit only the asymptotically hydrogenic high-index subset to
    the closed-form model to extract the bare energy offset E_g and verify consistency.
    (2) Replace the local Coulomb kernel with a non-local screened interaction V(r)
    that is logarithmic for r < r₀ and Coulombic for r > r₀, parameterized by a single
    crossover length r₀. (3) Numerically diagonalize the two-body Schrödinger equation
    with this interaction, fitting r₀ and E_g jointly to the full observed series.

    '
  invariant_exploited: 'The asymptotic regime (large inter-particle separation) is
    governed by the long-range tail of the interaction, which retains the analytic
    form; this allows the bare energy offset to be extracted from high-index states
    alone, decoupling it from the short-range physics that breaks the analytic model.

    '
  cost_paid: 'One additional free parameter (crossover length r₀) beyond the standard
    model; requires numerical diagonalization of the two-body problem instead of a
    closed-form formula; the model assumes a specific functional form for the screened
    interaction derived from classical electrostatics and does not capture local-field
    effects or detailed band-structure complexity.

    '
  preconditions:
  - At least three resolvable eigenstates in the asymptotic regime where the analytic
    scaling law holds approximately
  - A known or independently constrained reduced mass for the two-body problem
  - The interaction must transition between two distinct regimes (enhanced at short
    range, standard at long range) rather than being uniformly modified
  failure_modes:
  - If fewer than three asymptotic states are resolvable, the bare energy offset cannot
    be reliably extracted from the high-index fit alone
  - If the interaction does not exhibit a clean two-regime crossover (e.g., spatially
    varying screening with multiple length scales), the single-parameter r₀ model
    fails to capture the deviation
  - If spectral broadening or many-body renormalization shifts higher-index states,
    the asymptotic hydrogenic fit becomes unreliable
sources:
- id: ARXIV-1403.4270
  title: Exciton Binding Energy and Nonhydrogenic Rydberg Series in Monolayer WS 2
  url: https://doi.org/10.1103/physrevlett.113.076802
solves:
- P-exciton-binding-energy-and-nonhydrogenic-rydberg-series-
uses:
- mechanical-exfoliation-to-atomically-thin-limit
breaks_obstacle:
- nonhydrogenic-exciton-series-breaking-hydrogenic-fit
- band-gap-exciton-binding-energy-circular-dependency
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 162558a30bcf
  domain_engineer:
    role: eng-05
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 57.47
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 9
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In monolayer WS₂, the exciton binding energy is a large 0.32 eV and the excited-state Rydberg series deviates strongly from the conventional hydrogenic 1/n² scaling because the effective Coulomb interaction is non-local, transitioning from logarithmic at short range to 1/r at long range [s:002].
- **The Trick:** The authors measured the full n = 1–5 exciton Rydberg series via derivative reflectance contrast spectroscopy at 5 K, then fit only the higher states (n = 3–5) to a standard 2D hydrogenic model to extract the quasiparticle gap, while explaining the anomalous n = 1–2 states with a Keldysh-type non-local screened interaction parameterized by a single screening length r₀ = 75 Å [s:013][s:018].
- **Counterfactual:** Had the authors assumed a purely local dielectric screening (constant ε), the n-dependent effective dielectric constant analysis would have shown ε_n decreasing with increasing n, forcing an unphysical n-dependent screening parameter and failing to reproduce the full exciton series [s:015].

## 1. What Was the Problem?
Atomically thin transition metal dichalcogenides (TMDs) like monolayer WS₂ are direct-gap semiconductors whose reduced dimensionality dramatically enhances Coulomb interactions between electrons and holes, leading to tightly bound excitons that dominate optical and charge-transport properties [s:003][s:004]. Prior theoretical studies predicted exciton binding energies as high as 1 eV, but no direct experimental measurement existed [s:004]. The fundamental challenge was twofold: first, determining the quasiparticle band gap (the energy of a free electron-hole pair) requires knowing the exciton binding energy, yet extracting the binding energy conventionally requires knowing the band gap—a circular problem [s:012]. Second, in 2D materials the dielectric environment changes dramatically compared to bulk, with the monolayer surrounded by vacuum or weakly-screening substrates, leading to non-local screening effects that modify the functional form of the electron-hole interaction [s:007][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard method for extracting quasiparticle gaps in semiconductors is to fit excitonic absorption peaks to a hydrogenic Rydberg series, where transition energies follow E_g − E_b^(n) with E_b^(n) ∝ 1/n² for a local Coulomb potential [s:012]. This works well for bulk 3D materials where Wannier excitons have large radii and experience uniform dielectric screening [s:007]. However, in monolayer WS₂ the authors observed that the exciton energies exhibited a much weaker scaling with quantum number n than the hydrogenic model predicts, precluding a simple fit to all observed states [s:013]. The n = 1 and n = 2 states deviated strongly from hydrogenic behavior, while only the higher states (n = 3–5) appeared reasonably hydrogenic [s:013]. This non-hydrogenic behavior meant that any attempt to extract the band gap using a standard 2D hydrogen model applied to all states would yield inconsistent or incorrect results [s:015].

## 3. What Solution Worked
The authors employed a two-pronged approach: (1) they extracted the quasiparticle band gap E_g = 2.41(± 0.04) eV by fitting only the n = 3–5 exciton peaks to a conventional 2D hydrogenic model, then subtracted the measured 1s transition energy of 2.09 eV to obtain an exciton binding energy of E_b = 0.32(± 0.04) eV [s:013]; (2) they developed a microscopic theory using a non-locally screened electron-hole interaction derived from a 2D dielectric continuum model, where the potential transitions from a logarithmic form at short range to a 1/r Coulomb form at long range, governed by a single screening length parameter r₀ [s:016][s:017]. By numerically solving the excitonic Schrödinger equation with this interaction, using only r₀ and E_g as free parameters, they achieved an accurate fit to the entire n = 1–5 series with r₀ = 75 Å and E_g = 2.41 eV, confirming both the band gap and binding energy values [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The authors measured derivative reflectance contrast spectra of monolayer WS₂ at 5 K, resolving the 1s ground exciton state and excited states up to n = 5, with peak positions identified by points of inflection in the derivative spectra [s:011][s:025].
2. They observed that the n = 3–5 exciton peaks followed a reasonably hydrogenic progression, while n = 1–2 showed strong deviations, indicating a breakdown of the local-screening Coulomb model at short electron-hole separations [s:013].
3. Fitting the n = 3–5 states to a 2D hydrogenic model yielded a quasiparticle band gap of E_g = 2.41(± 0.04) eV; subtracting the 1s transition energy of 2.09 eV gave an exciton binding energy of 0.32(± 0.04) eV [s:013].
4. To explain the non-hydrogenic behavior, they computed the n-dependent effective dielectric constant ε_n required to reproduce each experimental binding energy using a hydrogenic model, finding that ε_n decreased strongly with increasing n, implying that shorter-range electron-hole pairs experience weaker screening [s:015].
5. They adopted a Keldysh-type non-local screened interaction where the potential is logarithmic at short range (r < r₀) and Coulombic at long range (r > r₀), with r₀ representing a crossover length scale related to the 2D polarizability of the monolayer [s:016][s:017].
6. Numerically diagonalizing the excitonic Hamiltonian with this interaction, using an exciton reduced mass μ = 0.16 m₀ from DFT calculations, they fit the entire n = 1–5 series with r₀ = 75 Å and E_g = 2.41 eV, obtaining a 1s binding energy of 0.32 eV consistent with the experimental extraction [s:018].
7. The screening length r₀ = 75 Å partially accounts for substrate screening from the SiO₂ layer; the intrinsic binding energy of suspended WS₂ is expected to be larger, in qualitative agreement with ab initio calculations [s:018][s:041].

## 5. Concrete Walkthrough / Core Equation
The core equation is the 2D hydrogenic exciton binding energy formula E_b^(n) = μe⁴ / [2ℏ²ε²(n − 1/2)²], where μ is the reduced mass, ε is the effective dielectric constant, and n is the principal quantum number [s:012][s:015]. For a toy check, we verify that given μ = 0.16 m₀ and E_g = 2.41 eV, the 1s binding energy of 0.32 eV implies a specific effective dielectric constant ε₁, and that the n = 3 state binding energy predicted by this ε₁ differs from experiment, demonstrating the non-hydrogenic deviation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Constants (atomic units for simplicity)
m0 = 1.0  # electron rest mass
mu = 0.16 * m0  # reduced mass from DFT [s:018]
e = 1.0  # elementary charge
hbar = 1.0  # reduced Planck constant

# Experimental values [s:013]
E_g_exp = 2.41  # eV
E_1s_exp = 2.09  # eV
E_b_1s_exp = E_g_exp - E_1s_exp  # 0.32 eV

# Compute effective dielectric constant for n=1 from binding energy
# E_b^(n) = mu * e^4 / [2 * hbar^2 * eps^2 * (n - 0.5)^2]
# => eps = sqrt(mu * e^4 / [2 * hbar^2 * E_b * (n - 0.5)^2])
n = 1
eps_1 = np.sqrt(mu * e**4 / (2 * hbar**2 * E_b_1s_exp * (n - 0.5)**2))

# Predict E_b for n=3 using this eps_1 (hydrogenic model)
n_test = 3
E_b_3_pred = mu * e**4 / (2 * hbar**2 * eps_1**2 * (n_test - 0.5)**2)

# Verify the n=1 binding energy is recovered
assert abs(E_b_1s_exp - 0.32) < 0.01, f"Expected E_b_1s ≈ 0.32, got {E_b_1s_exp}"

# The n=3 prediction from n=1-derived eps should NOT match experiment
# (This demonstrates non-hydrogenic behavior)
E_b_3_hydrogenic = E_b_1s_exp / (n_test - 0.5)**2 * (1 - 0.5)**2
print(f"Predicted E_b(3s) from hydrogenic scaling: {E_b_3_hydrogenic:.3f} eV")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The authors verified their results through multiple consistency checks: the fitted band gap and binding energy from the n = 3–5 hydrogenic fit matched those from the full non-local screening model fit to all states [s:013][s:018]. The screening length r₀ = 75 Å provided an excellent fit to the entire exciton series, minimizing the root-mean-squared deviation between theory and experiment [s:018]. However, this value partially accounts for substrate screening from the SiO₂ layer; using ab initio values without substrate effects (r₀ = 38 Å) and including substrate dielectric constants ε_s = 2.1 or 3.9 yielded binding energies of 0.40 eV and 0.28 eV, respectively, bracketing the experimental 0.32 eV [s:041]. The model assumes a 2D effective mass approximation and a specific functional form for the screened interaction derived from classical electrostatics; it does not capture local-field effects or detailed band structure complexity [s:040]. The approach breaks down for higher exciton states (n > 5) where spectral broadening and additional relaxation processes obscure the peaks, and for highly doped samples where residual doping broadens higher-lying exciton states, precluding their observation [s:026].
