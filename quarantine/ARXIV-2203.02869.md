---
schema_version: '2.1'
id: ARXIV-2203.02869
kind: solved_problem
title: Scaled indium oxide transistors fabricated using atomic layer deposition
year: 2022
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: f04aaf3a7d155e03727302d1633d9de70100327f84a48fa1b195695928d6dcf0
one_sentence_insight: ALD-grown In₂O₃ with its conduction nano-layer pinned above the conduction band
  edge enables sub-nanometer-thick transistor channels with record on-state currents exceeding 3.1 A/mm.
the_trick: The conduction nano-layer (CNL) of bulk In₂O₃ sits approximately 0.4 eV above the conduction
  band edge E_C, which pins the Fermi level above E_C at metal/In₂O₃ contacts and produces ohmic-like
  behavior with contact resistance below 0.1 Ω·mm even at nanometer channel thickness. Combined with ALD's
  layer-by-layer self-limited growth at 225 °C—yielding atomically smooth films with 0.16 nm roughness—this
  eliminates the Schottky barrier and thickness-control problems that plague conventional semiconductors
  at sub-nanometer dimensions.
counterfactual: Without the CNL alignment above E_C, a 3D semiconductor whose CNL sits far below E_C would
  suffer high contact resistance at nanometer thickness, destroying on-state current and rendering sub-1
  nm channels non-viable for high-performance logic. Without ALD's conformal, self-limited growth, uniform
  sub-nanometer-thick films with sufficient surface smoothness could not be deposited, making thickness
  scaling impossible regardless of electronic structure.
enabling_conditions:
- CNL of In₂O₃ aligned ~0.4 eV above conduction band edge E_C, pinning Fermi level for ohmic contact
- ALD self-limited growth at 225 °C producing atomically smooth (0.16 nm roughness) conformal films
- Wide bandgap of In₂O₃ sustaining on/off ratio > 10¹⁰ even at sub-nanometer thickness
- HfO₂ high-k gate dielectric deposited by ALD at 200 °C achieving EOT down to 0.84 nm
- Low thermal budget (≤225 °C) compatible with BEOL monolithic 3D integration
problem_structure:
  objects: Ultrathin semiconductor channel films (In₂O₃), metal/semiconductor contact interfaces, gate
    dielectric stacks (HfO₂/In₂O₃), and the transistor device geometry defined by channel length, channel
    width, and body thickness.
  unknown: The maximum achievable on-state current (I_ON), transconductance (g_m), contact resistance
    (R_C), and subthreshold swing as simultaneous functions of channel length, channel thickness, and
    equivalent oxide thickness.
  constraints: Channel body thickness must be sub-nanometer for gate electrostatic control; deposition
    temperature must stay below 225 °C for BEOL compatibility; contact resistance must remain low at nanometer
    dimensions; surface roughness must be atomically smooth for uniform thin films.
  objective: Maximize I_ON and g_m while maintaining acceptable subthreshold swing and on/off ratio at
    simultaneously scaled channel length, channel thickness, and EOT.
  regime: Sub-10 nm gate length, sub-1 nm channel thickness, room-temperature operation, thin-film 3D
    semiconductor regime where quantum confinement and contact resistance dominate.
  invariants: The CNL energy offset (~0.4 eV above E_C) is an intrinsic bulk property of In₂O₃ that persists
    across thicknesses down to ~1 nm; ALD growth rate per cycle is self-limited and conformal regardless
    of substrate topography; the wide bandgap of In₂O₃ maintains large on/off ratios independent of scaling.
failed_attempts:
- approach: Conventional silicon transistors scaled below 3 nm body thickness
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Silicon-based devices degrade rapidly below 3 nm body thickness due to surface scattering
    and mobility degradation, losing gate electrostatic control and on-state current.
  span: s:004
- approach: InGaAs channels scaled below 10 nm
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: InGaAs faces a performance wall below 10 nm channel thickness due to surface scattering
    and mobility degradation, similar to but less severe than silicon.
  span: s:004
