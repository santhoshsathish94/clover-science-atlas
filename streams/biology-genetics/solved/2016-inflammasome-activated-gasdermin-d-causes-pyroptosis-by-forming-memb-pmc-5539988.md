---
schema_version: '2.1'
id: PMC-5539988
kind: solved_problem
title: Inflammasome-activated gasdermin D causes pyroptosis by forming membrane pores
year: 2016
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6f823d43e4951b41429b731f9747b4d38716f5d670d67aaa48e450084bbe479d
raw_observation:
  what_was_getting_in_the_way: Researchers knew inflammatory caspases cleave gasdermin D to release an
    N-terminal fragment, but nobody knew what that fragment actually does to kill cells [s:002]. Without
    a structural or biophysical framework, competing hypotheses—signaling molecule, enzyme, or membrane
    disruptor—could not be distinguished.
  what_changed: The authors directly visualized GSDMD-NT oligomerizing into ring-shaped membrane pores
    (~15 nm inner diameter) using negative-staining electron microscopy on reconstituted liposomes, and
    mapped its lipid-binding preferences to inner-leaflet phospholipids [s:011][s:009].
  what_moved: GSDMD-NT was shown to form oligomeric membrane pores visible by EM, bind selectively to
    inner-leaflet lipids, and kill both mammalian cells and bacteria at nanomolar concentrations, resolving
    the long-standing question of how caspase cleavage of GSDMD causes pyroptosis [s:016].
one_sentence_insight: GSDMD-NT is a lipid-selective pore-forming protein that kills from inside the cell
  by oligomerizing into ~15 nm ring pores on inner-leaflet membranes.
the_trick: The authors combined lipid-dot blots, Triton X-114 phase partitioning, and reconstituted liposome
  EM to trace GSDMD-NT from cleavage through oligomerization to pore formation. They then mutated four
  conserved basic residues (Arg138, Lys146, Arg152, Arg154 → Ala) to abolish all pore function without
  altering secondary structure, proving the lipid-binding helices—not nonspecific disruption—are essential.
counterfactual: Without the 4A mutation controls and lipid-binding assays, one might have attributed GSDMD-NT
  toxicity to nonspecific membrane disruption rather than a specific, regulated oligomeric pore mechanism
  [s:006][s:009].
enabling_conditions:
- Specialized membrane-fraction purification using DDM solubilization and ultracentrifugation at 200,000g
  to handle GSDMD-NT's toxicity during recombinant expression in E. coli [s:023]
- Reconstituted liposome system with controlled inner-leaflet lipid composition (PS, PIPs, cardiolipin)
  enabling direct EM visualization of ring-shaped pores [s:011]
- Four conserved basic residues (R138, K146, R152, R154) identified in predicted amphipathic α-helices
  whose alanine substitution abolishes function without structural collapse (ΔTm = 1.2°C) [s:005][s:006]
- Non-reducing vs. reducing SDS-PAGE comparison to confirm disulfide-cross-linked oligomerization of GSDMD-NT
  [s:003]
problem_structure:
  objects: Gasdermin D full-length protein (~30 kDa N-terminal fragment GSDMD-NT), phospholipid bilayers
    with defined leaflet asymmetry, inflammatory caspases (1/4/5/11), and target membranes (mammalian
    inner leaflet or bacterial).
  unknown: The molecular mechanism by which caspase-cleaved GSDMD-NT transitions from a soluble fragment
    to a membrane-bound oligomeric pore that kills cells and bacteria.
  constraints: GSDMD-NT is highly reactive and toxic during recombinant expression; oligomerization is
    sensitive to reducing conditions; lipid selectivity restricts binding to inner-leaflet phospholipids
    (PS, PIPs, cardiolipin, PA) but excludes PE and PC.
  objective: Identify and validate the pore-forming mechanism of GSDMD-NT, including its oligomeric stoichiometry,
    lipid-binding specificity, and functional consequence (pyroptosis and bacterial killing).
  regime: Physiological concentrations of inflammatory caspase activation during microbial infection;
    nanomolar GSDMD-NT concentrations sufficient for bacterial killing within 20 minutes.
  invariants: Four conserved basic residues (R138, K146, R152, R154) are essential for all pore function;
    disulfide bonds (Cys39, Cys192) are critical for oligomerization; secondary structure is preserved
    in the 4A mutant (Tm 46.8°C vs. 45.6°C).
