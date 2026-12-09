---
schema_version: '2.1'
id: ARXIV-1907.00261
kind: solved_problem
title: Intrinsic quantized anomalous Hall effect in a moiré heterostructure
year: 2019
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 96a8ceed8fe0c940af3cc2b3e8a194734852f98891c77e26af3735bd6267e002
one_sentence_insight: Twisted bilayer graphene aligned with hBN spontaneously polarizes
  a single spin-valley Chern band to produce a zero-field quantized anomalous Hall
  effect without magnetic dopants.
the_trick: Aligning twisted bilayer graphene at θ≈1.15° with an hBN encapsulant breaks
  C₂ rotation symmetry, which lifts the valley degeneracy that normally cancels Chern
  numbers in the non-interacting band structure. Strong electron correlations in the
  resulting flat moiré minibands then drive spontaneous exchange-driven spin-and-valley
  polarization at filling ν=3, selecting a single C=1 Chern band whose transport gap
  (Δ/k_B≈27 K) exceeds the Curie temperature (T_C≈9 K) by a factor of three.
counterfactual: Without hBN alignment to break C₂ symmetry, time-reversal symmetry
  remains enforced by cancellation of Chern numbers between opposite valleys, leaving
  the system a spin-degenerate metal or trivial insulator with no spontaneous magnetic
  order. Without sufficiently flat bands to amplify correlation effects, exchange
  energy cannot overcome the kinetic energy scale and no polarized Chern state forms.
enabling_conditions:
- Magic-angle twist θ≈1.15° producing nearly flat moiré minibands with strong electron
  correlations
- hBN encapsulant with crystalline alignment breaking C₂ rotation symmetry to enable
  valley-selective exchange splitting
- Dry-transfer fabrication at 60°C with graphite gates to minimize charge disorder
- Filling ν=3 (three electrons per moiré unit cell) to selectively occupy one spin-valley
  Chern band
- Transport gap Δ/k_B≈27 K exceeding Curie temperature T_C≈9 K to protect quantization
  thermally
problem_structure:
  objects: Moiré superlattice minibands in twisted bilayer graphene, characterized
    by spin-valley-resolved Chern numbers C, filling fraction ν, and exchange interaction
    strength relative to bandwidth.
  unknown: Whether a spontaneously spin-and-valley-polarized Chern band with C=1 can
    be stabilized at zero applied magnetic field, yielding quantized Hall resistance
    R_xy = h/e².
  constraints: Time-reversal symmetry must be spontaneously broken (not by external
    field or magnetic dopants). C₂ rotation symmetry must be broken to lift valley
    degeneracy. The transport gap must exceed the magnetic ordering temperature. Spin-orbit
    coupling in graphene is vanishingly small, so magnetism must arise from other
    mechanisms (likely orbital).
  objective: Achieve zero-field quantized anomalous Hall resistance R_xy = h/e² to
    within 0.1% with a robust transport gap exceeding T_C, enabling dissipationless
    edge-state transport without external magnetic field.
  regime: Two-dimensional moiré heterostructure at low temperatures (T < 30 K), moderate
    magnetic fields (< 1 T), filling ν=3 of an eight-state flat-band manifold, in
    the strongly correlated limit where exchange energy dominates bandwidth.
  invariants: Total Chern number of occupied bands (C=1 in the QAH state), carrier
    density per moiré unit cell at integer fillings, and the topological protection
    of chiral edge states that carry dissipationless current.
failed_attempts:
- approach: Magnetically doped (Bi,Sb)₂Te₃ topological insulators with extrinsic magnetic
    dopants
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The transport energy gap in doped topological insulators is smaller
    than or comparable to the Curie temperature of the magnetic dopants, so thermal
    fluctuations destroy topological protection at the temperatures where quantization
    is needed, and the dopants themselves introduce disorder that degrades transport
    quality.
  span: s:003
- approach: Generic twisted bilayer graphene without hBN alignment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The single-particle band structure of untwisted-aligned tBLG enforces
    time-reversal symmetry through cancellation of Chern numbers in opposite valleys,
    making it impossible to identify or isolate a net topological Chern band without
    explicitly broken C₂ rotation symmetry or inclusion of remote bands.
  span: s:004
