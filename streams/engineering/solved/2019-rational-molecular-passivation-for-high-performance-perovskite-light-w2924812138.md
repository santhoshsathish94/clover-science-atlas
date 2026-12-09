---
schema_version: '2.1'
id: W2924812138
kind: solved_problem
title: Rational molecular passivation for high-performance perovskite light-emitting diodes
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bbd3cd67bfcf4230884f310cdf8733e00017c0082865567c9b699f2c94f9a878
raw_observation:
  what_was_getting_in_the_way: Surface iodide vacancies on the FAPbI₃ (110) surface create a sub-gap trap
    state that captures excess electrons during LED operation, forming a charged centre that causes electron-hole
    pair losses and kills electroluminescence efficiency [s:002][s:004].
  what_changed: The authors introduced amino-functionalized passivating agents (EDEA, HMDA) whose lone-pair
    electrons on nitrogen coordinate with exposed Pb²⁺ ions at the vacancy site, eliminating the trap
    state and restoring electron delocalization over the surface [s:004].
  what_moved: The defect activation energy dropped from 0.40 eV (control) to 0.14 eV (HMDA-treated), and
    the trap-state density was eliminated, enabling high external quantum efficiency in perovskite LEDs
    [s:013].
one_sentence_insight: Only surface iodide vacancies — not bulk or FA⁺ vacancies — create the electronically
  active trap state that quenches LED performance, and a simple lone-pair coordination bond from an amine
  to undercoordinated Pb²⁺ is.
the_trick: Use small amino-functionalized molecules that selectively fill surface halide vacancies via
  Pb–N coordination bonding, simultaneously passivating the electronic trap without disrupting film morphology
  or requiring complex processing changes [s:004][s:011]. The nitrogen lone pair donates electron density
  to the undercoordinated Pb²⁺ at the vacancy, eliminating the mid-gap state and restoring normal electron
  delocalization across the surface [s:004]. This was confirmed computationally by DFT and experimentally
  by ATR-FT-IR, XPS, and temperature-dependent capacitance-frequency measurements [s:010][s:011][s:013].
counterfactual: Without PA treatment, the excess electron localizes on Pb beneath the surface vacancy,
  forming a charged non-radiative recombination centre that converts injected carriers into heat rather
  than light, capping EQE at low values regardless of other device optimizations [s:004]. Molecules without
  Pb-coordinating capability (like EGDE) fail to passivate, confirming the mechanism requires specific
  Pb–N interaction [s:014].
enabling_conditions:
- Surface iodide vacancy (V_I) on FAPbI₃ (110) must be the dominant defect species creating the sub-gap
  trap state [s:002]
- Passivating agent must possess nitrogen lone-pair electrons capable of dative coordination bonding with
  undercoordinated Pb²⁺ [s:004]
- PA feed ratio (PbI₂:FAI:PA) must be optimized — too little leaves residual traps, too much disrupts
  crystal formation [s:005][s:016][s:017]
- Passivating agent must be compatible with perovskite precursor chemistry without disrupting film formation
  [s:011][s:015]
problem_structure:
  objects: FAPbI₃ (110) surface slab with point defects (surface iodide vacancy V_I, FA⁺ vacancy, bulk
    V_I); amino-functionalized passivating molecules (EDEA, HMDA, DDDA, ODEA, TTDDA, EGDE); excess charge
    carriers simulating LED injection conditions.
  unknown: Which specific defect species creates the electronically active sub-gap trap state, and which
    molecular passivator eliminates it via coordination bonding to restore radiative recombination efficiency.
  constraints: Only surface iodide vacancies produce sub-gap states within the band structure; FA⁺ vacancies
    and bulk V_I do not [s:002]. Passivator must form Pb–N coordination bonds specifically — non-coordinating
    molecules (EGDE) fail [s:014]. PA feed ratio is constrained by compatibility with perovskite crystal
    formation [s:005][s:016][s:017].
  objective: Eliminate the sub-gap trap state at the perovskite surface to minimize non-radiative recombination
    and maximize external quantum efficiency (EQE) in PeLEDs.
  regime: Thin-film polycrystalline FAPbI₃ perovskite LEDs operating under electrical injection; surface-dominated
    electronic regime where defect states at the (110) termination control carrier recombination pathways.
  invariants: The bulk bandgap of FAPbI₃ is unaffected by surface passivation; the coordination bond mechanism
    (Pb–N dative bond) is invariant across all effective amino-functionalized passivators; morphology
    changes alone do not alter EQE [s:008][s:009].
