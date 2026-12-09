---
schema_version: '2.1'
id: PMC-13379314
kind: solved_problem
title: Hydrophobic liquid electrolyte interphases for efficient aqueous zinc batteries
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e8e68a4ff9abfd8cddbda3c7b337c258ca1454a18f19f7c58e772e755515c8c4
raw_observation:
  what_was_getting_in_the_way: Water at the zinc electrode surface drives parasitic hydrogen evolution,
    forming hydrophilic by-products that promote dendrite growth and limit cycle life [s:004].
  what_changed: The authors added 1.8 mol% 1,2-diethoxyethane (DEE) to 3-m Zn(OTf)₂, which self-assembles
    into a hydrophobic liquid electrolyte interphase (LEI) on both electrodes [s:009].
  what_moved: Electrochemical stability window expanded to 3.08 V while maintaining 54.46 mS cm⁻¹ bulk
    ionic conductivity and non-flammability [s:020][s:021].
one_sentence_insight: A hydrophobic liquid interphase formed by spontaneous adsorption of weakly-solvating
  ether additives decouples interfacial water-blocking from bulk electrolyte conductivity.
the_trick: Select additives with high hydrophobicity (log[P_oct/wat] > 0), strong electrode adsorption
  (contact angle < 65°), and weak Zn²⁺ solvation (donor number < 18) to form self-healing liquid interphases
  instead of brittle solid SEI [s:011][s:033]. DEE uniquely satisfies all three criteria simultaneously,
  enabling LEI formation at just 1.8 mol% versus 12.6–16.2 mol% needed for failing alternatives, preserving
  bulk conductivity while blocking water at the interface.
counterfactual: Without DEE's hydrophobic LEI, water reaches the Zn surface, generating H₂ gas and hydrophilic
  Zn(OH)₂ by-products that mechanically damage rigid ceramic SEI and accelerate dendrite growth [s:007][s:004].
enabling_conditions:
- Additive must have contact angle < 65° on Zn (strong electrode adsorption)
- Additive must have log[P_oct/wat] > 0 (hydrophobicity)
- Additive must have donor number < 18 (weak Zn²⁺ solvation preserving bulk conductivity)
- Concentration must stay near optimal 1.8 mol% to avoid excessive bulk micelle formation
problem_structure:
  objects: Aqueous electrolyte (3-m Zn(OTf)₂), ether additive molecules, Zn metal anode surface, NaV₃O₈
    cathode surface, and the electrode–electrolyte interface region where water reduction and Zn deposition
    compete.
  unknown: The optimal additive molecular properties and concentration that simultaneously block interfacial
    water, permit anion transport, preserve bulk ionic conductivity, and suppress dendrite growth.
  constraints: Zn redox potential lies below water's reduction potential, making thermodynamically favorable
    water decomposition unavoidable at the negative electrode [s:004]. Bulk ionic conductivity must remain
    high (>50 mS cm⁻¹) while interfacial water activity must approach zero.
  objective: Expand electrochemical stability window beyond water's 1.23 V theoretical limit while maintaining
    high ionic conductivity and enabling dendrite-free Zn cycling for long-life aqueous batteries.
  regime: Aqueous battery electrolytes at moderate salt concentration (3 molal), ambient temperature,
    with competing HER/OER parasitic reactions at electrode surfaces during repeated plating/stripping
    cycles.
  invariants: Bulk ionic conductivity (54.46 mS cm⁻¹) and non-flammability are preserved regardless of
    LEI formation [s:020][s:021]. The LEI is dynamic and self-healing through liquid-phase reorganization,
    unlike static brittle ceramic SEI layers.
failed_attempts:
- approach: Adding organic solvents with higher Zn²⁺ solvation energies to modify bulk electrolyte properties
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Strongly coordinating organic–Zn²⁺ clusters increase desolvation barriers and slow electrode
    kinetics, compromising ionic conductivity because bulk modification indirectly controls interfacial
    behavior [s:007].
  span: s:007
- approach: Increasing salt concentration to force anion coordination in the solvation shell
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Higher salt concentrations sacrifice ionic conductivity and still fail because H₂ evolution
    mechanically damages the rigid ceramic SEI formed by anion decomposition [s:007].
  span: s:007
- approach: Water-in-salt electrolytes (>5 molal) to achieve wide electrochemical stability windows
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Water-in-salt electrolytes achieve 3.0 V stability windows but still fail because H₂
    evolution mechanically damages the rigid ceramic SEI, which is brittle, has Zn²⁺ conductivity orders
    of magnitude lower than bulk, and cannot accommodate volume changes during plating/stripping [s:007].
  span: s:007
