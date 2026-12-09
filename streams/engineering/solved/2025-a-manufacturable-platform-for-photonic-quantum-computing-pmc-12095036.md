---
schema_version: '2.1'
id: PMC-12095036
kind: solved_problem
title: A manufacturable platform for photonic quantum computing
year: 2025
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 73fd440dc57e19e58090fed08b065cdc8f76d49fea1beb9d5a1567b52765ba92
raw_observation:
  what_was_getting_in_the_way: Useful photonic quantum computing requires millions of near-identical components—single-photon
    sources, superconducting detectors, interferometers—performing beyond the state of the art of conventional
    integrated photonics, and these components must be co-integrated on-chip with high heralding efficiency,
    low loss, and fast networking between modules [s:004][s:003].
  what_changed: The authors modified a commercial 300-mm silicon photonics manufacturing flow (GlobalFoundries)
    to include niobium nitride superconducting detector layers, deep metal-filled noise shields, and interferometrically
    coupled resonator photon sources, creating the first fully integrated platform capable of on-chip
    generation, manipulation, and detection of photonic qubits [s:009][s:010].
  what_moved: Dual-rail photonic qubit state preparation and measurement fidelity reached 99.98% ± 0.01%,
    Hong–Ou–Mandel quantum interference visibility between independent on-chip sources reached 99.50%
    ± 0.25%, two-qubit fusion fidelity reached 99.22% ± 0.12%, and chip-to-chip qubit interconnect fidelity
    reached 99.72% ± 0.04%, all conditional on photon detection [s:002][s:020].
one_sentence_insight: Adapting a high-volume commercial semiconductor foundry process to co-integrate
  photon sources, superconducting detectors, and quantum circuits on a single chip enables near-threshold
  photonic quantum computing at manufacturable scale [s:009][s:002].
the_trick: Couple multiple resonators interferometrically to shape the joint spectral intensity of photon
  pairs, achieving 99.5% ± 0.1% spectral purity without external filtering and circumventing the ~93%
  intrinsic limit of single-ring resonator sources [s:015]. Then co-locate the source, spectral filter
  network, and heralding detector on-chip so that pump rejection reaches 99.1 ± 1.2 dB while signal and
  herald photons pass through with only ~1 dB loss, enabling coincidences-to-accidentals ratios up to
  3,000 [s:024][s:023].
counterfactual: Without commercial foundry fabrication, the component density, yield uniformity, and cryogenic
  packaging required for fault-tolerant photonic quantum computing would remain infeasible [s:004][s:021].
  Without co-integration of source and heralding detector, heralding efficiency and system complexity
  would preclude scaling beyond single-chip demonstrations [s:021].
enabling_conditions:
- Commercial 300-mm silicon photonics foundry process (GlobalFoundries) with more than 20 photolithography
  levels providing industrial-scale reproducibility [s:010]
- Niobium nitride superconducting nanowire single-photon detectors integrated directly on-chip with hairpin
  designs achieving median on-chip efficiency of 93.4% [s:017]
- Interferometrically coupled resonator photon sources achieving 99.5% spectral purity without external
  spectral filtering [s:015]
- Deep metal-filled trenches encasing detectors to suppress scattered pump light, combined with in-guide
  interferometric filtering for pump rejection of 99.1 ± 1.2 dB [s:023]
- Undercut regions etched from the silicon substrate providing thermal insulation for phase shifters operating
  above 100 °C at 2 K cryogenic temperatures [s:019]
- Silicon nitride waveguides with single-mode loss of 1.8 ± 0.2 dB m⁻¹ and multimode loss of 0.5 ± 0.3
  dB m⁻¹ replacing lossy silicon waveguides [s:041]