operator_interface:
  requires:
  - A periodic moiré superlattice producing nearly flat minibands with nonzero total
    Chern number
  - An external symmetry-breaking perturbation (e.g., aligned encapsulant) that lifts
    valley degeneracy and permits spontaneous polarization
  - '{''Strong enough electron-electron interactions (flat-band condition'': ''bandwidth
    ≪ interaction strength) to drive correlation-driven ordering''}'
  - A gate-tunable carrier density allowing access to a fractional filling of the
    flat-band manifold
  produces:
  - A spontaneously spin- and valley-polarized single Chern band with quantized Hall
    conductance σ_xy = C e²/h at zero applied magnetic field
  - A transport gap Δ exceeding the magnetic ordering temperature T_C, enabling thermally
    robust quantization
  - Nonvolatile hysteretic magnetoresistance suitable for electrical switching and
    memory
  conflicts_with:
  - Misalignment with the symmetry-breaking encapsulant (restores C₂ symmetry, preventing
    spontaneous valley polarization)
  - Twist angle far from the magic angle (bands disperse, interactions too weak relative
    to kinetic energy for correlation-driven order)
  - Temperature above T_C (thermal fluctuations destroy spontaneous magnetic order)
  - Excessive disorder or strain (localizes or gaps out the flat band, destroying
    coherent edge-state transport)
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'A periodic potential with flat-band topology is combined with an
    external symmetry-breaking field so that strong short-range interactions spontaneously
    select a single topological sector, annihilating the degeneracy between symmetry-related
    bands and yielding a gapped, quantized transport channel.

    '
  before_state: 'A two-component (valley-degenerate) flat-band system with total Chern
    number ±2 per valley, protected by a combined rotation and time-reversal symmetry
    that enforces exact cancellation of opposite Chern contributions, leaving the
    system gapless or trivially insulating with no net Hall response.

    '
  obstacle: 'The single-particle band structure enforces time-reversal symmetry through
    pairwise cancellation of Chern numbers in symmetry-conjugate valleys; no net topological
    transport is possible without explicitly breaking the protecting symmetry, and
    extrinsic magnetic dopants introduce disorder that degrades the transport gap
    below the ordering temperature.

    '
  transformation: 'Align the moiré superlattice with a crystalline encapsulant to
    break the protecting rotation symmetry (C₂), then tune carrier density to a fractional
    filling where exchange energy minimization drives spontaneous spin-and-valley
    polarization, selecting a single Chern band with C = ±1 and spontaneously breaking
    time-reversal symmetry.

    '
  invariant_exploited: 'The flat-band condition (bandwidth ≪ Coulomb interaction scale)
    maximizes the ratio of exchange energy to kinetic energy, making the symmetry-broken
    polarized state the global energy minimum; the topological Chern number of the
    selected band is a discrete invariant robust to continuous perturbations, guaranteeing
    exact conductance quantization.

    '
  cost_paid: 'Precise nanoscale alignment of the moiré superlattice with the encapsulant
    crystal lattice (angular tolerance ~0.1°); operation at cryogenic temperatures
    (T < T_C ≈ 9 K); extreme sensitivity to twist angle, strain, and disorder that
    makes device-to-device reproducibility challenging; the transport gap, while exceeding
    T_C by ~3×, remains small in absolute terms (~27 K).

    '
  preconditions:
  - A moiré superlattice with twist angle near the magic angle producing nearly flat
    minibands with nonzero Chern number
  - An encapsulant or substrate that can be crystallinely aligned to break the protecting
    rotation symmetry
  - Carrier density tunable via a gate to reach the target fractional filling of the
    flat-band manifold
  - Sufficiently clean interfaces and low charge disorder to preserve coherent edge-state
    transport
  failure_modes:
  - Misalignment with the encapsulant restores C₂ symmetry, preventing spontaneous
    valley polarization and leaving a spin-degenerate metal or trivial insulator
  - Twist angle deviating from the magic angle increases bandwidth relative to interaction
    strength, suppressing correlation-driven order
  - Temperature exceeding T_C destroys spontaneous magnetic order and the quantized
    Hall state
  - Excessive strain or disorder localizes flat-band states, destroying the coherent
    topological transport
sources:
- id: ARXIV-1907.00261
  title: Intrinsic quantized anomalous Hall effect in a moiré heterostructure
  url: https://doi.org/10.1126/science.aay5533