failed_attempts:
- approach: Prior work identifying caspase cleavage of GSDMD without downstream mechanism
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Researchers knew GSDMD gets cleaved by inflammatory caspases after Asp276/Asp275 to release
    GSDMD-NT, but had no structural or biophysical framework to determine what the fragment does next—whether
    it signals, enzymatically acts, or disrupts membranes—leaving the execution mechanism of pyroptosis
    completely unknown.
  span: s:002
- approach: Recombinant expression of GSDMD-NT in standard E. coli purification pipelines
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: GSDMD-NT is highly reactive and inserts into bacterial membranes during recombinant expression,
    killing over 50% of E. coli after overnight induction, which made standard purification impossible
    and required a specialized membrane-fraction strategy using DDM solubilization and ultracentrifugation
    at 200,000g.
  span: s:023
operator_interface:
  requires:
  - A proteolytic trigger that releases a previously autoinhibited fragment from a full-length precursor
  - A membrane system with asymmetric lipid distribution (inner vs. outer leaflet composition differs)
  - A set of conserved surface residues identifiable by mutagenesis as candidate binding/oligomerization
    sites
  produces:
  - A ring-shaped oligomeric pore of defined inner diameter embedded in a selectively bound membrane leaflet
  - Selective membrane permeabilization permitting passage of cargo below the pore inner diameter
  - Spatial confinement of cytotoxicity to cells expressing the trigger protease and to membrane surfaces
    bearing the target lipid signature
  conflicts_with:
  - Membrane surfaces lacking the required inner-leaflet lipid signature (e.g., outer leaflet of healthy
    plasma membranes) are not targeted
  - Mutations at the conserved basic residue cluster abolish oligomerization and pore formation without
    altering global fold
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A proteolytically released fragment selectively binds a compositionally distinct sub-compartment
    membrane via conserved surface residues, then oligomerizes into a ring-shaped transmembrane pore that
    permeabilizes only that compartment, converting a protease signal into spatially confined structural
    disruption.

    '
  before_state: 'A full-length precursor protein exists in a folded, autoinhibited state where a C-terminal
    domain sterically occludes the N-terminal effector domain. The effector domain is inert and cytosolic.
    No membrane pores are present. The membrane maintains lipid asymmetry between leaflets.

    '
  obstacle: 'The downstream mechanism converting a known proteolytic cleavage event into a specific, regulated
    cell-death phenotype is entirely unknown—competing hypotheses (signaling molecule, enzyme, nonspecific
    membrane disruptor) cannot be distinguished without a structural/biophysical framework for the released
    fragment''s mode of action.

    '
  transformation: '(1) Proteolytic cleavage releases the N-terminal fragment from autoinhibition. (2)
    The fragment selectively binds inner-leaflet lipids (anionic phospholipids) via a cluster of conserved
    basic residues in amphipathic helices. (3) Bound fragments oligomerize (≥9 subunits, disulfide-cross-linked)
    into ring-shaped pores with ~15 nm inner diameter. (4) The pore permeabilizes the membrane, permitting
    efflux of inflammatory cargo and osmotic lysis.

    '
  invariant_exploited: 'Membrane lipid asymmetry: anionic phospholipids (PS, PIPs, cardiolipin) are restricted
    to the inner leaflet of mammalian plasma membranes and are present in bacterial membranes but absent
    from the outer leaflet. This compositional asymmetry provides a spatial invariant that confines pore
    formation to the correct membrane face, preventing bystander damage.

    '
  cost_paid: 'Irreversible self-termination: oligomerization is a one-way commitment to membrane permeabilization
    and cell death. The fragment is highly reactive during production (kills >50% of expression host bacteria),
    requiring specialized purification (DDM solubilization, ultracentrifugation at 200,000g). Oligomer
    heterogeneity in cellular contexts vs. homogeneity in reconstituted systems remains an unresolved
    cost of the in-vivo mechanism.

    '
  preconditions:
  - An active protease capable of cleaving the precursor at the specific recognition site to release the
    effector fragment
  - Autoinhibition of the effector domain by the C-terminal domain in the full-length precursor (cleavage
    must relieve this)
  - Target membrane must display the required anionic lipid signature on the accessible leaflet
  - Conserved basic residue cluster (≥4 residues) must be intact for lipid binding and oligomerization
  failure_modes:
  - Mutation of the conserved basic residue cluster (e.g., 4A mutant) abolishes lipid binding, oligomerization,
    pore formation, and cytotoxicity without altering secondary structure
  - Mutation of critical cysteine residues impairs disulfide-mediated oligomerization
  - Membranes lacking anionic inner-leaflet lipids (e.g., outer leaflet composed of PC/PE) are not targeted,
    limiting the operator's spatial range
  - In cellular contexts, oligomer size heterogeneity may prevent uniform pore formation; reconstituted
    system homogeneity may not reflect in-vivo pore uniformity
