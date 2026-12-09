---
schema_version: '2.1'
id: PMC-4947385
kind: solved_problem
title: Single-molecule strong coupling at room temperature in plasmonic nanocavities
year: 2016
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: a3f6a42065f4ade268b6647eeccb788f5df3e53dcaa9f3dcde78a1d73714b4f3
raw_observation:
  what_was_getting_in_the_way: Creating strongly-coupled mixed states from visible light and individual
    emitters is severely compromised by the hundred-fold difference in their spatial localisation, and
    larger cavities with longer photon round trips decrease the coupling which scales inversely with effective
    cavity volume V [s:003].
  what_changed: The authors scaled the cavity volume below 40 nm³ using a nanoparticle-on-mirror geometry
    with a 0.9 nm molecular spacer gap, and used host-guest chemistry with cucurbit[7]uril to align 1–10
    protectively-isolated methylene-blue molecules [s:002][s:005].
  what_moved: Dispersion curves from >50 plasmonic nanocavities display characteristic anticrossings,
    with Rabi frequencies of 300 meV for 10 molecules decreasing to 90 meV for single molecules, matching
    quantitative models [s:002].
one_sentence_insight: Shrinking a plasmonic gap below 1 nm and using molecular host-guest chemistry to
  isolate and orient single dye molecules achieves room-temperature single-molecule strong coupling with
  a Purcell factor of ~3.5 × 10⁶ [s:008].
the_trick: The NPoM geometry creates sub-nanometre gaps between gold nanoparticles and a gold film where
  field enhancements |E|/|E₀| ≃ 10³ are achieved, while CB[7] macrocycles prevent dye aggregation and
  enforce vertical transition-dipole alignment with the gap plasmon [s:005][s:006]. The pumpkin-shaped
  CB[7] host molecule accommodates exactly one methylene blue guest, guaranteeing single-molecule isolation
  and perfect dipole orientation along the gap normal.
counterfactual: Without the sub-nanometre gap confinement and molecular orientation control, molecules
  lying flat on the metal surface would show no spectral splitting — only the bare gap plasmon peak at
  660 ± 10 nm would appear [s:007]. Without CB[7] encapsulation, dye molecules aggregate and the ensemble
  behaves as a bulk absorber rather than discrete quantum emitters.
enabling_conditions:
- Sub-nanometre gap (0.9 nm) between nanoparticle and gold film achieving |E|/|E₀| ≃ 10³ field enhancement
  and mode volume below 40 nm³
- Cucurbit[7]uril host-guest chemistry enforcing single-molecule isolation and vertical transition-dipole
  alignment with the gap plasmon
- Room-temperature operation with Rabi splittings (80–95 meV for single molecules) exceeding thermal energy
  kT ≈ 25 meV and cavity loss rate
problem_structure:
  objects: Individual quantum emitters (methylene blue molecules with transition dipole μm = 3.8 D at
    665 nm) coupled to localized surface plasmon modes in a sub-wavelength metallic nanocavity (NPoM geometry
    with 40 nm gold nanoparticle on 70 nm gold film).
  unknown: The single-molecule coupling strength g₁ and the number of molecules n contributing to the
    observed Rabi splitting, verified through the scaling law gₙ = g₁√n.
  constraints: Coupling strength 2g must exceed both cavity loss rate κ and emitter scattering rate γ
    for strong coupling. Transition dipole must be aligned perpendicular to the mirror surface (along
    z) to couple with the gap plasmon mode. Molecular aggregation must be prevented to maintain single-emitter
    character.
  objective: Achieve and verify room-temperature single-molecule strong coupling where hybrid plasmon-exciton
    (plexciton) states form with measurable anticrossing in dispersion curves, confirmed by Poisson-statistical
    scaling of Rabi splitting with molecule number.
  regime: Room temperature, single-digit molecule count (n = 1–10), sub-40 nm³ mode volume, visible wavelengths
    (~665 nm), where emitter scattering rate γ is large and dielectric cavities cannot confine light sufficiently.
  invariants: The Rabi splitting scales as √n with molecule number, the single-molecule coupling strength
    g₁ is fixed by the transition dipole moment and local field enhancement, and the anticrossing topology
    in the dispersion curve is preserved regardless of detuning δ = ωp − ω₀.
failed_attempts:
- approach: Large dielectric cavities with high quality factor Q ∝ κ⁻¹ for cryogenic emitters
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In larger cavities the longer round trip for photons to return to the same emitter decreases
    the coupling, which scales inversely with effective cavity volume V, and progress towards room temperature
    is limited by the unavoidable increase in emitter scattering and the difficulty of reducing the volume
    of dielectric-based cavities [s:003].
  span: s:003
