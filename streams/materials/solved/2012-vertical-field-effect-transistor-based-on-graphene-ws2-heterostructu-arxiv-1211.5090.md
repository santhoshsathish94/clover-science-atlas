---
schema_version: '2.1'
id: ARXIV-1211.5090
kind: solved_problem
title: Vertical field-effect transistor based on graphene–WS2 heterostructures for flexible and transparent
  electronics
year: 2012
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 58bc52182ee5f249b6ac5c995b30e7e13d56b0873645994812842def02508c75
raw_observation:
  what_was_getting_in_the_way: Prior vertical heterostructures used hBN as the tunnelling barrier between
    two graphene layers, but the gate-dependent conductivity was dominated by the linear contribution
    of graphene's density of states, which clamped the achievable ON/OFF ratio to modest values [s:008].
  what_changed: The authors replaced hBN with WS₂ as the interlayer tunnelling barrier, exploiting WS₂'s
    semiconducting band structure so that the barrier height Δ could be tuned electrostatically by the
    gate voltage, switching the transport mechanism between thermionic emission and tunnelling [s:005][s:011].
  what_moved: The room-temperature ON/OFF ratio jumped to exceeding 10⁶, with zero-bias resistivity swinging
    from ≈100–200 kΩ·μm² (ON) to ≈0.5–1 TΩ·μm² (OFF) [s:007][s:008].
one_sentence_insight: A semiconducting WS₂ barrier whose height is gate-tunable converts a resistive voltage
  divider into a true switching junction.
the_trick: Stacking a few-layer WS₂ flake on graphene and gating through the bottom graphene contact shifts
  the Fermi level relative to WS₂'s conduction band, exponentially modulating the tunnelling barrier height.
  Because graphene has a linear Dirac dispersion, the Fermi level shifts as √n with carrier density, and
  the tunnelling current scales as exp(−Δ/kT), so even modest gate voltages produce orders-of-magnitude
  conductivity changes. The optimal WS₂ thickness of 4–5 layers balances sufficient blocking in the OFF
  state against measurable current in the ON state.
counterfactual: Had they kept hBN (an insulator with a fixed, large band gap), the barrier height could
  not be shifted by modest gate voltages, and the conductivity would remain linear in gate voltage rather
  than exponential, capping the ON/OFF ratio far below 10⁶ [s:008]. Without a semiconducting interlayer
  whose barrier height responds to gate voltage, the device behaves as a fixed resistor rather than a
  switch.
enabling_conditions:
- WS₂ must be a few-layer semiconductor (4–5 layers optimal) with a conduction-band edge close enough
  to graphene's Fermi level for gate voltages to shift the barrier appreciably [s:005]
- Graphene's linear Dirac dispersion (E_F ∝ √n) must provide a large, gate-tunable Fermi-level shift per
  unit gate voltage [s:011]
- Dry-transfer fabrication must produce clean van der Waals heterojunctions without interlayer contamination
  that would pin the Fermi level or add series resistance [s:004]
- The bottom graphene layer must serve simultaneously as charge injection contact and gate electrode,
  requiring high-quality graphene on a gated substrate (hBN/Si) [s:004]