sources:
- id: PMC-5539988
  title: Inflammasome-activated gasdermin D causes pyroptosis by forming membrane pores
  url: https://doi.org/10.1038/nature18629
solves:
- P-inflammasome-activated-gasdermin-d-causes-pyroptosis-by-
uses:
- targeted_molecular_or_genetic_perturbation
breaks_obstacle:
- unknown-effector-mechanism-downstream-of-protease-cleavage
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 57cef9a275a6
  domain_engineer:
    role: eng-13
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 54.88
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The mechanism by which the N-terminal fragment of gasdermin D (GSDMD-NT), released after inflammatory caspase cleavage, actually kills cells was unknown; prior work knew cleavage occurred but not how the fragment caused membrane death [s:002].
- **What Changed:** The authors directly visualized GSDMD-NT oligomerizing into ring-shaped membrane pores (~15 nm inner diameter) using negative-staining electron microscopy on reconstituted liposomes, and mapped its lipid-binding preferences to inner-leaflet phospholipids (PS, PIPs, cardiolipin) [s:011][s:009].
- **What Moved:** GSDMD-NT was shown to form oligomeric membrane pores visible by EM, bind selectively to inner-leaflet lipids, and kill both mammalian cells and bacteria—resolving the long-standing question of how caspase cleavage of GSDMD causes pyroptosis [s:016].
- **One-Sentence Insight:** GSDMD-NT is a lipid-selective pore-forming protein that kills from inside the cell by oligomerizing into ~15 nm ring pores on inner-leaflet membranes, explaining pyroptosis without damaging bystander cells [s:016].
- **The Trick:** The authors used lipid-dot blots, Triton X-114 phase partitioning, and reconstituted liposome EM to trace GSDMD-NT from cleavage through oligomerization to pore formation, while mutating four conserved basic residues (Arg138, Lys146, Arg152, Arg154 → Ala) to abolish all pore function [s:005][s:011].
- **Counterfactual:** Without the 4A mutation controls and lipid-binding assays, one might have attributed GSDMD-NT toxicity to nonspecific membrane disruption rather than a specific, regulated oligomeric pore mechanism [s:006][s:009].

## 1. What Was the Problem?

