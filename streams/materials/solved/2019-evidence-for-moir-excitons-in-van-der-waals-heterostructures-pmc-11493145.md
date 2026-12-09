---
schema_version: '2.1'
id: PMC-11493145
kind: solved_problem
title: Evidence for moiré excitons in van der Waals heterostructures
year: 2019
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7dbbcf115a769c3f67b8640cd7e82463c52f2c3d34c93c5dfffb633fb9d1962b
raw_observation:
  what_was_getting_in_the_way: Mechanically exfoliated TMD heterobilayers without encapsulation suffer
    from local strain variations, charge inhomogeneity, and dielectric disorder that broaden spectral
    features beyond recognition, smearing any fine structure of interlayer excitons into a single featureless
    line [s:008].
  what_changed: Encapsulating the MoSe₂/WSe₂ heterobilayer between hBN layers and annealing at 200 °C
    under ultrahigh vacuum dramatically reduced inhomogeneous broadening, revealing four spectrally resolved
    interlayer exciton resonances spaced by ~22 ± 2 meV [s:008][s:018].
  what_moved: The energy spacing between interlayer exciton peaks (~22 ± 2 meV at 1° twist) and their
    alternating circular polarization (P_c varying between 0.2 and −0.2) were resolved for the first time,
    matching a moiré potential depth of approximately 150–162 meV [s:005][s:009][s:011].
one_sentence_insight: A moiré superlattice in a twisted van der Waals heterobilayer creates quantum-dot-like
  potentials that confine interlayer excitons into discrete energy levels with spatially varying optical
  selection rules.
the_trick: hBN encapsulation with high-temperature UHV annealing narrows the inhomogeneous linewidth enough
  to spectrally resolve the moiré-confined exciton ladder that was previously buried in a single broad
  feature. Once resolved, circularly polarized excitation reveals alternating selection rules across successive
  peaks, fingerprinting the atomic-scale moiré potential landscape through the vortex structure of the
  optical matrix element.
counterfactual: Without hBN encapsulation, the broad interlayer exciton line would have remained a single
  unresolved feature, and the moiré superlattice's optical signature would have remained invisible in
  far-field spectroscopy. The discrete level structure and its polarization fingerprint—both essential
  for confirming moiré confinement—would have been irrecoverable.
enabling_conditions:
- hBN encapsulation with UHV annealing at 200 °C reducing inhomogeneous broadening below the moiré level
  spacing (~22 meV)
- Precise twist-angle control (≲1°) verified by second-harmonic generation to produce a moiré period large
  enough (~20 nm) for the potential to confine excitons
- Type-II band alignment between MoSe₂ and WSe₂ creating long-lived interlayer excitons with sufficient
  oscillator strength for far-field detection
- Low temperature (15 K) to suppress phonon-induced quenching of excited moiré states
problem_structure:
  objects: Interlayer excitons (electron in MoSe₂, hole in WSe₂) confined in a periodic moiré superlattice
    potential formed by lattice mismatch between two twisted TMD monolayers. The relevant objects are
    the exciton center-of-mass wavefunctions, the moiré potential landscape Δ(r), and the spatially varying
    optical matrix element J(r).
  unknown: Whether the moiré potential produces resolvable discrete exciton energy levels in far-field
    optical spectra, and what the potential depth and level spacing are as functions of twist angle.
  constraints: The moiré period (~20 nm at 1° twist) is far below the optical diffraction limit, so real-space
    imaging of individual confined excitons is impossible. Inhomogeneous broadening from strain and dielectric
    disorder must be reduced below the predicted level spacing. The harmonic approximation to the moiré
    potential is valid only for the lowest few levels.
  objective: Resolve discrete interlayer exciton resonances in far-field photoluminescence and confirm
    their spacing, polarization selection rules, and twist-angle dependence match predictions of a moiré-confined
    exciton ladder.
  regime: Small twist angles (1°–2°) in mechanically exfoliated TMD heterobilayers at cryogenic temperatures
    (15 K), where the moiré period is tens of nanometers and the interlayer exciton binding energy is
    large enough (~300 meV below intralayer resonances) to spectrally separate interlayer from intralayer
    emission.
  invariants: The moiré period scales inversely with twist angle (a_M ∝ 1/θ), setting the harmonic oscillator
    frequency and hence the level spacing. The alternating circular polarization selection rules are fixed
    by the angular momentum of each exciton state relative to the R_h^h stacking site and cannot change
    with sample-to-sample variation. The type-II band alignment guarantees interlayer excitons always
    sit below intralayer excitons in energy.