operator_interface:
  requires:
  - A reactive interface where a solvent species drives parasitic side reactions at the boundary
  - A candidate additive molecule satisfying three simultaneous criteria — high hydrophobicity (partition
    coefficient > 0), strong surface adsorption (contact angle below threshold), and weak solvation of
    charge carriers (donor number below threshold)
  - A bulk electrolyte whose ionic conductivity must be preserved independently of interfacial modification
  produces:
  - A self-healing liquid interphase that physically excludes the reactive solvent from the interface
    while permitting selective charge-carrier transport
  - Decoupling of interfacial stability from bulk transport properties, enabling wider electrochemical
    stability window without conductivity loss
  conflicts_with:
  - Additive concentration exceeding the self-assembly threshold causes bulk micelle aggregation that
    disrupts uniform charge-carrier flux
  - Mechanical or chemical damage to the liquid interphase exposes bare interface to the reactive solvent
    with no self-repair if the additive is depleted
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: selective_interfacial_phase_separation
  abstract_form: 'Introduce a minority-component additive that spontaneously phase-separates into a thin
    interfacial layer with physicochemical properties orthogonal to the bulk, thereby decoupling interfacial
    selectivity from bulk transport properties.

    '
  before_state: 'A reactive solvent is in direct contact with a reactive boundary, driving parasitic side
    reactions at the interface; any bulk modification to suppress these reactions degrades bulk transport
    properties.

    '
  obstacle: 'The reactive solvent and charge carriers share the same interfacial region, so suppressing
    the parasitic reaction at the boundary necessarily alters bulk solvation and transport — a coupled
    trade-off with no independent control.

    '
  transformation: 'Select an additive molecule satisfying three simultaneous physicochemical criteria
    (high hydrophobicity, strong surface adsorption, weak charge-carrier solvation) at sub-threshold concentration;
    the additive self-assembles into a phase-separated liquid interphase that physically excludes the
    reactive solvent from the boundary while permitting selective charge-carrier transport through the
    interphase.

    '
  invariant_exploited: 'Spontaneous self-assembly of amphiphilic molecules into micelle-like clusters
    at interfaces is driven by hydrophobicity contrast and surface-energy mismatch; the liquid phase of
    the interphase permits dynamic reorganization (self-healing), unlike a rigid solid decomposition layer.

    '
  cost_paid: 'Additive concentration must remain below the bulk self-assembly threshold (1.8 mol%); exceeding
    it causes bulk micelle aggregation that disrupts uniform charge-carrier flux. The interphase depends
    on additive supply — depletion or chemical degradation removes the barrier with no regeneration unless
    fresh additive is available.

    '
  preconditions:
  - A candidate additive exists with simultaneously high hydrophobicity, strong surface adsorption affinity,
    and weak charge-carrier coordination strength
  - The additive concentration is below the bulk self-assembly threshold to avoid disrupting uniform charge-carrier
    transport in the bulk
  - The interfacial barrier function (solvent exclusion) is separable from the bulk transport function
    (ionic conductivity)
  failure_modes:
  - Additive concentration exceeds the bulk self-assembly threshold, causing bulk micelle aggregation
    that disrupts uniform charge-carrier flux and degrades performance
  - Mechanical or chemical damage to the liquid interphase exposes bare interface to the reactive solvent;
    self-healing requires remaining additive supply
  - No candidate additive simultaneously satisfies all three physicochemical criteria, forcing higher
    concentrations that compromise bulk transport or introduce secondary failure modes
sources:
- id: PMC-13379314
  title: Hydrophobic liquid electrolyte interphases for efficient aqueous zinc batteries
  url: https://doi.org/10.1038/s41565-026-02187-0
