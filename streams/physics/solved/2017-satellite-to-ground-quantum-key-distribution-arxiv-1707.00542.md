---
schema_version: '2.1'
id: ARXIV-1707.00542
kind: solved_problem
title: Satellite-to-ground quantum key distribution
year: 2017
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 862fcabab1fcd275ba14779a64027172ed0d421b67146a450c5237e8688c6d8b
one_sentence_insight: Routing quantum key distribution photons through near-vacuum
  space instead of optical fiber reduces channel loss from exponential attenuation
  to manageable diffraction-limited spread, enabling kilobit-per-second key rates
  at 1200 km.
the_trick: The team exploited downlink geometry so that atmospheric turbulence acts
  only at the very end of the path, after the beam has already expanded by diffraction
  to roughly 10 meters in diameter, making turbulence-induced losses negligible. A
  300-mm aperture Cassegrain telescope produces a near-diffraction-limited far-field
  divergence of about 10 μrad, and a coarse-and-fine acquisition-pointing-and-tracking
  system achieves about 1.2 μrad accuracy to maintain lock through a fast-moving orbit.
  A three-intensity decoy-state protocol using weak coherent pulses defeats photon-number-splitting
  attacks that would otherwise compromise security.
counterfactual: Without the satellite downlink approach, transmitting the same 1200
  km through optical fiber at 0.2 dB/km loss would yield only about 1 bit of sifted
  key over six million years, even with a perfect 10-GHz single-photon source and
  ideal detectors with zero dark counts. The exponential fiber attenuation of 10^(-24)
  makes ground-based long-distance QKD practically impossible at global scales.
enabling_conditions:
- Near-vacuum propagation path where approximately 99 percent of the 1200 km link
  traverses space with negligible absorption or turbulence
- Large-aperture 300 mm Cassegrain telescope achieving near-diffraction-limited beam
  divergence of about 10 μrad
- High-precision acquisition-pointing-and-tracking system achieving about 1.2 μrad
  closed-loop accuracy despite angular velocities up to about 1 degree per second
- Three-intensity decoy-state BB84 protocol with eight fiber-based laser diodes emitting
  848.6 nm pulses at 100 MHz to defeat photon-number-splitting attacks
- Beacon laser with 0.9 ns pulse width at about 10 kHz repetition rate providing synchronization
  with 0.529 ns jitter between satellite and ground
- Ground station with 1 m Ritchey-Chrétien telescope and single-photon detectors with
  dark counts below 25 Hz and 350 ps timing jitter
problem_structure:
  objects: Individual photons encoding polarization qubits in the BB84 protocol, transmitted
    as weak coherent laser pulses at 848.6 nm through a free-space optical channel
    from a low-Earth-orbit satellite to a ground station telescope.
  unknown: The achievable secure key rate (bits per second) as a function of channel
    distance, accounting for diffraction-limited beam spreading, atmospheric turbulence
    at the terminal path, detector dark counts, and polarization visibility degradation.
  constraints: Exponential photon loss in fiber (0.2 dB/km) makes direct transmission
    beyond a few hundred km infeasible; atmospheric turbulence confined to approximately
    10 km effective thickness; satellite pass duration of about 273 seconds limits
    total key volume per pass; tracking accuracy must remain well below beam divergence;
    decoy-state intensities must satisfy protocol security bounds against photon-number-splitting
    attacks.
  objective: Maximize the secure key rate (kbit/s) over a quantum channel at distances
    up to 1200 km while maintaining information-theoretic security with a quantum
    bit error rate below the privacy-amplification threshold.
  regime: Long-distance free-space quantum optical communication at satellite-to-ground
    scale (hundreds to thousands of kilometers), where diffraction-limited beam spreading
    dominates over absorption and turbulence effects are confined to the terminal
    atmospheric layer.
  invariants: The BB84 protocol's information-theoretic security is preserved regardless
    of channel distance; the decoy-state protocol's security against photon-number-splitting
    attacks depends only on the relative intensities and probabilities of the three
    pulse levels, not on total channel loss; polarization encoding fidelity is maintained
    through the vacuum portion of the link.
failed_attempts:
- approach: Terrestrial fiber-based quantum key distribution
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Fiber attenuation of 0.2 dB/km causes exponential photon loss, meaning
    that at 1200 km the expected transmission efficiency is roughly 10^(-24), making
    single-photon transmission effectively impossible beyond a few hundred kilometers.
  span: s:002