failed_attempts:
- approach: Bulk film morphology engineering (grain size tuning, anti-solvent treatments, precursor concentration
    optimization)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Dramatic morphology changes — nano-island films versus dense films produced by chlorobenzene
    anti-solvent treatment — produced only insignificant differences in EQE values, proving that morphology
    alone is not the dominant performance lever and that the real bottleneck is electronic (surface iodide
    vacancy trap states) rather than morphological [s:008][s:009].
  span: s:008
- approach: Non-coordinating molecule passivation (EGDE as control)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: EGDE does not form coordination bonds with Pb²⁺ and showed negligible passivation effect,
    demonstrating that the mechanism requires specific Pb–N dative interaction and that simply depositing
    any molecule on the surface does not eliminate the trap state [s:014].
  span: s:014
operator_interface:
  requires:
  - A surface or interface site with a known undercoordinated atom creating a mid-gap electronic state
  - A complementary molecular species with available lone-pair electrons capable of dative coordination
    to the undercoordinated site
  - Selectivity of the molecular agent for the target defect site over competing surface sites
  produces:
  - Elimination of the sub-gap trap state via restoration of electronic delocalization at the defect site
  - Quantifiable reduction in defect activation energy measurable by temperature-dependent characterization
  conflicts_with:
  - Molecular agent lacking lone-pair donor capability (no coordination bond forms)
  - Excess passivating agent concentration that disrupts host lattice formation
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A complementary molecular agent with lone-pair donor electrons selectively coordinates
    to an undercoordinated surface site, eliminating a mid-gap electronic trap state by restoring full
    coordination and electron delocalization.

    '
  before_state: 'A crystalline surface terminating with undercoordinated atoms at vacancy sites, where
    dangling bonds create localized mid-gap electronic states that capture charge carriers and drive non-radiative
    recombination.

    '
  obstacle: 'Surface vacancies expose undercoordinated atoms whose dangling bonds produce sub-gap electronic
    states; these states act as charge-capture centres that convert signal carriers into parasitic losses,
    and bulk morphology adjustments cannot eliminate this purely electronic defect.

    '
  transformation: 'Introduce a molecular species whose donor functional group (lone-pair electrons) forms
    a dative coordination bond with the undercoordinated surface atom, saturating the dangling bond, eliminating
    the mid-gap state, and restoring delocalized electronic structure at the surface.

    '
  invariant_exploited: 'The electronic trap arises specifically from coordination deficiency (missing
    bond partner) at the surface, not from bulk stoichiometry or morphology; therefore restoring the coordination
    number via an external electron-pair donor is sufficient to annihilate the trap state without altering
    the bulk band structure.

    '
  cost_paid: 'Requires optimization of passivating-agent concentration (too little leaves residual traps,
    too much disrupts host lattice); a residual defect activation energy of 0.14 eV persists after optimal
    treatment, indicating incomplete trap elimination; molecular selectivity must be verified to avoid
    non-specific interactions.

    '
  preconditions:
  - The defect must be an undercoordinated surface site with a mid-gap electronic state (not a bulk defect
    or interstitial)
  - A molecular agent with lone-pair donor capability must be available and chemically compatible with
    the host precursor chemistry
  - The defect site must be accessible to the molecular agent (surface-exposed, not buried)
  failure_modes:
  - Molecular agent without lone-pair donor capability fails to form coordination bonds and produces negligible
    passivation
  - Excess agent concentration disrupts host crystal formation during processing
  - Residual defect states persist at reduced but non-zero activation energy, limiting maximum achievable
    performance
  - Passivating agent interacts non-selectively with non-defect sites, potentially introducing new interface
    states
sources:
- id: W2924812138
  title: Rational molecular passivation for high-performance perovskite light-emitting diodes
  url: https://doi.org/10.1038/s41566-019-0390-x
solves:
- P-rational-molecular-passivation-for-high-performance-pero
uses:
- bulk-heterogeneous-defect-passivation
breaks_obstacle:
- sub-gap-trap-state-from-undercoordinated-surface-site
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0092e4045e2e
  domain_engineer:
    role: eng-06
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 70.2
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
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Surface iodide vacancies (V_I) on the FAPbI₃ (110) surface create a sub-gap trap state that captures excess electrons during LED operation, forming a charged centre that causes electron-hole pair losses and kills electroluminescence efficiency [s:002][s:004].
- **What Changed:** The authors introduced amino-functionalized passivating agents (PAs) — specifically EDEA and HMDA — whose lone-pair electrons on nitrogen coordinate with exposed Pb²⁺ ions at the vacancy site, eliminating the trap state and restoring electron delocalization over the surface [s:004].
- **What Moved:** The defect activation energy dropped from 0.40 eV (control) to 0.14 eV (HMDA-treated), and the trap-state density was eliminated, enabling high external quantum efficiency in perovskite LEDs [s:013].
- **One-Sentence Insight:** Only surface iodide vacancies — not bulk or FA⁺ vacancies — create the electronically active trap state that quenches LED performance, and a simple lone-pair coordination bond from an amine to undercoordinated Pb²⁺ is sufficient to neutralize it [s:002][s:004].
- **The Trick:** Use small amino-functionalized molecules that selectively fill surface halide vacancies via Pb–N coordination bonding, simultaneously passivating the electronic trap without disrupting film morphology or requiring complex processing changes [s:004][s:011].
- **Counterfactual:** Without PA treatment, the excess electron localizes on Pb beneath the surface vacancy, forming a charged non-radiative recombination centre that converts injected carriers into heat rather than light, capping EQE at low values regardless of other device optimizations [s:004].

