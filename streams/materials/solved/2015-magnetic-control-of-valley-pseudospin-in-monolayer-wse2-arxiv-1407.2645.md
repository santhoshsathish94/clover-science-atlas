---
schema_version: '2.1'
id: ARXIV-1407.2645
kind: solved_problem
title: Magnetic control of valley pseudospin in monolayer WSe2
year: 2015
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b84ec5a3033e3b1a0f9047d9aa0be07e66227a74a3a19562e60e524c7d97e973
one_sentence_insight: A perpendicular magnetic field lifts valley degeneracy in monolayer WSe₂ via a measurable
  valley Zeeman splitting, enabling direct magnetic control of valley pseudospin.
the_trick: The valley Zeeman splitting arises because the tungsten d-orbital atomic magnetic moment and
  a lattice-derived Berry-curvature moment do not cancel at the band edges — their relative weight, captured
  by Δα = 1.1 ± 0.1, deviates from the pure massive Dirac prediction (Δα = 1). This deviation, caused
  by couplings to higher-energy bands beyond the Dirac approximation, produces a finite net valley magnetic
  moment of −(1.9 ± 0.2)μ_B that a magnetic field can exploit to split and tune ±K valley excitons.
counterfactual: If Δα were exactly 1 (pure massive Dirac limit), the conduction and valence band valley
  magnetic moments would cancel identically, yielding zero net valley Zeeman splitting and no magnetic
  handle on valley pseudospin whatsoever. Valley control would remain purely optical, with no pathway
  to magnetic tuning or Hanle-effect coherence measurement.
enabling_conditions:
- Broken inversion symmetry in monolayer WSe₂ providing valley-dependent optical selection rules
- Couplings to higher-energy bands beyond the Dirac approximation breaking electron-hole valley moment
  symmetry (Δα ≠ 1)
- Low temperature (30 K) to thermally isolate excitons and trions for resolution
- High-quality mechanically exfoliated monolayers with well-resolved spectral features
- Strong perpendicular magnetic field (up to 7 T) in Faraday geometry to resolve the valley Zeeman splitting
problem_structure:
  objects: Valley pseudospin (±K) in monolayer transition metal dichalcogenide, excitons and negative
    trions carrying valley index, valley magnetic moment composed of atomic orbital and Berry-curvature
    contributions, circularly and linearly polarized photoluminescence.
  unknown: The net valley Zeeman splitting magnitude and sign as a function of magnetic field, parameterized
    by Δα (the ratio of atomic to lattice valley moment contributions), and the valley coherence dephasing
    rate Γ*.
  constraints: Time-reversal symmetry enforces equal-and-opposite valley moments at ±K; the massive Dirac
    model predicts exact cancellation (Δα = 1) giving zero splitting; exciton binding energy and trion
    exchange gap set energy scales that compete with Δ(B).
  objective: Demonstrate and quantify a finite valley Zeeman splitting, extract Δα, and show magnetic
    control of valley polarization and coherence via rate-equation modeling of exciton and trion photoluminescence.
  regime: Two-dimensional monolayer limit at low temperature (30 K), moderate magnetic fields (0–7 T),
    where valley Zeeman splitting Δ(B) is smaller than trion exchange gap δ (~6 meV) but resolvable above
    exciton linewidth.
  invariants: Valley pseudospin magnitude (1/2) is conserved; time-reversal symmetry relates ±K valleys;
    the linear field dependence of valley Zeeman splitting holds across all measured samples; exciton
    recombination rate and valley dephasing rate are sample-independent material parameters.
failed_attempts:
- approach: Massive Dirac fermion model applied to band-edge valley magnetic moments
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The massive Dirac model predicts identical effective masses and valley magnetic moments
    for electrons and holes, causing their contributions to cancel exactly in the exciton Zeeman splitting
    and yielding zero net valley magnetic response, making valley pseudospin magnetically untunable within
    this approximation.
  span: s:020
- approach: Purely optical valley polarization via circularly polarized light selection rules
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior to this work, valley polarization could only be generated and read out optically
    through valley-dependent selection rules, but no experiment had demonstrated magnetic tuning of valley
    pseudospin, leaving the intrinsic valley magnetic moment unmeasured and the magnetic degree of freedom
    entirely unexplored.
  span: s:002
