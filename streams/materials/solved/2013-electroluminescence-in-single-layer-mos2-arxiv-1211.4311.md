---
schema_version: '2.1'
id: ARXIV-1211.4311
kind: solved_problem
title: Electroluminescence in Single Layer MoS2
year: 2013
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4f54ae770d05b83b573cd075ef5260ec14ca3bfd99a8bc0738698213386f8d0e
one_sentence_insight: Single-layer MoS₂, a direct 1.8 eV band-gap semiconductor, can
  emit light under electrical bias in a field-effect transistor via hot-carrier excitation
  at Schottky contacts.
the_trick: The authors fabricate top-gated 1L-MoS₂ FETs on transparent glass substrates
  with Cr/Au contacts that form a 100–400 meV Schottky barrier, then drive high drain
  bias (up to 8 V) so that hot electrons at the contact inject sufficient kinetic
  energy to generate excitons via impact excitation and thermal population. Spatially
  resolved EL mapping confirms emission is localized at the metal–MoS₂ contact edges,
  and spectral overlap with photoluminescence proves both processes share the same
  A-exciton state at ~1.8 eV.
counterfactual: If bulk MoS₂ (indirect 1.3 eV gap) were used instead, the absence
  of a direct band gap at the Γ point would suppress radiative recombination, making
  efficient light emission impossible regardless of bias. Without the Schottky-barrier
  contact geometry, there would be no localized hot-carrier region to drive impact
  excitation, and independent electron-hole injection into the channel remains physically
  impossible.
enabling_conditions:
- Monolayer MoS₂ must possess a direct band gap at 1.8 eV (absent in bulk indirect-gap
  form)
- Cr/Au contacts must form a Schottky barrier (100–400 meV) that concentrates carrier
  injection at the interface
- Device must be fabricated on transparent glass substrate to allow optical collection
  from below
- Drain bias must exceed ~150 kW/cm² power density threshold to activate hot-carrier
  impact excitation
- PMMA-assisted transfer process must preserve monolayer integrity during substrate
  replacement
problem_structure:
  objects: A two-dimensional direct band-gap semiconductor (1L-MoS₂) in contact with
    metal electrodes forming a Schottky junction, embedded in a top-gated FET architecture
    on a transparent substrate.
  unknown: Whether and under what bias conditions the material produces measurable
    electroluminescence, and what physical mechanism generates the emitting excitons.
  constraints: Electrons and holes cannot be injected independently into the MoS₂
    channel (no bipolar injection). Emission requires hot-carrier processes at the
    Schottky contact rather than bulk recombination. The device must remain on a transparent
    substrate, constraining fabrication to transfer-based methods.
  objective: Demonstrate electrically driven photon emission from 1L-MoS₂, identify
    the emission mechanism, and confirm spectral and spatial consistency with the
    known A-exciton state.
  regime: Two-dimensional semiconductor limit at room temperature, high-bias nonequilibrium
    transport regime with power densities exceeding 150 kW/cm², where hot-carrier
    and impact-excitation processes dominate over simple drift-diffusion.
  invariants: The direct band gap at 1.8 eV (Γ-point A exciton) is preserved across
    both PL and EL processes. The Schottky barrier height is fixed by the metal work
    function minus the MoS₂ Fermi level. The EL and PL spectra must peak at the same
    wavelength if they share the same emitting state.
failed_attempts:
- approach: Bulk MoS₂ electroluminescence via indirect band-gap recombination
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Bulk MoS₂ has an indirect band gap of 1.3 eV, meaning electron-hole
    recombination requires phonon assistance and is inherently inefficient for light
    emission, making it unsuitable as an electroluminescent material regardless of
    drive conditions.
  span: s:002
- approach: Simple bipolar carrier injection into the MoS₂ channel
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Electrons and holes cannot be injected independently into the MoS₂
    channel, ruling out simple bipolar injection schemes and forcing reliance on hot-carrier
    and thermal mechanisms at the Schottky contacts instead.
  span: s:014
- approach: Low-bias electrical operation without hot-carrier excitation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: No prior work had demonstrated electrical injection of carriers into
    1L-MoS₂ at sufficient bias to generate hot carriers capable of producing excitons
    via impact excitation; below the 150 kW/cm² power density threshold, no significant
    EL is observed.
  span: s:014
