---
schema_version: '2.1'
id: PMC-2922021
kind: solved_problem
title: Structural conversion of neurotoxic amyloid-β1–42 oligomers to fibrils
year: 2010
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bd071adfc1d0b06f4c3f2d1a726991d0ffd78652d4bfd3abebc4e8ae685fa351
one_sentence_insight: Cooling Aβ42 at low salt freezes homogeneous pentameric oligomers
  that lack β-sheet structure yet retain a key hydrophobic contact, enabling atomic-resolution
  comparison with fibrils.
the_trick: Incubating pure Aβ42 at 4 °C in 5–10 mM NaCl kinetically arrests aggregation,
  yielding uniform disc-shaped pentamers (10–15 nm wide, ∼2 nm tall) that remain on-pathway
  for fibril formation. Warming to 37 °C triggers a rapid, synchronous structural
  conversion to β-sheet fibrils, allowing solid-state NMR to directly compare inter-strand
  packing and intra-peptide contacts between the toxic oligomer state and the mature
  fibril state.
counterfactual: Without low-temperature and low-salt stabilization, Aβ42 immediately
  forms heterogeneous mixtures of oligomers, protofibrils, and fibrils at 25 °C, making
  it impossible to isolate a single homogeneous species for structural characterization.
  Detergent-based alternatives (SDS) produce off-pathway conformations that never
  convert to fibrils, severing the structural link between toxic intermediates and
  mature plaques.
enabling_conditions:
- Chemically synthesized pure Aβ42 (no heterogeneous mixture from brain homogenate)
- Low temperature (4 °C) to kinetically arrest aggregation
- Low salt (5–10 mM NaCl) to prevent nonspecific hydrophobic clustering
- Solid-state DARR NMR with site-specific ¹³C labeling for inter-strand and intra-peptide
  distance measurements
- Reversibility of oligomer state upon warming to 37 °C (on-pathway confirmation)
problem_structure:
  objects: Aβ42 peptide monomers assembling into oligomeric intermediates (pentamers,
    protofibrils) and mature fibrils; each species characterized by secondary structure
    (β-sheet vs. disordered), inter-strand packing (parallel in-register vs. absent),
    and intra-peptide contacts (e.g., Phe19–Leu34).
  unknown: Atomic-resolution structural map of the toxic Aβ42 oligomer — specifically
    its secondary structure content, inter-strand alignment, and key hydrophobic contacts
    — and how these differ from the mature fibril.
  constraints: Oligomers must be homogeneous (single species) for any structural measurement;
    they must remain on-pathway (convertible to fibrils) to be biologically relevant;
    solid-state NMR distance measurements require parallel in-register β-strand alignment,
    which oligomers may lack.
  objective: Determine the secondary structure, inter-strand packing geometry, and
    intra-peptide hydrophobic contacts of the toxic Aβ42 pentamer, and correlate structural
    features with neurotoxicity across the oligomer-to-fibril transition.
  regime: Dilute aqueous solution at low temperature (4 °C) and low ionic strength
    (5–10 mM NaCl), far from physiological aggregation conditions, to kinetically
    trap a metastable homogeneous oligomer state.
  invariants: The Phe19–Leu34 intra-peptide contact is conserved in both oligomers
    and fibrils; the C-terminal hydrophobic core remains compact and solvent-protected
    in both states; total peptide sequence and covalent structure are unchanged across
    all aggregation states.
failed_attempts:
- approach: Physiological-temperature aggregation at 25 °C with standard salt
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Aβ42 rapidly forms heterogeneous mixtures of oligomers, protofibrils,
    and fibrils within hours at 25 °C, making it impossible to isolate a single homogeneous
    species for high-resolution structural determination.
  span: s:005
- approach: SDS detergent solubilization to stabilize Aβ42 globulomers for solution
    NMR
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: SDS-stabilized globulomers adopt off-pathway conformations that cannot
    convert to fibrils, breaking the structural connection between the toxic oligomer
    and the aggregation pathway it follows in vivo.
  span: s:006
- approach: Standard solid-state NMR fibril-structure methods applied directly to
    oligomers
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Solid-state NMR distance measurements for inter-strand packing require
    parallel in-register β-strand alignment, which Aβ42 oligomers lack entirely, rendering
    standard fibril-structure methods inapplicable to the toxic species.
  span: s:022