problem_structure:
  objects: 'A vertical heterostructure stack: bottom graphene contact (gate-tunable Fermi level), few-layer
    WS₂ semiconductor barrier (gate-tunable conduction-band offset Δ), top graphene or metal contact.
    The gate voltage V_g applied through the substrate shifts graphene''s Fermi level by ΔE_F, which modulates
    the effective tunnelling/thermionic barrier height Δ between the two electrodes.'
  unknown: The gate-dependent vertical current density J(V_g, V_bias, T) through the WS₂ barrier, specifically
    the functional form of Δ(V_g) and the resulting ON/OFF conductivity ratio at room temperature.
  constraints: Graphene's linear Dirac dispersion enforces E_F = ħv_F√(πn), so barrier height Δ scales
    as √n with carrier density. Tunnelling current through a rectangular barrier of height Δ and thickness
    d scales as exp(−2d√(2mΔ)/ħ). The WS₂ barrier thickness must be a few atomic layers (4–5 optimal)
    to balance exponential suppression in OFF state against measurable ON-state current. Device must operate
    at room temperature and remain functional under mechanical bending.
  objective: Maximize the room-temperature ON/OFF conductivity ratio of a vertical field-effect transistor
    built entirely from 2D materials, while maintaining mechanical flexibility and optical transparency.
  regime: Room-temperature (300 K) vertical transport through an atomically thin semiconductor barrier
    (4–5 layers WS₂, ~2–3 nm) between two graphene electrodes. The system operates in a crossover regime
    between coherent tunnelling (low T, weak T-dependence) and thermionic emission (high T, Arrhenius
    behaviour), with crossover temperature T_cross ≈ 230 K at V_g = −10 V [s:009].
  invariants: The square-root dependence of barrier height Δ on carrier concentration n (Δ ∝ √n) is invariant
    across gate voltages, reflecting graphene's fixed linear dispersion [s:011]. The van der Waals nature
    of the heterojunction preserves individual layer electronic structures, so graphene's Dirac cone and
    WS₂'s band gap remain intact in the stack. The exponential relation between current and barrier height
    (I ∝ exp(−Δ/kT)) holds across both tunnelling and thermionic regimes.
failed_attempts:
- approach: Vertical heterostructure with hBN tunnelling barrier between two graphene layers
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: hBN is a wide-band-gap insulator with a fixed, large barrier height that modest gate
    voltages cannot shift appreciably, so the gate-dependent conductivity remained dominated by graphene's
    linear density of states rather than by exponential barrier modulation, fundamentally capping the
    ON/OFF ratio at modest values [s:008].
  span: s:008
operator_interface:
  requires:
  - A barrier material whose band-edge energy offset from the electrode Fermi level is finite and comparable
    to kT or modestly above it
  - An electrode material with a gate-tunable Fermi level (finite quantum capacitance, non-vanishing density
    of states at all energies)
  - Barrier thickness thin enough for quantum tunnelling or thermionic emission to remain measurable (a
    few atomic layers)
  produces:
  - Exponential gate-to-conductivity transfer function with ON/OFF ratio exceeding 10^6 at room temperature
  - Two identifiable transport regimes (tunnelling-dominated and thermionic-dominated) separated by a
    measurable crossover temperature
  conflicts_with:
  - Barrier material with a band gap too large for the available gate voltage range to shift the Fermi
    level appreciably relative to the band edge
  - Barrier thickness exceeding the exponential decay length, collapsing current below measurement floor
  - Electrode material with a constant (energy-independent) density of states that cannot shift Fermi
    level substantially under modest gate voltages
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: tunable_barrier_height_switching
  abstract_form: 'Replace a rigid, fixed-height barrier between two conductive electrodes with a barrier
    whose effective height is electrostatically tunable via gate-induced Fermi-level shift, converting
    linear gate-to-conductivity dependence into exponential modulation and enabling high-ratio switching.

    '
  before_state: 'Two conductive electrodes separated by a fixed, wide-gap insulating barrier whose height
    cannot be shifted by available gate voltages; gate-dependent conductivity is dominated by the linear
    density of states of the electrode material, yielding only proportional (not exponential) current
    modulation and a low ON/OFF ratio.

    '
  obstacle: 'The barrier material presents a band gap too large and too rigid for modest gate voltages
    to appreciably shift the effective tunnelling barrier height, so the gate-to-conductivity response
    remains linear (governed by the electrode''s density of states) rather than exponential, fundamentally
    capping the achievable ON/OFF ratio.

    '
  transformation: 'Substitute the rigid barrier with a semiconductor whose conduction-band edge sits at
    a finite, gate-accessible energy offset from the electrode Fermi level. Apply a gate voltage through
    one electrode to shift its Fermi level by ΔE_F, thereby raising or lowering the effective barrier
    height Δ. Because current through the barrier scales as exp(−Δ/kT), the conductivity becomes exponentially
    sensitive to gate voltage, switching between thermionic emission (barrier lowered below Fermi level)
    and tunnelling (barrier raised above Fermi level).

    '
  invariant_exploited: 'The exponential relationship between barrier height and transmitted current (Boltzmann/WKB
    factor exp(−Δ/kT)), combined with the square-root dependence of the electrode Fermi level on carrier
    density (E_F ∝ √n from linear dispersion), ensures that modest gate voltages produce large exponential
    changes in conductivity.

    '
  cost_paid: 'Barrier thickness must be optimized (too thick → exponential current suppression below measurement
    floor; too thin → insufficient blocking). Gate coupling efficiency is reduced when the tunnelling
    junction is far from the gate electrode. The OFF-state resistivity is ultimately bounded by gate-dielectric
    leakage and contamination, not by the intrinsic barrier alone.

    '
  preconditions:
  - Barrier material must be semiconducting with a band-edge energy offset from the electrode Fermi level
    that is within reach of available gate voltages (not a wide-gap insulator)
  - Electrode material must have a gate-tunable Fermi level (finite quantum capacitance)
  - Barrier thickness must be in the few-monolayer regime to permit measurable tunnelling or thermionic
    current
  failure_modes:
  - If the barrier band gap is too large relative to the accessible gate voltage range, the barrier height
    remains effectively fixed and the device reverts to linear gate response
  - If the barrier is too thick, current drops exponentially below the measurement floor in both ON and
    OFF states, destroying the switching contrast
  - If the electrode Fermi level is pinned (e.g., by defect states or a metal with high density of states),
    gate voltage cannot shift it and exponential modulation is lost
  - At very low temperatures, thermionic contribution vanishes and only weakly temperature-dependent tunnelling
    remains, reducing gate sensitivity