problem_structure:
  objects: Photonic qubits encoded in optical path or polarization modes, single-photon sources based
    on spontaneous parametric down-conversion in coupled resonators, superconducting nanowire single-photon
    detectors, beam splitters, thermal and electro-optic phase shifters, and chip-to-chip optical interconnects
    fabricated on a silicon-on-insulator or silicon-nitride-on-silicon platform.
  unknown: Whether a single manufacturable integrated photonic platform can simultaneously achieve component-level
    performance (source purity, detector efficiency, waveguide loss, switch speed) approaching fault-tolerance
    thresholds for all required primitives—generation, manipulation, detection, and networking—of photonic
    qubits.
  constraints: All components must operate at telecommunications wavelengths compatible with standard
    fiber interconnects; superconducting detectors require cryogenic operation near 2 K; phase shifters
    must function at cryogenic temperatures despite local heating above 100 °C; heralding efficiency demands
    co-location of source and detector on-chip; fabrication must be compatible with high-volume 300-mm
    semiconductor processes.
  objective: Demonstrate that each critical photonic quantum computing primitive—heralded single-photon
    generation, qubit state preparation and measurement, two-qubit quantum interference, Bell fusion,
    and chip-to-chip interconnect—achieves fidelity or efficiency approaching error-correction thresholds,
    all within a single manufacturable platform.
  regime: Near-term fault-tolerant photonic quantum computing requiring millions of physical qubits, operating
    at telecom wavelengths with GHz-rate multiplexing, in a regime where component count scales superlinearly
    with logical qubit count and every component must perform beyond conventional integrated photonics
    state of the art.
  invariants: Photon indistinguishability between independent sources is required for Hong–Ou–Mandel interference
    and fusion operations; spectral purity of heralded single photons is bounded by the resonator geometry
    unless interferometric coupling is employed; heralding efficiency is fundamentally limited by the
    optical loss between source and heralding detector; unitarity of the linear optical network is preserved
    through beam splitters and phase shifters.
failed_attempts:
- approach: Single-ring resonator photon sources
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Single-ring resonator photon sources are intrinsically limited to a heralded photon purity
    of about 93%, which caps two-photon interference visibility and prevents high-fidelity quantum operations
    [s:015].
  span: s:015
- approach: Silicon-on-insulator waveguides for low-loss routing
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Silicon-on-insulator waveguides are limited in propagation loss owing to their large
    refractive index contrast, making them unsuitable for the low-loss routing required in large-scale
    photonic circuits [s:041].
  span: s:041
- approach: Off-chip sources and detectors
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Off-chip sources and detectors cannot achieve the heralding efficiency or component density
    needed for fault tolerance, because the heralding detector must be co-located with the source to minimize
    loss and maximize coincidence rates [s:021].
  span: s:021
- approach: Thermal phase shifters without substrate insulation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Thermal phase shifters reach local temperatures well in excess of 100 °C during operation,
    requiring thermal insulation via undercut regions etched from the silicon substrate to achieve sufficient
    efficiency at 2 K cryogenic temperatures [s:019].
  span: s:019
- approach: Conventional silicon photonics materials for high-speed optical switching
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: High-speed optical switching to multiplex non-deterministic photon sources requires materials
    with low loss-voltage products, which conventional silicon photonics does not provide [s:006].
  span: s:006
- approach: Integrated platforms without photon-number-resolving detection
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Photon-number-resolving detection, required for fusion-based quantum computing, was absent
    from integrated platforms, preventing the identification of unwanted events in entangled state generation
    [s:037].
  span: s:037
