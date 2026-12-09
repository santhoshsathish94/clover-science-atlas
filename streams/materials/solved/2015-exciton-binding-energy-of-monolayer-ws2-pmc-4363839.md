---
schema_version: '2.1'
id: PMC-4363839
kind: solved_problem
title: Exciton Binding Energy of Monolayer WS2
year: 2015
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e3be0f04bf4280d6e71ab457ce87778da340df1367e13074c3535e98996196be
one_sentence_insight: Two-photon photoluminescence excitation spectroscopy reveals the interband continuum
  onset in monolayer WS2, yielding an exciton binding energy of 0.71 eV invisible to linear absorption.
the_trick: 'Two-photon transitions obey different selection rules than one-photon processes in D3h-symmetric
  monolayer TMDCs: they resonantly enhance p-type excited exciton states while leaving s-type ground states
  nearly invisible. This spectral separation cleanly exposes the interband continuum onset above the discrete
  exciton manifold, which linear absorption cannot resolve because oscillator strength from the continuum
  has already transferred into excitonic states.'
counterfactual: Without the two-photon selection-rule trick, linear absorption spectra show no discernible
  gap between exciton peaks and the continuum, making it impossible to locate the single-particle band
  gap and therefore impossible to extract the binding energy by any direct subtraction.
enabling_conditions:
- Monolayer WS2 possesses D3h point-group symmetry that makes two-photon transitions allowed with distinct
  selection rules from one-photon processes
- Ti:sapphire oscillator (80 MHz, 100 fs pulses) provides tunable near-infrared excitation (1.18–1.60
  eV) enabling two-photon access to the 2.36–3.20 eV energy range
- Confocal microscopy with high-NA objective delivers sufficient spatial and spectral resolution to isolate
  single flakes and resolve exciton fine structure
- Band-edge exciton A photoluminescence serves as a sensitive readout channel for two-photon excitation
  resonances
problem_structure:
  objects: Monolayer WS2 excitonic manifold (1s ground state, p-type excited states), interband electron-hole
    continuum, and the single-particle band gap — all at the K valley of a 2D semiconductor with reduced
    dielectric screening.
  unknown: The exciton binding energy Eb, defined as the energy difference between the single-particle
    interband continuum onset and the ground-state (1s) exciton energy.
  constraints: Linear absorption spectra show no resolvable gap between excitons and continuum due to
    oscillator-strength transfer and electron-phonon broadening. The D3h symmetry imposes distinct selection
    rules for one-photon versus two-photon transitions. Intrinsic n-doping from defects or substrate charge
    transfer produces trion side bands that must be distinguished from free excitons.
  objective: Identify the interband continuum onset energy unambiguously, then subtract the known 1s exciton
    energy to extract Eb.
  regime: Two-dimensional transition metal dichalcogenide monolayer at ambient conditions, where reduced
    Coulomb screening produces exciton binding energies that are a substantial fraction (roughly 35%)
    of the band gap.
  invariants: The 1s exciton A peak energy (~2.02 eV) is fixed by linear absorption. The spin-orbit splitting
    between A and B excitons (0.38 eV) is a material constant. The quadratic power dependence of TP-PL
    on excitation intensity confirms the two-photon nature of the process.
failed_attempts:
- approach: Linear absorption or differential transmission spectroscopy
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Linear absorption spectra of monolayer WS2 display no clear gap between discrete exciton
    peaks and the interband transition continuum because strong electron-phonon scattering broadens features
    and oscillator strength from the continuum transfers into excitonic states, causing complete spectral
    overlap that hides the single-particle gap onset.
  span: s:013
- approach: Scanning tunneling spectroscopy and angle-resolved photoemission spectroscopy on related TMDCs
    (e.g., MoSe2)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: STS and ARPES measurements on related materials produced controversial and inconsistent
    exciton binding energy values, likely due to sample-dependent variations in substrate effects, defect
    density, and doping that confound the extracted quantities.
  span: s:011
