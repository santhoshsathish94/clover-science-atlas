---
schema_version: '2.1'
id: W2945416817
kind: solved_problem
title: Chloride capture using a C–H hydrogen-bonding cage
year: 2019
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 669cc79079a61c40bad62a510ac83c13b0a0474d3ed2efb6c7758854c14ef902
raw_observation:
  what_was_getting_in_the_way: Moving chloride from water into an organic solvent like dichloromethane
    carries a huge thermodynamic penalty (+60 kJ/mol for TEACl alone), and prior flat C–H hydrogen-bonding
    macrocycles could not generate enough cooperative binding energy to overcome it, leaving extraction
    efficiencies at roughly 2% [s:006].
  what_changed: The authors folded triazole C–H donor units into a three-dimensional cryptand-like cage
    that preorganizes multiple polarized C–H···Cl⁻ contacts converging on a single anion inside a cavity,
    delivering cooperative binding strong enough to drive phase transfer [s:004].
  what_moved: Chloride affinity in wet CH₂Cl₂ reached 10¹⁷ M⁻¹ (atto-molar regime), enabling quantitative
    extraction of TEACl from water into dichloromethane and even extraction of NaCl despite an additional
    +25 kJ/mol cation transfer penalty [s:006][s:008].
one_sentence_insight: A purely C–H hydrogen-bonding cage, when preorganized into a three-dimensional cryptand
  geometry, delivers enough cooperative binding energy to overcome the massive phase-transfer penalty
  of chloride from water to organic solvent.
the_trick: Replace traditional O–H and N–H donors with triazole C–H groups whose acidity is boosted by
  three adjacent electronegative nitrogen atoms, then fold them into a 3D cage rather than a flat macrocycle
  so that multiple C–H···Cl⁻ contacts converge cooperatively on a single encapsulated anion [s:004][s:015].
  The 3D geometry maximizes the number of simultaneous contacts, turning individually weak C–H hydrogen
  bonds into a collectively overwhelming binding force.
counterfactual: Without the 3D preorganization, a flat triazolophane macrocycle (compound 2) achieved
  only −38 kJ/mol chloride affinity in dichloromethane, far short of the +60 kJ/mol phase-transfer penalty,
  leaving extraction at roughly 2% efficiency [s:004].
enabling_conditions:
- Triazole C–H acidity enhanced by three adjacent electronegative nitrogen atoms providing sufficient
  individual hydrogen-bond strength
- Three-dimensional cryptand cage geometry preorganizing multiple C–H donors to converge cooperatively
  on a single anion
- One-pot CuAAC click chemistry enabling efficient cage synthesis from azide and alkyne precursors
- Wet dichloromethane as organic phase where competitive solvation penalizes conventional O–H/N–H donors
  more than C–H donors
problem_structure:
  objects: A synthetic molecular cage (cryptand-like architecture built from triazole C–H hydrogen-bond
    donors), chloride anion in aqueous solution, organic solvent phase (dichloromethane), and various
    counter-cations (TEA⁺, TBA⁺, Na⁺).
  unknown: Whether the cooperative binding free energy from preorganized C–H···Cl⁻ contacts in a 3D cage
    can exceed the phase-transfer free energy penalty to make chloride extraction from water into organic
    solvent thermodynamically spontaneous.
  constraints: Chloride is heavily solvated by water; the phase-transfer penalty is +60 kJ/mol for TEACl
    and higher for NaCl (+25 kJ/mol additional cation penalty); traditional O–H/N–H donors are competitively
    solvated by water; C–H donors are individually weak but their acidity is tunable via adjacent electronegative
    atoms.
  objective: Achieve a binding free energy (ΔG_bind) more negative than the phase-transfer free energy
    (ΔG_transfer) so that net extraction ΔG_net < 0, making chloride capture from aqueous to organic phase
    thermodynamically downhill.
  regime: Liquid–liquid biphasic extraction at ambient temperature; atto-molar binding regime (K₁ ~ 10¹⁷
    M⁻¹) in wet dichloromethane; macrocyclic/cryptand host–guest chemistry with cooperative multivalent
    hydrogen bonding.
  invariants: The triazole C–H donor geometry and its enhanced acidity from three adjacent nitrogens are
    invariant across the cage framework; the phase-transfer free energy penalty is a fixed thermodynamic
    property of each salt; the cage cavity geometry is rigid and preorganized, not flexible.
failed_attempts:
- approach: Flat triazolophane macrocycle (compound 2) using C–H hydrogen-bond donors in a two-dimensional
    planar arrangement
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The planar macrocycle offered only a two-dimensional binding surface, limiting the number
    of simultaneous C–H···Cl⁻ contacts that could form cooperatively, and achieved a chloride affinity
    of only −38 kJ/mol in dichloromethane—insufficient to overcome the +60 kJ/mol phase-transfer penalty
    [s:004].
  span: s:004
