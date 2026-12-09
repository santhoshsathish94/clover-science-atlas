---
schema_version: '2.1'
id: ARXIV-1902.01180
kind: solved_problem
title: Single-photon light emitting diodes based on pre-selected quantum dots using
  a deterministic lithography technique
year: 2019
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2d29c7515e5e23a7b66d3df4efc5813fd43204de60134dc3103bcbe438999caf
one_sentence_insight: Pre-selecting a single quantum dot by electrical screening during
  lithography enables deterministic fabrication of a single-photon LED around a known-good
  emitter.
the_trick: During low-temperature photolithography, a DC current is applied to electrically
  excite individual quantum dots, allowing spatial and spectral identification of
  a single isolated emitter before any device processing begins. This replaces the
  three-channel optical screening setup with a simpler two-channel electrical method,
  and the final device aperture (~8 μm) is defined around the pre-verified QD so that
  current is confined to exactly one emitter.
counterfactual: Without electrical pre-selection, devices are fabricated with large
  apertures containing many randomly placed QDs, and single-dot emission is achieved
  only by accidentally reducing voltage until one dot happens to emit. This makes
  reproducible, scalable single-photon sources impossible.
enabling_conditions:
- Low-temperature photolithography compatible with electrical QD excitation during
  processing
- Pre-verified spatially and spectrally isolated single QD identified via electroluminescence
  mapping under DC bias
- Small device aperture (~8 μm) defined by wet-chemical oxidation of a high-Al layer
  to confine current to the single pre-selected QD
- Pulsed electrical excitation (200 MHz, 200 ps pulse width) to minimize re-excitation
  and preserve single-photon statistics
problem_structure:
  objects: Individual InP quantum dots embedded in a semiconductor heterostructure,
    each acting as a potential single-photon emitter; device apertures, contacts,
    and oxidation layers that define current pathways.
  unknown: The spatial and spectral location of a single, isolated, high-quality quantum
    dot emitter that can serve as the sole active element in a fabricated LED device.
  constraints: QDs are randomly distributed with finite density; device apertures
    must be small enough to confine current to one QD; lithography must proceed at
    low temperature; electrical screening must not degrade QD quality; residual background
    and re-excitation set a floor on g²(0).
  objective: Deterministically fabricate a single-photon LED containing exactly one
    verified quantum dot, achieving g²_dcc(0) < 0.5 under electrical pulsed excitation.
  regime: Nanoscale semiconductor device regime with low QD density, sub-wavelength
    apertures, and picosecond electrical pulse excitation at cryogenic temperatures.
  invariants: Each pre-selected QD emits at a fixed spectral line with a characteristic
    radiative decay time (~599 ps); the fine structure splitting (2.79 μeV) and excitonic
    nature of the transition remain constant once the QD is identified.
failed_attempts:
- approach: Optical excitation screening requiring three separate channels (collection,
    lithography, and optical excitation)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The three-channel optical setup complicated alignment and introduced
    time-dependent instabilities from laser drift, making reliable pre-selection of
    a single QD before device fabrication impractical.
  span: s:004
- approach: Fabricating devices with large apertures containing many QDs and reducing
    voltage to isolate single-dot emission
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Single-emitter behavior was achieved only by accident when voltage
    was lowered until one randomly located QD happened to emit, which was neither
    controllable nor scalable and wasted fabrication effort on devices with multiple
    or defective emitters.
  span: s:006
