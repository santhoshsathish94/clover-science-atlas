---
schema_version: '2.1'
id: PMC-3717497
kind: solved_problem
title: High transconductance organic electrochemical transistors
year: 2013
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 68bdbca9fcf4596e5b8c463f22846c88f979ab3eca196b5a5cc2f46a80ac7a06
raw_observation:
  what_was_getting_in_the_way: Organic transistors were dismissed as low-performance because their transconductance
    was far below inorganic semiconductors, and prior electrolyte-gated designs relied on interfacial
    charge accumulation at a dielectric boundary, limiting the volume of charge that could modulate the
    channel current [s:005] [s:014].
  what_changed: The authors used a thick (400 nm) PEDOT:PSS film as the channel so that ions from the
    electrolyte inject into the bulk volume of the polymer rather than merely accumulating at a surface,
    turning the entire film into an active electrochemical gate [s:006] [s:014].
  what_moved: Peak transconductance reached 2.7 mS for a typical device and 4.0 mS for the best device,
    outperforming electrolyte-gated graphene by one order of magnitude and silicon by two orders of magnitude
    [s:008].
one_sentence_insight: Injecting ionic charge into the volume of a conducting-polymer channel, not just
  its surface, unlocks transconductance in the mS range from a soft, flexible organic device.
the_trick: 'Remove the gate dielectric entirely so ions can penetrate the full 400-nm PEDOT:PSS film,
  doping or dedoping holes throughout the bulk and producing a large, volumetric modulation of drain current
  [s:006] [s:014]. The channel is a mixed ionic-electronic conductor: cations from the electrolyte compensate
  the sulphonate counter-ions on PSS and reduce hole density throughout the film volume, so the entire
  3D bulk—not just a 2D interface—contributes to current modulation.'
counterfactual: Without bulk ion injection—i.e., keeping a dielectric layer between electrolyte and channel—the
  device would behave like an electrolyte-gated field-effect transistor, confining charge to the interface
  and yielding transconductance an order of magnitude lower [s:014].
enabling_conditions:
- Channel must be a mixed ionic-electronic conductor (PEDOT:PSS) allowing both electronic holes and ionic
  cations to coexist and be modulated throughout its bulk volume [s:006].
- No gate dielectric between electrolyte and channel, so cations can physically penetrate the full film
  thickness rather than accumulating at a surface [s:006] [s:014].
- Channel thickness (400 nm) must be large enough to provide volumetric charge capacity but thin enough
  that ion transit time does not completely kill the operating frequency [s:014].
- Aqueous electrolyte (100-mM NaCl) with mobile cations capable of injecting into and compensating the
  polymer's fixed anions [s:006].
problem_structure:
  objects: A mixed ionic-electronic conducting polymer film (PEDOT:PSS) serving as both channel and gate-active
    layer, an electrolyte supplying mobile cations, and source/drain electrodes injecting and collecting
    electronic current.
  unknown: The maximum achievable transconductance g_m = ΔI_D / ΔV_G for an organic transistor, and the
    physical mechanism governing volumetric charge injection and its frequency dependence.
  constraints: Charge modulation is limited by ion mobility in the polymer bulk; electronic transit time
    (τ_e = 12.6 μs) is much faster than ion transit, so ion transport sets the bandwidth ceiling [s:010]
    [s:011]. Device operates only in depletion mode (positive gate bias reduces drain current) [s:007].
    Channel thickness trades off transconductance against switching speed [s:014].
  objective: Maximize transconductance (and hence power gain) of an organic transistor while retaining
    mechanical flexibility and biocompatibility for bioelectronic applications [s:004] [s:005].
  regime: Low-frequency (DC to ~1 kHz) volumetric doping regime of a thick mixed conductor; below the
    ion-transport cutoff frequency where transconductance is ion-limited rather than electronics-limited
    [s:010].
  invariants: The total fixed negative charge density from PSS sulphonate anions in the film is conserved;
    each injected cation compensates one anion and dedopes one hole, so the volumetric charge balance
    Q = ∫ρ_ion dV governs the maximum modulation depth [s:014].
failed_attempts:
- approach: Interfacial charge accumulation in electrolyte-gated transistors with a gate dielectric
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior electrolyte-gated transistors accumulated ionic charge only at the interface between
    the electrolyte and a gate dielectric or semiconducting channel, confining the active charge to a
    two-dimensional sheet and inherently capping transconductance [s:014].
  span: s:014