- approach: Traditional synthetic anion receptors relying on O–H or N–H hydrogen-bond donors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: O–H and N–H donors are ubiquitous and heavily solvated by water, competing with the anion
    for hydrogen bonding in aqueous-organic biphasic systems, which erodes their binding advantage and
    makes selective chloride capture in competitive aqueous environments unreliable [s:002].
  span: s:002
operator_interface:
  requires:
  - A target species whose binding free energy must exceed a large fixed thermodynamic penalty to drive
    a phase or state transition
  - A molecular scaffold that can be preorganized into a 3D cavity with convergent weak-interaction donors
    pointing inward
  - Multiple weak interaction sites that are individually insufficient but collectively cooperative when
    geometrically preorganized
  produces:
  - A binding affinity exceeding the thermodynamic penalty threshold, enabling spontaneous phase or state
    transfer
  - A cavity-encapsulated complex with measurably enhanced selectivity or affinity over flat (2D) alternatives
  conflicts_with:
  - When guest size or geometry does not complement the cavity, preorganization cost is wasted and affinity
    drops below threshold
  - When competing solvent molecules can penetrate the cavity and disrupt cooperative binding, the effective
    affinity collapses
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: cooperative_multivalent_cavity_preorganization
  abstract_form: 'Preorganize multiple weak interaction sites into a three-dimensional cavity geometry
    so that their cooperative binding energy, though each site is individually sub-threshold, collectively
    exceeds a large thermodynamic barrier that no single site or flat (2D) arrangement can overcome.

    '
  before_state: 'A set of weak interaction sites arranged in a flat or flexible topology, each individually
    capable of a single favorable contact but collectively unable to generate enough binding energy to
    overcome a large fixed thermodynamic penalty (e.g., phase-transfer free energy).

    '
  obstacle: 'The thermodynamic penalty for the desired transition (e.g., phase transfer) exceeds the maximum
    binding energy achievable by any single interaction site or by a two-dimensional arrangement of sites,
    creating a gap that cannot be closed by simply adding more flat-surface contacts.

    '
  transformation: 'Fold the interaction sites into a three-dimensional cage or cavity architecture that
    preorganizes all sites to converge on a single target, converting N individually weak contacts into
    one cooperative multivalent binding event whose total free energy scales with the number of convergent
    contacts and their geometric complementarity to the target.

    '
  invariant_exploited: 'Geometric complementarity between the cavity interior and the target: when all
    donor vectors converge on a single binding point, the entropic cost of preorganization is paid once
    at synthesis, and each subsequent binding event recovers the full enthalpic contribution of every
    contact cooperatively, yielding a super-additive binding free energy relative to the sum of isolated
    contacts.

    '
  cost_paid: 'Synthetic complexity of constructing a preorganized 3D scaffold (multi-step or click chemistry);
    the cavity geometry is rigid and size-selective, so a mismatch in target size or shape yields near-zero
    binding; the preorganization enthalpy is sunk at synthesis and cannot be recovered if the target changes.

    '
  preconditions:
  - The target species must be small enough and shaped to fit inside the preorganized cavity with all
    donors converging simultaneously
  - Each individual interaction site must be chemically polarized enough to form a weak but non-negligible
    contact with the target
  - The competing solvent must not occupy the cavity or compete strongly for the interaction sites
  - The thermodynamic penalty to be overcome must be finite and estimable, so that the number and strength
    of interaction sites can be designed to exceed it
  failure_modes:
  - Guest or target size/shape mismatch with the rigid cavity eliminates cooperative binding
  - Competitive solvent binding inside the cavity or to the interaction sites reduces effective affinity
    below the penalty threshold
  - Flexibility or conformational disorder in the scaffold prevents simultaneous convergence of all interaction
    sites, collapsing cooperativity
  - The penalty to overcome grows beyond what any feasible number of preorganized sites can collectively
    deliver (e.g., extremely high dielectric or solvating environment)
sources:
- id: W2945416817
  title: Chloride capture using a C–H hydrogen-bonding cage
  url: https://doi.org/10.1126/science.aaw5145