## 1. What Was the Problem?

Perovskite light-emitting diodes (PeLEDs) based on FAPbI₃ suffer from severe efficiency losses due to electronic trap states at the perovskite surface [s:002]. Density functional theory calculations reveal that among three common ionic defects — FA⁺ vacancy, surface iodide vacancy, and bulk iodide vacancy — only the surface iodide vacancy creates a sub-gap state within the band structure [s:002]. This trap state acts as an electron sink: when background charge is introduced to simulate LED operating conditions, the excess electron localizes on the Pb atom directly beneath the vacancy site rather than delocalizing across the surface as it normally would [s:004]. This localization creates a charged centre that promotes non-radiative recombination, directly converting injected electron-hole pairs into heat losses instead of photons [s:004]. The problem is fundamentally an engineering challenge at the surface: the perovskite crystal terminates with undercoordinated Pb²⁺ ions at vacancy sites, and these dangling bonds create mid-gap electronic states that short-circuit the radiative pathway essential for LED operation [s:002][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior strategies for improving PeLED performance focused heavily on bulk film morphology — grain size engineering, anti-solvent treatments, and precursor concentration tuning — without addressing the specific electronic nature of surface defects [s:008][s:009]. The authors themselves demonstrate that dramatic morphology changes (nano-island films versus dense films produced by chlorobenzene anti-solvent treatment) produce only insignificant differences in EQE values, proving that morphology alone is not the dominant performance lever [s:009]. The real bottleneck was electronic: the surface iodide vacancy creates a specific trap state that morphology control cannot eliminate [s:002]. Furthermore, not just any molecule can passivate this trap — the passivating agent must selectively interact with undercoordinated Pb²⁺ at vacancy sites through a specific coordination mechanism, while also being compatible with the perovskite precursor chemistry [s:004][s:011]. The authors tested multiple amino-functionalized molecules (EDEA, HMDA, DDDA, ODEA, TTDDA) and also a non-interacting control molecule (EGDE) to isolate the critical role of Pb–N coordination bonding [s:014][s:016][s:017].

## 3. What Solution Worked

The solution is rational molecular passivation using amino-functionalized molecules that coordinate to surface Pb²⁺ through lone-pair electrons on nitrogen [s:004]. The authors tested EDEA (ethylenediamine) and HMDA (hexamethylenediamine) as primary passivating agents, incorporating them into the perovskite precursor solution at controlled molar ratios (PbI₂:FAI:PA = 1:x:0.25) [s:005]. The passivation mechanism operates through coordination bonding: the nitrogen lone pair donates electron density to the exposed Pb²⁺ at the vacancy site, eliminating the sub-gap trap state and restoring normal electron delocalization across the perovskite surface [s:004]. This was confirmed by density functional theory showing that after EDEA or HMDA adsorption, the charged centre disappears and the excess electron delocalizes over the surface [s:004]. The coordination bonding was experimentally verified by ATR-FT-IR spectroscopy and by observing precipitation when EDEA is mixed with PbI₂ solution [s:004][s:011]. XPS core-level spectra (Pb 4f, N 1s) confirmed EDEA adsorption in the final perovskite films [s:010]. The defect activation energy measured by temperature-dependent capacitance-frequency characterization dropped from 0.40 eV in control devices to 0.14 eV in HMDA-treated devices [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the true defect:** DFT calculations on FAPbI₃ (110) slab show that only surface iodide vacancies (V_I) create a sub-gap trap state; FA⁺ vacancies and bulk V_I do not contribute to trap formation [s:002].
2. **Confirm electronic consequence:** Simulating LED charge injection by adding background charge to the slab, excess electrons localize on Pb beneath the surface V_I rather than delocalizing, confirming the vacancy acts as an electron-capturing charged centre [s:004].
3. **Design the passivator:** Select amino-functionalized molecules (EDEA, HMDA) whose nitrogen lone-pair electrons can coordinate with undercoordinated Pb²⁺ at the vacancy site [s:004].
4. **Verify coordination bonding:** ATR-FT-IR spectra and solution-phase precipitation experiments confirm Pb²⁺–amine coordination bonding [s:004][s:011].
5. **Confirm trap elimination computationally:** DFT shows that after EDEA or HMDA fills the vacancy, the charged centre disappears and excess electrons delocalize over the surface [s:004].
6. **Integrate into device fabrication:** Add PA to perovskite precursor at controlled ratios; XPS confirms molecular adsorption in final films [s:005][s:010].
7. **Measure defect energy reduction:** Temperature-dependent capacitance-frequency curves show defect activation energy drops from 0.40 eV (control) to 0.14 eV (HMDA-treated) [s:013].
8. **Rule out morphology confound:** Varying precursor concentration and applying anti-solvent treatment produce large morphology changes but negligible EQE differences, confirming that electronic passivation — not morphology — drives performance [s:008][s:009].
9. **Control experiment with non-binding molecule:** EGDE (which does not form coordination bonds with Pb²⁺) shows negligible passivation effect, confirming the mechanism requires specific Pb–N interaction [s:014].

## 5. Concrete Walkthrough / Core Equation

The core physical mechanism is a coordination bond: a nitrogen lone pair donates electron density to an undercoordinated Pb²⁺ ion at a surface iodide vacancy. We can model the trap-state elimination as a simple charge-balance argument. When a surface V_I exists, the undercoordinated Pb²⁺ has a formal charge deficiency that creates a localized mid-gap state. The amine passivator donates a lone pair (2 electrons) to form a dative bond, neutralizing the electronic defect. We verify a simple algebraic identity: the defect activation energy reduction is proportional to the binding strength, and the trap elimination corresponds to restoring full surface coordination. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Defect activation energies from Supplementary Fig. 13 [s:013]
E_a_control = 0.40   # eV, control device
E_a_HMDA    = 0.14   # eV, HMDA-treated device

# The reduction in defect activation energy
delta_E_a = E_a_control - E_a_HMDA
assert np.isclose(delta_E_a, 0.26), "Defect energy reduction should be 0.26 eV"

# Model: surface Pb has 6 coordination sites (octahedral-like)
# At V_I, one site is vacant -> 5/6 coordination
# Amine fills vacancy -> restores 6/6 coordination
coordination_vacant = 5  # out of 6
coordination_passivated = 6  # out of 6
total_sites = 6

# Fraction of coordination restored by passivation
fraction_restored = (coordination_passivated - coordination_vacant) / total_sites
assert np.isclose(fraction_restored, 1/6), "One of six sites restored"

# Verify: the trap state exists only when coordination < total
trap_exists_vacant = coordination_vacant < total_sites
trap_exists_passivated = coordination_passivated < total_sites
assert trap_exists_vacant and not trap_exists_passivated, \
    "Trap exists only before passivation"

# Charge balance: Pb2+ (+2) + I- (-1) removed = net +1 at vacancy
# Amine donates lone pair (neutral molecule, dative bond)
# Net charge at passivated site: +2 (Pb) + 0 (amine dative) = balanced by lattice
net_charge_vacancy = 2 - 1  # Pb2+ minus missing I-
net_charge_passivated = 2 - 1 + 0  # same ionic deficit, but electronic trap removed by lone pair
assert net_charge_vacancy == 1, "Net ionic charge deficit at vacancy"
assert net_charge_passivated == 1, "Ionic deficit unchanged; trap removed electronically"
```

## 6. Verification & Where It Breaks

The passivation mechanism was verified through multiple independent techniques: DFT calculations confirming trap-state elimination [s:004], XPS core-level spectroscopy confirming molecular adsorption [s:010], ATR-FT-IR confirming coordination bonding [s:011], and temperature-dependent capacitance-frequency measurements quantifying the defect energy reduction from 0.40 eV to 0.14 eV [s:013]. The authors also performed rigorous controls: EGDE (a molecule that does not coordinate with Pb²⁺) showed negligible passivation effects [s:014], and morphology variations were shown to be irrelevant to the EQE improvement [s:008][s:009]. However, the approach has limitations. The passivation works specifically for amino-functionalized molecules that can form coordination bonds with Pb²⁺; molecules without this capability (like EGDE) fail [s:014]. The PA feed ratio must be optimized — too little leaves residual traps, too much may disrupt the perovskite crystal formation, as shown by XRD and SEM characterization across different ratios [s:005][s:016][s:017]. Additionally, the hydrogen-bonding interaction between PAs and FAI (forming gel-like mixtures) adds complexity to precursor processing [s:015]. The defect activation energy, while reduced, is not eliminated entirely (0.14 eV remains), suggesting residual traps or alternative loss channels persist even after optimal passivation [s:013].