operator_interface:
  requires:
  - A quasi-particle system whose dimensionality reduction from bulk to thin-layer
    creates a direct (momentum-conserving) radiative transition channel
  - A metal–semiconductor contact with a tunable Schottky barrier enabling carrier
    injection under high bias
  - A transparent substrate or optical access path enabling spatially resolved photon
    detection
  produces:
  - Electroluminescence spectrum co-located with the photoluminescence peak, confirming
    a single shared excited state
  - Spatial map localizing emission to contact edges, identifying the excitation mechanism
  - Threshold power-density criterion separating sub-threshold from super-threshold
    emission regimes
  conflicts_with:
  - Schottky barrier too large for hot-carrier injection (prevents carrier acceleration
    above exciton formation energy)
  - Excessive device heating without reaching threshold power density (thermal quenching
    dominates)
  - Bulk (indirect-gap) phase of the same material (momentum mismatch suppresses radiative
    recombination)
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Reducing a layered material from bulk to monolayer eliminates interlayer
    coupling at a critical symmetry point, converting an indirect (momentum-forbidden)
    transition into a direct (momentum-allowed) one, thereby enabling efficient radiative
    recombination under electrical drive.

    '
  before_state: 'A layered material in bulk form where the conduction-band minimum
    and valence-band maximum sit at different points in reciprocal space, making radiative
    recombination phonon-assisted and inherently inefficient.

    '
  obstacle: 'The indirect band gap enforces a momentum mismatch between the electron
    and hole states, suppressing direct radiative recombination and preventing electroluminescence
    regardless of carrier injection quality.

    '
  transformation: 'Exfoliation or growth of the material down to a single atomic layer
    removes interlayer orbital hybridization at the critical Brillouin-zone point,
    shifting the band extrema to coincide in momentum space and opening a direct transition
    channel at higher energy.

    '
  invariant_exploited: 'The Γ-point band degeneracy is preserved under layer-number
    reduction; only the interlayer coupling term (which splits the degenerate extrema
    in bulk) vanishes, so the direct-gap symmetry is an invariant of the reduced-dimensionality
    Hamiltonian.

    '
  cost_paid: 'The direct gap opens at a higher energy than the indirect bulk gap (1.8
    eV vs. 1.3 eV), requiring higher bias and power density (≥150 kW/cm²) to drive
    hot-carrier excitation; emission efficiency remains low due to modest exciton-to-photon
    conversion and contact-localized generation.

    '
  preconditions:
  - The material must be layered with interlayer coupling that shifts band extrema
    away from a high-symmetry point in bulk
  - Monolayer identification (optical or spectroscopic) must be confirmed before device
    fabrication
  - A contact metal whose work function creates a Schottky barrier in the range permitting
    hot-carrier acceleration under applied bias
  - Optical access (transparent substrate or bottom illumination) for emission detection
  failure_modes:
  - If the Schottky barrier is too large, injected carriers cannot gain sufficient
    kinetic energy for impact excitation, and no electroluminescence is observed
  - If the layer is not truly monolayer (bilayer or thicker regions), the indirect
    gap persists locally and emission is quenched or spectrally shifted
  - If thermal dissipation is insufficient, Joule heating raises the lattice temperature
    above the threshold for non-radiative recombination dominance, suppressing net
    photon output
sources:
- id: ARXIV-1211.4311
  title: Electroluminescence in Single Layer MoS2
  url: https://doi.org/10.1021/nl400516a
solves:
- P-electroluminescence-in-single-layer-mos2
uses:
- hot-carrier-impact-excitation
- schottky-barrier-carrier-injection
- spatially-resolved-emission-mapping
breaks_obstacle:
- indirect-bandgap-suppresses-radiative-recombination
- absence-of-independent-bipolar-carrier-injection
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c171c3234d06
  domain_engineer:
    role: eng-05
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 67.31
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Single-layer MoS₂, a direct band-gap semiconductor at 1.8 eV, can emit light when driven by an electric field in a field-effect transistor, and this electroluminescence arises from the same excited state responsible for its photoluminescence [s:001].
- **The Trick:** The authors exploit hot-carrier processes at the metal–MoS₂ Schottky contacts under high bias to generate excitons via impact excitation and thermal population, then map the emission spatially to confirm it is localized at the contacts [s:014][s:019].
- **Counterfactual:** If bulk MoS₂ (indirect 1.3 eV gap) were used instead, the absence of a direct band gap at the Γ point would suppress the strong radiative recombination needed for efficient light emission [s:002].

## 1. What Was the Problem?

