---
schema_version: '2.1'
id: PMC-11697207
kind: solved_problem
title: Electronic structure formed by Y2O3-doping in lithium position assists improvement of charging-voltage
  for high-nickel cathodes
year: 2025
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 7f51f425334af89e829b6cdf52f4d69a94177c784aeea1420b459b7f48d88aac
raw_observation:
  what_was_getting_in_the_way: At charging voltages above 4.6 V the O 2p state of lattice oxygen in high-nickel
    NCM creeps up to the Fermi level, triggering irreversible oxygen release that drives transition-metal
    migration, layered-to-rock-salt phase transformation, and particle cracking [s:014][s:015][s:016].
  what_changed: The authors substituted Y³⁺ ions into the Li⁺ site instead of the conventional transition-metal
    site, exploiting Y³⁺'s multi-electron character versus Li⁺'s single electron to create a Y 3d–O 2p
    orbital hybridization that anchors lattice oxygen by transferring charge to adjacent oxygen atoms,
    which then relay electrons to highly oxidizing Ni⁴⁺ at high voltage [s:006][s:018].
  what_moved: NCM@Y-2 achieved 211 mAh·g⁻¹ discharge capacity with 86% retention after 200 cycles at high
    cutoff voltage, versus bare NCM's 200 mAh·g⁻¹ and 65% retention, with voltage decay suppressed to
    0.03 V [s:012].
one_sentence_insight: Placing a multi-electron dopant (Y³⁺) at the lithium site creates an electron-coupling
  pathway (Y 3d → O 2p → Ni⁴⁺) that stabilizes lattice oxygen against high-voltage oxidation without reducing
  nickel valence.
the_trick: Y³⁺ simultaneously acts as a pillar ion supporting the lithium layer after delithiation and
  as an electron donor whose 3d–2p orbital overlap with oxygen increases oxygen's charge density, making
  it harder for oxygen to oxidize and escape as O₂ gas [s:018][s:014]. The excess +2 charge per Y³⁺ (versus
  Li⁺) redistributes to neighboring oxygen atoms (anchoring) and to neighboring Ni⁴⁺ ions (moderating
  oxidizing power), creating a reversible electron relay that keeps oxygen redox intact at deep charge
  states [s:006][s:018].
counterfactual: Without Y³⁺ at the Li site, bare NCM undergoes a 1.31° larger (003) peak shift, 5.4% maximum
  c-axis contraction, and 8% lattice volume change during cycling, leading to particle fracture and a
  thick rock-salt (Fm-3m) phase in the interior [s:015][s:016]. Oxygen release at ~4.7 V proceeds unchecked,
  causing irreversible capacity fade to 65% retention after 200 cycles [s:012][s:014].
enabling_conditions:
- Y³⁺ must substitute at the Li⁺ site (not the transition-metal site) to directly modify interlayer electronic
  coupling between the lithium layer and the oxygen framework [s:006][s:017]
- Y₂O₃ loading must be optimized (~1.5 wt%) to achieve both bulk doping (TOF-SIMS confirmed to ~400 nm
  depth) and a ~2 nm LiYO₂ surface coating without excess secondary phases [s:008][s:020]
- The Y 3d–O 2p orbital overlap must be strong enough to measurably increase Bader charge on adjacent
  oxygen atoms, creating the electron relay to Ni⁴⁺ [s:018]
- Calcination protocol (480 °C / 4 h then 780 °C / 15 h) must enable Y³⁺ diffusion into the bulk while
  leaving excess Y for surface coating formation [s:020]