operator_interface:
  requires:
  - A sparse ensemble of candidate active elements distributed over a substrate surface
  - A contact scheme enabling in-situ electrical excitation and readout during fabrication
  - Spatial and spectral isolation of at least one candidate element from its neighbors
  - A material layer amenable to selective lateral confinement (e.g., oxidation-selective
    composition)
  produces:
  - A device containing exactly one verified active element with confirmed sub-Poissonian
    emission statistics
  - Deterministic spatial registration of the active element within a sub-wavelength
    aperture
  - Guaranteed single-element operation without post-fabrication voltage tuning
  conflicts_with:
  - Candidate element density too high for spatial/spectral isolation during screening
  - Excitation pulse duration too long relative to emitter radiative lifetime, inducing
    re-excitation
  - Spectral background from unresolved neighboring elements contaminating autocorrelation
    measurement
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a stochastic many-candidate fabrication problem to a deterministic
    single-candidate device by interleaving in-situ verification with progressive
    confinement, transforming "find one good element after fabrication" into "fabricate
    around a pre-verified element."

    '
  before_state: 'A substrate hosting many randomly distributed candidate active elements,
    with no guarantee that any device aperture will contain exactly one functioning
    emitter; device performance is stochastic and post-fabrication isolation requires
    ad-hoc parameter reduction.

    '
  obstacle: 'The candidate elements are distributed stochastically, so any fixed-aperture
    device captures a random subset; there is no post-hoc way to guarantee single-element
    operation without reducing global drive parameters, which sacrifices efficiency
    and reproducibility.

    '
  transformation: 'Interleave a verification pass (electrical excitation + spatial/spectral
    mapping) with progressive device fabrication steps: first identify a single isolated
    candidate in-situ, then define successively smaller confinement apertures centered
    on that candidate, so that each fabrication step is committed only after the prior
    step has confirmed the target element''s quality and isolation.

    '
  invariant_exploited: 'The candidate elements are spatially discrete and spectrally
    distinguishable at the single-element level under electrical excitation, enabling
    unambiguous identification and spatial registration before irreversible fabrication
    steps are taken.

    '
  cost_paid: 'Additional fabrication steps (in-situ contact patterning, low-temperature
    lithography, intermediate etching/deposition cycles) and the requirement that
    the candidate ensemble be dilute enough for unambiguous spatial/spectral isolation
    during screening.

    '
  preconditions:
  - Candidate elements must be spatially sparse enough that at least one is isolated
    from neighbors in both position and spectrum
  - Each candidate element must be individually addressable and excitable via a contact
    scheme compatible with the fabrication process
  - A confinement mechanism (e.g., selective oxidation, etch stop) must exist that
    can shrink the active region around a known coordinate
  failure_modes:
  - Candidate density too high, making spatial/spectral isolation ambiguous during
    the verification pass
  - Excitation pulse too long relative to the emitter relaxation time, causing re-excitation
    that degrades the verification signal and the final single-element statistics
  - Spectral overlap between neighboring candidates prevents unambiguous identification,
    leading to fabrication around a multi-element cluster
sources:
- id: ARXIV-1902.01180
  title: Single-photon light emitting diodes based on pre-selected quantum dots using
    a deterministic lithography technique
  url: https://arxiv.org/abs/1902.01180
solves:
- P-single-photon-light-emitting-diodes-based-on-pre-selecte
uses:
- electrical-electroluminescence-screening
- low-temperature-photolithographic-alignment
- wet-chemical-lateral-oxidation-aperture
- pulsed-current-injection
breaks_obstacle:
- stochastic-multi-emitter-incorporation
- post-fabrication-isolation-by-voltage-reduction
- multi-channel-optical-screening-alignment-instability
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 69.27
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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

- **One-Sentence Insight:** A deterministic, electrically pre-selected lithography process enables fabrication of a single-photon LED from a single, known-good InP quantum dot, eliminating the randomness of prior device fabrication [s:002][s:007].
- **The Trick:** During low-temperature photolithography, a DC current excites individual QDs so that only a spatially and spectrally isolated emitter is identified before device processing begins, ensuring the final device contains exactly one active QD [s:005][s:009].
- **Counterfactual:** Without pre-selection, devices contained multiple QDs randomly placed in a large aperture, requiring voltage reduction to isolate single-dot emission, making deterministic integration impossible [s:006].

## 1. What Was the Problem?

