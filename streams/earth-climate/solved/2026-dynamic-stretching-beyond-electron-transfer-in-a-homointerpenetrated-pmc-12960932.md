---
schema_version: '2.1'
id: PMC-12960932
kind: solved_problem
title: Dynamic stretching beyond electron transfer in a homointerpenetrated metal‒organic framework for
  enhanced Fenton-like reactions
year: 2026
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: b3652d7d9f1b482aabd2a63eb5e50e29709877f0017ff13581e4179cd3dbe9be
raw_observation:
  what_was_getting_in_the_way: Electron transfer from Fe catalytic sites to peroxydisulfate (PDS) was
    inherently slow because conventional catalysts were structurally rigid and could not undergo the dynamic
    bond stretching needed to facilitate charge flow, capping catalytic efficiency for Fenton-like degradation
    of refractory pollutants [s:004].
  what_changed: The authors synthesized BUC-95, a homointerpenetrated MOF whose two entangled but noncovalently
    bonded identical frameworks possess tunable spatial separation enabling reversible large-scale dynamic
    stretching in response to chemical stimuli like H₂O and PDS [s:005][s:006].
  what_moved: The pseudo-first-order rate constant for ofloxacin degradation jumped from 0.03 min⁻¹ (rigid
    BUC-96) to 5.52 min⁻¹ (dynamic BUC-95), a 184-fold increase, despite BUC-95 having weaker electron
    transfer than BUC-96 [s:013][s:034].
one_sentence_insight: Dynamic framework stretching bypasses the electron-transfer bottleneck entirely
  by enabling a direct Fe–OH → Fe(IV)=O pathway that does not rely on efficient charge injection into
  PDS.
the_trick: Interpenetrate two identical MOF networks without hydrogen-bond "locking" (as in BUC-96) so
  the framework can reversibly breathe, creating dynamic dual-Fe sites (Fe–Fe′, 6.96–8.40 Å apart) that
  adsorb –OH, modulate Fe 3d orbital electron density, and lower the activation barrier for high-valent
  iron-oxo formation [s:027][s:021]. The dynamic stretching induces a crystal field transition from tetrahedral
  to octahedral upon PDS/–OH co-adsorption, transferring two electrons from Fe d_z² orbitals to promote
  Fe(IV)=O formation with a total co-adsorption energy of −9.61 eV [s:021][s:020].
counterfactual: Without dynamic stretching—e.g., locking the interpenetrated framework with DMF hydrogen
  bonds as in BUC-96—the catalytic rate collapses by 2.3 orders of magnitude even though electron transfer
  to PDS is actually better in the rigid structure [s:013][s:028]. This paradox proves that electron-transfer
  efficiency alone is not the controlling factor; dynamic structural flexibility is the true bottleneck
  [s:031].
enabling_conditions:
- Two identical interpenetrated 3D MOF networks with no hydrogen-bond locks between them, allowing reversible
  large-scale dynamic stretching [s:007][s:009]
- Presence of oxygen vacancies (EPR signal at g = 2.003) serving as Lewis acidic Fe(II) sites for –OH
  adsorption [s:019]
- PDS as oxidant with strong adsorption preference (E_ads = −6.95 eV) over H₂O₂ or PMS [s:012]
- Dynamic dual-Fe sites (Fe–Fe′, 6.96–8.40 Å apart) capable of crystal field transition from tetrahedral
  to octahedral upon co-adsorption [s:027][s:021]
problem_structure:
  objects: A homointerpenetrated metal–organic framework (BUC-95, Fe₄(bpy)₄(bdc)₄) with two noncovalently
    bonded identical 3D networks, Fe catalytic sites with oxygen vacancies, and peroxydisulfate (PDS)
    as oxidant in aqueous solution.
  unknown: The optimal structural dynamic stretching architecture that maximizes catalytic rate for Fenton-like
    degradation of refractory pollutants via high-valent iron-oxo (Fe(IV)=O) pathway.
  constraints: Framework must maintain structural integrity across pH 2.5–8.5 and in the presence of common
    anions (Cl⁻, SO₄²⁻, NO₃⁻, HCO₃⁻) and humic acid [s:014]. Fe leaching must remain below 1.5 mg L⁻¹
    over ten cycles [s:014]. The mechanism is specific to electrophilic Fe(IV)=O attack on electron-rich
    substrates [s:022].
  objective: Maximize pseudo-first-order rate constant for pollutant degradation by enabling dynamic structural
    flexibility that lowers the activation barrier for Fe(IV)=O formation, rather than maximizing electron-transfer
    efficiency alone.
  regime: Aqueous-phase advanced oxidation process at ambient conditions, pH 2.5–8.5, with continuous-flow
    reactor operation over 110.0 h hydraulic residence time of 62.5 min [s:032].
  invariants: The homointerpenetrated topology (two identical noncovalently bonded 3D networks) is preserved
    during catalytic cycling. The Fe–Fe′ dynamic site separation (6.96–8.40 Å) and oxygen vacancy sites
    remain active across multiple reaction cycles. The crystal field transition mechanism (tetrahedral
    → octahedral upon co-adsorption) is reversible [s:025][s:026].
