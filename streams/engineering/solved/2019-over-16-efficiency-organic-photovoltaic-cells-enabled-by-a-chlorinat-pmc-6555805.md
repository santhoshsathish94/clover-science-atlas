---
schema_version: '2.1'
id: PMC-6555805
kind: solved_problem
title: Over 16% efficiency organic photovoltaic cells enabled by a chlorinated acceptor with increased
  open-circuit voltages
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 91d62a278384959d961304d3eb83ea17458526f179dfbd9913ab7bb4b5bb3273
one_sentence_insight: Chlorinating a non-fullerene acceptor raises open-circuit voltage by 33 mV despite
  a 100 meV LUMO downshift, because non-radiative energy loss drops by 24 meV.
the_trick: Replace fluorine with chlorine on the BTP-4F (Y6) acceptor backbone to exploit chlorine's stronger
  intramolecular charge transfer, which broadens absorption and boosts short-circuit current. Simultaneously,
  engineer the blend morphology to achieve a 2.5× higher electroluminescence quantum efficiency (3.47×10⁻⁴
  vs 1.40×10⁻⁴), suppressing non-radiative recombination enough to more than offset the expected voltage
  penalty from the deeper LUMO.
counterfactual: Without the 24 meV reduction in non-radiative loss, the 100 meV LUMO downshift from chlorination
  would have strictly lowered V_OC below the fluorinated counterpart, collapsing power conversion efficiency
  just as seen in prior chlorinated acceptors like IT-4Cl.
enabling_conditions:
- Chlorine substitution on the BTP-4F/Y6 acceptor backbone to enhance intramolecular charge transfer and
  broaden absorption
- Blend morphology optimization via chlorobenzene/1-chloronaphthalene processing to suppress non-radiative
  recombination
- Higher charge carrier mobility (1.82×10⁻⁴ vs 7.45×10⁻⁵ cm² V⁻¹ s⁻¹) and longer carrier lifetimes (2.4
  μs vs 1.5 μs) in BTP-4Cl blends
problem_structure:
  objects: Non-fullerene organic acceptor molecules (BTP-4F, BTP-4Cl) blended with a polymer donor (PBDB-TF),
    characterized by molecular orbital energies (LUMO, HOMO), optical absorption spectra, and thin-film
    blend morphology in a multilayer OPV device stack.
  unknown: The open-circuit voltage (V_OC) and overall power conversion efficiency (PCE) achievable when
    broadening absorption via chlorination, specifically whether V_OC can be maintained or improved despite
    a predicted LUMO downshift.
  constraints: V_OC is bounded by the energy gap minus total energy loss (ΔE = E_g − eV_OC). The LUMO
    offset between donor and acceptor sets an upper bound on V_OC. Non-radiative recombination losses
    (ΔE₃) are coupled to charge carrier dynamics and blend morphology, not independently tunable via molecular
    design alone.
  objective: Maximize power conversion efficiency by broadening optical absorption (increasing J_SC) while
    maintaining or increasing V_OC, thereby minimizing total energy loss ΔE.
  regime: Small-molecule and polymer bulk-heterojunction organic photovoltaic devices operating under
    1-sun AM1.5G illumination, with active layer thicknesses in the 100 nm range and device areas from
    0.09 cm² to 1 cm².
  invariants: The donor polymer (PBDB-TF) and device architecture (ITO/ZnO/active/MoO₃/Al) are held constant.
    The molecular backbone of the acceptor is preserved; only the terminal halogen substitution changes.
    The fundamental relationship ΔE = E_g − eV_OC and the decomposition into radiative and non-radiative
    components remain fixed.
failed_attempts:
- approach: Chlorination of non-fullerene acceptors (e.g., IT-4F → IT-4Cl) relying solely on the LUMO
    downshift to improve J_SC without addressing non-radiative losses
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The 100 meV LUMO downshift caused by chlorination overwhelmed the benefits of red-shifted
    absorption, strictly lowering V_OC and reducing overall PCE despite improved short-circuit current,
    because the non-radiative energy loss was not independently addressed or optimized.
  span: s:006
- approach: Fluorination-based acceptor design (e.g., BTP-4F/Y6) as the established high-efficiency pathway,
    assumed to be near-optimal
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Fluorination provides weaker intramolecular charge transfer than chlorination, limiting
    the breadth of optical absorption and capping J_SC, leaving efficiency gains on the table that chlorination
    could unlock if non-radiative losses were simultaneously managed.
  span: s:002