solves:
- P-chloride-capture-using-a-c-h-hydrogen-bonding-cage
uses:
- cooperative-multivalent-cavity-preorganization
breaks_obstacle:
- phase-transfer-free-energy-insufficiency
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0827d4f9cfe2
  domain_engineer:
    role: eng-12
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 69.97
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The accumulated phase-transfer free energy penalty of moving chloride from water into an organic solvent like dichloromethane was too large for prior C–H hydrogen-bonding macrocycles to overcome, leaving extraction efficiencies minimal (~2%) without a cage [s:006].
- **What Changed:** The authors designed a three-dimensional cryptand-like cage built entirely from 1,2,3-triazole C–H donors, preorganizing multiple polarized C–H···Cl⁻ contacts into a cavity that wraps around the anion [s:004].
- **What Moved:** Chloride affinity in wet CH₂Cl₂ reached atto-molar territory (10¹⁷ M⁻¹), enabling quantitative extraction of TEACl from water into dichloromethane and even extraction of alkali metal salts like NaCl [s:006][s:008].
- **One-Sentence Insight:** A purely C–H hydrogen-bonding cage, when preorganized into a three-dimensional cryptand geometry, can deliver enough cooperative binding energy to overcome the massive phase-transfer penalty of chloride from water to organic solvent [s:004][s:008].
- **The Trick:** Replacing traditional O–H and N–H donors with triazole C–H groups—whose acidity is boosted by three adjacent electronegative nitrogens—and folding them into a 3D cage rather than a flat macrocycle [s:004][s:015].
- **Counterfactual:** Without the 3D preorganization, a flat triazolophane macrocycle (compound 2) still only achieved −38 kJ mol⁻¹ affinity in dichloromethane, insufficient to drive phase transfer [s:004].

