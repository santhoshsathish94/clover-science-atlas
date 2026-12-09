---
schema_version: '2.1'
id: PMC-5497063
kind: solved_problem
title: Ultrafast water sensing and thermal imaging by a metal-organic framework with
  switchable luminescence
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 5adbfe2305082f5806ac575319879b0155f42a7378115c9001b40ca4628956a1
one_sentence_insight: A zinc-MOF whose ligand undergoes excited-state proton transfer
  switches blue-to-cyan emission in ~2 seconds driven solely by water coordination,
  enabling ultrafast selective water sensing.
the_trick: The H₂hpi2cf ligand carries a hydroxyl group and an imine nitrogen separated
  by 2.552 Å, forming an intramolecular hydrogen bond that enables ESIPT between enol
  and keto tautomers. In the hydrated MOF, a coordinating water molecule bridges to
  the hydroxyl via intermolecular hydrogen bonds (2.797 Å), physically blocking proton
  transfer and locking blue enol emission at 463 nm. Removing water locally releases
  this block, allowing keto emission at 493 nm—selectivity arises because only water
  participates in the critical H-bond gate.
counterfactual: Without the ESIPT-gated hydrogen-bond mechanism, any small molecule
  entering the pores would cause non-selective quenching, as seen in triplet-state
  oxygen-sensing MOFs that respond identically to nitric oxide and nitrobenzene. The
  sensor would lose molecular-level selectivity and revert to bulk-adsorption behaviour
  with minute-scale response times.
enabling_conditions:
- Ligand must contain an intramolecular H-bond donor–acceptor pair (–OH and imine
  N) at ~2.5 Å separation to enable ESIPT
- Coordinating water must form intermolecular H-bonds strong enough to block proton
  transfer yet weak enough (67.8 J g⁻¹ release enthalpy) to be removed in seconds
- MOF framework must undergo reversible single-crystal-to-single-crystal transformation
  so local water loss does not destroy bulk structure
- Amphipathic microporosity below 3 Å to admit water but exclude larger interfering
  molecules
problem_structure:
  objects: A crystalline Zn-MOF (LIFM-CL1) built from an ESIPT-active H₂hpi2cf ligand,
    with coordinated water molecules acting as reversible H-bond gates between enol
    and keto tautomers in the solid state.
  unknown: The local water concentration (humidity, water fraction in organic solvents,
    or temperature) mapped to a two-colour luminescence ratio (463 nm enol vs 493
    nm keto emission).
  constraints: Only water molecules can gate ESIPT via specific intermolecular H-bonding
    to the hydroxyl group; other small molecules cannot participate in this mechanism.
    The structural transformation must be reversible without fatigue and occur locally
    without destroying the crystal lattice.
  objective: Maximize selectivity (water-only response), sensitivity (sub-1% detection
    limit), and speed (seconds-level response) of photoluminescence-based water sensing.
  regime: Trace-water regime (0.05% v/v in organic solvents, <1% RH in gases) at ambient
    to moderately elevated temperatures (295–375 K) in porous crystalline solids.
  invariants: The enol emission wavelength (463 nm) and keto emission wavelength (493
    nm) remain fixed; the intramolecular H-bond geometry (2.552 Å) and ESIPT energy
    gap are conserved across cycles; the SC–SC transformation preserves the overall
    crystal phase.
failed_attempts:
- approach: Triplet-state oxygen quenching MOF sensors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Triplet-state quenching MOFs respond similarly to any molecule with
    a triplet electronic ground state, including nitric oxide and nitrobenzene, making
    it impossible to distinguish water from other analytes based on emission change
    alone.
  span: s:003
- approach: Bulk-adsorption-based MOF luminescence sensors
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Conventional porous sensors rely on collective adsorption where enough
    water molecules must accumulate before luminescence changes, preventing ultrafast
    localized sensing at the molecular level and yielding minute-scale rather than
    second-scale response times.
  span: s:020
- approach: Karl Fischer titration and electrochemical water detection
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traditional methods lack the versatility of photoluminescence sensing,
    which offers easy preparation, simple operability, high sensitivity, and non-invasive
    detection that titration and electrochemical approaches cannot provide.
  span: s:004