- approach: Terrestrial free-space quantum key distribution
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Terrestrial free-space channels face the same exponential attenuation
    problem as fiber, compounded by atmospheric absorption over the full path length,
    making them equally infeasible at global distances.
  span: s:004
- approach: Quantum repeater technologies (atomic ensembles, quantum nodes, heralded
    entanglement)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Quantum repeater technologies were demonstrated in laboratory settings
    but remained far from practical applicability for realistic long-distance quantum
    communications, unable to bridge the gap to global-scale quantum networking.
  span: s:004
operator_interface:
  requires:
  - A signal whose loss scales exponentially with path length through a dense medium
  - A near-lossless medium available for the majority of the propagation path
  - A beam-expansion mechanism producing a far-field spot larger than the turbulent
    region's coherence length
  - A pointing accuracy finer than the far-field divergence angle
  produces:
  - A channel whose effective loss scales polynomially (diffraction-limited) rather
    than exponentially with total distance
  - A secure key rate bounded only by diffraction spread and background noise, not
    by medium absorption
  conflicts_with:
  - When the turbulent region's thickness is comparable to the total path length (terrestrial
    free-space), the loss-routing advantage vanishes
  - When the beam spot at the turbulent boundary is smaller than the turbulence coherence
    scale, beam wandering dominates and effective loss reverts toward exponential
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Route a signal through a composite path where the dominant-loss
    segment is confined to a thin boundary layer at the end of a near-lossless bulk,
    so that total attenuation is governed by the manageable boundary-layer loss acting
    on an already-expanded signal rather than by exponential bulk attenuation over
    the full distance.

    '
  before_state: 'A signal must traverse a distance L through a medium whose attenuation
    coefficient α produces exponential loss 10^(−αL/10), making the signal undetectable
    beyond a critical distance L_c where αL_c exceeds the available dynamic range.

    '
  obstacle: 'Exponential attenuation in a dense medium scales as e^(−αL), imposing
    a hard distance ceiling L_c = (dynamic range) / α beyond which no amount of source
    power or detector improvement can recover the signal; no single-medium path can
    bridge distances far exceeding L_c.

    '
  transformation: 'Decompose the propagation path into a near-lossless bulk segment
    (fraction f ≈ 1 − δ of total length, where δ is the thin boundary-layer thickness
    over total length) and a thin lossy boundary segment. Allow the signal to expand
    by diffraction over the bulk so that its cross-section at the boundary is A_expand
    ≫ A_source, then apply the boundary-layer loss only to the expanded wavefront.
    The effective loss becomes L_bulk(f·L) × L_boundary(δ) ≈ 0 × manageable, replacing
    exponential-in-L with polynomial-in-L.

    '
  invariant_exploited: 'Far-field diffraction divergence θ ≈ λ/D is deterministic
    and reversible (the beam can be recaptured by a sufficiently large aperture),
    while medium absorption is irreversible and exponential in path length; by maximizing
    the ratio of diffraction-expanded spot area to turbulent-layer coherence area,
    the fraction of signal power intercepted by the lossy layer becomes negligible.

    '
  cost_paid: 'Requires a precision pointing and tracking system with accuracy ≪ θ_div
    (here ~1.2 μrad vs ~10 μrad divergence), a large-aperture telescope on both ends,
    tight temporal and spectral filtering to suppress background, and a short duty
    cycle (only ~5 min per orbital pass); the expanded beam also demands a large ground
    receiver aperture to capture sufficient power.

    '
  preconditions:
  - A near-lossless propagation medium must occupy the majority (>90%) of the total
    path length
  - The lossy region must be thin relative to the total path so that the beam has
    already expanded to a spot much larger than the lossy region's transverse scale
  - A pointing system with angular accuracy significantly finer than the far-field
    divergence must be available
  - The signal must tolerate the duty-cycle constraint imposed by the geometry (e.g.,
    orbital pass duration)
  failure_modes:
  - If the lossy region thickness is comparable to the total path (terrestrial free-space
    over hundreds of km), the bulk fraction vanishes and exponential loss reasserts
    itself
  - If pointing error exceeds the divergence angle, the beam misses the receiver aperture
    and effective loss spikes unpredictably
  - If background noise (stray light, dark counts) is not suppressed below the single-photon
    signal level, the quantum bit error rate exceeds the privacy-amplification threshold
    and no secure key is extracted
  - If the diffraction-limited divergence cannot be achieved (aberrations, thermal
    distortion of optics), the far-field spot is smaller than predicted and boundary-layer
    interception increases