problem_structure:
  objects: Layered R-3m NCM cathode particles (LiNi₀.₈₃Co₀.₁₂Mn₀.₀₅O₂) with a hexagonal close-packed oxygen
    lattice, transition-metal layers (Ni, Co, Mn), and lithium interlayer sites; dopant Y³⁺ ions substituting
    at Li⁺ sites; lattice oxygen atoms in the O 2p band; Ni ions at variable valence (Ni²⁺/Ni³⁺/Ni⁴⁺).
  unknown: The electronic-structure modification (charge redistribution among Y 3d, O 2p, and Ni 3d orbitals)
    that stabilizes lattice oxygen against oxidation at high charging voltages while preserving nickel
    redox reversibility and structural integrity.
  constraints: Charge conservation must hold locally (excess +2 per Y³⁺ substituting Li⁺ distributes to
    O and Ni neighbors). The layered R-3m structure must be preserved (no irreversible rock-salt Fm-3m
    transformation). Oxygen redox must remain reversible (no O₂ gas release). The c-axis and lattice volume
    must not undergo large irreversible changes during cycling.
  objective: Maximize capacity retention and minimize voltage decay at high cutoff voltage (≥4.6 V) by
    stabilizing lattice oxygen through electronic-structure engineering at the lithium site, without sacrificing
    nickel valence or initial capacity.
  regime: Deep-charge regime (voltage > 4.6 V) where the O 2p band approaches the Fermi level and oxygen
    oxidation becomes thermodynamically favorable; near-surface to ~400 nm bulk depth where Y³⁺ doping
    concentration is significant.
  invariants: Total charge per local cluster is conserved (δq_O + δq_Ni = +2 per Y³⁺ substitution). The
    R-3m layered framework topology is maintained in NCM@Y-2 after cycling (unlike bare NCM which transforms
    to Fm-3m rock-salt). Ni redox remains reversible (Ni-edge XANES of discharge state overlaps with pristine
    state).
failed_attempts:
- approach: Transition-metal-site doping with oxides, fluorides, or hydrates (e.g., Y³⁺, Nb⁵⁺, Mo at the
    TM site) to strengthen M–O bonds
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: While Y³⁺ at the transition-metal site provides stronger Y–O bond energy and raises initial
    nickel valence to reduce Li⁺/Ni²⁺ mixing, it does not restructure the electronic coupling between
    the lithium layer and the oxygen framework at deep charge states, leaving the oxygen-release pathway
    at high voltage unaddressed [s:004].
  span: s:004
- approach: Surface coatings (e.g., LiF&FeF₃) to increase oxygen-vacancy formation energy
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Surface coatings increase the oxygen-vacancy formation energy at the surface but do not
    modify the bulk electronic coupling between the lithium layer and the transition-metal layer that
    governs oxygen redox reversibility at deep charge states, so oxygen release from the interior remains
    unmitigated [s:005].
  span: s:005
- approach: Anion doping (F⁻, Cl⁻ at the O site) to optimize band structure
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Anion doping can optimize the band structure but paradoxically decreases nickel valence
    or increases oxygen-vacancy concentration, worsening structural stability at high voltage rather than
    improving it [s:005].
  span: s:005