operator_interface:
  requires:
  - A high-volume, multi-layer planar fabrication process with >20 lithography levels and demonstrated
    yield uniformity at 300-mm scale
  - A target application demanding co-located generation, routing, and detection of discrete quanta with
    sub-percent conditional fidelity
  - Access to a materials stack supporting superconducting detection layers, low-loss dielectric waveguides,
    and electro-optic modulation on a single substrate
  produces:
  - A monolithic platform achieving >99% conditional fidelity for state preparation, two-source interference,
    Bell fusion, and chip-to-chip interconnect, all benchmarked on a single foundry-fabricated chip
  - Spectral purity >99.3% from quantum sources without external spectral filtering, enabled by interferometrically
    coupled resonator networks
  - Coincidences-to-accidentals ratios up to 3,000 via on-chip heralding with co-integrated detectors
    and scattered-light shielding
  conflicts_with:
  - Applications requiring unconditional (loss-free) operation, since all reported fidelities are conditional
    on photon detection and do not account for propagation loss at scale
  - Platforms where component count per logical unit is below ~10^4, where the fixed cost of foundry integration
    is not amortized
  - Systems requiring operation at wavelengths outside the transparency window of the chosen dielectric
    waveguide material
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Co-design a multi-material monolithic fabrication stack so that all components of a
    multi-stage quantum signal chain—generation, spectral filtering, routing, switching, and detection—are
    integrated on a single high-volume-manufactured substrate, eliminating inter-stage coupling losses
    and enabling component-level performance to meet system-level thresholds at manufacturable scale.

    '
  before_state: 'A multi-stage quantum signal chain whose individual stages (source, filter, router, detector)
    each exist as separate off-chip or heterogeneous modules, with inter-module coupling losses, thermal-mismatch
    instabilities, and component densities that preclude scaling to the millions-of-components regime
    required for fault tolerance.

    '
  obstacle: 'Each stage of the signal chain individually achieves performance below the threshold required
    for the full system, and no existing fabrication process supports co-integration of all required material
    systems (superconducting detectors, low-loss dielectrics, electro-optic modulators, quantum emitters)
    on a single high-yield substrate.

    '
  transformation: 'Extend a commercial high-volume planar process with additional material layers (superconducting
    nanowire detectors, deep metal noise shields, undercut thermal-insulation regions, electro-optic films)
    and redesign key sub-components—interferometrically coupled resonators replacing single-ring sources,
    cascaded resonator networks replacing tunable filters, spatially multiplexed detector arrays—so that
    every stage meets or exceeds its system-level performance target on-chip.

    '
  invariant_exploited: 'The interferometric coupling of multiple resonators shapes the joint spectral
    intensity to cancel the spectral correlations that limit single-resonator sources to ~93% purity,
    exploiting the algebraic structure of coupled-mode interference to achieve >99.3% purity without external
    filtering; additionally, the coincidence-detection protocol exploits temporal orthogonality between
    heralded signal photons and pump leakage to suppress accidental coincidences by three orders of magnitude.

    '
  cost_paid: 'Fabrication complexity increases by >20 additional lithography levels beyond a standard
    silicon photonic process; cryogenic operation at ~2 K is required for superconducting detectors; all
    reported fidelities are conditional on photon detection and do not account for cumulative propagation
    loss, which scales with circuit depth and will dominate at fault-tolerant scale; waveguide crossing
    and splitting losses remain ~2× above target.

    '
  preconditions:
  - A commercial foundry process with >20 lithography levels, 300-mm wafer capability, and demonstrated
    yield uniformity
  - Each subsystem (source, detector, waveguide, switch) must have a demonstrated single-device performance
    metric that, when combined, approaches the system-level fidelity threshold
  - The signal chain must be decomposable into stages whose inter-stage coupling loss is the dominant
    bottleneck (not intrinsic stage inefficiency)
  failure_modes:
  - If cumulative propagation loss across a deep circuit exceeds the heralding efficiency, conditional
    fidelities collapse despite high per-component performance
  - If the number of required components per logical unit is small, the fixed overhead of foundry integration
    (mask sets, cryogenic packaging) is not amortized and the platform is economically infeasible
  - If a required material system cannot be monolithically integrated without degrading adjacent layers
    (e.g., superconducting deposition temperature damaging electro-optic films), the co-integration premise
    fails for that material
sources:
- id: PMC-12095036
  title: A manufacturable platform for photonic quantum computing
  url: https://doi.org/10.1038/s41586-025-08820-7