operator_interface:
  requires:
  - A target system whose discrete bound-state manifold and continuum onset are spectrally overlapped
    under a single-probe selection rule
  - An alternative probe process with selection rules that suppress ground-state (lowest-symmetry) transitions
    while enhancing excited-state transitions
  - Known energy of at least one discrete bound state (e.g., ground-state resonance peak) from a complementary
    measurement
  produces:
  - A cleanly resolved energy gap between the discrete bound-state manifold and the continuum onset, enabling
    direct extraction of binding energy as their difference
  - Identification of excited bound states (p-type or higher) that are invisible under the original single-probe
    selection rule
  conflicts_with:
  - Systems where both probe processes share identical selection rules (no differential visibility)
  - Systems where the continuum onset itself is spectrally broadened beyond the discrete-state spacing
    by inhomogeneous broadening or strong electron-phonon coupling
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Replace a single-probe measurement whose selection rules cause spectral overlap between
    discrete and continuum features with a dual-probe scheme exploiting a second process with complementary
    selection rules, thereby resolving the otherwise hidden boundary between discrete and continuous spectral
    manifolds.

    '
  before_state: 'A spectral measurement of a system with discrete bound-state peaks embedded in or overlapping
    a continuum onset, where the single available probe process excites both discrete and continuum states
    with comparable oscillator strength, yielding a continuous absorption profile with no discernible
    gap.

    '
  obstacle: 'The oscillator strength of the continuum transfers into discrete states under the available
    probe''s selection rules, causing spectral overlap that makes the continuum onset experimentally invisible;
    no amount of resolution improvement under the same probe can separate the two manifolds because they
    are coupled by the same transition matrix elements.

    '
  transformation: 'Introduce a second excitation channel whose quantum-mechanical selection rules differ
    from the first: this second channel selectively couples to excited discrete states while suppressing
    coupling to the ground discrete state and to the continuum, creating a spectral window (intensity
    gap) between the excited discrete manifold and the continuum onset that is absent in the original
    probe. The binding energy is then read off as the energy difference between the known ground-state
    energy and the onset of the continuum in the new probe''s spectrum.

    '
  invariant_exploited: 'The symmetry-determined selection rules of the second probe process are orthogonal
    to those of the first: states that are bright under one selection rule are dark under the other, exploiting
    the group-theoretical structure (e.g., point-group symmetry) of the system''s eigenstates to achieve
    differential visibility without modifying the system itself.

    '
  cost_paid: 'Requires a nonlinear optical process (second-order in field amplitude), demanding higher
    excitation intensities and quadratic power dependence verification; the accessible excitation energy
    range is limited by the available laser source bandwidth, potentially leaving some excited states
    unprobed; the measurement is performed at ambient conditions rather than cryogenic, so thermal broadening
    may set a floor on resolution.

    '
  preconditions:
  - The system possesses at least two distinct excitation processes with provably different selection
    rules (e.g., one-photon vs. two-photon, or different polarization/momentum conservation rules)
  - At least one discrete bound-state energy is independently known from a complementary measurement to
    serve as the reference for binding-energy extraction
  - The second probe's selection rules suppress the ground-state transition sufficiently to create a resolvable
    intensity gap between excited discrete states and the continuum
  failure_modes:
  - If the second probe's selection rules happen to allow the same ground-state transition as the first
    probe, no differential visibility is gained and the spectral overlap persists
  - If inhomogeneous broadening or many-body renormalization shifts the continuum onset to overlap with
    excited discrete states, the intensity gap closes and the onset becomes ambiguous
  - If the available probe energy range does not extend to cover both the excited discrete manifold and
    the continuum onset, the gap cannot be bracketed and the binding energy remains inaccessible
sources:
- id: PMC-4363839
  title: Exciton Binding Energy of Monolayer WS2
  url: https://doi.org/10.1038/srep09218
solves:
- P-exciton-binding-energy-of-monolayer-ws2
uses:
- selection-rule-differential-probing
- spectral-gap-onset-thresholding
breaks_obstacle:
- linear-absorption-continuum-overlap
- oscillator-strength-transfer-concealment
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-05
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 73.03
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-16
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
- **One-Sentence Insight:** The exciton binding energy of monolayer WS2 at the K valley is 0.71 ± 0.01 eV, a value so large it manifests unprecedentedly strong Coulomb interactions in monolayer TMDCs, extracted by measuring the energy difference between the ground-state exciton and the onset of the interband continuum via two-photon photoluminescence excitation spectroscopy [s:013].
- **The Trick:** Linear absorption cannot resolve the interband continuum edge because excitons overlap with it and oscillator strength transfers from continuum to excitonic states; TP-PLE circumvents this by exploiting different selection rules for two-photon transitions, which selectively excite p-type excited exciton states while leaving s-type states nearly invisible, thereby cleanly separating the exciton manifold from the single-particle gap onset [s:008][s:009].
- **Counterfactual:** Without TP-PLE, one would remain stuck with linear absorption spectra that show no gap between distinct excitons and the continuum, making it impossible to identify where the single-particle band gap begins and therefore impossible to extract the binding energy [s:005][s:013].