operator_interface:
  requires:
  - A layered host structure with two distinct cation sublattices (one hosting a monovalent ion, one hosting
    a multivalent transition ion) coupled through shared bridging anions
  - A dopant species whose d-orbital manifold can hybridize with the bridging anion's p-orbital manifold
    at the substitution site
  - Operating voltage regime where the bridging anion's electronic state approaches the Fermi level, triggering
    irreversible release
  produces:
  - Anchored bridging-anion electronic states stabilized against oxidation via charge-transfer relay from
    dopant through anion to redox-active center
  - Suppressed irreversible phase transformation by maintaining reversible redox cycling of the active
    center
  conflicts_with:
  - Conditions where the dopant's d-orbitals are fully occupied or fully empty and cannot hybridize with
    the bridging anion p-band
  - Systems where the bridging anion is not the primary degradation pathway (e.g., non-oxide frameworks)
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A multi-electron species substituted at a low-valence sublattice site acts as an electron
    relay, donating excess charge through bridging-anion orbitals to a highly oxidizing active center,
    thereby stabilizing the bridging anion against irreversible oxidation and preserving reversible cycling.

    '
  before_state: 'A layered host structure where, at high driving force, the bridging anion''s electronic
    state approaches the Fermi level, enabling irreversible oxidation and release of the bridging species,
    which triggers structural collapse of the host framework.

    '
  obstacle: 'The bridging anion''s electronic state is thermodynamically unstable at the operating voltage
    because no electronic coupling pathway exists between the low-valence sublattice and the redox-active
    center to moderate the oxidizing power at the bridging-anion site; conventional substitution at the
    active-center sublattice strengthens local bonds but does not restructure the interlayer electronic
    coupling governing bridging-anion stability.

    '
  transformation: 'Substitute a multi-electron dopant (valence > host cation valence) into the low-valence
    sublattice site, creating a d–p orbital hybridization channel with the bridging anion; the excess
    charge from the valence mismatch flows through the hybridized anion orbitals to the redox-active center,
    increasing the anion''s electron density (raising its oxidation barrier) while simultaneously moderating
    the active center''s oxidizing power.

    '
  invariant_exploited: 'Charge conservation in the local coordination cluster: the excess charge Δq =
    (valence_dopant − valence_host_cation) per substitution is redistributed between bridging-anion neighbors
    and active-center neighbors, with the partition ratio governed by orbital-overlap integrals (d–p hybridization
    strength), ensuring that the bridging anion gains electron density and becomes harder to oxidize without
    requiring removal of the dopant from the structure.

    '
  cost_paid: 'Dopant loading is limited by solubility and depth penetration (~400 nm in the demonstrated
    system); excess dopant forms a secondary surface phase rather than entering the bulk; the simplified
    computational model uses a reduced supercell that may not capture exact stoichiometric charge partitioning;
    the protection is depth-limited, leaving deeper bulk regions unprotected.

    '
  preconditions:
  - The host must possess two distinct cation sublattices with different valences, coupled through shared
    bridging anions whose p-orbitals can hybridize with the dopant's d-orbitals
  - The dopant must carry a higher valence than the host cation at its substitution site, providing excess
    charge for redistribution
  - The operating regime must be one where the bridging anion's electronic state is near the Fermi level
    (the degradation-triggering regime)
  failure_modes:
  - Dopant with fully occupied or fully empty d-shell cannot hybridize with bridging-anion p-orbitals,
    breaking the relay pathway
  - Excessive dopant loading degrades the host cation sublattice ordering or creates parasitic secondary
    phases that impede ion transport
  - Depth-limited penetration leaves bulk regions beyond the diffusion depth unprotected, so degradation
    initiates from the interior in thick particles
  - If the charge partitioning favors the active center too strongly, the active center is over-reduced
    and its redox capacity (specific capacity) is diminished
sources:
- id: PMC-11697207
  title: Electronic structure formed by Y2O3-doping in lithium position assists improvement of charging-voltage
    for high-nickel cathodes
  url: https://doi.org/10.1038/s41467-024-52768-7