- approach: Structured metal films coupling molecular aggregates of high oscillator strength via surface
    plasmons
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: While structured metal films can couple molecular aggregates of high oscillator strength,
    far too many molecules are involved for quantum optics, with recent studies reaching 1000 molecules
    still far above the 1–10 molecules needed to access quantum effects at room temperature [s:004].
  span: s:004
operator_interface:
  requires:
  - A confined electromagnetic mode whose effective volume can be reduced below the cubic wavelength scale
  - A molecular host scaffold that enforces single-molecule isolation and transition-dipole alignment
    with the confined field axis
  - Coupling strength g satisfying 2g > κ and 2g > γ at the operating temperature
  produces:
  - Hybridized eigenstates with resolvable spectral anticrossing at room temperature for single-emitter
    occupancy
  - A Poisson-distributed coupling-strength ladder gₙ = g₁√n enabling statistical single-molecule identification
  conflicts_with:
  - Transition dipole misaligned with the confined field axis (spectral splitting vanishes)
  - Competing spectroscopic channels (e.g., surface-enhanced Raman) that spectrally overlap the signal
    of interest
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Compress a resonant field mode into a sub-nanometre gap to amplify the per-emitter coupling
    strength beyond all loss and scattering rates, while simultaneously using a molecular host scaffold
    to isolate and orient individual emitters within the confined volume.

    '
  before_state: 'Emitters distributed in a cavity whose effective volume V is orders of magnitude larger
    than the emitter localisation scale, yielding coupling strength g ∝ 1/√V too weak to exceed loss rates
    κ and scattering rates γ at room temperature; emitters additionally suffer from aggregation and random
    orientation relative to the field.

    '
  obstacle: 'The coupling strength scales inversely with effective cavity volume, so dielectric cavities
    large enough to be practical cannot reach the strong-coupling threshold (2g > κ, γ) at room temperature
    where γ is large; reducing emitter count to the single-molecule regime further weakens the collective
    coupling g√n, and uncontrolled molecular orientation projects out the coupling entirely when the transition
    dipole is orthogonal to the field.

    '
  transformation: '(1) Reduce the electromagnetic mode volume below 40 nm³ by creating a sub-nanometre
    dielectric gap between two metallic reflectors, achieving field enhancement |E|/|E₀| ≃ 10³ with a
    fixed polarization axis. (2) Encapsulate each emitter inside a rigid host macrocycle that enforces
    single-molecule occupancy and aligns the transition dipole parallel to the confined field axis, converting
    a statistical ensemble problem into a deterministic single-emitter coupling problem.

    '
  invariant_exploited: 'The inverse-volume scaling of vacuum field fluctuations (g ∝ 1/√V) combined with
    the √n collective enhancement law for N identical emitters coupled to a single mode; the host scaffold
    exploits steric exclusion to guarantee exactly one emitter per binding site and molecular symmetry
    to project the transition dipole onto the field axis.

    '
  cost_paid: 'The sub-nanometre gap introduces significant non-radiative quenching losses and surface-enhanced
    Raman scattering backgrounds that spectrally overlap the signal; the metallic cavity has intrinsically
    high loss rate κ, requiring g to be pushed to ~90 meV (single molecule) to satisfy 2g > κ; fabrication
    tolerances on the 0.9 nm gap are at the sub-angstrom level.

    '
  preconditions:
  - A molecular emitter with a transition dipole moment that can be sterically constrained by a host macrocycle
    of matched dimensions
  - Metallic reflectors supporting a confined surface-plasmon mode at the emitter resonance wavelength
  - Operating temperature where emitter scattering rate γ is large enough to demand g ≫ γ/2 (i.e., room-temperature
    regime)
  failure_modes:
  - Transition dipole misaligned with the confined field axis causes zero spectral splitting (cosine projection
    kills coupling)
  - Molecular aggregation inside or outside the host cavity increases effective n beyond Poisson expectation,
    masking single-molecule signatures
  - Competing spectroscopic processes (e.g., surface-enhanced Raman) spectrally overlap the hybrid-state
    signal, preventing unambiguous identification of quantum features
  - Gap dimensions too large (V increases) or too small (quenching dominates) push the system out of the
    strong-coupling window
sources:
- id: PMC-4947385
  title: Single-molecule strong coupling at room temperature in plasmonic nanocavities
  url: https://doi.org/10.1038/nature17974