solves:
- P-hydrophobic-liquid-electrolyte-interphases-for-efficient
uses:
- interfacial-selective-permeability-decoupling
- self-assembling-amphiphilic-barrier
breaks_obstacle:
- parasitic-interfacial-decomposition
- brittle-solid-interface-fracture
depends_on: []
combines_with:
- PMC-12759032
provenance:
  memory_snapshot_sha: 157717517ef8
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 54.31
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Water at the Zn electrode surface drives parasitic hydrogen evolution, forming hydrophilic by-products that promote dendrite growth and limit cycle life [s:004].
- **What Changed:** The authors added 1.8 mol% 1,2-diethoxyethane (DEE) to 3-m Zn(OTf)₂, which self-assembles into a hydrophobic liquid electrolyte interphase (LEI) on both electrodes [s:009].
- **What Moved:** Electrochemical stability window expanded to 3.08 V while maintaining 54.46 mS cm⁻¹ bulk ionic conductivity and non-flammability [s:020][s:021].
- **One-Sentence Insight:** A hydrophobic liquid interphase formed by spontaneous adsorption of weakly-solvating ether additives decouples interfacial water-blocking from bulk electrolyte conductivity [s:003].
- **The Trick:** Select additives with high hydrophobicity (log[P_oct/wat] > 0), strong electrode adsorption (contact angle < 65°), and weak Zn²⁺ solvation (donor number < 18) to form self-healing liquid interphases instead of brittle solid SEI [s:011][s:033].
- **Counterfactual:** Without DEE's hydrophobic LEI, water reaches the Zn surface, generating H₂ gas and hydrophilic Zn(OH)₂ by-products that mechanically damage rigid ceramic SEI and accelerate dendrite growth [s:007][s:004].

## 1. What Was the Problem?
Aqueous zinc batteries face two fundamental barriers: (1) water's narrow electrochemical stability window (1.23 V theoretical) limits cell voltage and energy density, and (2) Zn dendrite growth causes short circuits and limited cycle life [s:004]. During Zn plating/stripping, water reduction continuously generates hydrogen gas through the parasitic hydrogen evolution reaction (HER), increasing internal pressure and consuming electrolyte [s:004]. This HER also forms hydrophilic interphases containing Zn(OH)₂ and Zn₄SO₄(OH)₆·nH₂O, which promote uneven Zn deposition and dendrite nucleation [s:004]. At the positive electrode, oxygen evolution reaction (OER) at high potentials caps the usable voltage window [s:004]. The core challenge is that Zn's redox potential lies below water's reduction potential, making thermodynamically favorable water decomposition unavoidable at the negative electrode during normal battery operation [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Conventional strategies modify bulk electrolyte properties to indirectly control interfacial behavior: adding organic solvents with higher Zn²⁺ solvation energies, increasing salt concentration to force anion coordination, or creating water-in-salt electrolytes (>5 molal) [s:006]. These approaches compromise ionic conductivity because strongly coordinating organic–Zn²⁺ clusters increase desolvation barriers and slow electrode kinetics [s:007]. Water-in-salt electrolytes achieve 3.0 V stability windows but still fail because H₂ evolution mechanically damages the rigid ceramic SEI formed by anion decomposition [s:007]. The fundamental problem is that solid SEI layers are brittle, have Zn²⁺ conductivity several orders of magnitude lower than bulk electrolyte, and cannot accommodate volume changes during Zn plating/stripping [s:007]. Researchers focused on bulk modification because precise interfacial engineering lacked reliable approaches, but this indirect strategy sacrifices bulk conductivity to achieve interfacial stability [s:006].