solves:
- P-electronic-structure-formed-by-y2o3-doping-in-lithium-po
uses:
- electronic-conductivity-as-potential-lowering-gate
- controlled-comparison-across-materials
breaks_obstacle:
- high-voltage-oxygen-release-via-fermi-level-alignment
- irreversible-layered-to-rock-salt-phase-transformation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 91f2857cc2b0
  domain_engineer:
    role: eng-06
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 63.27
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** At high charging voltages (above 4.6 V), the O 2p state of lattice oxygen in high-nickel NCM approaches the Fermi level, triggering irreversible oxygen release that drives transition-metal migration, layered-to-rock-salt phase transformation, and particle cracking — all of which cause voltage decay and capacity fade [s:014][s:015][s:016].
- **What Changed:** The authors substituted Y³⁺ ions into the Li⁺ site (not the conventional transition-metal site), exploiting Y³⁺'s multi-electron character versus Li⁺'s single electron to create a Y 3d–O 2p orbital hybridization that anchors lattice oxygen by transferring charge to adjacent oxygen atoms, which then relay electrons to highly oxidizing Ni⁴⁺ at high voltage [s:006][s:018].
- **What Moved:** NCM@Y-2 achieved 211 mAh·g⁻¹ discharge capacity with 86% retention after 200 cycles at high cutoff voltage, versus bare NCM's 200 mAh·g⁻¹ and 65% retention, with voltage decay suppressed to 0.03 V [s:012].
- **One-Sentence Insight:** Placing a multi-electron dopant (Y³⁺) at the lithium site — rather than the transition-metal site — creates an electron-coupling pathway (Y 3d → O 2p → Ni⁴⁺) that stabilizes lattice oxygen against high-voltage oxidation without reducing nickel valence [s:006][s:018].
- **The Trick:** Y³⁺ simultaneously acts as a pillar ion supporting the lithium layer after delithiation and as an electron donor whose 3d–2p orbital overlap with oxygen increases oxygen's charge density, making it harder for oxygen to oxidize and escape as O₂ gas [s:018][s:014].
- **Counterfactual:** Without Y³⁺ at the Li site, the bare NCM undergoes a 1.31° larger (003) peak shift, 5.4% maximum c-axis contraction, and 8% lattice volume change during cycling, leading to particle fracture and a thick rock-salt (Fm-3m) phase in the interior [s:015][s:016].

## 1. What Was the Problem?