operator_interface:
  requires:
  - A molecular switch whose two-state interconversion is gated by a single specific
    intermolecular interaction (not bulk adsorption)
  - A reversible structural transformation that propagates locally without destroying
    the bulk phase
  - A readout signal (e.g., emission wavelength) that is bimodal between the two states
    with sufficient spectral separation
  produces:
  - Ultrafast (<seconds), selective, reversible binary-to-analog signal transduction
    from a single molecular interaction event
  - Spatially localized sensing that does not require global phase change of the host
    material
  conflicts_with:
  - Analytes that participate in the same gating interaction (cross-reactivity)
  - Operating conditions beyond the thermal stability window of the reversible transformation
  - Environments where competing interactions of similar strength to the gating interaction
    are present
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: gated_intermolecular_interaction_switch
  abstract_form: 'A specific intermolecular interaction acts as a reversible gate
    on an intrinsic molecular bistability, converting the presence or absence of a
    single target species into a discrete, spectrally resolvable two-state output
    with sub-second switching kinetics.

    '
  before_state: 'A bistable molecular unit whose two states are interconvertible in
    principle but are kinetically blocked by an intermolecular hydrogen-bond (or equivalent
    specific interaction) with a particular guest species; the blocking interaction
    is present, locking the system in one state.

    '
  obstacle: 'Conventional porous sensors rely on collective bulk adsorption thresholds,
    making them non-selective (any similarly sized guest triggers the same response)
    and slow (requiring macroscopic uptake before signal change).

    '
  transformation: 'Remove the gating guest species (e.g., by dehydration), which eliminates
    the specific intermolecular interaction that was kinetically blocking the intrinsic
    molecular transformation; the bistable unit then switches to its alternative state,
    producing a distinct spectral signature. Re-introduction of the guest re-blocks
    the transformation, restoring the original state—achieving fully reversible, selective,
    ultrafast switching.

    '
  invariant_exploited: 'The intrinsic molecular bistability (e.g., enol–keto tautomerism
    via excited-state intramolecular proton transfer) is invariant to the host framework;
    only the kinetic gate (a specific intermolecular H-bond) is toggled. The low enthalpy
    of the gating interaction (~46 kJ/mol) ensures it can be broken and reformed without
    structural fatigue, while the bistability itself has a much higher intrinsic barrier
    that is never crossed by the host.

    '
  cost_paid: 'Selectivity is absolute—only the species that forms the gating interaction
    is detected; all other analytes are invisible. The thermal window for reversible
    operation is bounded (here 295–375 K). Quantitative readout requires calibration
    against known concentrations because the spectral shift is nonlinear with respect
    to guest concentration in some solvents.

    '
  preconditions:
  - The molecular switch must possess an intrinsic two-state interconversion with
    distinct spectral signatures (e.g., ESIPT-active fluorophore)
  - A specific, reversible intermolecular interaction must exist between the switch
    and exactly one target guest species, with binding enthalpy low enough for sub-second
    cycling
  - The host framework must accommodate local, non-destructive structural rearrangement
    (e.g., SC–SC transformation) so that switching does not propagate destructively
  failure_modes:
  - Competing guest species that form the same type of gating interaction cause false
    positives (loss of selectivity)
  - Temperatures outside the reversible window cause irreversible structural change
    or no further switching
  - In solvents where the target guest interacts differently with the host (e.g.,
    stronger solvation), the gating interaction is weakened and the spectral contrast
    diminishes
  - If the gating interaction enthalpy is too high, switching kinetics slow beyond
    the ultrafast regime; if too low, the blocked state is thermally unstable at ambient
    conditions
sources:
- id: PMC-5497063
  title: Ultrafast water sensing and thermal imaging by a metal-organic framework
    with switchable luminescence
  url: https://doi.org/10.1038/ncomms15985
solves:
- P-ultrafast-water-sensing-and-thermal-imaging-by-a-metal-o
uses:
- esipt-gated-hydrogen-bond-switch
- single-crystal-to-single-crystal-reversible-phase-transition
breaks_obstacle:
- non-selective-pore-adsorption-sensing
- collective-adsorption-threshold-response
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f9260cba9797
  domain_engineer:
    role: eng-12
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 58.03
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A Zn-MOF (LIFM-CL1) with an ESIPT-active ligand switches between blue (enol) and cyan (keto) emission in ~2 seconds driven solely by water coordination/decoordination, enabling ultrafast, selective, and reversible water sensing at the molecular level [s:005][s:009].
- **The Trick:** The coordinating water molecule forms intermolecular hydrogen bonds that block excited-state intramolecular proton transfer (ESIPT); removing water releases this block, turning on keto emission—achieving selectivity because only water participates in the critical H-bond gate [s:008][s:020].
- **Counterfactual:** Without the ESIPT-gated H-bond mechanism, any small molecule entering the pore would cause non-selective quenching, as seen in triplet-state oxygen-sensing MOFs that respond similarly to nitric oxide and nitrobenzene [s:003].