- approach: Electrolyte-gated graphene transistors
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The best-performing electrolyte-gated graphene transistor achieved only 420 μS of transconductance,
    roughly an order of magnitude below what volumetric doping delivers, because charge was still confined
    to the 2D graphene sheet at the interface [s:022].
  span: s:022
- approach: Solid-state organic transistors with ionic liquid gel (e.g., P3HT)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Solid-state organic transistors using P3HT with ionic liquid gel reached only 50 μS transconductance,
    still far below the mS range, because the interfacial accumulation mechanism limited the total modulated
    charge [s:022].
  span: s:022
- approach: Organic transistors broadly (historical reputation)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Organic transistors were "largely viewed as belonging to the low-end of the performance
    spectrum" and no organic device had demonstrated transconductance in the mS range, a perception rooted
    in the interfacial-only charge modulation bottleneck [s:002] [s:008].
  span: s:002
operator_interface:
  requires:
  - A mixed ionic-electronic conducting medium whose thickness is comparable to or exceeds the charge
    screening length, so that injected charge can populate a bulk volume rather than a single interface
  - Direct (dielectric-free) exposure of the conducting medium to the charge-injection source, enabling
    volumetric penetration
  - A charge-injection rate (ion mobility) that is the limiting transport timescale, not the electronic
    transit time
  produces:
  - A modulation depth (output change per unit input drive) that scales with the volume of the conducting
    medium rather than its surface area, yielding orders-of-magnitude gain over interfacial-only designs
  - Depletion-mode or accumulation-mode volumetric control of bulk conductivity, confirmed by monotonic
    output-current vs. input-voltage characteristic
  conflicts_with:
  - When the conducting medium is too thick relative to the charge-injection timescale, the modulation
    bandwidth collapses (frequency roll-off) because volumetric transport cannot keep pace with the drive
    signal
  - When a dielectric barrier is re-introduced between the injection source and the conducting medium,
    the mechanism reverts to interfacial accumulation and the volumetric scaling advantage is lost
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: volumetric_charge_injection_modulation
  abstract_form: 'Replace a surface-confined charge-accumulation mechanism with a volumetric charge-injection
    mechanism by removing the interfacial barrier, so that the modulated quantity scales with the volume
    of a mixed-conductor medium rather than its cross-sectional area.

    '
  before_state: 'A charge-modulated transport system where injected charge is confined to a two-dimensional
    interface between a dielectric barrier and a conducting channel, limiting the total modulated charge
    to a monolayer-scale sheet.

    '
  obstacle: 'The interfacial barrier (dielectric layer) that confines charge accumulation to a 2D sheet,
    capping the total modulated charge and therefore the output-to-input gain at a level set by interfacial
    capacitance alone.

    '
  transformation: 'Remove the dielectric barrier so that charge carriers from the injection source penetrate
    the full thickness of a mixed ionic-electronic conductor, doping or dedoping the entire bulk volume
    and producing a modulation proportional to the channel volume rather than its surface area.

    '
  invariant_exploited: 'The volumetric charge capacity of a mixed conductor (both electronic and ionic
    carriers coexisting throughout the bulk) far exceeds the areal charge capacity of an interface; the
    transformation exploits the fact that removing the barrier converts a surface-extensive quantity into
    a volume-extensive one.

    '
  cost_paid: 'The volumetric ion-transport timescale (governed by ionic mobility in the medium) becomes
    the bandwidth-limiting factor, imposing a frequency ceiling (~1 kHz in the demonstrated case) that
    is orders of magnitude slower than the electronic transit time; additionally, thicker channels increase
    response time, creating a direct trade-off between gain and speed.

    '
  preconditions:
  - The conducting medium must be a mixed ionic-electronic conductor (both carrier types mobile and able
    to coexist)
  - The medium thickness must be on the order of or exceed the ionic charge penetration depth at the operating
    frequency
  - The injection source must be in direct contact with the medium (no intervening dielectric)
  - The medium must be chemically stable under the applied electrochemical doping/dedoping cycle
  failure_modes:
  - At drive frequencies exceeding the ionic transport rate, volumetric charge injection cannot keep up
    and modulation depth collapses toward zero
  - If the medium is made too thin to reduce response time, the volumetric advantage vanishes and modulation
    depth drops proportionally with thickness
  - If the medium cannot sustain reversible volumetric doping (e.g., irreversible chemical degradation),
    the device fails after limited cycling
  - If the injection source is incompatible with the medium (e.g., non-aqueous electrolyte with an aqueous-processable
    conductor), ionic penetration is blocked or parasitic reactions dominate