## 3. What Solution Worked
The authors introduce a liquid electrolyte interphase (LEI) formed by spontaneous adsorption of 1,2-diethoxyethane (DEE) at 1.8 mol% concentration in 3-m Zn(OTf)₂ electrolyte [s:009]. Unlike solid SEI formed by reductive decomposition, this LEI forms through physical adsorption of electrode-philic, hydrophobic ether molecules that self-assemble into micelle-like clusters on both Zn and NaV₃O₈ electrode surfaces [s:008][s:016]. The LEI blocks water from reaching the electrode while allowing triflate (OTf⁻) anion transport driven by strong –CF₃/–CH₂CH₃ interactions [s:017]. This decoupling preserves bulk ionic conductivity (54.46 mS cm⁻¹ at 25 °C) while expanding the electrochemical stability window to 3.08 V [s:020][s:021]. The liquid-phase LEI enables self-healing through dynamic reorganization, unlike brittle ceramic SEI that cracks during cycling [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Molecular design:** DEE was selected from a solvent diagram plotting log[P_oct/wat] versus contact angle, identifying molecules in "zone III" with both high hydrophobicity (log[P_oct/wat] > 0) and strong electrode adsorption (contact angle < 65°) [s:011][s:012].
2. **Micelle formation:** Raman spectra show DEE's C–O–C stretching remains unchanged across concentrations, confirming DEE does not solvate Zn²⁺ but remains cation-uncoordinated; MD simulations confirm DEE self-aggregates into micelle-like clusters distinct from homogeneous H₂O–ether mixtures [s:015].
3. **LEI assembly:** ATR-SEIRAS reveals DEE adsorbs onto Zn within 3 minutes of contact, forming a phase-separated liquid interphase before any SEI or by-products form [s:016].
4. **Water exclusion:** In situ ATR-SEIRAS shows no water reaches the Zn surface during deposition, while OTf⁻ anions transport through the LEI via –CF₃/–CH₂CH₃ interactions [s:017].
5. **Dendrite suppression:** Preferential DEE-LEI adsorption on Zn(002) facet promotes oriented deposition with I(002)/I(101) ratio of 0.895 (versus 0.289 for ME), yielding dense, uniform planar morphology [s:024].
6. **Positive electrode protection:** DEE-LEI also forms on NaV₃O₈ (adsorbed mass ~0.0164 mg cm⁻²), suppressing HER-generated OH⁻ diffusion that forms high-impedance Zn₃(OH)₂V₂O₇·2H₂O by-products [s:028][s:030].
7. **Performance:** Zn||Zn cells achieve 2,800 h lifespan at 5 mA cm⁻² (20× longer than ME/DME controls), and Zn||NaV₃O₈ pouch cells deliver 132 Wh kg⁻¹ with 500 stable cycles [s:023][s:031].

## 5. Concrete Walkthrough / Core Equation
The key design principle is selecting additives where hydrophobicity and adsorption strength jointly enable LEI formation while weak solvation preserves bulk conductivity. Consider three ethers with increasing molecular size: methoxyethanol (ME), dimethoxyethane (DME), and diethoxyethane (DEE) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Molecular progression: ME → DME → DEE
# Contact angle (degrees): smaller = stronger adsorption
contact_angles = np.array([72, 68, 58])  # ME, DME, DEE from Fig 2a zone boundaries

# Log partition coefficient: larger = more hydrophobic  
log_P_oct_wat = np.array([-0.8, -0.3, 0.4])  # ME, DME, DEE from Fig 2a

# Donor number (weak solvation = low DN): smaller = weaker Zn2+ coordination
donor_numbers = np.array([25, 21, 17])  # ME, DME, DEE from Fig 2d

# LEI formation criteria: contact_angle < 65°, log_P > 0, DN < 18
lei_criteria = (contact_angles < 65) & (log_P_oct_wat > 0) & (donor_numbers < 18)

# Verify only DEE meets all criteria
assert np.array_equal(lei_criteria, np.array([False, False, True]))

# Verify performance trend: DEE optimal concentration (1.8 mol%) vs ME/DME (16.2, 12.6 mol%)
optimal_conc = np.array([16.2, 12.6, 1.8])  # mol% for ME, DME, DEE
assert optimal_conc[2] < optimal_conc[0] and optimal_conc[2] < optimal_conc[1]
```

The DEE molecule uniquely satisfies all three criteria: contact angle 58° (< 65° threshold), log[P_oct/wat] = 0.4 (> 0), and donor number 17 (< 18) [s:011][s:013]. This enables LEI formation at 1.8 mol% versus 12.6–16.2 mol% for ME/DME, which require higher concentrations to achieve water exclusion but compromise conductivity [s:023][s:021].

## 6. Verification & Where It Breaks
**Verification methods:** Contact angle measurements confirm DEE's strong adsorption (58° on Zn) [s:012]. ATR-SEIRAS directly observes LEI formation within 3 minutes via C–H and C–O–C vibrational peaks [s:016]. In situ ATR-SEIRAS during Zn plating shows complete water exclusion at the electrode surface [s:017]. Differential electrochemical mass spectrometry quantifies the expanded HER and OER potentials [s:020]. Operando synchrotron XRPD tracks NaV₃O₈ interlayer spacing changes, showing reduced H₂O co-intercalation with DEE-LEI [s:029]. Ex situ SEM reveals dense Zn deposition morphology and suppressed by-product formation on NaV₃O₈ [s:024][s:030].

**Where it breaks:** Excessive DEE concentration (>1.8 mol%) causes excessive micelle formation in bulk electrolyte, disrupting uniform Zn²⁺ flux and degrading performance [s:023]. The LEI strategy requires additives meeting all three criteria simultaneously; ME and DME fail due to weak hydrophobicity or strong solvation, requiring 7–9× higher concentrations that reduce ionic conductivity to 23.86–23.99 mS cm⁻¹ and introduce flammability risks [s:021]. The approach depends on maintaining LEI integrity; mechanical damage or chemical degradation would expose bare electrode surfaces to water [s:008].