failed_attempts:
- approach: Conventional rigid MOF catalysts (MIL-series Fe-MOFs) with fixed framework geometry for PDS
    activation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Structural rigidity of conventional catalysts prevented the kind of dynamic bond-length
    modulation that could facilitate charge flow to adsorbed PDS molecules, achieving only modest ofloxacin
    removal rates (41–54% within 10 min) [s:004][s:011].
  span: s:004
- approach: BUC-96 isostructural analog with DMF hydrogen-bond locking within interpenetrated channels
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: DMF molecules formed strong hydrogen bonds (2.509 Å O···H) that almost completely restricted
    dynamic stretching, collapsing the catalytic rate to 0.03 min⁻¹ despite BUC-96 actually exhibiting
    faster electron transfer (larger double-layer capacitance, smaller EIS semicircle, greater Bader charge
    transfer of 1.6870 e⁻ vs. 1.6437 e⁻) [s:009][s:013][s:024][s:028].
  span: s:028
- approach: Reliance on radical ROS pathways (SO₄•⁻, •OH) as dominant degradation mechanism in Fenton-like
    systems
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Quenching experiments showed radical species contributed minimally (<6% each) to pollutant
    degradation in the optimized system, revealing that the dominant pathway was a nonradical high-valent
    iron-oxo (Fe(IV)=O) mechanism that had been underexploited [s:015][s:016][s:023].
  span: s:015
operator_interface:
  requires:
  - A catalytic system whose rate-limiting step is structural rigidity preventing dynamic modulation of
    active-site geometry, NOT slow electron injection per se
  - Two identical but noncovalently entangled sub-networks with tunable spatial separation (no inter-sub-network
    locks such as strong hydrogen bonds)
  - At least one redox-active metal center per sub-network capable of coordination-number and crystal-field
    changes upon stimulus adsorption
  - A chemical stimulus (adsorbate) that induces reversible large-amplitude structural deformation rather
    than irreversible phase change
  produces:
  - A dynamic dual-active-site architecture whose reversible structural breathing creates a lower-barrier
    alternative reaction pathway that bypasses the original bottleneck
  - Crystal-field symmetry transition (e.g., tetrahedral → octahedral) at active sites upon co-adsorption,
    enabling new orbital-electron redistribution channels
  - Activation-energy reduction for the dominant product-forming pathway, decoupled from electron-transfer
    efficiency to the primary oxidant
  conflicts_with:
  - If inter-sub-network hydrogen bonds or covalent locks are introduced, dynamic stretching is frozen
    and catalytic rate collapses by orders of magnitude despite potentially better electron transfer
  - If the target substrate is electron-deficient (low HOMO), the electrophilic high-valent intermediate
    produced by the new pathway attacks it poorly
  - If the stimulus causes irreversible structural collapse rather than reversible deformation, the dynamic
    mechanism is lost after one cycle
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dynamic_flexibility_pathway_bypass
  abstract_form: 'Introduce reversible large-amplitude structural deformation in a dual-site catalytic
    architecture so that a lower-barrier alternative reaction pathway opens through stimulus-induced geometric
    modulation of active-site electronic structure, bypassing the original rate-limiting bottleneck entirely.

    '
  before_state: 'A rigid catalytic framework with fixed active-site geometry where the rate-limiting step
    is slow charge injection into an oxidant; structural parameters (bond lengths, coordination geometry)
    are static and cannot respond to adsorbate binding.

    '
  obstacle: 'Structural rigidity prevents the dynamic bond-length and coordination-geometry modulation
    needed to open a lower-barrier alternative reaction pathway; improving electron-transfer efficiency
    alone does not help because the true bottleneck is the absence of a geometrically enabled mechanistic
    bypass, not charge-injection speed.

    '
  transformation: 'Remove inter-sub-network locks (e.g., hydrogen bonds) from an interpenetrated dual-framework
    architecture to enable reversible large-scale structural breathing; upon stimulus co-adsorption, the
    framework dynamically stretches, inducing a crystal-field symmetry transition at dual active sites
    that modulates d-orbital electron density and lowers the activation barrier for a high-valent intermediate
    formation pathway distinct from the original oxidant-injection route.

    '
  invariant_exploited: 'The reversibility of large-amplitude structural deformation preserves the framework
    topology across cycles; the crystal-field splitting difference between two coordination symmetries
    (e.g., tetrahedral vs. octahedral) provides a discrete, switchable electronic degree of freedom that
    gates access to the alternative pathway.

    '
  cost_paid: 'Slightly reduced electron-transfer efficiency to the primary oxidant (Bader charge transfer
    1.6437 e⁻ vs. 1.6870 e⁻ for the rigid analog); gradual active-site degradation (Fe leaching <1.5 mg/L
    over 10 cycles); requirement for precise synthetic control to avoid inter-framework locking during
    crystallization.

    '
  preconditions:
  - Two identical interpenetrated sub-networks must be noncovalently entangled with tunable separation
    (no strong inter-framework bonds)
  - Active sites must be redox-flexible metals capable of coordination-number changes and crystal-field
    transitions upon adsorbate binding
  - The alternative pathway (e.g., high-valent oxo formation) must be thermodynamically accessible once
    the activation barrier is lowered by geometric modulation
  - The structural deformation must be reversible under operating conditions (not a one-time phase transition)
  failure_modes:
  - Introduction of inter-framework locks (e.g., solvent hydrogen bonds) freezes the dynamic stretching,
    collapsing catalytic rate by ~2.3 orders of magnitude even if electron transfer improves
  - Substrates with low electron density (electron-poor aromatics) are poorly attacked by the electrophilic
    high-valent intermediate produced by the new pathway
  - Irreversible framework degradation under prolonged operation (beyond tested stability window) terminates
    the dynamic mechanism
  - If the dominant ROS contribution from the alternative pathway is suppressed (e.g., by competing radical
    scavengers), the bypass provides no advantage over the original bottlenecked route