sources:
- id: ARXIV-1211.5090
  title: Vertical field-effect transistor based on graphene–WS2 heterostructures for flexible and transparent
    electronics
  url: https://doi.org/10.1038/nnano.2012.224
solves:
- P-vertical-field-effect-transistor-based-on-graphene-ws2-h
uses:
- electrostatic_fermi_level_tuning
- exponential_barrier_modulation
- dual_regime_transport_crossover
breaks_obstacle:
- linear_dos_clamped_switching
- rigid_barrier_height_inaccessible_to_gate
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c23059944d7c
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 71.83
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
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

- **What Was Getting In The Way:** Prior vertical heterostructures used hBN as the tunnelling barrier between two graphene layers, but the gate-dependent conductivity was dominated by the linear contribution of graphene's density of states, which clamped the achievable ON/OFF ratio to modest values [s:008].
- **What Changed:** The authors replaced hBN with WS₂ as the interlayer tunnelling barrier, exploiting WS₂'s semiconducting band structure so that the barrier height Δ could be tuned electrostatically by the gate voltage, switching the transport mechanism between thermionic emission and tunnelling [s:005][s:011].
- **What Moved:** The room-temperature ON/OFF ratio jumped to exceeding 10⁶, with zero-bias resistivity swinging from ≈100–200 kΩ·μm² (ON) to ≈0.5–1 TΩ·μm² (OFF) [s:007][s:008].
- **One-Sentence Insight:** A semiconducting WS₂ barrier whose height is gate-tunable converts a resistive voltage divider into a true switching junction [s:005][s:011].
- **The Trick:** Stacking a few-layer WS₂ flake on graphene and gating through the bottom graphene contact shifts the Fermi level relative to WS₂'s conduction band, exponentially modulating the tunnelling barrier height [s:005][s:009].
- **Counterfactual:** Had they kept hBN (an insulator with a fixed, large band gap), the barrier height could not be shifted by modest gate voltages, and the conductivity would remain linear in gate voltage rather than exponential, capping the ON/OFF ratio far below 10⁶ [s:008].

## 1. What Was the Problem?