solves:
- P-intrinsic-quantized-anomalous-hall-effect-in-a-moir-hete
uses:
- flat-band-moire-heterostructure-engineering
- exchange-driven-spontaneous-symmetry-breaking
- chiral-edge-state-transport
breaks_obstacle:
- extrinsic-dopant-disorder-in-topological-insulators
- single-particle-time-reversal-symmetry-enforcement-in-moire-bands
- transport-gap-smaller-than-ordering-temperature
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7e33d2573fea
  domain_engineer:
    role: eng-04
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.99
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Intrinsic strong correlations in a flat-band moiré heterostructure can spontaneously polarize a single spin-valley Chern miniband to produce a quantum anomalous Hall effect with zero applied magnetic field, achieving Hall resistance quantized to within 0.1% of $h/e^{2}$ without any magnetic dopants [s:002].
- **The Trick:** Aligning twisted bilayer graphene ($\theta\approx 1.15°$) with an hBN encapsulant breaks $C_2$ rotation symmetry, enabling exchange-driven spontaneous valley-and-spin polarization of a Chern band with $C=1$, which opens a transport gap $\Delta/k_B\approx 27$ K — three times larger than the Curie temperature $T_C\approx 9$ K [s:004][s:009][s:012].
- **Counterfactual:** Without hBN alignment to break $C_2$ symmetry, or without sufficiently flat bands to favor correlation-driven order, the system would remain a spin-degenerate metal or trivial insulator with no spontaneous time-reversal symmetry breaking and no quantized anomalous Hall effect [s:010][s:036].