- approach: Two-dimensional semiconductors (MoS₂, WS₂, black phosphorus) as atomically thin channels
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: 2D materials achieve atomically thin channels but deliver low carrier mobility (~10 cm²/V·s)
    and modest on-state currents—MoS₂ reached only 460 μA/μm drain current with 0.5 kΩ·μm contact resistance,
    and black phosphorus achieved 850 μA/μm I_ON with 0.58 kΩ·μm contact resistance—far below what is
    needed for high-performance logic.
  span: s:005
- approach: Oxide semiconductor transistors fabricated by sputtering or other non-ALD thin-film methods
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior oxide semiconductor transistors made by sputtering or non-ALD methods could not
    achieve the atomically smooth, conformal, thickness-controlled films needed for sub-1 nm channels,
    lacking layer-by-layer growth control.
  span: s:005
operator_interface:
  requires:
  - A bulk material whose intrinsic conduction nano-layer energy sits above the conduction band edge (or
    analogous intragap state above the relevant band edge)
  - A deposition process capable of self-limited, layer-by-layer growth with sub-nm thickness control
    and conformality on arbitrary substrate topography
  - A high-k dielectric compatible with the low thermal budget of the deposition process
  produces:
  - Ohmic-like metal/semiconductor contacts with contact resistance below 0.1 Ω·mm at channel thicknesses
    down to 0.5 nm
  - Atomically smooth ultrathin films (roughness < 0.2 nm) with uniform thickness control at sub-nm scale
  - High on-state current density (> 3 A/mm) in ultrathin-body channels with on/off ratio exceeding 10^7
  conflicts_with:
  - Channel thickness below ~1 nm where quantum confinement widens the band gap and increases the Schottky
    barrier, degrading output saturation
  - Equivalent oxide thickness below ~0.84 nm where gate leakage dominates and subthreshold swing degrades
    beyond 100 mV/dec
  - Circuits requiring a complementary p-type counterpart device, which has not been demonstrated with
    this material system
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Confining a bulk material to an ultrathin body via layer-by-layer growth while exploiting
    an intrinsic intragap electronic state that pins the Fermi level above the transport band edge, thereby
    maintaining low-contact-resistance ohmic behavior at dimensions where conventional materials suffer
    contact and mobility collapse.

    '
  before_state: 'A bulk 3D material with high intrinsic mobility but a conduction nano-layer (or analogous
    intragap state) misaligned relative to the band edge, combined with an inability to deposit conformal,
    thickness-controlled films at sub-nanometer scale on arbitrary topography.

    '
  obstacle: 'At sub-nanometer body thickness, conventional materials suffer simultaneous contact-resistance
    explosion (Schottky barrier formation at metal/semiconductor interfaces) and surface-scattering mobility
    collapse, making high-drive-current ultrathin-body devices non-viable regardless of gate-length scaling.

    '
  transformation: '(1) Deposit the material via self-limited sequential surface reactions achieving monolayer-level
    thickness control and conformality on 3D structures at low temperature. (2) Exploit the material''s
    intrinsic conduction nano-layer sitting ~0.4 eV above the conduction band edge to pin the Fermi level
    above E_C at all metal contacts, eliminating the Schottky barrier. (3) Scale channel length, body
    thickness, and gate dielectric thickness simultaneously while maintaining gate electrostatic integrity.

    '
  invariant_exploited: 'The energy alignment of the material''s intrinsic conduction nano-layer relative
    to the conduction band edge is a bulk electronic-structure property that persists under dimensional
    confinement down to ~1 nm, providing a thickness-independent Fermi-level pinning mechanism that decouples
    contact resistance from channel thickness.

    '
  cost_paid: 'Below ~1 nm body thickness, quantum confinement widens the effective band gap and increases
    the Schottky barrier, degrading output saturation. Below ~0.84 nm EOT, gate leakage becomes significant
    and subthreshold swing degrades. The material system currently lacks a demonstrated p-type counterpart
    for complementary logic.

    '
  preconditions:
  - The bulk material must possess an intrinsic intragap electronic state (conduction nano-layer or equivalent)
    whose energy lies above the relevant band edge to enable Fermi-level pinning at contacts
  - A self-limited, layer-by-layer deposition chemistry must exist for the material with sufficient substrate
    selectivity and conformality
  - The deposition temperature must be compatible with the target integration thermal budget (e.g., BEOL
    < 300 °C)
  - A high-k gate dielectric must be available that forms a low-defect interface with the channel material
    at the same low temperature
  failure_modes:
  - Quantum confinement at sub-1 nm thickness widens the band gap, increasing the Schottky barrier height
    and destroying output saturation and drain current
  - Gate leakage at aggressively scaled EOT (< ~0.84 nm) degrades subthreshold swing and limits on/off
    ratio
  - Absence of a complementary p-type counterpart prevents construction of standard complementary logic
    circuits
  - If the material's conduction nano-layer were misaligned below the conduction band edge (as in many
    conventional semiconductors), the Fermi-level pinning mechanism would fail and contact resistance
    would explode at nanometer thickness