The problem was demonstrating that single-layer MoS₂ — a quasi-2D direct band-gap semiconductor — could function as an electrically driven light emitter within a transistor architecture [s:001]. While strong photoluminescence at ~1.8 eV was already known for 1L-MoS₂, no prior work had shown electroluminescence (EL) from this material [s:003]. Without EL, MoS₂ could not be deployed in active optoelectronic devices such as 2D light detectors and emitters integrated into circuits [s:001]. The challenge required fabricating a working FET on a transparent substrate, confirming monolayer identity via optical and Raman signatures, and then driving sufficient current through the device to produce measurable photon emission [s:004][s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Bulk MoS₂ has an indirect band gap of 1.3 eV, meaning electron-hole recombination requires phonon assistance and is inherently inefficient for light emission [s:002]. Only in the single-layer form does MoS₂ develop a direct band gap at 1.8 eV due to the absence of interlayer coupling at the Γ point of the Brillouin zone [s:002]. Prior to this work, no one had successfully demonstrated electrical injection of carriers into 1L-MoS₂ at sufficient bias to generate hot carriers capable of producing excitons via impact excitation [s:014]. Additionally, electrons and holes cannot be injected independently into the MoS₂ channel, ruling out simple bipolar injection schemes and forcing reliance on hot-carrier and thermal mechanisms at the Schottky contacts [s:014]. The device also needed to be on a transparent substrate (glass) rather than silicon, requiring a non-trivial PMMA-based transfer process [s:006].

## 3. What Solution Worked

The solution was to fabricate top-gated 1L-MoS₂ FETs on glass substrates using PMMA transfer, e-beam lithography for Cr/Au source-drain contacts, and ALD Al₂O₃ gate dielectric [s:006]. Under high drain bias (up to 8 V, with currents reaching 164 μA and beyond), hot electrons injected at the Schottky contacts undergo impact excitation and thermal population of the emitting state, producing electroluminescence peaked at ~685 nm (matching the PL peak at ~680 nm) [s:015][s:016]. The EL exhibits a clear threshold behavior: significant emission only appears above a power density of 150 kW/cm² injected into the channel [s:018]. Spatially resolved EL mapping confirmed that emission is localized at the metal–MoS₂ contact edges, consistent with the hot-carrier mechanism [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Monolayer fabrication and transfer:** 1L-MoS₂ flakes were exfoliated onto 100 nm SiO₂, identified by PL and Raman signatures, then transferred to glass via a PMMA-assisted process enabling optical access from below [s:005][s:006].
2. **Device architecture:** Source and drain contacts (50 nm Au / 2 nm Cr) were patterned by e-beam lithography; a 30 nm Al₂O₃ gate dielectric was deposited by ALD, forming a top-gated FET with on-state resistance of 2 MΩ and on-off ratio of 10³ [s:006][s:011].
3. **Schottky barrier formation:** The Cr/Au work function (4.8–5.1 eV) against the n-doped MoS₂ Fermi level (4.7 eV) creates a Schottky barrier of 100–400 meV, concentrating carrier injection at the contacts [s:013].
4. **Hot-carrier excitation:** At high bias, electrons gain sufficient kinetic/thermal energy at the contact to generate excitons via impact excitation, analogous to processes in semiconducting nanotubes [s:014].
5. **Threshold and spatial localization:** EL appears only above 150 kW/cm² power density and is spatially confined to the contact edges, confirming the hot-carrier origin [s:018][s:019].
6. **Spectral confirmation:** The EL peak at ~685 nm matches the PL peak at ~680 nm, proving both processes involve the same 1.8 eV excited state (A exciton) [s:016].

## 5. Concrete Walkthrough / Core Equation

The Schottky barrier height φ_SB is determined by the difference between the metal work function and the MoS₂ Fermi level [d:toy_check]. The paper states φ_SB = φ_Cr/Au − φ_MoS₂, with φ_Cr/Au ranging from 4.8 eV to 5.1 eV and φ_MoS₂ = 4.7 eV, yielding φ_SB between 100 meV and 400 meV [s:013]. Below is a deterministic verification of this identity using fixed values from the paper.

```python
# [d:toy_check]
import numpy as np

# Fermi level of n-doped 1L-MoS2 (from [s:013])
phi_MoS2 = 4.7  # eV

# Work function range of Cr/Au contacts (from [s:013])
phi_CrAu_min = 4.8  # eV
phi_CrAu_max = 5.1  # eV

# Schottky barrier: phi_SB = phi_CrAu - phi_MoS2
phi_SB_min = phi_CrAu_min - phi_MoS2  # should be 0.1 eV
phi_SB_max = phi_CrAu_max - phi_MoS2  # should be 0.4 eV

# Verify against paper's stated range of 100-400 meV
assert np.isclose(phi_SB_min, 0.1, atol=1e-10), f"Expected 0.1 eV, got {phi_SB_min}"
assert np.isclose(phi_SB_max, 0.4, atol=1e-10), f"Expected 0.4 eV, got {phi_SB_max}"
print(f"Schottky barrier range: {phi_SB_min*1000:.0f}–{phi_SB_max*1000:.0f} meV ✓")
```

## 6. Verification & Where It Breaks

The EL spectrum was verified by overlaying it with absorption and PL spectra on the same device, confirming peak alignment at ~680 nm [s:016]. The threshold behavior (150 kW/cm²) was confirmed by plotting integrated photon count rate versus injected electrical power density across multiple devices [s:018]. Spatial localization at contacts was verified by raster-scanning EL images and overlaying them with elastic scattering images that precisely locate the Cr/Au contacts [s:019]. However, the EL efficiency remains low — the exciton-to-phonon conversion efficiency calculation accounts for detector quantum efficiency, solid-angle collection, and optical losses, yet the absolute photon flux is modest [s:018]. The mechanism breaks down if the Schottky barrier is too large (preventing hot-carrier injection) or if the device heats excessively without reaching the threshold power density [s:014][s:018]. The authors note that better electrostatic gating and techniques like polymer-electrolyte doping or intercalation are needed to improve control and efficiency for practical optoelectronic devices [s:020].