operator_interface:
  requires:
  - A molecular or material system where a structural modification simultaneously shifts energy levels
    AND alters non-radiative recombination kinetics
  - Measurable electroluminescence quantum efficiency (EQE_EL) to quantify non-radiative loss independently
  - A decomposition framework separating total energy loss into radiative and non-radiative components
  produces:
  - A modified system with broadened absorption spectrum and suppressed non-radiative loss, yielding net
    voltage gain despite unfavorable energy-level shift
  - Quantified energy-loss budget (radiative vs. non-radiative) enabling targeted further optimization
  conflicts_with:
  - Systems where the structural modification increases non-radiative recombination (e.g., introduces
    trap states), in which case the LUMO downshift penalty is compounded rather than offset
  - Molecular backbones where the halogen substitution does not alter dipole moment or molecular geometry
    sufficiently to change recombination kinetics
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: compensatory_loss_engineering
  abstract_form: 'A structural perturbation that worsens one performance metric (energy-level alignment)
    is compensated by an independently engineered reduction in a loss channel (non-radiative recombination),
    yielding a net improvement in the target metric despite the unfavorable primary shift.

    '
  before_state: 'A system with a known trade-off: modifying a component to improve one output (absorption
    breadth / current) inevitably degrades another output (voltage) through a predictable, monotonic relationship
    (deeper energy level → lower voltage).

    '
  obstacle: 'The established monotonic coupling between a structural modification''s primary effect (energy-level
    downshift) and the target performance metric (voltage) makes it impossible to improve absorption without
    sacrificing voltage, because the loss channel (non-radiative recombination) was previously unmeasured
    and unoptimized.

    '
  transformation: 'Apply the structural perturbation (chlorination) to gain the desired primary effect
    (broader absorption, higher current), then independently engineer the secondary loss channel (suppress
    non-radiative recombination by increasing radiative efficiency via improved charge mobility and carrier
    lifetime), such that the reduction in non-radiative loss exceeds the primary penalty, yielding net
    voltage gain.

    '
  invariant_exploited: 'Additive decomposition of total energy loss into independent radiative and non-radiative
    components: ΔE_total = ΔE_radiative + ΔE_non-radiative. The non-radiative component is independently
    controllable via charge-dynamics engineering (mobility, carrier lifetime), decoupling it from the
    energy-level alignment that governs the radiative component.

    '
  cost_paid: 'Requires a different processing solvent system (higher processing complexity and potential
    morphology sensitivity); the strategy is backbone-specific and does not guarantee transferability
    across different molecular scaffolds with different symmetry or dipole characteristics.

    '
  preconditions:
  - The structural modification must alter charge-dynamics parameters (mobility, carrier lifetime) in
    a direction that suppresses non-radiative recombination
  - The non-radiative loss reduction must quantitatively exceed the primary energy-level penalty (ΔE_loss_nr_reduction
    > ΔE_lumo_downshift_penalty)
  - A measurable radiative efficiency (EQE_EL) must exist to verify that the loss decomposition is physically
    grounded
  failure_modes:
  - If the structural modification introduces trap states or disorder that increase non-radiative recombination,
    the energy-level penalty compounds and voltage drops further
  - If the molecular backbone geometry or symmetry changes such that the halogen substitution does not
    enhance ICT or alter dipole direction, the expected charge-dynamics improvement does not materialize
  - If processing conditions (solvent, additive) are not co-optimized with the new molecular structure,
    morphology defects can dominate and negate the intrinsic molecular advantage
sources:
- id: PMC-6555805
  title: Over 16% efficiency organic photovoltaic cells enabled by a chlorinated acceptor with increased
    open-circuit voltages
  url: https://doi.org/10.1038/s41467-019-10351-5