sources:
- id: PMC-12960932
  title: Dynamic stretching beyond electron transfer in a homointerpenetrated metal‒organic framework
    for enhanced Fenton-like reactions
  url: https://doi.org/10.1038/s41467-026-68917-z
solves:
- P-dynamic-stretching-beyond-electron-transfer-in-a-homoint
uses:
- heterogeneous-electron-transfer-at-low-overpotential
breaks_obstacle:
- structural-rigidity-blocking-dynamic-bond-modulation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 52a19ad1e9c6
  domain_engineer:
    role: eng-07
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 54.07
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Electron transfer from Fe catalytic sites to peroxydisulfate (PDS) was inherently limited in conventional catalysts because their structural rigidity prevented the dynamic bond stretching needed to facilitate charge flow, capping catalytic efficiency for Fenton-like degradation of refractory pollutants [s:004].
- **What Changed:** The authors synthesized BUC-95, a homointerpenetrated MOF whose two entangled but noncovalently bonded identical frameworks possess tunable spatial separation enabling reversible large-scale dynamic stretching in response to chemical stimuli like H₂O and PDS [s:005][s:006].
- **What Moved:** The pseudo-first-order rate constant for ofloxacin degradation jumped from 0.03 min⁻¹ (rigid BUC-96) to 5.52 min⁻¹ (dynamic BUC-95), a 184-fold increase, despite BUC-95 having *weaker* electron transfer than BUC-96 [s:013][s:034].
- **One-Sentence Insight:** Dynamic framework stretching can bypass the electron-transfer bottleneck entirely by enabling a direct Fe–OH → Fe(IV)=O pathway that does not rely on efficient charge injection into PDS [s:031].
- **The Trick:** Interpenetrate two identical MOF networks without hydrogen-bond "locking" (as in BUC-96) so the framework can reversibly breathe, creating dynamic dual-Fe sites (Fe–Fe′, 6.96–8.40 Å apart) that adsorb –OH, modulate Fe 3d orbital electron density, and lower the activation barrier for high-valent iron-oxo formation [s:027][s:021].
- **Counterfactual:** Without dynamic stretching—e.g., locking the interpenetrated framework with DMF hydrogen bonds as in BUC-96—the catalytic rate collapses by 2.3 orders of magnitude even though electron transfer to PDS is actually *better* in the rigid structure [s:013][s:028].