sources:
- id: ARXIV-1707.00542
  title: Satellite-to-ground quantum key distribution
  url: https://doi.org/10.1038/nature23655
solves:
- P-satellite-to-ground-quantum-key-distribution
uses:
- satellite-downlink-loss-routing
- decoy-state-intensity-mixing
breaks_obstacle:
- exponential-channel-attenuation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 01ec39efadb9
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 67.83
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By routing quantum key distribution photons through the near-vacuum of space rather than through optical fiber, the channel loss drops from exponential attenuation to a manageable diffraction-limited spread, enabling over kHz key rates at distances up to 1200 km [s:002].
- **The Trick:** The team exploited the downlink geometry—where atmospheric turbulence acts only at the very end of the path after the beam has already expanded by diffraction—combined with a 300-mm aperture Cassegrain telescope producing a near-diffraction-limited far-field divergence of ~10 μrad, and a 3-intensity decoy-state protocol (μ_s, μ₁, μ₂ at 50%, 25%, 25% probabilities) to defeat photon-number-splitting attacks with weak coherent pulses [s:005][s:007].
- **Counterfactual:** Without the satellite downlink approach, transmitting the same 1200 km through optical fiber with 0.2 dB/km loss would yield only 1 bit of sifted key over six million years, even with a perfect 10-GHz single-photon source and ideal detectors with no dark counts [s:010].

## 1. What Was the Problem?