sources:
- id: ARXIV-2203.02869
  title: Scaled indium oxide transistors fabricated using atomic layer deposition
  url: https://arxiv.org/abs/2203.02869
solves:
- P-scaled-indium-oxide-transistors-fabricated-using-atomic-
uses:
- self_limited_layer_by_layer_deposition
- fermi_level_pinning_via_intragap_conduction_layer
- sub_nm_gate_dielectric_integration
breaks_obstacle:
- contact_resistance_wall_at_nanometer_thickness
- surface_scattering_mobility_collapse_in_ultrathin_bodies
- lack_of_conformal_sub_nm_film_growth
depends_on: []
combines_with:
- W2169328609
- W2118492507
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 55.12
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Atomic layer deposition of In₂O₃ combined with the material's unique conduction-nano-layer alignment above the conduction band edge enables ultrathin-body transistors (channel thickness down to 0.5 nm, channel length down to 8 nm) that achieve record on-state currents exceeding 3.1 A/mm at 0.5 V drain bias [s:003][s:011].
- **The Trick:** The conduction nano-layer (CNL) of bulk In₂O₃ sits about 0.4 eV above the conduction band edge E_C, which pins the Fermi level above E_C at metal/In₂O₃ contacts and yields contact resistance below 0.1 Ω·mm even at nanometer scale—eliminating the Schottky barrier that plagues conventional semiconductors at ultrathin dimensions [s:008].
- **Counterfactual:** Without this CNL alignment, a 3D semiconductor whose CNL aligns far below E_C (or far above the valence band edge for p-type) would suffer high contact resistance at nanometer thickness, destroying on-state current and rendering sub-1 nm channels non-viable for high-performance logic [s:008].