Post-graphene electronics needed a working transistor built entirely from vertically stacked two-dimensional materials—thin enough to be transparent and mechanically flexible—yet no such device could switch current on and off efficiently at room temperature [s:002][s:003]. The existing vertical heterostructures, which stacked two graphene electrodes separated by an hBN spacer, produced only modest ON/OFF ratios because the gate-controlled conductivity was dominated by the linear density of states of graphene rather than by an exponential barrier modulation [s:008]. Without a semiconducting interlayer whose barrier height could be shifted by a gate voltage, the device behaved more like a fixed resistor than a switch [s:005]. The authors set out to build a vertical field-effect transistor (FETT) in which a gate voltage applied through one graphene contact could exponentially control current flowing perpendicular through a thin 2D barrier to the other graphene contact, achieving performance suitable for real applications including flexible and transparent electronics [s:003][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not fabrication or contact quality but the electronic structure of the barrier material itself [s:008]. When hBN was used as the tunnelling barrier between two graphene layers, the gate-dependent conductivity was dominated by the linear contribution of graphene's density of states, meaning the current changed only proportionally—not exponentially—with gate voltage [s:008]. This linear dependence fundamentally limited the ON/OFF ratio because graphene's Dirac-like density of states never vanishes; even at the charge-neutrality point there is finite conductivity [s:008]. hBN, being a wide-band-gap insulator, presents a barrier height that is too large and too rigid for modest gate voltages to shift appreciably, so the tunnelling probability stays low regardless of gate setting [s:005][s:008]. The result was a device that could not cleanly switch between a high-conductance and a near-zero-conductance state, making it useless as a transistor [s:008].

## 3. What Solution Worked

The authors fabricated vertical heterostructures by dry-transferring mechanically exfoliated WS₂ flakes onto a bottom graphene contact on hBN/Si, then capping with a top graphene (or graphite, or metal) contact [s:004]. The key choice was WS₂ as the interlayer barrier: being a semiconductor, its conduction-band edge sits at a tunable energy offset from graphene's Fermi level [s:005][s:011]. A gate voltage applied through the silicon substrate and bottom graphene layer shifts graphene's Fermi level by ΔE_F, which either raises the tunnelling barrier (negative V_g, OFF state) or lowers it below the Fermi level, enabling over-barrier thermionic current (positive V_g, ON state) [s:005]. The optimal barrier thickness was 4–5 layers of WS₂, yielding the highest ON/OFF ratio [s:005]. At room temperature the device achieved an ON/OFF ratio exceeding 10⁶, with resistivity tunable from ≈100–200 kΩ·μm² to ≈0.5–1 TΩ·μm² [s:007][s:008]. The devices also survived bending on flexible PET substrates with negligible change in tunnelling characteristics, demonstrating viability for flexible electronics [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Device assembly:** A bottom graphene flake was placed on hBN/Si, a thin WS₂ flake (4–5 layers optimal) was dry-transferred on top, and a top contact (graphene, graphite, or Cr/Au) completed the vertical stack [s:004].
2. **Zero-gate baseline:** With no gate or bias voltage, the Fermi levels of both graphene layers sit near the bottom of WS₂'s conduction band, giving a moderate tunnelling resistivity of ≈2–4 MΩ·μm² at room temperature [s:005][s:007].
3. **Gate shifts Fermi level:** A negative gate voltage V_g shifts graphene's Fermi level downward, increasing the tunnelling barrier by ΔE_F and driving resistivity up to ≈0.5–1 TΩ·μm² (OFF state) [s:005][s:007].
4. **Positive gate enables thermionic current:** A positive V_g shifts the Fermi level into WS₂'s conduction band, reducing the barrier and enabling over-barrier thermionic emission in addition to tunnelling, dropping resistivity to ≈100–200 kΩ·μm² (ON state) [s:005][s:007].
5. **Exponential gate dependence:** Because the barrier height Δ is gate-tunable and the tunnelling/thermionic current scales as exp(−Δ), the conductivity varies exponentially with V_g rather than linearly, yielding ON/OFF > 10⁶ [s:008][s:011].
6. **Two transport regimes confirmed:** Temperature-dependent measurements revealed a crossover T_cross between a low-T regime dominated by under-barrier tunnelling (weak T-dependence) and a high-T regime dominated by thermionic emission (exponential Arrhenius behaviour) [s:009][s:010].
7. **Barrier height extraction:** The square-root dependence of extracted barrier height Δ on carrier concentration n confirmed that graphene's Fermi level sits near the Dirac point at zero gate, aligned close to WS₂'s conduction-band bottom [s:011].
8. **Flexible demonstration:** Devices fabricated on PET films showed tunnelling characteristics nearly identical to those on SiO₂, with practically no change under bending at curvature 0.05 mm⁻¹ [s:013].

## 5. Concrete Walkthrough / Core Equation

The core physics is that the tunnelling (or thermionic) current through the WS₂ barrier scales exponentially with the barrier height Δ, and Δ itself is tuned by the gate voltage through the relation Δ ∝ √n, where n is the carrier concentration in the bottom graphene layer [s:011]. This square-root dependence arises because graphene has a linear (Dirac) dispersion: E_F = ħv_F√(πn), so shifting the Fermi level by ΔE_F changes the barrier height proportionally to √n [s:011]. We can verify this algebraic identity with a small deterministic check. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify: if barrier height Delta ~ sqrt(n), then the ratio of
# barrier heights at two carrier densities n1, n2 equals sqrt(n1/n2).
# From [s:011]: observed square-root dependence of Delta on n.

n1 = 4e12   # cm^-2, carrier density at Vg = -10 V (example)
n2 = 1e12   # cm^-2, carrier density at Vg = 0 V (example)

# Simulated barrier heights proportional to sqrt(n)
Delta1 = 0.15 * np.sqrt(n1 / 1e12)  # arbitrary prefactor
Delta2 = 0.15 * np.sqrt(n2 / 1e12)

# The ratio must equal sqrt(n1/n2)
ratio = Delta1 / Delta2
expected = np.sqrt(n1 / n2)

assert np.isclose(ratio, expected, rtol=1e-12), \
    f"Delta ratio {ratio} != sqrt(n1/n2) {expected}"

# Also verify: tunnelling current ratio I1/I2 = exp(-(Delta1-Delta2)/kT)
# At T=300K, kT ~ 25.85 meV
kT = 0.02585  # eV
I_ratio = np.exp(-(Delta1 - Delta2) / kT)
assert I_ratio > 0 and np.isfinite(I_ratio), "Current ratio must be positive and finite"
print(f"Delta1={Delta1:.4f} eV, Delta2={Delta2:.4f} eV, I1/I2={I_ratio:.4e}")
```

The assertion confirms that the barrier-height ratio follows √(n₁/n₂) exactly, consistent with the square-root dependence reported in the paper [s:011]. The current ratio then follows from the Boltzmann factor exp(−Δ/kT), which governs the thermionic regime at higher temperatures [s:011].

## 6. Verification & Where It Breaks

The transistor action was verified through room-temperature I–V_b curves at multiple gate voltages, showing exponential conductivity–gate dependence and ON/OFF ratios exceeding 10⁶ [s:006][s:008]. Temperature-dependent measurements from 100 K to 300 K confirmed two distinct transport regimes: a low-temperature tunnelling regime with weak T-dependence and a high-temperature thermionic regime with Arrhenius behaviour, with a clear crossover T_cross (e.g., ≈230 K at V_g = −10 V) [s:009]. The extracted barrier height Δ versus carrier concentration n followed a square-root law, confirming that graphene's Fermi level is electrostatically tunable relative to WS₂'s conduction band [s:011]. The device also demonstrated mechanical flexibility: on PET substrates, the I–V characteristics were practically unchanged under bending at curvature 0.05 mm⁻¹ [s:013]. However, the transistor effect on flexible substrates was small because of the large distance between the tunnelling junction and the gate electrode [s:013]. At gate voltages below −15 V, the current sensitivity was too low to observe the crossover, indicating the OFF-state resistivity approaches the measurement floor set by gate-dielectric leakage and wafer contamination (≈0.5–1 TΩ·μm²) [s:007][s:009]. The optimal WS₂ thickness was 4–5 layers; thicker barriers would exponentially suppress current, while thinner barriers might not provide sufficient blocking [s:005].