## 1. What Was the Problem?

Fenton-like reactions using iron catalysts to activate peroxydisulfate (PDS) for degrading emerging contaminants like fluoroquinolone antibiotics face a fundamental bottleneck: electron transfer from Fe active sites to PDS is inherently slow, limiting the generation of reactive oxygen species (ROS) needed for pollutant degradation [s:003][s:004]. Conventional catalysts—whether homogeneous Fe(II) or MIL-series MOFs—achieved only modest ofloxacin removal rates (e.g., 13.0% for homogeneous Fe(II)/PDS, 41–54% for various MIL-Fe/PDS systems within 10 min) [s:011]. The structural rigidity of these materials prevented the kind of dynamic bond-length modulation that could facilitate charge flow to adsorbed PDS molecules [s:004]. Additionally, the dominant ROS in such systems was assumed to be radical species (SO₄•⁻, •OH), but quenching experiments showed these contributed minimally (< 6% each) in the optimized system, pointing instead to a nonradical high-valent iron-oxo (Fe(IV)=O) pathway that had been underexploited [s:015][s:016][s:023].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two fundamental limitations constrained prior work: (1) the catalytic improvement achievable through stretching vibrations of metal–oxygen bonds was inherently capped because conventional catalysts lacked the structural adaptability to undergo large-scale reversible deformation, and (2) synthetic strategies for engineering catalysts with programmable dynamic stretching architectures remained technically undeveloped, particularly for advanced oxidation processes [s:004]. The relationship between structural dynamic stretching and resulting catalytic activity was poorly defined [s:004]. When the authors synthesized BUC-96—an isostructural analog where DMF molecules hydrogen-bond within the interpenetrated channels—the hydrogen bonds (2.509 Å O···H) almost completely restricted dynamic stretching, and the catalytic rate collapsed to 0.03 min⁻¹ despite BUC-96 actually exhibiting *faster* electron transfer (larger double-layer capacitance, smaller EIS semicircle, greater Bader charge transfer of 1.6870 e⁻ vs. 1.6437 e⁻) [s:009][s:013][s:024][s:028]. This paradox revealed that electron transfer efficiency alone was not the controlling factor; the dynamic structural flexibility was the true bottleneck [s:031].

## 3. What Solution Worked