operator_interface:
  requires:
  - A system whose components rapidly self-assemble into heterogeneous aggregates
    at ambient conditions
  - A thermodynamic or kinetic handle (e.g., temperature, ionic strength) that can
    suppress off-pathway branching while preserving on-pathway intermediates
  - A spectroscopic or diffusive probe capable of resolving inter-component contacts
    at sub-nanometer resolution
  produces:
  - A homogeneous population of metastable intermediates that are structurally characterized
    and kinetically connected to the final endpoint
  - Atomic-resolution distance constraints (intra- and inter-component) for both the
    metastable intermediate and the endpoint structure
  conflicts_with:
  - Systems where the metastable intermediate is an off-pathway dead end (no kinetic
    route to endpoint)
  - Systems where the structural probe requires a periodic repeating arrangement absent
    in the intermediate
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Suppress the kinetic rate of heterogeneous self-assembly by lowering
    temperature and ionic strength to stabilize a homogeneous metastable intermediate,
    then apply a controlled trigger (warming) to drive on-pathway conversion while
    probing structural differences between the intermediate and the endpoint via site-specific
    distance measurements.

    '
  before_state: 'A population of identical subunits that, under ambient conditions,
    rapidly and irreversibly aggregate into a heterogeneous mixture of kinetically
    trapped species of varying size and structure, preventing isolation of any single
    species for characterization.

    '
  obstacle: 'The aggregation energy landscape is dominated by a large number of competing
    off-pathway nucleation channels at ambient conditions, producing a kinetically
    heterogeneous ensemble whose structural variance exceeds the resolution of any
    single probe; detergent-based isolation collapses the system into off-pathway
    conformations that cannot reach the endpoint.

    '
  transformation: '(1) Quench the system to a low-temperature, low-ionic-strength
    regime that kinetically arrests branching nucleation, yielding a homogeneous metastable
    intermediate of defined stoichiometry. (2) Verify homogeneity via size-exclusion
    and electrophoretic mobility. (3) Confirm on-pathway connectivity by triggering
    conversion (warming) and monitoring endpoint formation. (4) Apply site-specific
    isotopic labeling and solid-state distance-recoupling NMR to extract intra- and
    inter-subunit contact maps for both the intermediate and the endpoint, revealing
    shared and divergent structural motifs.

    '
  invariant_exploited: 'The on-pathway intermediate retains a specific long-range
    intra-subunit contact (e.g., a hydrophobic anchor pair) that is also present in
    the endpoint, establishing a structural continuity invariant across the conversion
    despite global secondary-structure rearrangement; the kinetic arrest at low temperature
    preserves the native aggregation pathway by suppressing entropically favored off-pathway
    channels.

    '
  cost_paid: 'Low-temperature incubation requires extended time (hours) and tight
    temperature control; the stabilized intermediate is metastable and reverts to
    heterogeneous aggregation if conditions drift; solid-state NMR distance measurements
    require isotopic enrichment and yield only sparse pairwise constraints (not full
    structures); the method is limited to systems where a kinetically arrested intermediate
    exists and is on-pathway.

    '
  preconditions:
  - The system must possess a metastable on-pathway intermediate that is kinetically
    accessible at reduced temperature and ionic strength
  - Subunit identity must be chemically uniform (synthetic or recombinant) to ensure
    homogeneous oligomerization
  - A site-specific labeling strategy must exist to place isotopic probes at residue-level
    resolution for distance measurements
  - The endpoint structure must be amenable to solid-state NMR (i.e., capable of forming
    aligned fibrils or periodic assemblies)
  failure_modes:
  - If the metastable intermediate is an off-pathway dead end, warming will not produce
    the endpoint and the structural comparison is meaningless
  - If the intermediate is too heterogeneous even at low temperature (e.g., multiple
    stoichiometries coexist), size-exclusion cannot isolate a single species for structural
    analysis
  - If the key structural probe requires parallel in-register periodicity (absent
    in the intermediate), inter-subunit distance measurements yield only null results,
    limiting structural inference to intra-subunit contacts
  - At higher concentrations or physiological salt, the stabilized intermediate associates
    into larger assemblies, breaking the homogeneity assumption
sources:
- id: PMC-2922021
  title: Structural conversion of neurotoxic amyloid-β1–42 oligomers to fibrils
  url: https://doi.org/10.1038/nsmb.1799