sources:
- id: PMC-3717497
  title: High transconductance organic electrochemical transistors
  url: https://doi.org/10.1038/ncomms3133
solves:
- P-high-transconductance-organic-electrochemical-transistor
uses:
- volumetric-charge-injection-through-thick-mixed-conductor
breaks_obstacle:
- interfacial-charge-accumulation-transconductance-ceiling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7902701548ba
  domain_engineer:
    role: eng-05
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 66.06
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Organic transistors were dismissed as low-performance because their transconductance was far below inorganic semiconductors, and prior electrolyte-gated designs relied on interfacial charge accumulation at a dielectric boundary, limiting the volume of charge that could modulate the channel current [s:005] [s:014].
- **What Changed:** The authors used a thick (400 nm) PEDOT:PSS film as the channel so that ions from the electrolyte inject into the *bulk volume* of the polymer rather than merely accumulating at a surface, turning the entire film into an active electrochemical gate [s:006] [s:014].
- **What Moved:** Peak transconductance reached 2.7 mS for a typical device and 4.0 mS for the best device, outperforming electrolyte-gated graphene by one order of magnitude and silicon by two orders of magnitude [s:008].
- **One-Sentence Insight:** Injecting ionic charge into the *volume* of a conducting-polymer channel, not just its surface, unlocks transconductance in the mS range from a soft, flexible organic device [s:014].
- **The Trick:** Remove the gate dielectric entirely so ions can penetrate the full 400-nm PEDOT:PSS film, doping or dedoping holes throughout the bulk and producing a large, volumetric modulation of drain current [s:006] [s:014].
- **Counterfactual:** Without bulk ion injection—i.e., keeping a dielectric layer between electrolyte and channel—the device would behave like an electrolyte-gated field-effect transistor, confining charge to the interface and yielding transconductance an order of magnitude lower [s:014].