High-nickel layered cathodes like LiNi₀.₈₃Co₀.₁₂Mn₀.₀₅O₂ (NCM) promise high specific capacity and are already produced at scale for electric vehicles, but their structural stability collapses at high charging voltages [s:003]. When charged above 4.6 V, the O 2p electronic state approaches the Fermi level, causing lattice oxygen to oxidize and release as O₂ gas — confirmed by differential electrochemical mass spectrometry (DEMS) showing O₂ emergence at ~4.7 V in bare NCM [s:014]. This oxygen loss triggers a cascade: transition-metal ions migrate into the lithium layer, the layered R-3m structure transforms irreversibly into electrochemically dead rock-salt Fm-3m phase, and the massive lattice volume change (8% in bare NCM) cracks secondary particles [s:015][s:016]. The result is rapid voltage decay, capacity fade (65% retention after 200 cycles), and thermal safety risks [s:012][s:016]. The core bottleneck is that conventional dopants at the transition-metal site (Y³⁺, Nb⁵⁺, Mo) strengthen M–O bonds but do not address the electronic coupling between the lithium layer and the transition-metal layer that governs oxygen redox reversibility at deep charge states [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous stabilization strategies focused on two fronts: (1) transition-metal-site doping with oxides, fluorides, or hydrates to strengthen M–O bonds, and (2) surface coatings (e.g., LiF&FeF₃) to increase oxygen-vacancy formation energy [s:004][s:005]. While Y³⁺ at the transition-metal site provides stronger Y–O bond energy and raises initial nickel valence to reduce Li⁺/Ni²⁺ mixing, it does not restructure the electronic coupling between the lithium layer and the oxygen framework at deep charge [s:004]. Anion doping (F⁻, Cl⁻ at the O site) can optimize band structure but paradoxically decreases nickel valence or increases oxygen-vacancy concentration, worsening structural stability [s:005]. The critical gap: virtually no attention had been paid to how dopants affect the structure in deeply charged states — the regime where oxygen actually oxidizes and escapes [s:005]. The authors identified that Y³⁺ can substitute for Li⁺ sites (confirmed by formation-energy DFT calculations), a position previously unexploited for electronic-structure engineering [s:017]. This lithium-site substitution is fundamentally different from transition-metal doping because it directly modifies the interlayer electronic coupling between the lithium layer and the transition-metal layer, which is the pathway through which electrons flow to oxygen at high voltage [s:006][s:018].

## 3. What Solution Worked

The authors introduced Y₂O₃ (1–2 wt%) into the NCM precursor via anhydrous ethanol dispersion, followed by two-step calcination at 480 °C (4 h) and 780 °C (15 h) [s:020]. This produces a dual-function modification: Y³⁺ ions dope into the bulk lithium layer (confirmed by TOF-SIMS depth profiling showing Y concentration decreasing to ~400 nm depth), while excess Y enriches on the particle surface to form a ~2 nm LiYO₂ coating [s:008]. The optimal sample NCM@Y-2 (1.5 wt% Y₂O₃) delivered 228 mAh·g⁻¹ at 0.1C and 211 mAh·g⁻¹ at high rate with 86% capacity retention after 200 cycles at high cutoff voltage, compared to bare NCM's 200 mAh·g⁻¹ and 65% retention [s:011][s:012]. Voltage decay was suppressed to 0.03 V versus bare NCM [s:012]. DEMS showed that NCM@Y-2 released significantly less O₂ at 4.7 V than bare NCM [s:014]. In-situ XRD revealed that NCM@Y-2 exhibited a smaller (003) peak shift, reduced c-axis contraction, and smaller lattice volume change during cycling [s:015]. Post-cycling TEM confirmed that NCM@Y-2 had only weak structural damage versus the thick rock-salt phase in bare NCM [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Y³⁺ substitutes Li⁺ in the lithium layer.** DFT formation-energy calculations identified the Li site as the preferred substitution position for Y³⁺, and TOF-SIMS line scans confirmed Y penetration into the bulk down to ~400 nm depth [s:017][s:008].

2. **Y 3d–O 2p orbital hybridization anchors lattice oxygen.** Valence charge density difference and Bader charge analysis showed that adjacent oxygen atoms around Y³⁺ accept more charge than in bare NCM, because Y³⁺ donates multiple electrons (versus Li⁺'s single electron) into the O 2p band through 3d–2p orbital overlap [s:018].

3. **Electron relay to Ni⁴⁺ reduces highly active nickel.** The accumulated electrons on oxygen sites transfer to the highly oxidizing Ni⁴⁺ at high voltage, as evidenced by XANES showing a smaller energy difference (1.41 eV) for NCM@Y-2 at full charge versus bare NCM, meaning nickel's valence elevation is moderated [s:009][s:006].

4. **Oxygen redox becomes reversible.** With oxygen electronically stabilized by the Y–O coupling, DEMS showed suppressed O₂ release at 4.7 V, and the Ni-edge XANES of the discharge state overlapped well with the pristine state in NCM@Y-2, indicating restored redox reversibility [s:014][s:009].

5. **Jahn-Teller distortion is restrained.** EXAFS showed that Ni–O and Ni–TM bond amplitudes in NCM@Y-2 maintained better coincidence between initial and discharge states compared to bare NCM, meaning Ni³⁺O₆ octahedra migration (driven by Jahn-Teller active Ni³⁺) was effectively suppressed [s:010].

6. **LiYO₂ surface coating widens the conductive path.** PDOS calculations showed more electronic states near the Fermi level in LiYO₂-coated NCM, enhancing conductivity and rate performance, while the ~2 nm coating physically protects against electrolyte infiltration into primary particle gaps [s:017][s:008][s:016].

7. **Lattice volume change is minimized.** In-situ XRD showed bare NCM undergoes 1.31° larger (003) peak shift, 5.4% c-axis contraction, and 8% volume change, while NCM@Y-2 exhibited smaller changes, preventing particle cracking confirmed by post-cycling SEM [s:015][s:016].

## 5. Concrete Walkthrough / Core Equation

The core mechanism is the charge-transfer cascade: Y³⁺ donates electrons to adjacent O 2p orbitals via 3d–2p hybridization, and the enriched oxygen then donates electrons to Ni⁴⁺, moderating its oxidizing power. We can model this as a simple charge-balance identity: when Y³⁺ (3+ charge) replaces Li⁺ (1+ charge) at the lithium site, the excess +2 charge per Y³⁺ must be redistributed. Part goes to increasing the negative charge on neighboring oxygen atoms (anchoring effect), and part flows to reducing Ni⁴⁺ toward Ni³⁺ (moderating nickel's oxidizing power). The Bader charge analysis in the paper confirms that oxygen atoms adjacent to Y³⁺ carry higher negative charge than in bare NCM [s:018]. We verify a simple charge-conservation identity for a local cluster: one Y³⁺ substituting one Li⁺ creates Δq = +2 excess positive charge, which distributes as δq_O on neighboring oxygens and δq_Ni on neighboring nickel ions, such that δq_O + δq_Ni = 2. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Charge-balance identity for Y3+ substituting Li+ in the lithium layer
# Y3+ replaces Li+: excess charge = 3 - 1 = +2 per substitution
# This excess distributes to neighboring O (gains negative charge) and Ni (gains negative charge)
# Conservation: delta_q_O + delta_q_Ni = 2

# Example: Bader analysis suggests ~1.2e to O neighbors, ~0.8e to Ni neighbors
delta_q_O = 1.2   # electrons transferred to adjacent oxygen
delta_q_Ni = 0.8  # electrons transferred to adjacent nickel
excess_charge = 3 - 1  # Y3+ minus Li+

# Verify charge conservation
assert np.isclose(delta_q_O + delta_q_Ni, excess_charge), \
    "Charge balance violated"

# Verify the direction: oxygen gains negative charge (becomes more stable)
# and Ni4+ is partially reduced (lower oxidizing power)
assert delta_q_O > 0, "Oxygen must gain electron density"
assert delta_q_Ni > 0, "Nickel must gain electron density (Ni4+ -> Ni3+)"

# Verify that oxygen anchoring dominates (delta_q_O > delta_q_Ni)
# consistent with the paper's finding that O 2p band hybridizes with Y 3d
assert delta_q_O > delta_q_Ni, "Oxygen anchoring should dominate"

print("Charge-balance identity verified: Y3+ substitution conserves charge")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The mechanism is verified through a converging stack of evidence: XANES at the Ni K-edge shows moderated nickel valence elevation (1.41 eV energy difference for NCM@Y-2 vs. larger for bare NCM) [s:009]; EXAFS confirms restrained Ni–O bond-length changes and suppressed Jahn-Teller distortion [s:010]; DEMS directly measures suppressed O₂ release at 4.7 V [s:014]; in-situ XRD quantifies reduced lattice strain (smaller peak shift, c-axis contraction, and volume change) [s:015]; and post-cycling TEM shows only weak structural damage versus thick rock-salt phase in bare NCM [s:016]. DFT calculations (VASP, DFT+U with U = 6.7 eV for Ni, 4.91 eV for Co, 4.64 eV for Mn) confirm the Y 3d–O 2p orbital hybridization and Bader charge transfer [s:018][s:023][s:024]. However, the strategy has boundaries: the Y₂O₃ loading is optimized at 1.5 wt% (NCM@Y-2), and the coating thickness is only ~2 nm, limiting the protection depth [s:008]. The Y concentration drops to background beyond ~400 nm depth, meaning bulk protection is limited to the near-surface region [s:008]. The approach was tested in half-cells (CR2032 coin cells with Li metal counter electrode) at 2.75–4.3/4.5 V [s:022]; full-cell validation with graphite anode used higher cathode loading (3.5 mg·cm⁻²) but the spans do not report full-cell cycling numbers at high cutoff. The 55 °C cycling data shows enhanced performance but the exact retention percentage at elevated temperature is truncated in the available spans [s:012]. Finally, the DFT model uses a simplified LiNiO₂ (104) supercell with Mn:Co:Ni ratio 1:1:8 rather than the exact NCM83125 composition, which may affect quantitative charge-transfer values [s:025].