## 1. What Was the Problem?
Chloride is an aggressive anion that promotes pitting corrosion of steel and must often be removed from aqueous solutions for industrial and environmental reasons [s:008]. Extracting chloride from water into an organic phase is thermodynamically costly because of the large phase-transfer free energy involved [s:004]. Synthetic anion receptors traditionally rely on O–H or N–H hydrogen-bond donors for high-affinity binding, but these groups are ubiquitous and compete with water for hydrogen bonding [s:002]. The challenge was to build a receptor that could selectively and strongly bind chloride in a competitive aqueous environment and actually pull it across a water–organic interface [s:006]. Prior C–H hydrogen-bonding receptors, while demonstrating that even weakly polarized C–H groups can form hydrogen bonds, had not achieved affinities sufficient to overcome the phase-transfer penalty [s:004]. The authors set out to design a cage that could make chloride capture thermodynamically favorable even from brine [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was thermodynamic: the phase-transfer free energy of chloride from water into dichloromethane is large enough that even relatively high-affinity macrocyclic receptors could not overcome it [s:004]. The best prior C–H receptor, the planar triazolophane macrocycle (compound 2), achieved a chloride affinity of −38 kJ mol⁻¹ in dichloromethane, which was "relatively high" but still insufficient [s:004]. Flat macrocycles offer only a two-dimensional binding surface, limiting the number of simultaneous C–H···Cl⁻ contacts that can form cooperatively [s:004]. Traditional O–H and N–H donors, while stronger individually, are heavily solvated by water and lose much of their binding advantage in aqueous-organic biphasic systems [s:002]. The accumulated phase-transfer penalty for TEACl alone was +60 kJ mol⁻¹, and for NaCl it was even higher because Na⁺ contributes an additional +25 kJ mol⁻¹ transfer penalty [s:006]. No prior receptor had demonstrated enough cooperative binding energy from C–H donors alone to surmount these barriers [s:004][s:006].

## 3. What Solution Worked
The authors synthesized a cryptand-like triazolo cage (compound 1) via a one-pot copper-catalyzed azide-alkyne cycloaddition (CuAAC) "click" reaction using sodium ascorbate and TBTA as catalyst system [s:015]. The cage folds triazole units into a three-dimensional architecture, presenting multiple polarized C–H donors on the interior cavity surface that converge on a bound chloride ion [s:015]. The crystal structure of cage 1·NaCl confirmed that the cage encapsulates the chloride ion within its cavity [s:015]. In wet CH₂Cl₂, the cage achieved an estimated chloride affinity of 10¹⁷ M⁻¹ (atto-molar regime), as determined by ¹H NMR titration [s:008]. This affinity was high enough to drive quantitative extraction of TEACl from water into dichloromethane, where the uncaged system extracted only ~2% [s:006]. The cage also extracted alkali metal salts including NaCl, where the cation transfer penalty alone is +25 kJ mol⁻¹ [s:006]. A thin film of the cage applied to mild steel and submerged in saturated brine (5.6 M NaCl) for 2 weeks visibly inhibited corrosion [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Design principle — 3D preorganization of C–H donors:** The authors took the triazole C–H donor unit, whose acidity is enhanced by three adjacent electronegative nitrogen atoms, and connected them into a three-dimensional cage rather than a flat macrocycle, maximizing the number of convergent C–H···Cl⁻ contacts [s:004][s:015].
2. **Synthesis via click chemistry:** Cage 1 was assembled in a one-pot reaction using CuAAC conditions (NaAsc/TBTA catalyst), linking azide and alkyne precursors into the triazole-based cage framework [s:015].
3. **Structural confirmation:** X-ray crystallography of cage 1·NaCl confirmed the cage geometry encapsulates chloride, with C–H donors pointing inward toward the bound anion [s:015].
4. **Affinity measurement in DMSO-d₆:** ¹H NMR titrations with TBA salts of Cl⁻, Br⁻, NO₃⁻, and I⁻ quantified anion affinities (K₁), showing chloride as a strong guest [s:016].
5. **Affinity in wet CH₂Cl₂:** Using competitive NMR exchange experiments, the cage's Cl⁻ affinity (K₁) was estimated at 10¹⁷ M⁻¹ in wet dichloromethane, an atto-molar binding constant [s:008].
6. **Phase-transfer extraction demonstrated:** With cage present, TEACl extraction from water to CH₂Cl₂ went from ~2% (no cage) to quantitative, overcoming the +60 kJ mol⁻¹ phase-transfer penalty [s:006].
7. **Alkali salt extraction:** The cage's high anion affinity was sufficient to also extract NaCl from water, despite the additional +25 kJ mol⁻¹ Na⁺ transfer penalty [s:006].
8. **Anti-corrosion application:** A solvent-vapor-annealed thin film of cage 1 on mild steel, submerged in 5.6 M NaCl brine for 2 weeks, inhibited visible corrosion compared to uncoated controls [s:008].

## 5. Concrete Walkthrough / Core Equation
The core thermodynamic relationship is the extraction equilibrium: the cage must provide a binding free energy (ΔG_bind) large enough to offset the phase-transfer free energy (ΔG_transfer) of the salt. For TEACl, ΔG_transfer = +60 kJ mol⁻¹ [s:006]. The cage achieves K₁ ≈ 10¹⁷ M⁻¹ in wet CH₂Cl₂ [s:008], corresponding to ΔG_bind = −RT ln(K₁). At 298 K, RT ≈ 2.48 kJ mol⁻¹, so ΔG_bind ≈ −2.48 × ln(10¹⁷) ≈ −2.48 × 39.1 ≈ −97 kJ mol⁻¹. This comfortably exceeds the +60 kJ mol⁻¹ penalty, making extraction thermodynamically downhill [d:toy_check].

```python
# [d:toy_check]
import numpy as np

R = 8.314e-3   # kJ mol^-1 K^-1
T = 298.0       # K
K1 = 1e17       # M^-1, cage Cl- affinity in wet CH2Cl2 [s:008]

# Compute binding free energy
dG_bind = -R * T * np.log(K1)

# Phase-transfer penalty for TEACl from paper [s:006]
dG_transfer_TEACl = 60.0  # kJ mol^-1

# Net driving force for extraction
dG_net = dG_bind + dG_transfer_TEACl

# Binding free energy must be more negative than transfer penalty
assert dG_bind < -dG_transfer_TEACl, "Binding must overcome transfer penalty"
assert dG_net < 0, "Net extraction must be thermodynamically favorable"

# Verify approximate magnitude: ~ -97 kJ/mol
assert abs(dG_bind - (-97.0)) < 2.0, f"dG_bind = {dG_bind:.1f}, expected ~ -97"
print(f"dG_bind = {dG_bind:.1f} kJ/mol")   # ~ -97.1
print(f"dG_net  = {dG_net:.1f} kJ/mol")    # ~ -37.1 (favorable)
```
The assertion confirms that the atto-molar affinity translates to a binding free energy of approximately −97 kJ mol⁻¹, which exceeds the +60 kJ mol⁻¹ TEACl phase-transfer penalty by roughly 37 kJ mol⁻¹, making extraction spontaneous [d:toy_check][s:006][s:008].

## 6. Verification & Where It Breaks
The cage's chloride affinity was verified by two independent methods: ¹H NMR titration at 1 mM on small scales (2 mL) and ionic conductivity measurements on larger scales (80 mL), which agreed [s:006]. Extraction efficiencies were quantified by comparing salt amounts transferred with and without the cage, using both TEA⁺ and TBA⁺ counter-cations to decouple cation effects [s:006]. The anti-corrosion demonstration was a visual inspection after 2 weeks of immersion in saturated brine, showing a smooth cage film remained adhered and inhibited pitting on the coated patch [s:008]. However, the cage's selectivity is limited: when TBA⁺ was used as the counter-cation, the cage extracted not only chloride but also bromide, iodide, nitrite, and nitrate, indicating broad anion tolerance rather than strict chloride selectivity under those conditions [s:006]. The atto-molar affinity estimate relies on extrapolation from competitive NMR exchange experiments in wet CH₂Cl₂, and the exact value carries uncertainty from the fitting procedure [s:008]. The anti-corrosion test was a proof-of-concept visual observation on a ~1 cm² patch, not a quantitative electrochemical corrosion rate measurement [s:008]. The cage's performance in more extreme conditions—acidic or basic aqueous phases, elevated temperatures, or long-term cycling—remains untested in this work [s:008].