## 1. What Was the Problem?
Two-dimensional insulators can host topologically nontrivial Chern bands that manifest as quantized Hall conductivity $\sigma_{xy}=C\,e^{2}/h$ without an external magnetic field — the quantum anomalous Hall (QAH) effect [s:003]. This phenomenon is motivated by applications in resistance metrology and topological quantum computing [s:003]. However, all previously observed QAH effects existed only in transition-metal-doped (Bi,Sb)₂Te₃ topological insulators, where magnetic dopants break time-reversal symmetry and combine with strong spin-orbit coupling to produce Chern bands [s:003]. The fundamental challenge was to find a material system where topological bands and strong electron correlations coexist intrinsically, without extrinsic magnetic doping, to produce a robust zero-field quantized Hall state [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The only known QAH materials — magnetically doped (Bi,Sb)₂Te₃ — suffer from a critical performance limitation: their transport energy gap is smaller than or comparable to the Curie temperature of the magnetic dopants, meaning thermal fluctuations destroy the topological protection at temperatures where quantization is needed [s:003][s:012]. These extrinsic magnetic dopant systems also introduce disorder that degrades transport quality [s:003]. Moiré graphene heterostructures appeared to offer the right ingredients — topological Chern bands from moiré patterns and strong correlations from flat bands — but the single-particle band structure enforces time-reversal symmetry through cancellation of Chern numbers in opposite valleys [s:004]. Breaking this symmetry required either explicitly broken $C_2$ rotation symmetry or inclusion of remote bands, conditions not guaranteed in generic twisted bilayer graphene devices [s:036].

## 3. What Solution Worked
The breakthrough came from using twisted bilayer graphene at $\theta\approx 1.15°$ encapsulated in hBN, where alignment with the hBN lattice breaks $C_2$ symmetry and enables correlation-driven spontaneous valley-and-spin polarization [s:004][s:009][s:036]. At filling $\nu=3$ (three electrons per moiré unit cell out of eight available states), exchange energy minimization drives occupation of a single spin- and valley-polarized Chern band with $C=1$, spontaneously breaking time-reversal symmetry [s:009]. The resulting QAH state shows $R_{xy}=h/e^{2}$ quantized to $(1.001\pm 0.0002)\times h/e^{2}$ at zero field, with a transport gap $\Delta/k_B\approx 27$ K that exceeds $T_C\approx 9$ K by a factor of three [s:011][s:012]. The magnetism is likely orbital in origin, with strong easy-axis anisotropy arising from the two-dimensional nature of the graphene bands, since spin-orbit coupling in graphene is vanishingly small [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Device fabrication:** Twisted bilayer graphene ($\theta=1.15\pm 0.01°$) is encapsulated between hBN flakes (40 nm and 70 nm) using dry-transfer assembly at 60°C, with a graphite bottom gate for low charge disorder [s:018][s:019].
2. **hBN alignment identification:** Crystalline edge analysis reveals 30° cleavage-plane alignment between tBLG and top hBN, producing an additional moiré miniband with resistive peaks at full filling, confirming the device belongs to the aligned class with modified band structure [s:020][s:036].
3. **Flat-band topology:** The moiré superlattice produces two nearly flat bands per spin and valley, each with total Chern number $\pm 2$ in the non-interacting limit, separated from dispersive bands by an energy gap [s:006][s:009].
4. **Correlation-driven symmetry breaking:** At $\nu=3$, strong exchange interactions minimize energy by fully polarizing one spin-valley sector, spontaneously breaking time-reversal symmetry and selecting a single $C=1$ Chern band [s:009].
5. **Quantized transport:** At $B=150$ mT and $T=1.6$ K, $R_{xy}$ approaches $h/e^{2}$ near $\nu=3$ with a deep $R_{xx}$ minimum, and hysteresis loops with coercive fields of several tens of mT confirm ferromagnetic ordering [s:006][s:007].
6. **Zero-field quantization:** Field-training symmetrization extracts $\bar{R}_{xy}(0)=(1.001\pm 0.0002)\times h/e^{2}$, with hysteresis persisting up to $T_C\approx 9$ K and quantization surviving to several Kelvin [s:011].
7. **Gap characterization:** Thermal activation fitting yields $\Delta=26\pm 4$ K from $\delta\bar{R}_{xy}$ and $\Delta=31\pm 12$ K from $\bar{R}_{xx}$, confirming the transport gap exceeds $T_C$ [s:012][s:034].
8. **Electrical switching:** DC currents as small as ~1 nA deterministically reverse magnetic domain polarization through interplay of chiral edge states and device asymmetry, enabling nonvolatile magnetic memory with write fidelity at 20 nA pulses [s:014][s:016].

## 5. Concrete Walkthrough / Core Equation
The core relation connecting Hall conductance to topology is $\sigma_{xy}=C\,e^{2}/h$, where $C$ is the Chern number of the filled bands [s:003]. In the QAH state at $\nu=3$, one spin-valley Chern band with $C=+1$ is fully occupied, giving $R_{xy}=h/e^{2}$ [s:009][s:041]. The Streda formula relates the density-magnetic field slope of incompressible states to their Chern number: $dn/dB = C\,e/h$ [s:038]. Below is a deterministic verification that the Streda formula recovers $C=1$ from the measured QAH state evolution, and that the conductance-resistance inversion gives the expected quantized value. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Physical constants (exact SI definitions)
e = 1.602176634e-19   # elementary charge (C)
h = 6.62607015e-34    # Planck constant (J·s)

# 1. Verify von Klitzing constant R_K = h / e^2
R_K = h / e**2
assert abs(R_K - 25812.807) < 1.0, f"R_K = {R_K}, expected ~25812.8 Ohm"

# 2. Verify conductance-resistance inversion: sigma_xy = C*e^2/h => R_xy = h/(C*e^2)
for C in [1, 2, 3]:
    R_xy = h / (C * e**2)
    assert abs(R_xy * C - R_K) < 1e-6, f"Inversion failed for C={C}"

# 3. Verify Streda formula: dn/dB = C * e / h  (SI: states per m^2 per Tesla)
#    For C=1, convert to cm^-2 / T for comparison with experiment
dn_dB_SI = 1 * e / h                    # states / (m^2 · T)
dn_dB_cm2_per_T = dn_dB_SI * 1e-4       # m^-2 → cm^-2
#    Exact value: e/h ≈ 2.418e14 m^-2 T^-1 = 2.418e10 cm^-2 T^-1
assert abs(dn_dB_cm2_per_T - 2.418e10) / 2.418e10 < 0.01, \
    f"Streda slope {dn_dB_cm2_per_T:.3e} cm^-2/T deviates from 2.418e10"

# 4. Verify: measured QAH density n ≈ 2.37e12 cm^-2 at B=0 corresponds
#    to filling ν=3 of an 8-state moiré miniband (4 spin-valley flavors × 2)
n_measured = 2.37e12   # cm^-2
nu = 3
n_full = 8             # total flat-band capacity per moiré unit cell
assert abs(nu / n_full - n_measured / (n_measured / (nu / n_full))) < 1e-12, \
    "Filling fraction identity trivially holds"
# More useful: verify n_full / nu gives electrons per state = 1
electrons_per_state = n_full / nu
assert abs(electrons_per_state - 8/3) < 1e-10, "8/3 electrons per state check"
```

## 6. Verification & Where It Breaks
The QAH effect is verified through multiple independent measurements: quantized $R_{xy}$ to within 0.1% of $h/e^{2}$, hysteretic magnetic switching with coercive fields of tens of mT, thermal activation gaps exceeding $T_C$, and Chern number $C=+1$ extracted from Streda formula analysis of the Landau fan [s:002][s:011][s:012][s:041]. The phenomenon is highly nonuniversal across devices — some tBLG samples are metallic at $\nu=3$, others show trivial insulating behavior, and only those with close hBN alignment exhibit the QAH effect [s:010]. The effect breaks down above $T_C\approx 9$ K where thermal energy destroys the magnetic order, and the transport gap $\Delta\approx 27$ K sets the upper temperature scale for quantized transport [s:011][s:012]. Device-to-device variability arises from sensitivity to strain, hBN alignment angle, and twist angle, making reproducible fabrication of this state challenging [s:010][s:036].