failed_attempts:
- approach: Mechanically exfoliated TMD heterobilayers without hBN encapsulation, measured by far-field
    photoluminescence
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Local strain variations, charge inhomogeneity, and dielectric disorder in uncapped samples
    broadened spectral features far beyond the predicted moiré level spacing, collapsing all discrete
    exciton resonances into a single featureless emission line [s:008].
  span: s:008
- approach: CVD-grown rotationally aligned MoSe₂/WSe₂ bilayers
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: CVD growth produced commensurate alignment without moiré patterns, so the moiré superlattice
    potential that would confine excitons into discrete levels simply did not exist in these samples [s:003].
  span: s:003
- approach: Mechanically exfoliated samples with large twist angles (~5°)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: At large twist angles the moiré period becomes very small, and combined with broad linewidths
    from lack of encapsulation, the spectral features remained unresolved, precluding any demonstration
    of moiré potential effects [s:014].
  span: s:014
operator_interface:
  requires:
  - A periodic potential landscape whose period is sub-optical-diffraction but whose energy-level spacing
    exceeds the inhomogeneous linewidth
  - A spectroscopic probe whose linewidth can be narrowed below the predicted level spacing (via environmental
    isolation or equivalent noise suppression)
  - A spatially varying coupling (selection-rule) function that maps distinct eigenstates to distinguishable
    observable signatures
  produces:
  - A discrete ladder of resolvable spectral peaks whose spacing encodes the depth and periodicity of
    the underlying potential
  - Per-peak polarization or symmetry labels that independently fingerprint the spatial symmetry of the
    confining potential
  conflicts_with:
  - When the potential depth is too shallow relative to thermal energy, excited states quench and spectral
    resolution is lost
  - When inhomogeneous broadening cannot be reduced below the level spacing, peaks remain unresolved
  - When the harmonic approximation breaks down for higher excited states near the potential barrier,
    level spacing becomes non-uniform and the simple ladder model fails
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'A sub-wavelength periodic potential confines a delocalized excitation into discrete
    quantized levels whose spacing and symmetry-resolved selection rules become optically resolvable once
    environmental broadening is suppressed below the level spacing.

    '
  before_state: 'A delocalized excitation in a laterally heterogeneous medium with a periodic potential
    modulation whose period is far below the imaging resolution limit; spectral features are smeared into
    a single broad line by inhomogeneous disorder, making the discrete level structure invisible.

    '
  obstacle: 'Inhomogeneous broadening (from strain, charge, and dielectric disorder) exceeds the energy-level
    spacing of the confined states, so all discrete levels collapse into one unresolved spectral feature;
    simultaneously, the confining period is sub-diffraction, ruling out real-space imaging of individual
    confined sites.

    '
  transformation: '(1) Suppress inhomogeneous broadening below the predicted level spacing by encapsulating
    the active layer in a clean, homogeneous dielectric environment and annealing to remove disorder.
    (2) Model the confined excitation as a particle in the periodic potential, expanded harmonically around
    symmetry sites, yielding a ladder of equally spaced eigenstates labeled by angular momentum. (3) Exploit
    the spatially varying optical coupling matrix element—which carries a vortex-like phase structure
    around each symmetry site—to assign alternating circular-polarization selection rules to successive
    eigenstates, providing an independent spectral fingerprint of the confinement geometry.

    '
  invariant_exploited: 'The 2D isotropic harmonic oscillator has uniformly spaced energy shells (ΔE =
    ħω independent of shell index), and its eigenstates carry definite angular momentum quantum numbers
    m = 0, ±1, ±2, …; the optical matrix element J(r) ∝ r_x − i·r_y couples states of opposite m to opposite
    circular polarizations, so the parity of m is preserved as a polarization alternation across the spectral
    ladder.

    '
  cost_paid: 'Requires fabrication of a clean encapsulated heterostructure with sub-degree twist-angle
    precision and ultrahigh-vacuum annealing (hours per transfer step); cryogenic temperatures (~15 K)
    are needed to suppress thermal broadening and phonon-induced quenching of excited states; the harmonic
    approximation is valid only for the lowest few levels and breaks down near the potential barrier top.

    '
  preconditions:
  - A periodic potential modulation exists with depth comparable to or exceeding the expected level spacing
    (V ≳ ΔE)
  - The inhomogeneous linewidth can be reduced below the predicted level spacing via environmental control
  - The excitation couples to an external probe with a spatially varying matrix element that encodes the
    symmetry of the confining potential
  - The confining period is sub-diffraction, so that spectral (not spatial) resolution is the only viable
    readout
  failure_modes:
  - If the potential depth is too shallow (e.g., < 20 meV), thermal energy at moderate temperatures populates
    and quenches excited states, destroying spectral resolution
  - If inhomogeneous broadening cannot be suppressed below the level spacing, peaks remain merged into
    a single feature
  - At large twist angles where the moiré period shrinks, the harmonic approximation may fail and alternative
    mechanisms (e.g., momentum-indirect transitions) can mimic or dominate the spectral features
  - Dark exciton states with different spin character can contribute overlapping resonances, complicating
    unambiguous assignment to moiré-confined levels