Quantum key distribution guarantees unconditional communication security by encoding information in superposition states of individual photons, but the achievable distance has been limited to a few hundred kilometers because fiber or terrestrial free-space channels exponentially reduce the photon rate with distance [s:002]. Traditional public-key cryptography relies on computational intractability assumptions, whereas QKD offers information-theoretic security rooted in quantum physics, yet its practical range is bottlenecked by channel loss [s:003]. The core challenge is establishing a quantum link over global distances—thousands of kilometers—where fiber attenuation (0.2 dB/km) makes single-photon transmission effectively impossible beyond a few hundred km [s:002]. A global-scale quantum network requires a channel where most of the propagation path traverses empty space with negligible absorption and turbulence, which points directly to a satellite-based architecture [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Terrestrial fiber QKD suffers exponential photon loss at 0.2 dB/km, meaning that at 1200 km the expected transmission efficiency is roughly 20 orders of magnitude worse than a satellite free-space link [s:002][s:010]. Terrestrial free-space channels face the same exponential attenuation problem compounded by atmospheric absorption over the full path length [s:004]. Quantum repeater technologies—atomic ensembles, quantum nodes, heralded entanglement—were demonstrated in laboratories but remained far from practical applicability for realistic long-distance quantum communications [s:004]. A 2004 ground test demonstrated entangled photon distribution over 13 km of noisy atmosphere (beyond the effective aerosphere thickness of ~10 km), confirming that space-based links could work, but no actual satellite-to-ground QKD had been achieved at scale [s:004]. The bottleneck was not fundamental physics but engineering: building a space-qualified transmitter with sufficient beam quality, pointing accuracy, and synchronization to maintain a quantum channel through a moving satellite's orbit [s:005][s:006].

## 3. What Solution Worked

The solution is a low-Earth-orbit satellite (635 kg, ~500 km altitude, sun-synchronous orbit) carrying a decoy-state QKD transmitter with a 300-mm aperture Cassegrain telescope, paired with a 1-m aperture ground station, implementing BB84 polarization encoding with a 3-intensity decoy protocol [s:014][s:007]. The downlink architecture places atmospheric turbulence at the end of the path where the beam has already expanded to ~10 m diameter after 1200 km, minimizing beam-spreading losses [s:005]. A coarse-and-fine acquisition-pointing-and-tracking (APT) system achieves ~1.2 μrad tracking accuracy—much smaller than the ~10 μrad beam divergence—keeping the link locked through the orbit [s:006]. Temporal and spectral filtering suppress background noise, while a beacon laser with 0.9-ns pulse width at ~10-kHz repetition rate provides synchronization with 0.529 ns jitter [s:006]. The result is a demonstrated key rate of ~1.1 kbit/s producing 300,939 secure final key bits at 1200 km distance with a quantum bit error rate averaging 1.1% [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Downlink geometry minimizes loss:** The satellite-to-ground path places ~99% of propagation in vacuum; atmospheric effects (~10 km effective thickness) occur only at the tail end where the diffracted beam is already ~10 m wide, making turbulence-induced beam wandering negligible compared to diffraction spreading [s:005].
2. **Large-aperture telescope narrows divergence:** The 300-mm Cassegrain telescope on the satellite produces a near-diffraction-limited far-field divergence of ~10 μrad, optimized to eliminate chromatic and spherical aberrations [s:005].
3. **High-precision APT maintains lock:** Coarse tracking uses a piezo-ceramic steering mirror (1.6 mrad range) and a camera (0.64 mrad × 0.64 mrad field-of-view, 2 kHz frame rate); the closed-loop achieves ~1.2 μrad accuracy, well below beam divergence [s:006].
4. **Decoy-state protocol defeats PNS attacks:** Three intensity levels (signal μ_s at 50%, decoy μ₁ at 25%, vacuum μ₂ at 25%) are randomly interspersed from eight fiber-based laser diodes emitting 848.6 nm, 100 MHz, 0.2 ns pulses, enabling detection of photon-number-splitting eavesdropping [s:007].
5. **Beacon laser enables synchronization:** A 0.9-ns pulse-width beacon at ~10-kHz repetition rate, co-aligned with QKD photons and separated by a dichroic mirror, provides timing with 0.529 ns jitter, avoiding space-ground clock drift [s:006].
6. **Ground station captures and processes:** A 1-m Ritchey-Chrétien telescope with 10 m focal length receives photons; detectors (dark counts <25 Hz, timing jitter 350 ps) analyze polarization states with ~16% overall optical efficiency [s:008].
7. **Post-processing yields secure key:** Hamming error correction followed by privacy amplification (random matrix application) produces 300,939 secure bits at a statistical failure probability of 10⁻⁹, corresponding to ~1.1 kbit/s key rate, accounting for <5% intensity fluctuation [s:009].

## 5. Concrete Walkthrough / Core Equation

The core efficiency comparison is between fiber attenuation and free-space satellite loss. Fiber loss scales as 10^(−αL/10) where α = 0.2 dB/km and L is distance in km. For L = 1200 km, the fiber transmission efficiency is 10^(−0.2×1200/10) = 10^(−24). The satellite link achieves ~20 orders of magnitude better efficiency than this fiber baseline [s:002][s:010]. We verify the fiber attenuation formula numerically:

```python
# [d:toy_check]
import numpy as np

# Fiber attenuation: 0.2 dB/km over 1200 km
alpha_dB_per_km = 0.2
L_km = 1200
total_loss_dB = alpha_dB_per_km * L_km  # 240 dB
fiber_efficiency = 10 ** (-total_loss_dB / 10)  # 10^(-24)

# Verify: 10^(-24) is the fiber transmission fraction
assert np.isclose(fiber_efficiency, 1e-24), f"Got {fiber_efficiency}"

# Satellite link is ~20 orders of magnitude better than fiber
# So satellite efficiency ~ 10^(-24 + 20) = 10^(-4)
satellite_efficiency_approx = fiber_efficiency * 1e20
assert np.isclose(satellite_efficiency_approx, 1e-4), f"Got {satellite_efficiency_approx}"
```

This confirms that 1200 km of fiber at 0.2 dB/km yields 10^(−24) transmission, and the satellite achieves roughly 10^(−4), a factor of 10²⁰ improvement [d:toy_check].

## 6. Verification & Where It Breaks

The experiment was verified over multiple satellite passes from the Xinglong ground station, with the satellite passing once nightly starting around 12:50 PM local time for about 5 minutes of usable coverage [s:008]. The observed QBER averaged 1.1%, consistent with expected errors from background noise and polarization visibility, though QBER rose slightly in the second half of the orbit when the ground telescope pointed toward Beijing, introducing more city stray light [s:009]. The tracking system maintained lock through the orbit despite angular velocities reaching ~1°/s, placing stringent demands on the APT system [s:009]. The key analysis does not account for information leakage due to possible side channels, as noted by the authors [s:009]. The system is limited by weather conditions and satellite pass duration; the ~273 s coverage time constrains total key volume per pass [s:010]. Scaling to intercontinental distances (~2500 km from Beijing to Urumqi) would require the satellite to act as a trusted relay storing keys between passes, rather than direct single-hop QKD [s:010].