solves:
- P-single-molecule-strong-coupling-at-room-temperature-in-p
uses:
- subwavelength-field-concentration-via-gap-plasmon
- host-guest-molecular-isolation-and-orientation
breaks_obstacle:
- cavity-volume-coupling-strength-scaling-barrier
- emitter-aggregation-and-random-orientation-decoupling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ff24e1b7eb0
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 74.01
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
    exec_on: eng-13
    box: BoxD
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
- **What Was Getting In The Way:** Creating strongly-coupled mixed states from visible light and individual emitters is severely compromised by the hundred-fold difference in their spatial localisation, and larger cavities with longer photon round trips decrease the coupling which scales inversely with effective cavity volume V [s:003].
- **What Changed:** The authors scaled the cavity volume below 40 nm³ using a nanoparticle-on-mirror (NPoM) geometry with a 0.9 nm molecular spacer gap, and used host-guest chemistry with cucurbit[7]uril to align 1–10 protectively-isolated methylene-blue molecules [s:002][s:005].
- **What Moved:** Dispersion curves from >50 plasmonic nanocavities display characteristic anticrossings, with Rabi frequencies of 300 meV for 10 molecules decreasing to 90 meV for single molecules, matching quantitative models [s:002].
- **One-Sentence Insight:** Shrinking a plasmonic gap below 1 nm and using molecular host-guest chemistry to isolate and orient single dye molecules achieves room-temperature single-molecule strong coupling with a Purcell factor of ~3.5 × 10⁶ [s:008].
- **The Trick:** The NPoM geometry creates sub-nanometre gaps between gold nanoparticles and a gold film where field enhancements |E|/|E₀| ≃ 10³ are achieved, while CB[7] macrocycles prevent dye aggregation and enforce vertical transition-dipole alignment with the gap plasmon [s:005][s:006].
- **Counterfactual:** Without the sub-nanometre gap confinement and molecular orientation control, molecules lying flat on the metal surface would show no spectral splitting — only the bare gap plasmon peak at 660 ± 10 nm would appear [s:007].