The authors synthesized BUC-95 (CCDC: 2352385), a homointerpenetrated MOF with formula Fe₄(bpy)₄(bdc)₄, crystallizing in a triclinic unit cell (a = 11.490 Å, b = 16.460 Å, c = 21.183 Å) [s:007]. The two interpenetrated frameworks are noncovalently bonded with tunable spatial separation, enabling reversible large-scale dynamic stretching [s:005]. This creates dynamic dual-Fe sites (Fe–Fe′) with interatomic distances of 6.96–8.40 Å that can modulate their coordination environment during catalysis [s:027]. In the BUC-95/PDS system, Fe(IV)=O was identified as the dominant ROS (85.6% contribution to OFC degradation), formed via a two-step pathway: –OH adsorption onto Lewis acidic Fe(II) sites at oxygen vacancies → Fe–OH intermediate → oxygen atom transfer to generate Fe(IV)=O and SO₄²⁻ [s:019][s:023]. The dynamic stretching regulated Fe 3d orbital electron density, induced a crystal field transition from tetrahedral to octahedral upon PDS/–OH co-adsorption, and greatly reduced the activation energy barrier for Fe(IV)=O formation [s:021][s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Framework design:** BUC-95 is built from two identical interpenetrated 3D networks with no hydrogen-bond "locks" between them, unlike BUC-96 where DMF encapsulation creates strong H-bonds (2.509 Å) that freeze the framework [s:007][s:009].
2. **Dynamic stretching confirmed:** In situ PXRD shows reversible peak shifts in BUC-95 upon H₂O/PDS exposure; in situ Raman reveals Fe–O bond redshift from 708.6 to 702.4 cm⁻¹ and Fe–N from 769.9 to 765.7 cm⁻¹ upon PDS addition, both reversible [s:025][s:026].
3. **PDS activation preference:** DFT shows PDS adsorbs most favorably on BUC-95 (E_ads = −6.95 eV) vs. H₂O₂ (−4.94 eV) or PMS (−2.16 eV), with Bader charge transfer of 1.6437 e⁻ from BUC-95 to PDS [s:012].
4. **Fe(IV)=O formation pathway:** Oxygen vacancies (EPR signal at g = 2.003) serve as sites for –OH adsorption onto Fe(II); O 1s XPS shows new peak at 533.2 eV post-reaction confirming Fe–OH formation; Mössbauer reveals quadrupole splitting shift of −0.17 mm s⁻¹ characteristic of HVIO [s:019][s:017].
5. **Dynamic stretching enables the pathway:** The Fe–Fe′ dynamic sites undergo crystal field transition from tetrahedral to octahedral upon PDS/–OH co-adsorption, with two electrons from Fe d_z² orbitals transferred to promote Fe(IV)=O formation; total adsorption energy for –OH + PDS co-adsorption is −9.61 eV [s:021][s:020].
6. **Performance:** BUC-95/PDS achieves >99.99% OFC removal in 10.0 min (k_obs = 5.52 min⁻¹), a 184-fold enhancement over rigid BUC-96, with Fe(IV)=O contributing 85.6% of degradation [s:011][s:013][s:023][s:034].

## 5. Concrete Walkthrough / Core Equation

The core kinetic relationship is pseudo-first-order decay: ln(C_t/C₀) = −kt [s:038]. We verify this identity with a concrete numerical example using the paper's reported values: BUC-95 achieves >99.99% OFC removal in 10.0 min with k_obs = 5.52 min⁻¹ [s:011]. We check that the first-order model reproduces this removal fraction. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Pseudo-first-order kinetics: ln(Ct/C0) = -k*t
k_obs = 5.52  # min^-1, from [s:011]
t = 10.0      # min, reaction time from [s:011]

# Compute remaining fraction
remaining_fraction = np.exp(-k_obs * t)

# Verify >99.99% removal means remaining fraction < 0.0001
assert remaining_fraction < 1e-4, f"Expected <0.01% remaining, got {remaining_fraction*100:.6f}%"

# Verify the rate constant reproduces the claimed performance
# ln(Ct/C0) = -5.52 * 10.0 = -55.2
log_ratio = np.log(remaining_fraction)
assert np.isclose(log_ratio, -55.2, atol=0.01), f"log ratio mismatch: {log_ratio}"

# Cross-check: BUC-96 with k=0.03 min^-1 over same time
k_buc96 = 0.03  # min^-1, from [s:013]
remaining_buc96 = np.exp(-k_buc96 * t)
# BUC-96 removes only ~26% in 10 min
assert 0.70 < remaining_buc96 < 0.75, f"BUC-96 remaining fraction unexpected: {remaining_buc96:.4f}"

# Rate ratio: 184-fold enhancement
rate_ratio = k_obs / k_buc96
assert np.isclose(rate_ratio, 184.0, atol=1.0), f"Rate ratio: {rate_ratio:.1f}"
```

## 6. Verification & Where It Breaks

The dynamic stretching mechanism is verified through multiple independent techniques: in situ PXRD peak shifts, in situ XPS binding energy shifts (0.4 eV for BUC-95 vs. 0.07 eV for BUC-96), in situ XANES edge shifts (ΔE = 1.29 eV for BUC-95), and in situ Raman/FTIR bond-frequency redshifts [s:025][s:026]. DFT calculations confirm that BUC-96 actually has *better* electron transfer (Bader charge 1.6870 e⁻ vs. 1.6437 e⁻; larger Fe 3d orbital area change Δarea = 0.74 vs. 0.04), yet performs 184-fold worse, proving that dynamic stretching—not electron transfer—is the rate-limiting factor [s:028][s:029][s:031]. The system breaks down outside tested conditions: performance was validated across pH 2.5–8.5 and in the presence of common anions (Cl⁻, SO₄²⁻, NO₃⁻, HCO₃⁻) and humic acid [s:014]. However, Fe leaching remains at <1.5 mg L⁻¹ after ten cycles, indicating gradual degradation [s:014]. The continuous-flow reactor achieved >99.99% OFC removal over 110.0 h with 62.5 min hydraulic residence time, but long-term stability beyond that window was not reported [s:032]. The mechanism is specific to Fe(IV)=O-dominated pathways; electron-deficient pollutants (BA, NBA with HOMO −7.62 and −8.23 eV) are poorly degraded because Fe(IV)=O is electrophilic and preferentially attacks electron-rich substrates [s:022].