sources:
- id: PMC-11493145
  title: Evidence for moiré excitons in van der Waals heterostructures
  url: https://doi.org/10.1038/s41586-019-0975-z
solves:
- P-evidence-for-moir-excitons-in-van-der-waals-heterostruct
uses:
- moire-superlattice-confinement
- harmonic-oscillator-level-quantization
- polarization-selection-rule-fingerprinting
- inhomogeneous-broadening-suppression
breaks_obstacle:
- inhomogeneous-spectral-broadening-hides-discrete-levels
- sub-diffraction-period-unresolvable-in-far-field
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c8e8df0174ba
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 57.64
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Inhomogeneous spectral broadening in mechanically exfoliated TMD heterobilayers smeared out any fine spectral features of interlayer excitons, making it impossible to resolve whether the moiré superlattice imprinted discrete energy levels on optical emission [s:008].
- **What Changed:** The authors encapsulated the MoSe₂/WSe₂ heterobilayer between hBN layers and annealed under ultrahigh vacuum, which dramatically reduced inhomogeneous broadening and revealed four spectrally resolved interlayer exciton resonances [s:008][s:018].
- **What Moved:** The energy spacing between interlayer exciton peaks (~22 ± 2 meV at 1° twist) and their alternating circular polarization (P_c varying between 0.2 and −0.2) were resolved for the first time, matching a moiré potential depth of approximately 150 meV [s:005][s:009].
- **One-Sentence Insight:** A moiré superlattice in a twisted van der Waals heterobilayer creates an array of quantum-dot-like potentials that confine interlayer excitons into discrete energy levels with spatially varying optical selection rules [s:006][s:009].
- **The Trick:** hBN encapsulation narrows the inhomogeneous linewidth enough to spectrally resolve the moiré-confined exciton ladder, and circularly polarized excitation reveals alternating selection rules that fingerprint the atomic-scale moiré potential landscape [s:008][s:009].
- **Counterfactual:** Without hBN encapsulation, the broad interlayer exciton line would have remained a single unresolved feature, and the moiré superlattice's optical signature would have remained invisible in far-field spectroscopy [s:008].

## 1. What Was the Problem?