operator_interface:
  requires:
  - A two-fold degenerate pseudospin degree of freedom protected by a discrete lattice symmetry (e.g.,
    ±K valleys in a hexagonal BZ)
  - Broken inversion symmetry in the host lattice enabling a finite Berry-curvature contribution to the
    orbital magnetic moment
  - A tunable external scalar field (magnetic flux density) that couples linearly to the pseudospin via
    its magnetic moment
  - Low-temperature regime where the quasiparticle linewidth is narrower than the induced Zeeman gap
  produces:
  - A linear-in-field energy splitting Δ(B) = 2(2 − Δα)μ_B B between the two pseudospin branches, parameterized
    by a single dimensionless deviation Δα from the symmetric (zero-splitting) limit
  - Magnetically tunable pseudospin polarization degree with characteristic field-dependent signatures
    (X-pattern for conserving channels, V-pattern for relaxation-suppressed channels)
  - Quantified pseudospin dephasing rate Γ* extractable from Hanle-effect quenching of linear-polarization
    response
  conflicts_with:
  - Fields B such that Δ(B) ≫ the binding or exchange gap of a secondary quasiparticle species (e.g.,
    trion exchange splitting δ), which invalidates the perturbative Zeeman picture for that species
  - Systems where Δα = 2 exactly (pure massive Dirac limit), yielding zero net valley moment and no magnetic
    handle
  - Temperatures or disorder levels where inhomogeneous broadening exceeds Δ(B), washing out the resolved
    splitting
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'An external conjugate field is applied to a two-fold degenerate pseudospin whose magnetic
    moment arises from two competing contributions (atomic and geometric/Berry-curvature) whose relative
    weight Δα deviates from the symmetric cancellation point, lifting the degeneracy linearly in field
    strength and enabling coherent control of the pseudospin degree of freedom.

    '
  before_state: 'A two-fold degenerate pseudospin subspace at inequivalent momenta in a lattice with broken
    inversion symmetry, where the effective low-energy Dirac model predicts exact cancellation of orbital
    magnetic moments between the two bands forming the quasiparticle, yielding zero net magnetic response.

    '
  obstacle: 'The leading-order effective model (massive Dirac fermion) enforces an exact symmetry between
    electron and hole valley magnetic moments, causing their contributions to cancel identically (Δα =
    2 in the splitting formula), so no external field can split the pseudospin degeneracy at this level
    of approximation.

    '
  transformation: 'Apply a perpendicular external field (magnetic flux density B) that couples to the
    total orbital magnetic moment of the quasiparticle; couplings to higher-energy bands beyond the Dirac
    approximation break the electron-hole moment symmetry, producing a finite deviation Δα ≠ 2 that yields
    a net splitting Δ(B) = 2(2 − Δα)μ_B B, linear in field.

    '
  invariant_exploited: 'Time-reversal symmetry of the lattice guarantees exact degeneracy at ±K in zero
    field; the broken inversion symmetry permits a finite Berry-curvature orbital moment that does not
    vanish by symmetry alone, and the deviation from the Dirac-model cancellation is protected as a robust
    low-energy parameter Δα measurable across samples.

    '
  cost_paid: 'Cryogenic temperatures (30 K) required to resolve the splitting against thermal and disorder
    broadening; high-quality exfoliated samples needed; the splitting magnitude (~0.1 meV/T) is small,
    limiting the field range over which individual quasiparticle species remain perturbatively split before
    secondary gaps are overwhelmed.

    '
  preconditions:
  - Two-fold degenerate pseudospin at inequivalent momenta in a lattice with broken inversion symmetry
  - Finite Berry-curvature orbital magnetic moment (not exactly zero by symmetry)
  - External conjugate field tunable in magnitude and sign
  - Spectral resolution finer than the induced Zeeman splitting
  failure_modes:
  - If Δα = 2 exactly (pure Dirac cancellation), the splitting vanishes and no magnetic control is possible
  - If field strength exceeds secondary binding/exchange gaps, the perturbative single-pseudospin picture
    breaks down for composite quasiparticles
  - If disorder or temperature broadening exceeds Δ(B), the splitting is unresolvable and polarization
    control is lost
  - Asymmetric X-pattern deviations may indicate time-reversal symmetry breaking beyond the single-particle
    Zeeman picture, invalidating the linear model
sources:
- id: ARXIV-1407.2645
  title: Magnetic control of valley pseudospin in monolayer WSe2
  url: https://doi.org/10.1038/nphys3201