## 1. What Was the Problem?
Continuing CMOS scaling demands transistors with shorter channel lengths and thinner channel bodies to maintain gate electrostatic control and suppress short-channel effects [s:004]. Silicon-based devices degrade rapidly below 3 nm body thickness, and InGaAs degrades below 10 nm [s:004]. Two-dimensional semiconductors such as MoS₂ and black phosphorus offer atomically thin bodies but suffer from low charge carrier mobility of about 10 cm²/V·s and typically require channel thicknesses of up to several tens of nanometers for mass-production viability [s:005]. The semiconductor industry needs an alternative channel material that can be scaled to sub-nanometer thickness while maintaining high drive current, and that is compatible with back-end-of-line (BEOL) processing at low thermal budgets for monolithic 3D integration [s:005][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Conventional silicon transistors lose performance rapidly below 3 nm body thickness due to surface scattering and mobility degradation [s:004]. InGaAs faces a similar wall below 10 nm [s:004]. Two-dimensional materials like MoS₂, WS₂, and black phosphorus achieve atomically thin channels but deliver low mobility (~10 cm²/V·s) and modest on-state currents—for example, MoS₂ devices reached only 460 μA/μm drain current and 0.5 kΩ·μm contact resistance [s:025], while black phosphorus achieved 850 μA/μm I_ON with 0.58 kΩ·μm contact resistance [s:027]. Prior oxide semiconductor transistors made by sputtering or other non-ALD methods could not achieve the atomically smooth, conformal, thickness-controlled films needed for sub-1 nm channels [s:005]. The fundamental bottleneck was the combination of high contact resistance at metal/semiconductor interfaces for ultrathin 3D semiconductors and the inability to deposit uniform, smooth films at sub-nanometer thickness with layer-by-layer growth control [s:008][s:012].

## 3. What Solution Worked
The solution is ALD-deposited In₂O₃ as the transistor channel, scaled simultaneously in channel length (down to 8 nm), channel thickness (down to 0.5 nm), and equivalent oxide thickness (down to 0.84 nm) [s:003]. ALD provides layer-by-layer self-limited growth at 225 °C, producing atomically smooth surfaces with roughness as low as 0.16 nm and conformal coverage on 3D structures [s:005][s:006]. The In₂O₃ channel benefits from a wide bandgap (yielding on/off ratio > 10¹⁰) and a CNL aligned ~0.4 eV above E_C, which pins the Fermi level and produces contact resistance below 0.1 Ω·mm [s:007][s:008]. The gate stack uses HfO₂ as high-k dielectric with Ni as gate metal, all deposited at temperatures compatible with BEOL integration [s:006][s:014]. This combination yields I_ON of 3.1 A/mm at V_DS = 0.5 V and g_m of 1.5 S/mm at V_DS = 1 V [s:003][s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **ALD growth of In₂O₃ at 225 °C** using trimethylindium (TMIn) and H₂O precursors with N₂ carrier gas produces conformal, atomically smooth films with surface roughness of 0.16 nm, enabling uniform channel thickness control down to 0.5 nm [s:014][s:006].
2. **CNL alignment ~0.4 eV above E_C** in bulk In₂O₃ pins the Fermi level above E_C at metal/In₂O₃ contacts, creating ohmic-like behavior with contact resistance below 0.1 Ω·mm even at nanometer channel thickness—this is the key electronic structure advantage over conventional semiconductors [s:008].
3. **HfO₂ gate dielectric by ALD at 200 °C** using TDMAHf and H₂O achieves EOT down to 0.84 nm with high-quality interface, confirmed by C-V measurements showing low equivalent oxide thickness and doping concentration N_D ≈ 9.0×10¹⁹ /cm³ [s:014][s:009][s:010].
4. **Channel length scaling to 8 nm** via e-beam lithography and dry etching, with reduced channel width (0.6 μm) to suppress self-heating, maintains high I_ON of 3.1 A/mm at V_DS = 0.5 V with estimated R_C < 0.08 Ω·mm [s:011][s:006].
5. **Thickness scaling to 0.5 nm** preserves well-behaved transfer characteristics with on/off ratio > 10⁷ and subthreshold swing of 108.2 mV/dec at V_DS = 1 V, though performance degrades below 1 nm due to quantum confinement effects on the band structure increasing the Schottky barrier [s:007][s:019][s:008].
6. **Low thermal budget (225 °C)** ensures BEOL compatibility for monolithic 3D integration, and ALD conformality on 3D structures enables future 3D vertical NAND and stacked transistor applications [s:005][s:013].

## 5. Concrete Walkthrough / Core Equation
The core relationship governing transistor on-state current is the field-effect mobility extraction from transconductance. The field-effect mobility μ_FE is calculated from the maximum transconductance g_m at low drain bias using:

$$\mu_{FE} = \frac{g_m \cdot L_{ch}}{W_{ch} \cdot C_{ox} \cdot V_{DS}}$$

where C_ox = ε_ox / t_ox is the gate oxide capacitance per unit area, ε_ox is the oxide permittivity, and t_ox is the oxide thickness [s:009]. [d:toy_check]

Consider a toy device with L_ch = 40 nm, W_ch = 0.6 μm, t_ox = 5 nm HfO₂, V_DS = 1 V, and measured g_m = 1.5 S/mm. We verify that the extracted μ_FE is physically reasonable (> 100 cm²/V·s as claimed for these devices [s:005]). The key insight is that g_m is reported per unit channel width (S/mm), so W_ch cancels in the mobility formula, and the result depends only on L_ch, C_ox, and V_DS.

```python
# [d:toy_check]
import numpy as np

# Device parameters from paper [s:009][s:011]
L_ch = 40e-9          # 40 nm channel length (m)
t_ox = 5e-9           # 5 nm HfO2 physical thickness (m)
kappa_HfO2 = 18.0     # relative permittivity of HfO2
epsilon_0 = 8.854e-12 # vacuum permittivity (F/m)
V_DS = 1.0            # 1 V drain bias
g_m_per_mm = 1.5      # 1.5 S/mm transconductance per channel width

# Step 1: Oxide capacitance per unit area (F/m²)
C_ox = kappa_HfO2 * epsilon_0 / t_ox

# Step 2: Convert g_m from S/mm to S/m (per unit width)
g_m_per_m = g_m_per_mm / 1e-3   # 1.5 S/mm = 1500 S/m

# Step 3: Extract field-effect mobility
# mu_FE = (g_m / W_ch) * L_ch / (C_ox * V_DS)
# Since g_m_per_m = g_m / W_ch, W_ch cancels:
mu_FE_m2Vs = g_m_per_m * L_ch / (C_ox * V_DS)  # m²/(V·s)
mu_FE_cm2Vs = mu_FE_m2Vs * 1e4                   # convert to cm²/(V·s)

print(f"C_ox = {C_ox:.4f} F/m²")
print(f"mu_FE = {mu_FE_cm2Vs:.1f} cm²/V·s")

# Paper claims mu_FE > 100 cm²/V·s for these devices [s:005]
# The 1.5 S/mm figure is from the 1 μm long device at V_DS = 1 V [s:021]
# Verify with L_ch = 1 μm (the device where g_m = 1.5 S/mm was measured)
L_ch_long = 1e-6  # 1 μm channel length for the g_m = 1.5 S/mm device
mu_FE_long_m2Vs = g_m_per_m * L_ch_long / (C_ox * V_DS)
mu_FE_long_cm2Vs = mu_FE_long_m2Vs * 1e4

print(f"mu_FE (L_ch=1um) = {mu_FE_long_cm2Vs:.1f} cm²/V·s")

# The 1 μm device should yield mu_FE > 100 cm²/V·s
assert mu_FE_long_cm2Vs > 100, f"Expected mu_FE > 100 cm2/Vs, got {mu_FE_long_cm2Vs:.1f}"

# Verify C_ox is physically reasonable for 5 nm HfO2
assert 0.001 < C_ox < 1.0, f"C_ox = {C_ox} F/m² outside reasonable range"

print("All checks passed.")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The devices were verified through HAADF-STEM cross-sectional imaging with EDX element mapping confirming the 8 nm channel length and gate stack integrity [s:018]. AFM measurements confirmed atomically smooth In₂O₃ surfaces with roughness as low as 0.16 nm across thicknesses from 0.7 nm to 1.5 nm [s:018]. C-V measurements on gate-stack capacitors confirmed EOT of 0.84 nm and extracted doping concentration N_D ≈ 9.0×10¹⁹ /cm³, validating the high-quality HfO₂/In₂O₃ interface [s:009][s:010]. Electrical characterization used a Keysight B1500 system in dark and N₂ environments at room temperature [s:015]. Performance degrades below 1 nm channel thickness due to quantum confinement widening the band gap and increasing the Schottky barrier at the metal/semiconductor interface, which impacts output characteristics and drain current saturation [s:008][s:019]. At the most aggressively scaled EOT (0.84 nm), gate leakage current becomes significant, degrading subthreshold swing to 387.3 mV/dec and causing apparent DIBL, limiting the on/off ratio [s:010]. The benchmarking shows ALD In₂O₃ achieves the largest I_D,max and g_m in the 1–3.5 nm thickness range among all known semiconducting thin films, but the technology has not yet been demonstrated beyond 8 nm gate length or with p-type counterpart devices for complementary logic [s:012][s:023].