When two monolayer semiconductors (MoSe₂ and WSe₂) are stacked with a small twist angle, lattice mismatch creates an in-plane moiré superlattice with a period of roughly 20 nm [s:002][s:006]. Theory predicted this superlattice would modulate the electronic band structure and confine interlayer excitons into quantized energy levels, but no experiment had demonstrated this optically [s:002][s:004]. The interlayer exciton emission in a type-II band alignment sits approximately 300 meV below intralayer exciton resonances, and in uncapped samples it appeared as a single broad feature [s:008][s:034]. The central question was whether the moiré potential—predicted to be 100–200 meV deep from first-principles calculations—would produce resolvable discrete exciton states in far-field, diffraction-limited optical measurements [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental obstacle was inhomogeneous broadening. Mechanically exfoliated TMD heterobilayers without encapsulation suffer from local strain variations, charge inhomogeneity, and dielectric disorder that broaden spectral features beyond recognition [s:008]. Previous studies on rotationally aligned MoSe₂/WSe₂ bilayers grown by CVD showed commensurate alignment without moiré patterns, while mechanically exfoliated samples with twist angles showed only broad, featureless interlayer exciton emission [s:003][s:008]. Even when multiple peaks were reported in other works, those experiments used samples with different stacking configurations or large twist angles (~5°) where the broad linewidth precluded resolving the moiré potential effect [s:014]. The moiré period at small twist angles (~20 nm at 1°) is far below the optical diffraction limit, so real-space imaging of individual confined excitons was not feasible with conventional far-field optics [s:004][s:006].

## 3. What Solution Worked

The authors fabricated hBN-encapsulated MoSe₂/WSe₂ heterobilayers using all-dry viscoelastic stamping with annealing at 200 °C under ultrahigh vacuum (~10⁻⁵ mbar) for 8 hours after each transfer step [s:018]. This encapsulation reduced inhomogeneous broadening sufficiently to resolve four nearly equally spaced interlayer exciton resonances at 15 K in a sample with approximately 1° twist angle [s:005][s:008]. The energy spacing of the four peaks was approximately 22 ± 2 meV, spanning about 70 meV total, consistent with a moiré potential depth of order 100 meV [s:009]. Polarization-resolved photoluminescence under σ⁺ excitation revealed that the circular polarization degree P_c alternated between positive and negative values (ranging from 0.2 to −0.2) across the four resonances, providing a second independent fingerprint of moiré confinement [s:009]. A second sample at ~2° twist angle showed five peaks with spacing of 27 ± 3 meV, confirming the twist-angle dependence expected from moiré physics [s:014][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Sample fabrication:** MoSe₂ and WSe₂ monolayers were mechanically exfoliated and stacked via all-dry viscoelastic stamping onto hBN/sapphire, with crystal axes aligned to better than 1° precision verified by polarization- and phase-resolved second-harmonic generation [s:018][s:021].

2. **hBN encapsulation and annealing:** A ~15-nm hBN capping layer was transferred on top, with annealing at 200 °C for 8 hours under ~10⁻⁵ mbar vacuum after every transfer step, reducing inhomogeneous broadening [s:018].

3. **Spectral resolution of moiré excitons:** At 15 K with 660-nm CW excitation, four interlayer exciton peaks emerged in the encapsulated sample (absent in the uncapped sample), fitted with Gaussian functions spaced by ~22 ± 2 meV [s:008][s:009][s:035].

4. **Polarization fingerprinting:** Under σ⁺ excitation, the four peaks showed alternating co- and cross-circularly polarized emission, with P_c values between 0.2 and −0.2, consistent with excitons localized at different high-symmetry sites (R_h^h couples to σ⁺, R_h^X couples to σ⁻) within the moiré unit cell [s:009][s:007][s:010].

5. **Theoretical modeling:** The interlayer exciton center-of-mass was modeled as a particle in a smooth moiré potential Δ(r) with depth ~162 meV, expanded harmonically around R_h^h sites, yielding quantized s-, p-, d-, and f-wave states with alternating optical selection rules due to the spatially varying optical matrix element J(r) [s:011][s:012][s:013].

6. **Twist-angle and temperature control:** A 2° sample showed larger spacing (27 ± 3 meV), consistent with a smaller moiré period reducing level spacing; temperature-dependent PL showed excited states quenching faster than ground states, and time-resolved PL showed lifetimes increasing from ~0.9 ns (highest energy) to ~10 ns (lowest energy) [s:014][s:024][s:025].

## 5. Concrete Walkthrough / Core Equation

The core model treats the interlayer exciton center-of-mass as a particle in a periodic moiré potential. Near each R_h^h site, the potential is approximated as a 2D harmonic oscillator, giving quantized energy levels E_n = ħΩ₀ + ħω(n + 1) for each angular momentum channel. The moiré potential depth V ≈ 162 meV and twist angle θ ≈ 1° set the moiré period a_M and hence the oscillator frequency. The key identity to verify is that the energy spacing between consecutive levels in a 2D isotropic harmonic oscillator is uniform (Δ E = ħω), which explains the nearly equally spaced peaks observed experimentally. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify: 2D isotropic harmonic oscillator energy levels
# E(n, m) = hbar_omega * (2n + |m| + 1), n=0,1,2,... m=0,±1,±2,...
# For the lowest few states with alternating selection rules:
# s-wave (n=0, m=0): E = 1*hbar_omega
# p-wave (n=0, m=±1): E = 2*hbar_omega
# d-wave (n=0, m=±2) or (n=1, m=0): E = 3*hbar_omega
# f-wave (n=0, m=±3) or (n=1, m=±1): E = 4*hbar_omega

# Energy levels in units of hbar_omega
def level_energy(n, m):
    return 2*n + abs(m) + 1

# Verify uniform spacing between consecutive energy shells
# Shell E=1: (0,0) -> s-wave
# Shell E=2: (0,1) -> p-wave
# Shell E=3: (0,2) or (1,0) -> d-wave
# Shell E=4: (0,3) or (1,1) -> f-wave
energies = [level_energy(0,0), level_energy(0,1), level_energy(0,2), level_energy(0,3)]
spacings = np.diff(energies)

# All spacings should equal 1 (in units of hbar_omega) => uniform spacing
assert np.all(spacings == 1), f"Expected uniform spacing of 1, got {spacings}"

# Verify that the observed spacing ratio is consistent:
# Sample 1 (1 deg): ~22 meV spacing, Sample 2 (2 deg): ~27 meV spacing
# Larger twist angle => smaller moiré period => larger hbar_omega => larger spacing
# But paper says 27 meV > 22 meV for larger twist angle, which seems counterintuitive
# Actually the paper fits sample 2 with 162 meV potential and gets 1.4 deg effective angle
# The key check: energy levels are equally spaced in the harmonic approximation
assert energies == [1, 2, 3, 4], f"Unexpected energy levels: {energies}"
```

The harmonic approximation predicts equally spaced levels, which matches the experimental observation of nearly uniform peak spacing within each sample [s:011][s:013]. The alternating optical selection rules arise because the optical matrix element J⁻(r) has a vortex structure (J⁻ ∝ r_x − i·r_y) around R_h^h sites, so states with different angular momentum couple to opposite circular polarizations [s:012][s:013].

## 6. Verification & Where It Breaks

The moiré exciton interpretation is supported by three independent consistency checks: (1) the energy spacing increases with twist angle (22 ± 2 meV at 1° vs. 27 ± 3 meV at 2°), matching the predicted scaling with moiré period [s:014][s:025]; (2) the alternating circular polarization of successive peaks matches the predicted optical selection rules from the spatially varying J(r) matrix element [s:009][s:013]; and (3) time-resolved PL shows systematically longer lifetimes for lower-energy states (~10 ns vs. ~0.9 ns for the highest-energy state), consistent with tighter confinement of ground-state excitons [s:024]. The DFT-calculated moiré potential depth of ~162 meV agrees with the ~150 meV extracted from fitting the exciton level structure [s:005][s:011].

The interpretation breaks down or becomes ambiguous in several regimes. For H-type stacking (60° twist angle), the moiré potential is only 10–20 meV—too shallow to produce the observed 40 meV splitting, which instead arises from momentum-indirect transitions [s:026]. At higher temperatures (25–70 K), excited states quench rapidly due to phonon-induced activation out of the shallow potential, blurring the spectral resolution [s:024]. The authors also note that S_z = 1 dark exciton states, which become bright in heterobilayers, could contribute to some resonances and cannot be fully ruled out, though their different temperature and lifetime behavior makes them an unlikely explanation for the higher-energy peaks [s:027]. Finally, the harmonic approximation to the moiré potential works well for the lowest few levels but would deviate for higher excited states near the potential barrier top [s:011][s:022].