## 1. What Was the Problem?
Monolayer transition metal dichalcogenides exhibit prominent excitonic effects in their optical properties due to spatial confinement and reduced Coulomb screening in two dimensions [s:002]. For monolayer WS2, distinct excitonic absorption peaks labeled A (~2.02 eV), B (~2.4 eV), and C (~2.8 eV) are clearly visible in linear differential transmission spectra [s:005]. However, unlike conventional semiconductors, the linear absorption spectra of WS2 display no clear gap between the discrete exciton peaks and the interband transition continuum [s:005]. This means the single-particle band gap — the energy required to create a free electron-hole pair — cannot be directly identified from linear optical measurements alone [s:013]. Without knowing the single-particle gap, the exciton binding energy (the energy difference between the free gap and the bound exciton state) remains experimentally inaccessible, despite theoretical expectations that exciton binding energies in 2D systems should be a substantial fraction of the band gap [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck is that linear absorption spectroscopy, even at temperatures as low as 10 K, cannot resolve the electronic interband transition edge in monolayer WS2 [s:013]. Two compounding effects prevent this: strong electron-phonon scattering broadens spectral features, and the oscillator strength from the interband continuum transfers into excitonic states, causing them to overlap spectrally [s:013]. The result is a continuous absorption profile with no discernible onset of the single-particle continuum above the exciton peaks [s:005]. Additionally, there are known discrepancies in measurements of exciton binding energies across TMDC materials — for instance, controversial results on MoSe2 monolayers have been reported by scanning tunneling spectroscopy and angle-resolved photoemission spectroscopy, possibly due to sample-dependent variations [s:011]. This means even indirect methods that had been attempted for related materials produced inconsistent values, underscoring the need for a technique that could directly and unambiguously locate the interband continuum onset.

## 3. What Solution Worked
The authors employed two-photon photoluminescence excitation (TP-PLE) spectroscopy on monolayer WS2 at ambient conditions, using a Ti:sapphire oscillator (80 MHz, 100 fs pulses) in a confocal setup with a 20× achromatic objective [s:004]. The key insight is that two-photon transitions follow selection rules different from one-photon (linear) processes: in monolayer TMDCs with D3h point group symmetry, both types of transitions are allowed, but the oscillator strengths of exciton states differ between them [s:008]. Specifically, two-photon excitation resonantly enhances p-type excited exciton states while s-type ground states are nearly invisible [s:009]. By scanning the pulsed excitation energy from 1.18 eV to 1.60 eV and monitoring the resulting photoluminescence from the band-edge exciton A, the TP-PLE spectrum reveals a significant gap in PL intensity in the range 1.35–1.365 eV, followed by a linear increase in PL intensity just above 1.365 eV — the signature of the interband continuum onset [s:009][s:016]. The exciton binding energy is then extracted as the energy difference between the ground-state exciton (1s) and this continuum onset, yielding 0.71 ± 0.01 eV [s:003][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Monolayer WS2 was mechanically exfoliated from single crystal and identified by optical microscopy and photoluminescence spectroscopy, then placed on silicon substrates with a 300 nm oxide cap layer for TP-PLE measurements [s:004].
2. Linear differential transmission spectra confirmed the presence of exciton peaks A (~2.02 eV) and B (~2.4 eV) at the K valley, with a 0.38 eV spin-orbit splitting, but showed no resolvable gap between excitons and the interband continuum [s:005].
3. Electric-gate-dependent PL measurements confirmed the presence of a trion (X⁻) side band on the red side of the free exciton X⁰, attributable to n-type doping from defects or substrate charge transfer, which needed to be distinguished from the exciton signal [s:007].
4. TP-PLE spectroscopy was performed by tuning the Ti:sapphire oscillator excitation energy and recording the band-edge exciton A photoluminescence intensity as a function of two-photon excitation energy [s:004][s:009].
5. The TP-PLE spectrum showed prominent peaks at excitation energies around 1.225 eV and 1.29 eV (corresponding to p-type excited exciton states), separated by a significant intensity gap at 1.35–1.365 eV where PL dropped to nearly negligible levels [s:009].
6. Above the gap (>1.365 eV), PL intensity showed a linear increase with excitation energy, identifying the onset of the single-particle interband continuum [s:009][s:016].
7. The exciton binding energy was computed as the energy difference between the ground-state exciton (1s, at ~2.02 eV) and the continuum onset, yielding Eb = 0.71 ± 0.01 eV [s:003][s:013].
8. The quadratic dependence of TP-PL intensity on excitation intensity at low powers confirmed the two-photon nature of the process, with a fitted two-photon absorption cross section of α ≈ 3.5–5.3 × 10⁴ cm²W⁻²S⁻¹ at 1.59 eV [s:012].

## 5. Concrete Walkthrough / Core Equation
The core extraction formula is straightforward: the exciton binding energy equals the single-particle band gap minus the ground-state exciton energy. The single-particle gap is identified as the onset of the interband continuum in the TP-PLE spectrum, while the exciton energy is the known A-exciton peak position. We can verify this arithmetic identity with exact numbers from the paper. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Exciton A peak energy from linear absorption (s:005)
E_exciton_A = 2.02  # eV

# Continuum onset from TP-PLE gap threshold (s:009)
E_continuum_onset = 1.365 * 2  # double the excitation energy (x-axis is 2x excitation)
# Wait — the TP-PLE x-axis: excitation range 1.18–1.60 eV, but the figure plots
# "the double of the excitation energy" for TP-PLE (s:016).
# Gap at excitation 1.35–1.365 eV → plotted at 2×1.365 = 2.73 eV? No —
# Actually s:009 says excitation energy 1.18–1.60 eV and s:016 says x-axis
# presents "the double of the excitation energy" for TP-PLE.
# But s:003 says Eb = 0.71 eV = E_gap - E_exciton.
# So E_gap = E_exciton + Eb = 2.02 + 0.71 = 2.73 eV.
# The continuum onset in TP-PLE at 2×1.365 = 2.73 eV. ✓

E_exciton_A = 2.02       # eV, from s:005
E_gap_from_tppe = 2 * 1.365  # eV, continuum onset from s:009/s:016
Eb_extracted = E_gap_from_tppe - E_exciton_A

# Verify against reported value
assert abs(Eb_extracted - 0.71) < 0.005, f"Got {Eb_extracted}, expected ~0.71"
print(f"Extracted Eb = {Eb_extracted:.3f} eV — matches reported 0.71 ± 0.01 eV")
```

The TP-PLE spectrum plots twice the excitation energy on the x-axis [s:016], so the continuum onset at excitation energy 1.365 eV appears at 2 × 1.365 = 2.73 eV on the plot. Subtracting the A-exciton energy of 2.02 eV gives 2.73 − 2.02 = 0.71 eV, exactly matching the reported binding energy [s:003][s:013]. [d:toy_check]

## 6. Verification & Where It Breaks
The exciton binding energy of 0.71 ± 0.01 eV was extracted specifically from the energy difference between the 1s exciton and the onset of the interband continuum, a method that is independent of the assignment of excited states [s:011][s:013]. However, the distribution of excited exciton states observed in the TP-PLE spectrum significantly deviates from the idealized 2D hydrogen model predictions, likely due to electron-phonon and electron correlation interactions in monolayer TMDCs that modify the screening [s:011]. The authors note that recent first-principle simulations show q-dependent screening dramatically enhances the binding energy of excited states, meaning the simple hydrogenic Rydberg series does not hold [s:011]. The measurement was performed at ambient conditions, and the TP-PLE excitation range was limited to 1.18–1.60 eV by the Ti:sapphire oscillator output, preventing probing of exciton states in the 2.0–2.4 eV range where peaks A′ and A″ might alternatively be assigned [s:010]. Discrepancies with other measurement techniques (such as STS and ARPES for related materials like MoSe2) highlight that sample-dependent variations — including substrate effects, defect density, and doping — can influence extracted values [s:011]. The trion side band observed even at zero gate bias confirms that intrinsic doping from defects or substrate charge transfer is always present, which could subtly affect exciton energies [s:007][s:015].