## 1. What Was the Problem?
Fast and sensitive detection of water molecules in organic solvents and gases is an important challenge for chemical industrial processes, environmental monitoring, pharmaceutical and food inspection [s:004]. Traditional methods like Karl Fischer titration and electrochemical approaches lack the versatility of photoluminescence (PL) sensing, which offers easy preparation, simple operability, high sensitivity, and non-invasive detection [s:004]. However, existing MOF-based PL sensors suffer from poor selectivity because other molecules with similar size or properties can also enter pores and change emission analogously [s:003]. For instance, oxygen-sensing MOFs based on triplet-state quenching show similar luminescence responses to nitric oxide and nitrobenzene [s:003]. The goal was to design a highly selective, fast (seconds-level), and sensitive (<1% v/v) water PL sensor using MOF materials with adequate porosity and switchable luminescence behaviour [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The selectivity bottleneck in MOF-based PL sensors arises because guest molecules with similar or smaller size and similar properties can enter pores and cause analogous emission changes [s:003]. Triplet-state oxygen quenching sensors, for example, always show similar luminescence quenching when exposed to other molecules with triplet electronic ground states such as nitric oxide and nitrobenzene [s:003]. Prior fast water sensors achieved minute-scale response times and <1% v/v sensitivity but lacked molecular-level selectivity [s:004]. The fundamental issue is that conventional porous sensors rely on bulk adsorption where "enough water molecules' adsorption are reached" before luminescence changes, rather than individual water molecules driving pinpoint structural and emission changes [s:020]. This collective adsorption mechanism prevents ultrafast, localized sensing at the molecular level [s:020].

## 3. What Solution Worked
The team designed a Zn-MOF (LIFM-CL1) from an ESIPT-active H₂hpi2cf ligand that features amphipathic microporosity (<3 Å) with reversible single-crystal-to-single-crystal (SC–SC) transformation between hydrated LIFM-CL1-H₂O and dehydrated LIFM-CL1 [s:005]. The key innovation is that water-driven structural interconversion causes ESIPT-related two-colour luminescence switching: blue emission at 463 nm (enol form, Φ_PL = 22%) in the hydrated state switches to cyan at 493 nm (keto form) upon dehydration [s:008][s:009]. The transformation is ultrafast (~2 seconds via gas blowing), reversible without fatigue, and occurs locally without destroying the whole crystal [s:009][s:014]. Two film types were fabricated: paper-based films and ZnO-supported hybrid films for practical sensing applications [s:012]. The material detects humidity below 1% RH, water in organic solvents at 0.05% v/v, and enables thermal imaging through temperature-driven water release [s:015][s:016][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Ligand design with ESIPT capability:** The H₂hpi2cf ligand contains a hydroxyl (–OH) group and imine N-atom separated by 2.552 Å (intramolecular H-bond), enabling excited-state intramolecular proton transfer between enol (E) and keto (K) tautomers [s:007][s:008].
2. **MOF assembly with water-gated H-bonding:** Zn²⁺ connects two hpi2cf²⁻ ligands through carboxylate O-atoms plus one DMF and one water molecule; the coordinating water (O6) forms intermolecular H-bonds with uncoordinating carboxylate O2-atom (2.581 Å) and hydroxyl O1-atom (2.797 Å) of neighbouring chains [s:006][s:007].
3. **Water blocks ESIPT in hydrated state:** In LIFM-CL1-H₂O, H-bonding between water and –OH group effectively hampers excited state proton transfer to the imidazole N-atom, yielding blue enol emission at 463 nm with Φ_PL = 22% [s:008].
4. **Water removal enables ESIPT:** Dehydrated LIFM-CL1 has no interference on intramolecular proton transfer, allowing keto emission at 493 nm; Zn1–O2 binding occurs upon water escape, leaving hydroxyl O1-atom far away (≥3.781 Å) without intermolecular H-bonds [s:007][s:008].
5. **Low-energy water release:** Differential scanning calorimetry reveals only 67.8 J g⁻¹ (46.4 kJ mol⁻¹) enthalpy for complete water release, comparable to mild H-bonding energy; breaking Zn–O water bond (2.027 Å) is compensated locally by Zn–O2 bond formation without significantly moving other atoms [s:011].
6. **Ultrafast reversible switching:** Dry gas blowing triggers blue-to-cyan change in ~2 seconds; exposure to wet gases or air restores blue emission instantly; cycling shows no fatigue effect [s:009][s:013].
7. **Local, non-destructive transformation:** Water escape/uptake occurs individually in local crystal parts without altering the rest crystal phase, enabling pinpoint sensing with nondestructive sensor recovery [s:010][s:020].
8. **Film fabrication for applications:** Paper-based films via simple coating and ZnO-supported hybrid films via in-situ reaction of H₂hpi2cf with ZnO precursor on nanorod films at 100°C in DMF/H₂O (1:1 v/v) [s:012].
9. **Quantitative sensing capability:** Linear relationship between CIE coordinates and temperature (295–375 K) or water content in organic solvents enables quantitative determination [s:018][s:019].

## 5. Concrete Walkthrough / Core Equation
Let's verify the ESIPT energy relationship: the emission wavelength shift from enol (463 nm) to keto (493 nm) corresponds to a specific energy difference that can be calculated from the Planck relation. The red shift of ~30 nm represents the energy stabilization of the keto tautomer relative to the enol form after proton transfer [s:008][s:009].

```python
# [d:toy_check]
import numpy as np

# Emission wavelengths from paper [s:008][s:009]
lambda_enol_nm = 463  # hydrated LIFM-CL1-H2O (E* emission)
lambda_keto_nm = 493  # dehydrated LIFM-CL1 (K* emission)

# Planck constant and speed of light in SI units
h = 6.62607015e-34  # J·s
c = 2.99792458e8    # m/s

# Convert wavelengths to meters
lambda_enol_m = lambda_enol_nm * 1e-9
lambda_keto_m = lambda_keto_nm * 1e-9

# Calculate photon energies
E_enol = h * c / lambda_enol_m  # Joules
E_keto = h * c / lambda_keto_m  # Joules

# Energy difference (keto is lower energy = red-shifted)
delta_E = E_enol - E_keto

# Verify: keto should be lower energy (positive delta_E)
assert delta_E > 0, "Keto emission should be lower energy than enol"

# Verify red shift magnitude (~30 nm)
wavelength_shift_nm = lambda_keto_nm - lambda_enol_nm
assert abs(wavelength_shift_nm - 30) < 1, f"Red shift should be ~30 nm, got {wavelength_shift_nm}"

# Convert energy difference to kJ/mol for chemical intuition
NA = 6.02214076e23  # Avogadro's number
delta_E_kJ_per_mol = delta_E * NA / 1000  # kJ/mol

# The energy difference should be reasonable for ESIPT (typically 10-50 kJ/mol)
assert 10 < delta_E_kJ_per_mol < 50, f"ESIPT energy gap {delta_E_kJ_per_mol:.1f} kJ/mol outside expected range"

print(f"Enol emission: {lambda_enol_nm} nm ({E_enol*1e19:.2f} zJ)")
print(f"Keto emission: {lambda_keto_nm} nm ({E_keto*1e19:.2f} zJ)")
print(f"Energy gap: {delta_E_kJ_per_mol:.1f} kJ/mol")
```
[d:toy_check]

## 6. Verification & Where It Breaks
**Verification:** The SC–SC transformation was confirmed by in-situ X-ray diffraction showing fast reversible structural conversion with slightly shrunk unit cell under dry N₂ blowing at 25°C or moderate heating [s:006]. Variable temperature PXRD patterns distinctly show structural transformation from hydrated phase to dehydrated phase at 50°C, completing at 75°C [s:010]. Cycling emission intensity tests at 463 nm under repeating air-vacuum or air-N₂ atmospheres support fully reversible PL interconversion without any fatigue effect [s:013]. The material detects humidity below 1% RH (lower limit of hydrometer detection) with visual colour change in ~2 seconds [s:015]. Water detection in organic solvents works at 0.05% v/v threshold [s:016].

**Where It Breaks:** The sensor operates only within 295–375 K for quantitative temperature correlation [s:018]. Above 75°C, the structure remains unchanged and stable as dehydrated phase, so further heating cannot drive additional transformation [s:010]. The water titration in different organic solvents shows solvent-dependent behaviour: EtOH and MeOH show more continuous emission intensity changes, but emission maxima shift smaller, stopping at 476 and 477 nm after addition of 0.7% v-v and 1.3% v-v water respectively [s:019]. The mechanism relies exclusively on water H-bonding to gate ESIPT, making it unique to water responsiveness but also meaning it cannot detect other analytes [s:020]. The quantum yield measurement has estimated experimental error of 1% [s:023].