Prior single-photon LEDs based on InP quantum dots suffered from non-deterministic fabrication: multiple QDs were randomly incorporated into large device apertures, making it impossible to guarantee single-photon emission from a known, isolated emitter [s:006]. The only way to observe single-dot behavior was to lower the applied voltage until only one randomly located QD emitted, which was neither controllable nor scalable [s:006]. For quantum key distribution and scalable photonic devices, electrically driven single-photon sources with precise spatial and spectral control were essential [s:004][s:007]. The challenge was to fabricate a device around a *pre-verified* single QD, not to hope for isolation after fabrication [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Earlier demonstrations relied on optical excitation for QD screening, requiring three separate channels (collection, lithography, and optical excitation), which complicated alignment and introduced time-dependent instabilities from laser drift [s:004][s:005]. Devices were fabricated with large apertures containing many QDs, and single-emitter behavior was only achieved by accident—by reducing voltage until only one dot happened to emit [s:006]. This randomness prevented reproducible device performance and scaled poorly to integrated circuits [s:007]. The lack of electrical pre-selection meant that emitter quality could not be guaranteed *before* committing to device processing, wasting fabrication effort on devices with multiple or defective emitters [s:006].

## 3. What Solution Worked

The team developed a deterministic lithography technique where QDs are pre-selected via direct current electroluminescence (EL) during low-temperature photolithography, then the device is fabricated *around* the identified QD with precise spatial alignment [s:005][s:009]. This reduced the required channels to just two (collection and lithography), since electrical pumping replaced optical excitation for screening [s:005]. The final device features a small aperture (~8 μm) defined by wet-chemical oxidation of a high-Al layer, ensuring current confinement to the single pre-selected QD [s:011]. Under pulsed electrical excitation, the device exhibited single-photon emission with $g^{(2)}_\mathrm{dcc}(0) = 0.41 \pm 0.03$, confirming dominant single-photon behavior [s:015][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. A Cr/Au contact grid was patterned via UV photolithography and e-beam evaporation, enabling EL observation during processing [s:009].
2. The sample was spin-coated with positive resist, partially exposed, and wire-bonded to a DC source for electrical QD excitation [s:009].
3. A spatially and spectrally isolated QD was identified via EL mapping under DC bias [s:009][s:010].
4. A 30 μm × 30 μm window (with a ~20 μm circular exclusion) was exposed around the QD at low temperature, then etched via ICP-RIE with SiCl₄:Ar to expose the high-Al oxidation layer [s:010][s:021].
5. A second lithography defined a ~13 μm circle; after image reversal and Al₂O₃ deposition/lift-off, an insulating layer covered everything except the device center [s:011].
6. Wet-chemical oxidation defined an ~8 μm aperture in the high-Al layer, confining current flow to the pre-selected QD [s:011].
7. Pulsed electrical excitation (200 MHz, 200 ps pulse width) yielded single-photon emission from an excitonic line with decay time τ = 599 ps [s:012][s:013].

## 5. Concrete Walkthrough / Core Equation

Consider the background-corrected second-order autocorrelation formula: $g^{(2)}_{\text{bgc}}(0) = (g^{(2)}_\mathrm{dcc}(0) - (1 - \rho^2)) / \rho^2$ [s:016]. Suppose the measured dark-count-corrected value is $g^{(2)}_\mathrm{dcc}(0) = 0.41$ and the signal-to-background ratio is $\rho = 0.7$. Then:

$$g^{(2)}_{\text{bgc}}(0) = \frac{0.41 - (1 - 0.49)}{0.49} = \frac{0.41 - 0.51}{0.49} = \frac{-0.10}{0.49} \approx -0.204$$

This negative value is unphysical, indicating that $\rho = 0.7$ is too low for this $g^{(2)}_\mathrm{dcc}(0)$. For the reported result $g^{(2)}_{\text{bgc}}(0) = 0.23 \pm 0.05$ [s:017], we can solve for the required $\rho$:

$$0.23 = \frac{0.41 - (1 - \rho^2)}{\rho^2} \implies 0.23\rho^2 = 0.41 - 1 + \rho^2 \implies 0.23\rho^2 = \rho^2 - 0.59$$
$$\implies 0.77\rho^2 = 0.59 \implies \rho^2 = \frac{0.59}{0.77} \approx 0.766 \implies \rho \approx 0.875$$

[d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Given values from paper
g2_dcc = 0.41  # dark count corrected
g2_bgc_target = 0.23  # background corrected target

# Solve for rho^2: g2_bgc = (g2_dcc - (1 - rho^2)) / rho^2
# => g2_bgc * rho^2 = g2_dcc - 1 + rho^2
# => rho^2 * (g2_bgc - 1) = g2_dcc - 1
# => rho^2 = (g2_dcc - 1) / (g2_bgc - 1)

rho_squared = (g2_dcc - 1) / (g2_bgc_target - 1)
rho = np.sqrt(rho_squared)

# Verify the formula works
g2_bgc_computed = (g2_dcc - (1 - rho_squared)) / rho_squared

assert np.isclose(rho_squared, 0.59 / 0.77, rtol=1e-3), f"rho^2 mismatch: {rho_squared}"
assert np.isclose(g2_bgc_computed, g2_bgc_target, rtol=1e-10), f"g2_bgc mismatch: {g2_bgc_computed}"
assert 0 < rho < 1, f"rho out of physical range: {rho}"
```

## 6. Verification & Where It Breaks

The device was verified via time-correlated single-photon counting (TCSPC), polarization-dependent spectroscopy (revealing fine structure splitting of 2.79 μeV consistent with an excitonic transition), and second-order autocorrelation measurements [s:013][s:014][s:015]. The raw $g^{(2)}(0) = 0.42 \pm 0.02$ and dark-count-corrected $g^{(2)}_\mathrm{dcc}(0) = 0.41 \pm 0.03$ confirm dominant single-photon emission [s:015]. However, the non-zero values stem from residual background emission and re-excitation during the 200 ps electrical pulse [s:016][s:017]. The technique breaks down if: (1) QD density is too high, making it impossible to isolate a single emitter during pre-selection [s:011]; (2) pulse widths remain long, inducing re-excitation that degrades $g^{(2)}(0)$ [s:017]; or (3) spectral background from nearby QDs (unavoidable without spatial filtering in free-space detection) contaminates the autocorrelation [s:012]. Future improvements require shorter electrical pulses (<200 ps) to eliminate re-excitation [s:017].