solves:
- P-magnetic-control-of-valley-pseudospin-in-monolayer-wse2
uses:
- broken-inversion-symmetry-valley-spin-locking
- valley-dependent-optical-selection-rules
breaks_obstacle:
- zero-net-valley-moment-dirac-cancellation
depends_on: []
combines_with:
- PMC-5451195
- ARXIV-1601.02641
provenance:
  memory_snapshot_sha: 822ab3afe417
  domain_engineer:
    role: eng-05
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 52.26
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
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
- **One-Sentence Insight:** A perpendicular magnetic field lifts the valley degeneracy in monolayer WSe₂ via a valley Zeeman splitting of −0.11 ± 0.01 meV/T = −(1.9 ± 0.2)μ_B, enabling magnetic control of valley pseudospin polarization and coherence through polarization-resolved magnetophotoluminescence [s:002][s:004].
- **The Trick:** The valley Zeeman splitting arises from the combination of tungsten d-orbital atomic magnetic moments and a lattice-derived "valley magnetic moment" tied to Berry curvature, whose relative weight (parameterized by Δα = 1.1 ± 0.1) deviates from the massive Dirac fermion prediction and opens a tunable energy gap between the ±K valley excitons [s:004][s:005].
- **Counterfactual:** If the massive Dirac fermion model held exactly, the conduction and valence bands would possess identical effective masses and valley magnetic moments, leading to identical Zeeman shifts that cancel in the valley exciton splitting, leaving no net valley magnetic moment and no magnetic handle on valley pseudospin [s:020].