solves:
- P-over-16-efficiency-organic-photovoltaic-cells-enabled-by
uses:
- halogenation-driven-ict-enhancement
- non-radiative-loss-suppression-via-radiative-efficiency
- energy-loss-decomposition-into-radiative-and-non-radiative
breaks_obstacle:
- voltage-loss-from-lumo-downshift-during-absorption-broadening
- non-radiative-recombination-overwhelms-voltage-gain
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 59.1
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Replacing the fluorine atoms of the non-fullerene acceptor Y6 (BTP-4F) with chlorine to create BTP-4Cl unexpectedly yields a higher open-circuit voltage ($V_{\text{OC}}$) of 0.867 V compared to 0.834 V for the fluorinated version, despite a predicted LUMO downshift [s:007].
- **The Trick:** The design leverages the stronger intramolecular charge transfer of chlorine to broaden absorption and increase $J_{\text{SC}}$, while simultaneously achieving a higher electroluminescence quantum efficiency ($EQE_{\text{EL}}$) of $3.47 \times 10^{-4}$ to reduce non-radiative energy loss ($E_{\text{loss,nr}}$) to 0.206 eV [s:002][s:031].
- **Counterfactual:** Without this specific reduction in non-radiative energy loss, the 100 meV downshift of the LUMO level in BTP-4Cl would likely have decreased the $V_{\text{OC}}$ significantly, similar to previous chlorinated acceptors like IT-4Cl, thereby negating the efficiency gains [s:006].