solves:
- P-a-manufacturable-platform-for-photonic-quantum-computing
uses:
- precision-fabrication-platform-integration
- interferometric-spectral-engineering
- heralded-coincidence-filtering
breaks_obstacle:
- component-performance-below-application-threshold
- off-chip-component-integration-scaling-barrier
- single-resonator-spectral-purity-ceiling
- photonic-propagation-loss-floor
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 52d4ec7b4301
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 65.28
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Useful photonic quantum computing requires millions of near-identical components—single-photon sources, superconducting detectors, interferometers—performing beyond the state of the art of conventional integrated photonics, and these components must be co-integrated on-chip with high heralding efficiency, low loss, and fast networking between modules [s:004][s:003].
- **What Changed:** The authors modified a commercial 300-mm silicon photonics manufacturing flow (GlobalFoundries) to include niobium nitride superconducting detector layers, deep metal-filled noise shields, and interferometrically coupled resonator photon sources, creating the first fully integrated platform capable of on-chip generation, manipulation, and detection of photonic qubits [s:009][s:010].
- **What Moved:** Dual-rail photonic qubit state preparation and measurement fidelity reached 99.98% ± 0.01%, Hong–Ou–Mandel quantum interference visibility between independent on-chip sources reached 99.50% ± 0.25%, two-qubit fusion fidelity reached 99.22% ± 0.12%, and chip-to-chip qubit interconnect fidelity reached 99.72% ± 0.04%, all conditional on photon detection [s:002][s:020].
- **One-Sentence Insight:** By adapting a high-volume commercial semiconductor foundry process to co-integrate photon sources, superconducting detectors, and quantum circuits on a single chip, the authors demonstrated that photonic quantum computing components can achieve near-threshold performance at manufacturable scale [s:009][s:002].
- **The Trick:** Use interferometrically coupled resonators to achieve 99.5% ± 0.1% spectral purity without external filtering, circumventing the ~93% intrinsic limit of single-ring resonator sources, while co-locating source, filter, and heralding detector on-chip to enable high coincidences-to-accidentals ratios up to 3,000 [s:015][s:024].
- **Counterfactual:** Without commercial foundry fabrication, the component density, yield uniformity, and cryogenic packaging required for fault-tolerant photonic quantum computing would remain infeasible; without co-integration of source and heralding detector, heralding efficiency and system complexity would preclude scaling beyond single-chip demonstrations [s:004][s:021].

## 1. What Was the Problem?