solves:
- P-structural-conversion-of-neurotoxic-amyloid-1-42-oligome
uses: []
breaks_obstacle:
- kinetic-trapping-of-heterogeneous-intermediates
- detergent-induced-off-pathway-conformation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e8eb32181499
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 58.38
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Stable Aβ42 pentamers formed at low temperature and low salt lack β-sheet secondary structure and parallel in-register strand packing, yet retain a compact hydrophobic C-terminal fold with a Phe19–Leu34 contact; warming triggers a rapid structural conversion to toxic-to-fibril transition with reduced neurotoxicity [s:007][s:014][s:022][s:026].
- **The Trick:** Low temperature (4 °C) and low salt (5–10 mM NaCl) stabilize homogeneous disc-shaped pentamers (widths 10–15 nm, heights ∼2 nm) that remain on-pathway for fibril formation, enabling direct structural comparison between toxic oligomers and mature fibrils via solid-state NMR distance measurements [s:008][s:010][s:030].
- **Counterfactual:** Without low-temperature stabilization, Aβ42 forms heterogeneous mixtures of oligomers and protofibrils within hours at 25 °C, making high-resolution structural determination of the toxic species impossible [s:005][s:012].

## 1. What Was the Problem?

Alzheimer's disease pathology involves Aβ42 oligomers that cause neuronal dysfunction, disrupt long-term potentiation, and impair memory, yet the molecular structure of these toxic species remained unknown [s:005]. Aβ42 forms a wide range of soluble oligomeric species (diameters 5–25 nm) and protofibrils (lengths over 40 nm) within hours at 25 °C, creating heterogeneous mixtures that resist high-resolution structural analysis [s:005]. The inability to isolate homogeneous Aβ42 oligomers blocked determination of whether toxicity arises from specific structural features absent in fibrils [s:006][s:012]. Prior solution NMR studies of Aβ42 globulomers required SDS detergent, which produces off-pathway conformations that do not lead to fibril formation [s:006]. The structural transition from toxic oligomers to less toxic fibrils remained uncharacterized at atomic resolution [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Aβ42 oligomers rapidly aggregate into heterogeneous mixtures at physiological temperature and salt, preventing isolation of homogeneous samples for structural studies [s:005][s:012]. Detergent-based solubilization (SDS) stabilizes Aβ42 globulomers but produces off-pathway conformations that cannot convert to fibrils, breaking the connection between structure and aggregation pathway [s:006]. Unlike Aβ40 oligomers, which form spherical aggregates of 200–400 monomers with diameters 15–35 nm that slowly convert to fibrils after ∼55 h, Aβ42 oligomers at 25 °C immediately form protofibrils and fibrils [s:016]. Solid-state NMR distance measurements require parallel and in-register β-strand alignment, which oligomers lack, making standard fibril-structure methods inapplicable [s:022]. The heterogeneous nature of Aβ42 oligomers at physiological conditions prevented both structural characterization and toxicity comparison across defined aggregation intermediates [s:012].

## 3. What Solution Worked