Inflammatory caspases (caspases 1, 4, 5, and 11) are activated during microbial infection and danger signaling, and they cleave gasdermin D (GSDMD) after Asp276 (mouse) or Asp275 (human) to release an N-terminal fragment (GSDMD-NT) that triggers pyroptosis—a form of inflammatory cell death accompanied by release of cytokines like interleukin-1β [s:002]. The C-terminal fragment (GSDMD-CT) was thought to fold back on GSDMD-NT and inhibit its activation in full-length GSDMD, meaning cleavage relieves autoinhibition [s:002]. However, the downstream mechanism—how GSDMD-NT actually causes cell death—remained completely unknown [s:002]. This gap mattered because pyroptosis is central to innate immunity, and understanding its execution mechanism could reveal therapeutic targets for inflammatory diseases and explain how the immune system kills infected cells without causing uncontrolled tissue damage [s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not identifying that GSDMD gets cleaved by caspases—that was already known—but understanding what GSDMD-NT does after cleavage to kill cells [s:002]. Without a structural or biophysical framework for GSDMD-NT's mechanism, researchers could not distinguish between competing hypotheses: Was GSDMD-NT a signaling molecule? An enzyme? A membrane-disrupting protein? The key experimental challenge was that GSDMD-NT is highly reactive—it inserts into bacterial membranes during recombinant expression in *E. coli*, killing over 50% of bacteria after overnight induction, which made purification extremely difficult and required a specialized membrane-fraction purification strategy using n-dodecyl-β-D-maltoside (DDM) solubilization and ultracentrifugation at 200,000g [s:023]. Additionally, GSDMD-NT oligomerization was sensitive to reducing conditions, complicating biochemical characterization on standard SDS–PAGE gels [s:003].

## 3. What Solution Worked

The authors demonstrated that GSDMD-NT oligomerizes in membranes to form ring-shaped pores visible by electron microscopy, with ~15 nm inner and ~32 nm outer diameters [s:011]. They showed that GSDMD-NT binds selectively to phosphatidylinositol phosphates (PtdIns(4)P, PtdIns(4,5)P2), phosphatidylserine (PS), cardiolipin, and phosphatidic acid—all restricted to the inner leaflet of mammalian cell membranes or present in bacterial membranes—but not to phosphatidylethanolamine (PE) or phosphatidylcholine (PC), which dominate both plasma membrane leaflets [s:009]. This lipid selectivity means GSDMD-NT kills from within the cell and does not damage bystander cells or the outer leaflet of healthy membranes [s:012][s:016]. Four evolutionarily conserved basic residues in a pair of predicted amphipathic α-helices (mouse Arg138, Lys146, Arg152, Arg154) were essential: mutating all four to alanine (4A mutant) blocked oligomerization, membrane binding, pore formation, and pyroptosis without altering the protein's secondary structure (melting temperatures: wild-type 46.8°C vs. 4A mutant 45.6°C) [s:005][s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Oligomerization detection:** Flag-tagged GSDMD-NT expressed in HEK293T cells migrated as both an ~30 kDa monomer and ≥250 kDa multimer on non-reducing SDS–PAGE; the multimer disappeared under reducing conditions, indicating disulfide-cross-linked oligomers [s:003]. Native gel electrophoresis confirmed high molecular weight oligomers selectively in GSDMD-NT-transfected cells [s:003].

2. **Caspase-11 activation:** Co-transfection of Flag–GSDMD with wild-type (but not catalytically dead C254A) caspase-11 in HEK293T cells killed 60% of expressing cells and generated GSDMD-NT and its oligomer, confirming caspase-11 cleaves GSDMD to trigger oligomerization and pyroptosis [s:004].

3. **Membrane association:** Triton X-114 phase partitioning showed that only wild-type GSDMD-NT (not the 4A mutant) partitioned into the detergent phase, associating with cell membranes after caspase-11 activation [s:007]. Subcellular fractionation confirmed GSDMD-NT fractionated with the heavy membrane P7 fraction (plasma membrane fragments and mitochondria), with only the oligomeric form found in membrane fractions [s:008].

4. **Lipid specificity:** Lipid-dot blots revealed GSDMD-NT bound most strongly to cardiolipin, PtdIns(4)P, and PtdIns(4,5)P2, less strongly to phosphatidic acid and PS, but not to PE or PC [s:009]. Liposome binding and Tb³⁺ leakage assays confirmed wild-type GSDMD-NT bound and disrupted PS- and PIP-containing liposomes, while the 4A mutant bound none [s:010].

5. **Pore visualization:** Negative-staining EM of caspase-11-cleaved GSDMD on PS-containing liposomes revealed ruptured membranes decorated with neck-like structures (~30 nm diameter) at membrane openings [s:011]. Detergent-extracted, size-exclusion-purified pores appeared as stable ring structures with ~15 nm inner and ~32 nm outer diameters—large enough for interleukin-1β (~4.5 nm diameter) to pass through [s:011].

6. **Functional validation:** The 4A mutation (Arg138, Lys146, Arg152, Arg154 → Ala) abolished GSDMD-NT oligomerization, membrane binding, pore formation, and pyroptosis in Gsdmd-knockdown iBMDMs, while wild-type GSDMD restored pyroptosis [s:006]. Mutations of Cys39 or Cys192 also impaired oligomerization, identifying critical disulfide bonds [s:006].

7. **Bacterial killing:** Recombinant wild-type GSDMD-NT strongly inhibited colony formation of *E. coli* and *S. aureus* at nanomolar concentrations, killing ~80% of bacteria within 20 minutes, while 4A GSDMD-NT, GSDMD-CT, and full-length GSDMD had no antibacterial activity [s:014]. Pyroptotic cell supernatants reduced *E. coli* colony formation dose-dependently, and immunodepletion of GSDMD-NT from these supernatants inhibited bacterial killing [s:013].

## 5. Concrete Walkthrough / Core Equation

The paper establishes that GSDMD-NT oligomerization requires disulfide cross-linking: the multimeric band (≥250 kDa) on non-reducing SDS–PAGE disappears under reducing conditions [s:003]. The monomer is ~30 kDa. If we model the minimum oligomer as a set of *n* monomers cross-linked by disulfide bonds, the oligomer mass is simply *n* × 30 kDa. The observed ≥250 kDa band implies *n* ≥ 9 (since 8 × 30 = 240 < 250, and 9 × 30 = 270 ≥ 250). Additionally, the 4A mutation (four Arg/Lys → Ala substitutions) abolishes function without changing secondary structure, as verified by nearly identical melting temperatures (46.8°C vs. 45.6°C, a difference of 1.2°C) [s:005]. We can verify these two quantitative claims algebraically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Claim 1: Minimum oligomer size from SDS-PAGE band
monomer_kDa = 30.0
observed_band_kDa = 250.0
n_min = int(np.ceil(observed_band_kDa / monomer_kDa))
assert n_min == 9, f"Minimum oligomer should be 9, got {n_min}"

# Claim 2: Melting temperature difference between WT and 4A mutant
Tm_wt = 46.8   # °C
Tm_4A = 45.6   # °C
delta_Tm = Tm_wt - Tm_4A
assert abs(delta_Tm - 1.2) < 0.01, f"ΔTm should be 1.2°C, got {delta_Tm}"

# Claim 3: Pore inner diameter accommodates IL-1β (~4.5 nm)
pore_inner_diameter_nm = 15.0
il1b_diameter_nm = 4.5
assert pore_inner_diameter_nm > il1b_diameter_nm, "Pore too small for IL-1β"

# Claim 4: 4A mutation = 4 residue substitutions
mutant_residues = ["R138A", "K146A", "R152A", "R154A"]
assert len(mutant_residues) == 4, "4A mutant should have exactly 4 substitutions"

print("All algebraic checks passed.")
```

## 6. Verification & Where It Breaks

**Verification tier:** The pore hypothesis is supported by convergent evidence from multiple independent methods: (1) native gel electrophoresis showing oligomers [s:003], (2) Triton X-114 phase partitioning showing membrane association only for wild-type GSDMD-NT [s:007], (3) lipid-dot binding and liposome leakage assays [s:009][s:010], (4) direct EM visualization of ring structures [s:011], and (5) functional loss-of-function with the 4A mutation in both cell-based pyroptosis assays and bacterial killing assays [s:006][s:014].

**Where it breaks:** The oligomers observed on native gels in overexpressing cells appeared heterogeneous in size, whereas purified reconstituted pores appeared homogeneous—whether cellular pores are uniform remains unresolved [s:017]. The authors note that direct visualization of pores on cellular membranes (rather than reconstituted liposomes) is needed to settle this question [s:017]. Additionally, GSDMD-NT does not kill bystander cells because it only binds inner-leaflet lipids, but whether it is active only against bacteria that have escaped the phagosome remains unknown; the authors suggest phagosomes could be targeted since their outer leaflet derives from the inner leaflet of the plasma membrane [s:016]. The experiments were not randomized and investigators were not blinded to outcome assessment [s:018].