Fault-tolerant photonic quantum computing requires millions of physical qubits, each demanding near-identical, high-performance components fabricated at scale [s:003]. These components must perform beyond the state of the art of conventional integrated photonics and include non-standard devices such as high-efficiency single-photon detectors [s:004]. Prior photonic quantum computing platforms depended on off-chip single-photon sources, off-chip detectors, or both, which is sufficient for demonstration but cannot achieve the heralding efficiency and component density required for practical fault-tolerant operation [s:021]. The system must also integrate fast control electronics, high-power cryogenic cooling to support superconducting detectors, and low-loss, high-fidelity networking of qubits between modules [s:004]. Silicon waveguides incur too much propagation loss for fault tolerance, photon sources require complex and power-hungry tuning, and high-speed optical switching is unavoidably necessary to overcome the intrinsic non-determinism of spontaneous single-photon sources [s:032]. The challenge is not a single missing component but a complete technology stack: manufacturable sources, detectors, low-loss waveguides, fast switches, and chip-to-chip interconnects, all operating at telecommunications wavelengths with performance approaching error-correction thresholds [s:002][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Single-ring resonator photon sources are intrinsically limited to a heralded photon purity of about 93%, which caps two-photon interference visibility and prevents high-fidelity quantum operations [s:015]. Silicon-on-insulator waveguides are limited in propagation loss owing to their large refractive index contrast, making them unsuitable for the low-loss routing required in large-scale photonic circuits [s:041]. Off-chip sources and detectors cannot achieve the heralding efficiency or component density needed for fault tolerance, because the heralding detector must be co-located with the source to minimize loss and maximize coincidence rates [s:021]. Thermal phase shifters, while reconfigurable, reach local temperatures well in excess of 100 °C during operation, requiring thermal insulation via undercut regions etched from the silicon substrate to achieve sufficient efficiency at 2 K cryogenic temperatures [s:019]. High-speed optical switching to multiplex non-deterministic photon sources requires materials with low loss-voltage products, which conventional silicon photonics does not provide [s:006]. Finally, photon-number-resolving detection, required for fusion-based quantum computing, was absent from integrated platforms, preventing the identification of unwanted events in entangled state generation [s:037].

## 3. What Solution Worked

The authors developed a fully integrated silicon photonics platform fabricated in a commercial 300-mm foundry, including passive waveguides, niobium nitride superconducting nanowire single-photon detectors, deep metal-filled trenches for optical noise reduction, resistive heaters for phase control, and grating couplers for optical input/output [s:010]. They circumvented the 93% spectral purity limit of single-ring resonators by using interferometrically coupled resonator designs, achieving 99.5% ± 0.1% spectral purity without spectral filtering [s:015]. They integrated source, filter network, and heralding detector on-chip, demonstrating successful on-chip heralded single-photon production with coincidences-to-accidentals ratios up to 3,000 [s:024]. For next-generation performance, they introduced silicon nitride waveguides with single-mode loss of 1.8 ± 0.2 dB m⁻¹ and multimode loss of 0.5 ± 0.3 dB m⁻¹, waveguide crossings with 1.2 ± 0.4 mdB loss, and splitters with 0.5 ± 0.2 mdB loss [s:041]. They demonstrated cascaded resonator sources with 99.35% purity using an order of magnitude less pump power than interferometrically coupled sources, achieving >99% two-source indistinguishability over a ±400-pm resonance shift window [s:035][s:036]. They built waveguide-integrated photon-number-resolving detectors with 98.9% median on-chip efficiency and up to four-photon resolution [s:038]. They introduced barium titanate optical switches with a loss-voltage product of 0.33 ± 0.02 dB·V [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Commercial foundry fabrication:** The technology stack was developed in partnership with GlobalFoundries using a 300-mm, high-volume semiconductor process with more than 20 photolithography levels, inheriting the scalability and performance of industrial manufacturing [s:010].
2. **Interferometrically coupled resonator sources:** By coupling multiple resonators interferometrically, the authors engineered the joint spectral intensity of photon pairs to achieve 99.5% ± 0.1% spectral purity, circumventing the ~93% limit of single-ring resonators [s:015].
3. **On-chip heralding with co-integrated SNSPDs:** NbN superconducting nanowire single-photon detectors were integrated directly onto the photonic chip, with hairpin-shaped designs achieving median on-chip efficiency of 93.4% and average 88.9% ± 3.5% [s:017].
4. **Pump rejection via interferometric filtering:** A series of asymmetric Mach–Zehnder interferometers combined with add-drop resonators achieved pump rejection of 99.1 ± 1.2 dB, with signal and herald photons transmitted through filter networks with approximately 1 dB of loss [s:023].
5. **Scattered light shielding:** Detectors were encased in metal to suppress scattered pump light, combined with in-guide filtering to achieve coincidences-to-accidentals ratios up to 3,000 [s:023][s:024].
6. **Thermal phase shifter insulation:** Undercut regions etched from the silicon substrate provided thermal insulation, allowing phase shifters to reach local temperatures well in excess of 100 °C while maintaining 2 K cryogenic operation [s:019].
7. **Quantum benchmarking circuits:** Path-encoded qubits were prepared using heralded photons and two-mode interferometers, achieving average SPAM fidelity of 99.98% ± 0.01% conditional on photon detection [s:026].
8. **Chip-to-chip networking:** Qubits were transmitted over 42 m of standard telecommunications-grade optical fibre, converted to polarization encoding at the transmitter and back to path encoding at the receiver, achieving 99.72% ± 0.04% interconnect fidelity [s:027][s:020].
9. **HOM interference between independent sources:** Two heralded photons from different sources on the same chip exhibited 99.50% ± 0.25% visibility, the highest measured in any platform at the time, with a source coincidences-to-accidentals ratio of 929 ± 4 [s:029].
10. **Bell fusion measurement:** Two independent path-encoded qubits were projected onto a Bell state using a four-mode linear optical circuit, achieving 99.22% ± 0.12% fidelity with the ideal Bell state [s:031].
11. **Cascaded resonator sources for scalability:** A 24-resonator cascaded design achieved 99.35% purity with an order of magnitude less pump power, and >99% indistinguishability over a ±400-pm resonance shift window, enabling tunerless operation [s:035][s:036].
12. **Photon-number-resolving detection:** Spatial multiplexing of SNSPD elements yielded detectors with 98.9% median on-chip efficiency and the ability to resolve 0, 1, 2, 3, and 4+ photons, required for fusion-based quantum computing [s:038].
13. **Low-loss SiN waveguides:** Silicon nitride waveguides achieved single-mode loss of 1.8 ± 0.2 dB m⁻¹ and multimode loss of 0.5 ± 0.3 dB m⁻¹, with crossings at 1.2 ± 0.4 mdB and splitters at 0.5 ± 0.2 mdB loss [s:041].
14. **Electro-optic switching:** Barium titanate phase shifters grown by molecular-beam epitaxy achieved a loss-voltage product of 0.33 ± 0.02 dB·V, enabling GHz-rate optical switching to multiplex non-deterministic sources [s:006][s:040].

## 5. Concrete Walkthrough / Core Equation

Consider a two-mode interferometer used to prepare a path-encoded photonic qubit. The state of a single photon in two optical modes is controlled by two thermal phase shifters, enabling the encoding of arbitrary qubit states [s:026]. Let the input photon amplitude be split equally by a 50:50 beam splitter, then phase-shifted by φ₁ and φ₂ in the two arms, then recombined by a second 50:50 beam splitter. The output mode amplitudes are:

```python
# [d:toy_check]
import numpy as np

# 50:50 beam splitter matrix (real-valued for simplicity)
BS = 1/np.sqrt(2) * np.array([[1, 1],
                                [1, -1]])

# Input state: photon in mode 0
psi_in = np.array([1, 0])

# Phase shifters
phi1, phi2 = np.pi/3, np.pi/6
phase1 = np.array([[np.exp(1j*phi1), 0], [0, 1]])
phase2 = np.array([[1, 0], [0, np.exp(1j*phi2)]])

# Full circuit: BS -> phase1 -> phase2 -> BS
# Note: phase shifters applied to different arms
U = BS @ phase2 @ phase1 @ BS

# Output state
psi_out = U @ psi_in

# Verify unitarity
assert np.allclose(U @ U.conj().T, np.eye(2)), "Unitary check failed"

# Verify normalization
assert np.isclose(np.linalg.norm(psi_out), 1.0), "Normalization check failed"

# For phi1=0, phi2=pi, output should be in mode 1 (dark port)
U_dark = BS @ np.array([[1, 0], [0, -1]]) @ BS @ psi_in
assert np.isclose(U_dark[0], 0, atol=1e-10), "Dark port check failed"
```

This toy circuit demonstrates the unitary evolution of a single photon through a reconfigurable two-mode interferometer, which is the basic building block for qubit state preparation and measurement in the photonic quantum computing platform [s:026]. The phase shifters enable arbitrary single-qubit rotations, and the beam splitters enable superposition and interference between optical modes [d:toy_check].

## 6. Verification & Where It Breaks

The authors verified their platform through comprehensive quantum benchmarking circuits measuring single-qubit SPAM fidelity, two-qubit quantum interference visibility, Bell fusion fidelity, and chip-to-chip interconnect fidelity, all conditional on photon detection and not accounting for loss [s:020][s:002]. SPAM fidelity was measured by reconstructing the state with the target state for Pauli eigenstates, achieving 99.98% ± 0.01% with heralded photons and 99.996% ± 0.003% with bright coherent light and off-chip photodetectors, showing that higher SPAM fidelity is possible with improved HSPS signal-to-noise ratio [s:026]. HOM interference visibility was measured between heralded photons from two independent sources integrated on the same chip, achieving 99.50% ± 0.25% at a pump repetition rate of 125 MHz with a source coincidences-to-accidentals ratio of 929 ± 4 and a heralded g⁽²⁾(0) = 0.00358 ± 0.00024 [s:029]. Bell fusion fidelity was measured by projecting two independent path-encoded qubits onto a Bell state, achieving 99.22% ± 0.12% with the ideal Bell state [s:031]. Chip-to-chip interconnect fidelity was measured by transmitting qubits over 42 m of standard telecommunications-grade optical fibre, achieving 99.72% ± 0.04% [s:027][s:020].

The baseline technology performance is still not sufficient for useful photonic quantum computing [s:032]. Silicon waveguides incur too much propagation loss for fault tolerance, requiring the transition to silicon nitride waveguides with losses as low as 0.5 ± 0.3 dB m⁻¹ [s:006][s:041]. Photon sources require complex and power-hungry tuning, addressed by cascaded resonator sources with fabrication tolerance over a ±400-pm resonance shift window [s:036]. High-speed optical switching is unavoidably necessary to overcome the intrinsic non-determinism of spontaneous single-photon sources, requiring materials like barium titanate with low loss-voltage products [s:006][s:032]. The platform performance is conditional on photon detection and does not account for loss, which will become critical at scale [s:002][s:020]. Finally, the component losses in silicon nitride waveguide crossings and splitters are about two times away from the target value, whereas the waveguide losses are on target [s:041].