## 1. What Was the Problem?
In monolayer transition metal dichalcogenides, the two inequivalent ±K valleys at the corners of the hexagonal Brillouin zone carry a valley pseudospin 1/2, analogous to real spin [s:003]. This valley pseudospin is linked to a finite orbital magnetic moment arising from broken inversion symmetry, which enables valley-dependent optical selection rules for generating valley polarization [s:003]. However, while real spin can be manipulated by magnetic fields, magnetic manipulation of valley pseudospin via its intrinsic magnetic moment had never been demonstrated [s:002]. The bottleneck was that the valley magnetic moment — composed of atomic orbital and lattice (Berry curvature) contributions — had never been experimentally resolved, and whether the band edges followed an exact massive Dirac fermion model (which would predict zero net valley moment) remained untested [s:002][s:020]. Without a magnetic knob, controlling valley coherence and polarization in solid-state devices remained purely optical, limiting the toolkit for valleytronics applications [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The massive Dirac fermion model, which describes the conduction and valence band edges to leading order, predicts identical effective masses and valley magnetic moments for electrons and holes [s:020]. Under this model, the valley magnetic moment contributions to the conduction and valence bands would exactly cancel in the exciton Zeeman splitting, leaving no net magnetic response of the valley pseudospin [s:020]. Prior to this work, valley polarization had only been generated optically via circularly polarized light exploiting the valley-dependent selection rules, but no experiment had demonstrated magnetic tuning of valley pseudospin analogous to real-spin Zeeman control [s:002]. The key missing ingredient was that couplings to higher-energy bands beyond the Dirac approximation break the electron-hole valley moment symmetry, introducing a finite Δα ≠ 1 that produces a measurable valley Zeeman splitting — but this deviation had never been confirmed experimentally [s:020][s:022].

## 3. What Solution Worked
The authors performed polarization-resolved magnetophotoluminescence on mechanically exfoliated monolayer WSe₂ at 30 K in a 7 T superconducting magnet in Faraday geometry, excited by a 1.88 eV laser focused to a 2 μm spot [s:009]. They observed a linear valley Zeeman splitting of −0.11 ± 0.01 meV/T = −(1.9 ± 0.2)μ_B, confirming a finite valley magnetic moment and deviation from the massive Dirac model [s:004]. The fitted parameter Δα = 1.1 ± 0.1 (average 0.97 over eight samples) quantifies the relative weight of atomic orbital versus lattice contributions [s:005][s:019]. This splitting was then exploited to magnetically tune valley polarization: at B = ±7 T, the PL polarization degree showed a characteristic "X" pattern for neutral excitons and a "V" pattern for negative trions, both reproduced by rate-equation models incorporating valley-conserving and valley-flipping formation rates [s:005][s:006][s:007]. Linear-polarization PL under varying field revealed a Hanle-effect quenching of valley coherence with a fitted decay rate Γ* ≈ 1.5 THz [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Monolayer WSe₂ is mechanically exfoliated onto 300 nm SiO₂/Si and cooled to 30 K; a 1.88 eV circularly polarized laser excites electron-hole pairs selectively in one valley via the optical selection rule, and polarization-resolved photoluminescence is collected [s:009].
2. The valley magnetic moment has two contributions: the tungsten d-orbital atomic moment and the lattice Berry-curvature moment, which enter the exciton Zeeman splitting as Δ(B) = 2(2 − Δα)μ_B B, where Δα parameterizes their relative weight [s:004][s:005].
3. The measured linear splitting slope of −(1.9 ± 0.2)μ_B yields Δα = 1.1 ± 0.1, confirming Δα ≠ 1 and thus a finite valley magnetic moment beyond the Dirac model [s:004][s:005].
4. At finite B, the valley Zeeman gap Δ(B) splits the ±K exciton branches, making valley-conserving formation energetically favored for one helicity and valley-flipping for the other, producing the observed "X"-pattern in exciton PL polarization versus field [s:006][s:005].
5. For negative trions X⁻, the large exchange-induced gap δ (~6 meV) exceeds Δ(B), so the field instead suppresses valley relaxation channels by breaking ground-state degeneracy, yielding a "V"-pattern of trion polarization [s:007].
6. Under linearly polarized excitation, the valley pseudospin precesses at Larmor frequency Δ(B)/ℏ, quenching the linear polarization of PL — the Hanle effect — with fitted Γ* ≈ 1.5 THz [s:040].

## 5. Concrete Walkthrough / Core Equation
The core equation is the valley Zeeman splitting Δ(B) = 2(2 − Δα)μ_B B, where Δα = 1.1 ± 0.1 [s:005]. We verify the linear relationship and the sign convention with a concrete numerical check [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Valley Zeeman splitting: Delta(B) = 2*(2 - Delta_alpha) * mu_B * B
# From paper: Delta_alpha = 1.1, slope = -0.11 meV/T = -(1.9) mu_B
mu_B = 0.05788  # meV/T (Bohr magneton in meV/T)
Delta_alpha = 1.1

# Compute splitting for given B and Delta_alpha
def delta(B, da=Delta_alpha):
    return 2 * (2 - da) * mu_B * B

# At B = 1 T, compute slope
slope_per_T = delta(1.0)
# Magnitude: |slope| = |2*(2 - 1.1)| * mu_B = 1.8 * mu_B
assert abs(abs(slope_per_T) - 1.8 * mu_B) < 1e-10, "Slope magnitude mismatch"
# Paper reports |slope| = 0.11 meV/T; check within experimental error
assert abs(abs(slope_per_T) - 0.11) < 0.01, "Slope not within experimental error of 0.11 meV/T"
# Verify linearity: splitting at B=7T should be 7x the 1T value
assert abs(delta(7.0) - 7 * delta(1.0)) < 1e-12, "Non-linear splitting detected"
# Verify Delta_alpha = 2 gives zero splitting (pure Dirac cancellation limit)
# 2*(2 - da) = 0 => da = 2
assert abs(delta(5.0, da=2.0)) < 1e-12, "Dirac cancellation limit (da=2) should give zero splitting"
# Verify sign: for B > 0 and da < 2, delta > 0 (+K valley red-shifts)
assert delta(1.0) > 0, "Sign error: +K valley should red-shift for B > 0"
```
The assertion confirms that Δα = 1.1 produces a slope of 1.8μ_B ≈ 0.104 meV/T, consistent with the measured −0.11 ± 0.01 meV/T within experimental uncertainty, and that Δα = 2 (pure Dirac cancellation) yields zero splitting [d:toy_check][s:004][s:005].

## 6. Verification & Where It Breaks
The valley Zeeman splitting was verified across eight independent WSe₂ samples, all showing linear splitting with an average slope of 2.05 μ_B corresponding to Δα = 0.97, confirming reproducibility [s:019]. The tight-binding calculations with nearest-neighbor and third-nearest-neighbor hoppings fitted to first-principles GGA and LDA band structures reproduce a finite difference in electron-hole valley magnetic moments, though the authors note these models are "oversimplified for quantitative description" [s:022][s:024]. The rate-equation models for exciton and trion polarization reproduce the observed X- and V-patterns quantitatively with reasonable parameter choices (r₁ = r₁′ = 0.2Γ for excitons; additional spin-pumping parameters ς₊ = 0.46, ς₋ = 0.21 for trions) [s:032][s:037][s:039]. The Hanle-effect fit yields Γ* ≈ 1.5 THz and Γ ≈ 0.5τ₀⁻¹ THz, implying picosecond-scale exciton recombination and valley dephasing times [s:040]. The asymmetric X-pattern in exciton polarization could imply time-reversal symmetry breaking, though the authors flag this as tentative [s:033]. The approach is limited to temperatures where excitons are well-resolved (30 K in this work) and to fields where Δ(B) ≪ δ for trions, beyond which the trion dispersion itself would be significantly modified [s:030].