## 1. What Was the Problem?
Transistors need high transconductance ($g_m = \Delta I_D / \Delta V_G$) to amplify small input signals into large output currents, which is essential for switching, driving, and biosensing applications [s:005]. Organic semiconductors offer easy fabrication, synthetic tunability, and mechanical flexibility, but their transconductance was historically dismissed as inferior to inorganic alternatives like silicon, oxides, and graphene [s:005]. The challenge was to build an organic transistor whose gain rivals or exceeds conventional solid-state devices while retaining the mechanical compliance and biocompatibility needed for applications such as medical diagnostics and bioelectronic implants [s:004]. Prior organic transistors were "largely viewed as belonging to the low-end of the performance spectrum" [s:002], and no organic device had demonstrated transconductance in the mS range [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Electrolyte-gated transistors prior to this work accumulated ionic charge only at the *interface* between the electrolyte and a gate dielectric or semiconducting channel, meaning the active charge was confined to a two-dimensional sheet [s:014]. This interfacial mechanism inherently limits the total charge that can modulate the channel, capping transconductance. The best-performing electrolyte-gated graphene transistor achieved only 420 μS of transconductance [s:022], roughly an order of magnitude below what the authors demonstrate. Solid-state organic transistors (e.g., P3HT with ionic liquid gel) reached only 50 μS [s:022]. The fundamental bottleneck was geometric: without a dielectric, ions could not penetrate a thick channel to modulate its bulk conductivity, and with a dielectric, charge accumulation was restricted to a monolayer-scale interface [s:014].

## 3. What Solution Worked
The authors fabricated OECTs with a 400-nm-thick PEDOT:PSS channel (conductivity up to 1,000 S cm⁻¹), patterned by photolithography, with gold source/drain contacts and a 2-μm parylene-C insulating layer that exposes only the channel to a 100-mM NaCl electrolyte [s:006]. By eliminating the gate dielectric between the electrolyte and the channel, cations from the electrolyte inject into the entire volume of the PEDOT:PSS film, compensating the sulphonate anions on PSS and dedoping holes in PEDOT throughout the bulk [s:007] [s:014]. This volumetric doping mechanism produces a drain-current modulation proportional to the channel volume, yielding transconductance of 2.7 mS (typical, $L=5\;\mu\text{m}$, $W=10\;\mu\text{m}$) and 4.0 mS (best, $L=10\;\mu\text{m}$, $W=10\;\mu\text{m}$) [s:008]. The devices remain functional after aggressive mechanical crumpling and peeling from a sacrificial glass substrate [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Thick mixed ionic-electronic conductor channel:** A 400-nm PEDOT:PSS film is deposited and patterned, providing a bulk volume where both electronic holes and ionic cations can coexist and be modulated [s:006].
2. **No gate dielectric at the channel:** A parylene-C layer insulates the metal contacts but leaves the channel directly exposed to the electrolyte, allowing cations to enter the polymer film rather than accumulating at a dielectric surface [s:006].
3. **Volumetric dedoping mechanism:** A positive gate bias drives cations into the PEDOT:PSS, compensating PSS sulphonate anions and reducing hole density throughout the film volume—this is depletion-mode operation, confirmed by drain current decreasing with increasing gate voltage [s:007].
4. **Large injected charge:** At low frequencies, ~2.5 nC of ionic charge is injected, corresponding to $7.8 \times 10^{20}$ ions cm⁻³, within the doping level of PEDOT:PSS, indicating operation near complete dedoping [s:014].
5. **Frequency response set by ion transport:** The small-signal transconductance stays near the DC value up to ~1 kHz, limited by ion mobility in the polymer (electronic transit time $\tau_e = 12.6\;\mu\text{s}$, much faster) [s:010] [s:011].
6. **Power amplification:** At $V_D = -0.6\;\text{V}$, $V_G = 0.275\;\text{V}$, a 100 mV gate signal produces 270 μA drain-current change, yielding 59 dB power gain from <10 nA input current [s:016].

## 5. Concrete Walkthrough / Core Equation
The core relationship is the transconductance definition $g_m = \Delta I_D / \Delta V_G$. From the paper, at the bias point $V_D = -0.6\;\text{V}$, $V_G = 0.275\;\text{V}$, a 100 mV increase in gate voltage produces a 270 μA change in drain current [s:016]. We can verify this yields $g_m = 2.7\;\text{mS}$, matching the reported peak value [s:008]. We can also verify the power amplification: input signal power $= 100\;\text{mV} \times 2\;\text{nA} = 200\;\text{pW}$, output signal power $= 0.6\;\text{V} \times 270\;\mu\text{A} = 162\;\mu\text{W}$, giving a power gain ratio of $162\;\mu\text{W} / 200\;\text{pW} = 810{,}000$, which in dB is $10\log_{10}(810{,}000) \approx 59\;\text{dB}$ [s:016].

```python
# [d:toy_check]
import numpy as np

# Values from [s:016] and [s:008]
dVG = 100e-3        # 100 mV gate modulation
dID = 270e-6        # 270 μA drain current change
gm_reported = 2.7e-3  # 2.7 mS peak transconductance [s:008]

# Verify transconductance
gm_computed = dID / dVG
assert np.isclose(gm_computed, gm_reported, rtol=0.01), f"gm mismatch: {gm_computed}"

# Verify power amplification from [s:016]
V_in_signal = 100e-3   # 100 mV
I_in_signal = 2e-9     # 2 nA
P_in = V_in_signal * I_in_signal  # 200 pW

V_out_signal = 0.6     # 0.6 V
I_out_signal = 270e-6  # 270 μA
P_out = V_out_signal * I_out_signal  # 162 μW

power_gain_dB = 10 * np.log10(P_out / P_in)
assert np.isclose(power_gain_dB, 59, atol=1), f"Power gain mismatch: {power_gain_dB} dB"
```

## 6. Verification & Where It Breaks
The transconductance was verified across 12 devices of similar dimensions, showing a peak $g_m = 2.2 \pm 0.8\;\text{mS}$, confirming reproducibility [s:008]. Mechanical robustness was tested on 16 devices across three different substrates: after peeling from glass and aggressive crumpling, transconductance and time response showed little variation [s:013]. The frequency response was confirmed to be ion-transport-limited by matching the transconductance roll-off to the injected ionic charge $Q$ derived from impedance measurements [s:012]. However, the device breaks down or degrades in several scenarios: at frequencies above ~1 kHz, ion transport cannot keep up and transconductance drops [s:010]. Making the channel thinner speeds up response but reduces drain current and transconductance proportionally [s:014]. The device operates only in depletion mode (positive gate bias reduces drain current) [s:007], and the electrolyte must be aqueous—performance in non-aqueous or solid electrolytes is not demonstrated here. Finally, III–V bulk semiconductor devices can still achieve 30–50 mS transconductance at large channel widths, so the OECT does not surpass the absolute highest-performance solid-state technologies [s:008].