Low temperature (4 °C) and low salt (5–10 mM NaCl) stabilize Aβ42 as predominantly pentameric disc-shaped oligomers with widths 10–15 nm and heights ∼2 nm, confirmed by single-touch AFM, SEC (24 ± 3 kDa), and native gel electrophoresis (∼20 kDa molecular weight) [s:008][s:010]. These stable oligomers remain on-pathway for fibril formation: warming to 37 °C converts them to protofibrils within 6 h and mature fibrils within 12 days [s:009]. FTIR spectroscopy shows the amide I band shifts from 1645 cm⁻¹ (disordered) in oligomers to 1630 cm⁻¹ (β-sheet) upon warming, with conversion complete within 1 h [s:014]. Solid-state magic angle spinning NMR with site-specific ¹³C labeling measured inter-strand and intra-peptide distances, revealing that oligomers lack parallel in-register β-sheets but retain a Phe19–Leu34 contact also present in fibrils [s:018][s:020][s:026]. Toxicity assays on primary murine cortical neurons showed stable oligomers are significantly more toxic than protofibrils, with further reduction as mature fibrils form [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Stabilize homogeneous oligomers:** Incubate chemically synthesized pure Aβ42 at 4 °C in 5–10 mM NaCl to prevent rapid aggregation [s:007][s:008].
2. **Confirm oligomer composition:** SEC reveals a single size distribution of 24 ± 3 kDa (closer to pentamer 22.5 kDa than hexamer 27.0 kDa), and native gels show a single band at ∼20 kDa, indicating predominantly pentamers [s:010].
3. **Verify on-pathway behavior:** Warming to 37 °C converts oligomers to protofibrils within 6 h and fibrils within 12 days, with thioflavin T binding confirming β-sheet formation [s:009].
4. **Measure secondary structure:** FTIR shows amide I vibration at 1645 cm⁻¹ in oligomers (disordered) shifting to 1630 cm⁻¹ (β-sheet) upon warming, with conversion complete within 1 h [s:014].
5. **Test solvent accessibility:** Hydrogen-deuterium exchange NMR reveals solvent-accessible N-terminus up to Gly9 and accessible turns at His13-Gln15, Gly25-Gly29, and Gly37-Gly38 in oligomers [s:015].
6. **Measure inter-strand packing:** Solid-state DARR NMR with ¹³C labeling at Ala21, Gly33, and Gly37 shows distinct cross-peaks in fibrils (inter-strand distances < 6 Å) but only natural abundance cross-peaks in oligomers, proving oligomers lack parallel in-register β-sheets [s:018][s:020][s:021][s:022].
7. **Measure intra-peptide contacts:** DARR NMR with ring-¹³C₆-Phe19, U-¹³C₆-Leu34, and ¹³Cα-Gly38 shows intense Phe19–Leu34 cross-peaks in both oligomers and fibrils, but no Phe19–Gly38 contacts, contradicting the Lührs et al. model [s:024][s:025][s:026].
8. **Test staggered conformation:** DARR NMR with ¹³Cδ-Gln15 and ¹³Cα-Gly37 shows a cross-peak in fibrils (indicating staggered β-strands) but no cross-peak in oligomers, consistent with lack of β-sheet structure [s:028][s:029].
9. **Correlate structure with toxicity:** Primary murine cortical neuron cultures show stable oligomers are significantly more toxic than protofibrils, with toxicity further reduced in mature fibrils [s:013].
10. **Build structural model:** Oligomers are disc-shaped pentamers with hydrophobic C-termini oriented toward the center, protected from exchange, and a compact fold facilitated by solvent-accessible turns placing Phe19 in contact with Leu34 [s:032].

## 5. Concrete Walkthrough / Core Equation

The paper reports SEC molecular weights for Aβ42 oligomers: pentamer = 22.5 kDa, hexamer = 27.0 kDa, and measured oligomer mass = 24 ± 3 kDa [s:010]. We verify that 24 kDa is closer to the pentamer mass than the hexamer mass by computing absolute differences. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Molecular weights from [s:010]
pentamer_mw = 22.5  # kDa
hexamer_mw = 27.0   # kDa
measured_mw = 24.0  # kDa (central value)

# Compute distances to each oligomer type
dist_to_pentamer = abs(measured_mw - pentamer_mw)
dist_to_hexamer = abs(measured_mw - hexamer_mw)

# Verify measured mass is closer to pentamer
assert dist_to_pentamer < dist_to_hexamer, "Measured MW should be closer to pentamer"
assert dist_to_pentamer == 1.5, f"Distance to pentamer should be 1.5 kDa, got {dist_to_pentamer}"
assert dist_to_hexamer == 3.0, f"Distance to hexamer should be 3.0 kDa, got {dist_to_hexamer}"

# Verify the ratio of distances
ratio = dist_to_hexamer / dist_to_pentamer
assert ratio == 2.0, f"Ratio should be 2.0, got {ratio}"
```

## 6. Verification & Where It Breaks

The structural model is verified by multiple independent techniques: AFM dimensions (widths 10–15 nm, heights ∼2 nm) match the pentamer model with each monomer ∼5 nm diameter and 2 nm height [s:008][s:032]. SEC and native gel electrophoresis confirm pentameric composition [s:010]. FTIR and NMR hydrogen-deuterium exchange independently confirm lack of β-sheet structure and solvent accessibility patterns in oligomers [s:014][s:015]. Solid-state NMR distance measurements at Ala21, Gly33, Gly37, Phe19, Leu34, Gln15, and Gly38 provide atomic-resolution constraints on both intra-peptide and inter-peptide packing [s:018][s:020][s:021][s:024][s:026][s:029]. The Phe19–Leu34 contact is confirmed as intra-molecular by dilution experiments with unlabeled Aβ42 [s:026]. The model breaks down for higher-order oligomers: disc-shaped pentamers may associate to form decamers/dodecamers with heights ∼3–4 nm, favored at higher concentrations, higher temperature, and physiological salt [s:033]. The structural transition mechanism remains partially inferred: the entropy-driven release of bound water during oligomer-to-fibril conversion is proposed but not directly measured [s:031]. Toxicity assays show oligomers are more toxic than protofibrils, but the exact structural features conferring toxicity are not isolated [s:013][s:040].