## 1. What Was the Problem?
The general challenge in organic photovoltaics (OPV) is to broaden the optical absorption of materials to improve short-circuit current density ($J_{\text{SC}}$) without sacrificing the open-circuit voltage ($V_{\text{OC}}$) [s:002]. Halogenation of electron acceptors is a common strategy to enhance intramolecular charge transfer and reduce bandgaps, but it typically results in down-shifted molecular energy levels [s:005]. Specifically, replacing fluorine with chlorine usually leads to a lower $V_{\text{OC}}$ in the devices due to these energy level shifts [s:002]. For example, replacing fluorine atoms in IT-4F with chlorine to create IT-4Cl resulted in a 100 meV downshift of the LUMO level and a significant sacrifice of $V_{\text{OC}}$, which caused the overall power conversion efficiency (PCE) to decrease despite the increased $J_{\text{SC}}$ [s:006]. The problem was to achieve broad absorption via chlorination while maintaining high voltage output [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches using chlorinated acceptors faced a bottleneck where the benefits of broader absorption were offset by voltage losses [s:006]. The text notes that chlorination is easier in synthesis and plays a more pronounced role in enhancing the intramolecular charge transfer (ICT) effect than fluorination [s:006]. However, one of the biggest problems with chlorinated acceptors is that they usually exhibit downshifted Lowest Unoccupied Molecular Orbital (LUMO) levels [s:006]. This downshift leads to reduced $V_{\text{OC}}$ in the resulting OPV cells [s:006]. In the specific case of IT-4Cl compared to IT-4F, the 100 meV downshift of the LUMO level and 40 nm red-shift of the absorption spectrum led to a significant sacrifice of $V_{\text{OC}}$, resulting in a decreased overall PCE [s:006]. This posed a large challenge for broadening optical absorption while maintaining high $V_{\text{OC}}$ [s:006].

## 3. What Solution Worked
The solution involved reporting a chlorinated low bandgap acceptor named BTP-4Cl, created by replacing the halogen atoms of the fluorinated non-fullerene acceptor Y6 (herein named BTP-4F) [s:007]. The BTP-4Cl acceptor shows a redshift of ca. 20 nm in optical absorption and a ca. 100 meV downshift of the LUMO level [s:007]. However, in OPV cells fabricated using the polymer donor PBDB-TF, the BTP-4Cl-based device yielded an even higher $V_{\text{OC}}$ of 0.867 V compared with 0.834 V for the BTP-4F-based device [s:007]. This improvement was achieved because the BTP-4Cl-containing film exhibited a higher electroluminescence quantum efficiency ($EQE_{\text{EL}}$) of $3.47 \times 10^{-4}$, indicating a reduced non-radiative energy loss ($E_{\text{loss,nr}}$) of approximately 24 meV [s:007]. This resulted in record high efficiencies of 16.5% for 0.09 cm$^2$ cells and 15.3% for 1 cm$^2$ cells [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Molecular Design:** The authors synthesized BTP-4Cl by replacing the fluorine atoms of BTP-4F with chlorine atoms [s:009]. This modification resulted in a molecular dipole moment of 0.6882 Debye for BTP-4Cl, compared to 0.8653 Debye for BTP-4F, with the dipole direction turned opposite [s:011].
2.  **Energy Levels:** The BTP-4Cl acceptor exhibited a downshifted HOMO (by 30 meV) and LUMO (by 100 meV) compared to BTP-4F, resulting in an electrochemical bandgap narrowed by 70 meV [s:015].
3.  **Device Performance:** The PBDB-TF:BTP-4Cl device achieved a $V_{\text{OC}}$ of 0.867 V, a $J_{\text{SC}}$ of 25.4 mA cm$^{-2}$, and a PCE of 16.5% [s:020].
4.  **Loss Analysis:** The total energy loss ($\Delta E$) was 0.533 eV for BTP-4Cl, compared to 0.573 eV for BTP-4F [s:027].
5.  **Non-Radiative Loss:** The non-radiative energy loss ($\Delta E_3$) was calculated to be 0.206 eV for BTP-4Cl, which is 24 meV lower than the 0.230 eV for BTP-4F [s:027].
6.  **Mechanism:** The reduced non-radiative loss is attributed to a higher $EQE_{\text{EL}}$ of $3.47 \times 10^{-4}$ for BTP-4Cl versus $1.40 \times 10^{-4}$ for BTP-4F [s:031].
7.  **Charge Dynamics:** The BTP-4Cl device showed a longer carrier lifetime ($\tau$) of 2.4 $\mu$s compared to 1.5 $\mu$s for BTP-4F, and a higher mobility of $1.82 \times 10^{-4}$ cm$^2$ V$^{-1}$ s$^{-1}$ [s:024].

## 5. Concrete Walkthrough / Core Equation
The paper utilizes the relationship between the optical bandgap ($E_g$), open-circuit voltage ($V_{\text{OC}}$), and energy losses to explain the efficiency [s:028]. The total energy loss $\Delta E$ is the difference between the bandgap and the voltage output [s:028]. This loss is decomposed into radiative components ($\Delta E_1, \Delta E_2$) and non-radiative loss ($\Delta E_3$) [s:028]. We verify the values provided in Table 2 for the BTP-4Cl device [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Values from Table 2 [s:027] for PBDB-TF:BTP-4Cl
Eg_eV = 1.400          # Optical bandgap [s:027]
VOC_V = 0.867          # Open-circuit voltage [s:020]

# Calculate Total Energy Loss
delta_E_total = Eg_eV - VOC_V

# Values from Table 2 [s:027]
delta_E1 = 0.263       # Radiative loss above bandgap
delta_E2 = 0.065       # Radiative loss below bandgap
delta_E3 = 0.206       # Non-radiative loss (E_loss_nr)

# Verify summation of components equals total loss
delta_E_components = delta_E1 + delta_E2 + delta_E3

# Check consistency (allowing for 1 meV rounding tolerance)
assert abs(delta_E_total - delta_E_components) < 0.002, "Energy loss components do not sum to total loss"
assert abs(delta_E_total - 0.533) < 0.001, "Total loss mismatch with paper value"

# Verify the improvement in E_loss_nr compared to BTP-4F
# BTP-4F values from Table 2 [s:027]
delta_E3_BTP4F = 0.230
improvement = delta_E3_BTP4F - delta_E3

# Paper states ~24 meV reduction [s:007]
assert abs(improvement - 0.024) < 0.001, "Reduction in non-radiative loss mismatch"

print(f"Total Loss: {delta_E_total:.3f} eV")
print(f"Sum of Components: {delta_E_components:.3f} eV")
print(f"E_loss_nr Improvement: {improvement*1000:.1f} meV")
```

## 6. Verification & Where It Breaks
The results were verified by sending the best device to NIM, China, for certification [s:021]. The 1 cm$^2$ device yielded a certified PCE of 15.08% using a 0.807 cm$^2$ mask [s:022]. The statistical reliability of the 0.09 cm$^2$ devices was supported by a statistical diagram of 100 devices, showing an average PCE of 16.1% [s:021]. The mechanism of reduced voltage loss was verified by measuring highly sensitive EQE spectra and $EQE_{\text{EL}}$ to calculate the energy loss components [s:030]. The study notes that while chlorination broadens absorption, it requires careful management of the non-radiative loss to prevent the $V_{\text{OC}}$ penalty usually associated with LUMO downshifts [s:006]. The BTP-4Cl device required a different processing solvent (chlorobenzene/CN) compared to BTP-4F (chloroform/CN) to achieve optimal film morphology [s:034].