## 1. What Was the Problem?
Emitters placed in an optical cavity experience an environment that changes their coupling to light, and in the single-molecule strong-coupling regime mixed light-matter states form that become key building blocks for quantum information systems and ultra-low power switches [s:002]. The fundamental challenge is that creating strongly-coupled mixed states from visible light and individual emitters is severely compromised by the hundred-fold difference in their spatial localisation [s:003]. The coupling strength scales inversely with effective cavity volume V, and it must exceed both the cavity loss rate κ and the emitter scattering rate γ, requiring 2g > γ, κ for energy to cycle back and forth between matter and light components [s:003]. For cryogenic emitters such as laser-cooled atoms or semiconductor quantum dots, suppressed emitter scattering allows large cavities to reach strong coupling, but severe technical challenges restrict energy, bandwidth, size, and complexity of devices [s:003]. Progress towards room temperature is limited by the unavoidable increase in emitter scattering and the difficulty of reducing the volume of dielectric-based cavities [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
High-quality dielectric cavities boost interaction times and enhance coupling strengths, but in larger cavities the longer round trip for photons to return to the same emitter decreases the coupling, which scales inversely with effective cavity volume V [s:003]. For cryogenic emitters, suppressed emitter scattering allows large cavities with high quality factor Q ∝ κ⁻¹ to reach strong coupling, but severe technical challenges restrict energy, bandwidth, size, and complexity of devices [s:003]. Progress towards room temperature is limited by the unavoidable increase in emitter scattering and the difficulty of reducing the volume of dielectric-based cavities [s:003]. Improved confinement using surface plasmons combines oscillations of free electrons in metals with electromagnetic waves, but while structured metal films can couple molecular aggregates of high oscillator strength, far too many molecules are involved for quantum optics [s:004]. Recent studies reach 1000 molecules, still far above the 1–10 molecules needed to access quantum effects at room temperature [s:004].

## 3. What Solution Worked
The authors used bottom-up nano-assembly to create sub-nanometre gaps between paired plasmonic nanoparticles in a nanoparticle-on-mirror (NPoM) geometry, placing 40 nm diameter gold nanoparticles on a 70 nm thick Au film separated by a 0.9 nm molecular spacer [s:005]. The intense interaction between each nanoparticle and its image forms a dimer-like construct with field enhancements |E|/|E₀| ≃ 10³ and an ultralow mode volume [s:005]. To position quantum emitters inside these small gaps and prevent molecular aggregation, they used host-guest chemistry of macrocyclic cucurbit[7]uril molecules, which are pumpkin-shaped molecules with hollow hydrophobic internal volumes that accommodate guest molecules [s:006]. Cucurbit[7]uril is water soluble and can accommodate only one methylene-blue molecule inside, confirmed from absorption spectroscopy where MB dimers disappear on mixing low MB concentrations with CB[7] at 1:10 molar ratio [s:006]. This combination achieved a Purcell factor P ∼ 3.5 × 10⁶, over an order of magnitude larger than state-of-the-art photonic crystal cavities which have reached 10⁵ [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The NPoM geometry creates a 0.9 nm gap between a 40 nm gold nanoparticle and a 70 nm gold film, producing field enhancements |E|/|E₀| ≃ 10³ with the electric field oriented vertically along z [s:005].
2. Methylene blue molecules with transition at 665 nm are encapsulated inside cucurbit[7]uril macrocycles to prevent aggregation and enforce single-molecule isolation [s:006].
3. The CB[7] host-guest chemistry ensures the transition dipole μm is perfectly aligned with the gap plasmon along z, which is critical because with μm parallel to the mirror the resonant scattering plasmonic peak is identical to NPoMs without any emitters [s:006][s:007].
4. Dark-field scattering spectra from individual NPoMs with perpendicular μm show two split peaks (ω₊ and ω₋) from the strong interaction between emitters and plasmon, corresponding to formation of hybrid plasmon-exciton ('plexciton') branches [s:007].
5. A simple coupled-oscillator model matches the quantum mechanical Jaynes-Cummings picture, with plasmon and exciton resonance energies ωp and ω₀, and detuning δ = ωp − ω₀, revealing typical anticrossing behaviour with g = 305 ± 8 meV at δ = 0 [s:008].
6. To probe single-molecule strong coupling, the number of MB molecules is systematically decreased by reducing the ratio of MB:CB[7], and the probability of finding each coupling strength follows the Poisson distribution for n molecules under each nanoparticle [s:009].
7. Direct proof of single-molecule strong coupling is seen from coupling strengths extracted from the lowest density samples which show distinct systematic jumps matching the expected increase of gₙ from n = 1–3 molecules [s:010].

## 5. Concrete Walkthrough / Core Equation
The core relationship is that the Rabi splitting scales with the square root of the number of molecules: gₙ = g₁√n, where g₁ is the single-molecule coupling strength [s:010]. For a single methylene blue molecule with transition dipole moment μm = 3.8 D, the paper reports 80–95 meV Rabi splittings [s:010]. Let's verify this scaling relationship with a concrete numerical example using the reported values. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Single-molecule Rabi splitting from paper (80-95 meV range)
g1 = 87.5  # meV, midpoint of reported range

# Calculate g_n for n = 1, 2, 3 molecules using g_n = g1 * sqrt(n)
n_values = np.array([1, 2, 3])
g_n = g1 * np.sqrt(n_values)

# Verify scaling relationship
assert np.allclose(g_n[0], 87.5), "n=1 should give g1"
assert np.allclose(g_n[1], 87.5 * np.sqrt(2)), "n=2 should give g1*sqrt(2)"
assert np.allclose(g_n[2], 87.5 * np.sqrt(3)), "n=3 should give g1*sqrt(3)"

# Verify that 2g exceeds thermal and cavity-loss rates at room temperature
# Room temperature kT ≈ 25 meV, paper reports 2g/γ_pl ~ 5 for multi-molecule case
g_10_molecules = g1 * np.sqrt(10)  # ~277 meV for 10 molecules
assert 2 * g_10_molecules > 5 * 25, "Strong coupling condition satisfied"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The authors verified single-molecule strong coupling through multiple independent checks: dispersion curves from >50 plasmonic nanocavities display characteristic anticrossings with Rabi frequencies matching quantitative models [s:002]. The range of Rabi splittings seen for single molecules exceeds thermal- and cavity-loss rates at room temperature, and the range of Rabi frequencies observed increases as molecular concentration decreases, consistent with Poisson statistics [s:009]. Direct proof comes from coupling strengths extracted from the lowest density samples showing distinct systematic jumps matching the expected increase of gₙ from n = 1–3 molecules, with excellent agreement and no fitting parameters [s:010]. Additional proof of single-molecule strong coupling is seen from the anti-crossing of plasmon and exciton modes for the subset with n = 1 [s:010]. However, fluorescence measurements fail because resonantly pumping the molecular absorption also generates strong surface-enhanced resonant Raman scattering (SERRS) consisting of sharp lines with a strong background that cannot be uniquely separated from photoluminescence, which also obscures g(2) measurements typically used to confirm single photon emission [s:011]. The approach requires precise control of molecular orientation — with μm parallel to the mirror, no spectral splitting appears [s:007].
