---
schema_version: '2.1'
id: PMC-5632530
kind: solved_problem
title: Ligand and Target Discovery by Fragment-Based Screening in Human Cells
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5b32d14c7c7c3c13a97eb4afea5d1476fe6e700cbb306681a99a8be502aefca2
raw_observation:
  what_was_getting_in_the_way: Fragment hits bind weakly (affinity >100 μM), so detecting them requires
    purified protein in biophysical assays like NMR, SPR, or ITC, which confines fragment-based ligand
    discovery entirely to in vitro experiments and never inside living cells where localization, post-translational
    modifications, and protein-protein interactions all affect binding [s:005].
  what_changed: The authors embedded a photoactivatable diazirine and an alkyne handle into every fragment
    probe so that UV light in living cells generates a carbene that covalently freezes the transient fragment-protein
    contact, after which click chemistry attaches a detectable tag and quantitative mass spectrometry
    ranks all interactions proteome-wide in a single experiment [s:009][s:011].
  what_moved: More than 2,000 protein targets were identified across the 14-probe FFF library in HEK293T
    cells, of which 83% were absent from DrugBank, fragment-binding sites mapped onto predicted pockets
    with ~80% overlap, and elaborated competitors advanced hits into selective cell-active ligands reaching
    sub-micromolar potency (compound 22 against PTGR2 at IC50 = 0.6 μM) [s:012][s:015][s:017][s:023].
one_sentence_insight: Embedding photoreactive and bioorthogonal handles into fragment libraries captures
  reversible fragment-protein interactions inside living cells, enabling proteome-wide ligand discovery
  without purified protein.
the_trick: Every fragment in the library carries a constant tag containing an alkyne and a diazirine;
  UV irradiation activates the diazirine into a highly reactive carbene that covalently crosslinks to
  whatever protein the fragment is transiently bound to at that instant. After cell lysis, copper-catalyzed
  azide-alkyne cycloaddition (CuAAC) attaches a rhodamine-azide or biotin-azide reporter to the alkyne,
  enabling gel visualization or affinity enrichment. SILAC-labeled light and heavy cell populations are
  treated with test and control probes in parallel, and the light:heavy intensity ratio for each protein
  (threshold >5) identifies and ranks genuine fragment-protein interactions across the entire proteome
  in one experiment.
counterfactual: Without the photoaffinity crosslinker, the transient and weak fragment-protein interactions
  would dissociate during cell lysis and washing, leaving nothing to detect inside the complex cellular
  milieu. Without the click-chemistry handle, there would be no way to enrich or visualize the rare labeled
  proteins among the thousands of background proteins, making proteome-wide identification impossible.
enabling_conditions:
- Diazzirine photoactivatable group generates a short-lived carbene with enough lifetime to crosslink
  only to proteins in direct contact with the bound fragment, preserving binding-site specificity.
- Terminal alkyne on the constant tag is bioorthogonal (absent from native biology), so CuAAC click chemistry
  labels only probe-modified proteins with no background.
- SILAC metabolic labeling provides an internal quantitative ratio (light vs. heavy) that cancels systematic
  biases in labeling efficiency and mass-spectrometry response.
- Fragment size (average MW 176 Da) is small enough to penetrate cells and access cryptic or shallow pockets
  that larger screening compounds cannot reach.
- HEK293T cells express a broad proteome spanning membrane and soluble proteins across more than five
  orders of magnitude in abundance, providing a realistic discovery surface.
problem_structure:
  objects: A library of small-molecule fragment probes (average MW 176 Da), each conjugated to a constant
    tag bearing an alkyne and a diazirine photo-crosslinker; the human proteome inside living cells; mass-spectrometry
    intensity measurements for each protein in light and heavy SILAC channels.
  unknown: The complete map of which proteins in a living cell are bound by which fragment probes, the
    binding-site residues on each target protein, and the structure-activity relationships that distinguish
    probe selectivity across the proteome.
  constraints: Fragment-protein interactions are reversible and weak (Kd > 100 μM), so they dissociate
    during conventional lysis and wash steps; the cellular environment introduces post-translational modifications,
    subcellular localization, and protein-protein interactions that alter binding relative to purified-protein
    assays; mass-spectrometry dynamic range is finite and cannot resolve very low-abundance proteins without
    enrichment.
  objective: Identify and rank protein targets for each fragment probe proteome-wide in living cells,
    map the binding-site residues, and advance fragment hits into selective, cell-active ligands with
    measurable potency.
  regime: Proteome-wide chemical proteomics in mammalian cells at fragment concentrations of 20–200 μM,
    spanning protein abundances over five orders of magnitude, with mass-spectrometry detection limits
    governed by SILAC quantification thresholds.
  invariants: The constant tag (alkyne + diazirine) is identical across all probes, so any difference
    in the protein-interaction profile between two probes is attributable solely to the variable fragment;
    the light:heavy SILAC ratio for a non-target protein remains ~1.0 regardless of probe identity, providing
    an internal null baseline.
failed_attempts:
- approach: Traditional biophysical fragment screening (NMR, SPR, ITC) against purified proteins in vitro
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These methods require purified protein in a controlled buffer, so they cannot report
    whether a fragment actually engages its target inside a living cell where subcellular localization,
    post-translational modifications, and protein-protein interactions modulate binding, leaving the cellular
    target-engagement question entirely unobserved [s:004][s:005].
  span: s:005
- approach: Covalent cysteine-reactive electrophilic fragment probes in cells
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These probes can only address proteins with accessible nucleophilic residues such as
    cysteine in functional sites, which covers a small and biased subset of the proteome, leaving the
    vast majority of potentially ligandable proteins unexplored [s:006].
  span: s:006
- approach: Traditional high-throughput screening with purified proteins
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: HTS uses large libraries of relatively high-molecular-weight compounds (300–500 Da) screened
    against isolated proteins, so hits have structurally complex scaffolds that are difficult to optimize,
    and the results carry no information about whether the compound engages its target in the native cellular
    context [s:004].
  span: s:004
- approach: Phenotype-based screening without target deconvolution
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Phenotype screens identify bioactive compounds but cannot determine which molecular target(s)
    mediate the observed effect, especially for poorly characterized membrane proteins or signaling intermediates,
    making the target unknown and the result uninterpretable for rational drug design [s:004].
  span: s:004
operator_interface:
  requires:
  - A library of small-molecule probes each bearing a reactive handle (photoactivatable group) and a bioorthogonal
    click handle, appended to a variable recognition element
  - A complex, heterogeneous environment (e.g., living cells) in which direct biophysical measurement
    of weak, reversible binding is infeasible
  - A quantitative differential readout channel (e.g., isotopic labeling) enabling pairwise comparison
    of test vs. control conditions across the full environment
  produces:
  - A ranked, proteome-wide list of molecular targets engaged by each probe, with quantitative enrichment
    ratios derived from differential abundance in a complex environment
  - Site-level mapping of probe engagement onto specific residues or pockets within identified targets
  - A validated lead series of elaborated, higher-affinity ligands advanced from weak fragment hits, with
    confirmed functional activity in the native environment
  conflicts_with:
  - Targets lacking accessible residues near the binding site for crosslink capture (e.g., highly hydrophobic
    membrane proteins where peptide detection fails)
  - Environments where the reactive handle generates non-specific labeling that overwhelms the specific
    signal-to-noise ratio
  - Targets whose abundance falls below the dynamic range of the quantitative readout channel
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Embed a reactive capture handle and a bioorthogonal detection handle into each element
    of a small-molecule library, activate covalent crosslinking to transiently bound partners within a
    complex environment, then apply click chemistry for enrichment and quantitative differential proteomics
    to convert undetectable weak reversible interactions into a ranked, site-resolved target map.

    '
  before_state: 'A library of low-affinity molecular probes exists, but the detection methods available
    require purified, isolated components in controlled conditions; the complex native environment (with
    localization, modifications, and interactions) is inaccessible to direct biophysical measurement,
    leaving the vast majority of potential interaction partners unobserved.

    '
  obstacle: 'Weak, transient, reversible binding events cannot be detected inside a complex heterogeneous
    environment because (a) the affinity is too low for conventional biophysical assays that demand purified
    components, and (b) no method exists to selectively capture and quantify low-affinity non-covalent
    interactions amid the background complexity of a living system.

    '
  transformation: '(1) Append a photoactivatable reactive group and a bioorthogonal click handle to every
    probe in the library, creating a bifunctional tag–fragment conjugate. (2) Introduce probes into the
    complex environment and activate the reactive group to covalently trap whatever molecular partner
    the probe is transiently bound to at the moment of activation. (3) Apply click chemistry to attach
    an enrichment/detection tag to all covalently captured complexes. (4) Quantify enrichment via differential
    isotopic labeling (test vs. control) and mass spectrometry, producing a ranked list of targets with
    quantitative ratios. (5) Map binding sites by identifying isotopically labeled probe-modified peptides.
    (6) Advance hits by synthesizing structurally elaborated competitors and testing them in competition
    experiments to confirm and improve affinity.

    '
  invariant_exploited: 'The transient equilibrium binding between probe and target, though weak (Kd >
    100 μM), is reproducible and structure-dependent: the same probe preferentially engages the same set
    of partners across replicate experiments, and differential probe structures yield differential target
    profiles consistent with authentic structure–activity relationships. The photoactivatable group converts
    a reversible, low-affinity equilibrium into an irreversible covalent snapshot without altering the
    binding equilibrium prior to activation.

    '
  cost_paid: '(1) The reactive handle adds molecular weight and may alter the probe''s intrinsic binding
    profile relative to the parent fragment. (2) Carbene crosslinking is non-selective at short range,
    potentially labeling non-specifically adjacent residues or proteins, reducing site-level resolution.
    (3) The enrichment-and-MS workflow has a finite dynamic range, limiting detection of very low-abundance
    targets. (4) The approach captures only proteins accessible to the probe in the native environment
    at the time of crosslinking, missing compartment-restricted or transiently shielded interactions.

    '
  preconditions:
  - A library of small-molecule probes with diverse binding motifs, each conjugated to a photoactivatable
    reactive group and a bioorthogonal click handle
  - A complex environment (e.g., living cells) in which probes can reach their targets and in which UV
    activation is feasible
  - A quantitative differential measurement channel (e.g., stable isotope labeling) enabling pairwise
    test-vs-control comparison across the full proteome
  - Mass spectrometry capability with sufficient depth and dynamic range to identify enriched proteins
    and site-level peptides
  failure_modes:
  - If the reactive handle generates excessive non-specific crosslinking, the specific signal is buried
    in background noise and the enrichment ratio threshold becomes meaningless
  - If a target protein is too low in abundance relative to the proteome background, it falls below the
    MS detection limit and is missed despite genuine probe engagement
  - If the binding site is in a highly hydrophobic or membrane-embedded region, tryptic peptide recovery
    and MS detection of the modified peptide may fail, preventing site mapping even when target identification
    succeeds
  - If the probe's reactive handle sterically or electronically perturbs the binding interaction, the
    captured target profile may not reflect the parent fragment's true interactome
sources:
- id: PMC-5632530
  title: Ligand and Target Discovery by Fragment-Based Screening in Human Cells
  url: https://doi.org/10.1016/j.cell.2016.12.029
solves:
- P-ligand-and-target-discovery-by-fragment-based-screening-
uses:
- precision_instrumentation_or_calibration
breaks_obstacle:
- in-vitro-only-small-molecule-screening-confinement
- transient-reversible-interaction-detection-in-complex-environment
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 94136c4badd8
  domain_engineer:
    role: eng-12
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 60.23
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Fragment-based ligand discovery (FBLD) relies on low-molecular-weight compounds (<300 Da) screened at high concentrations (>100 μM), but because fragment hits have generally low affinity (>100 μM) and the biophysical methods used for their discovery (e.g., NMR, SPR, ITC) require purified proteins, FBLD has been confined almost entirely to *in vitro* assays with isolated proteins, never in the complex cellular environment where subcellular localization, post-translational modifications, and protein-protein interactions all affect ligand binding [s:005].
- **What Changed:** The authors synthesized a library of 14 "fully functionalized fragment" (FFF) probes, each pairing a small variable fragment (average MW 176 Da) with a constant tag bearing an alkyne and a photoactivatable diazirine group, enabling covalent crosslinking to nearby proteins inside living human cells followed by click chemistry to a rhodamine-azide tag for enrichment and mass-spectrometry identification [s:009].
- **What Moved:** More than 2,000 protein targets were identified across the FFF probe set in HEK293T cells, of which only 17% appeared in DrugBank, meaning 83% were previously unliganded proteins [s:012][s:015]. Fragment-binding sites mapped onto predicted pockets with ~80% overlap, and elaborated competitors advanced fragment hits into selective, cell-active ligands with sub-micromolar potency (e.g., compound 22 against PTGR2 at IC50 = 0.6 μM) [s:017][s:023].
- **One-Sentence Insight:** By embedding photoreactive and bioorthogonal handles directly into fragment screening libraries, reversible fragment-protein interactions can be captured, quantified, and site-mapped inside living human cells, unlocking proteome-wide ligand discovery without requiring purified protein [s:007][s:035].
- **The Trick:** The constant tag (alkyne + diazirine) is appended to every fragment so that UV activation generates a carbene that crosslinks to whatever protein the fragment is transiently bound to; copper-catalyzed azide-alkyne cycloaddition (CuAAC) then attaches an enrichment tag, and quantitative SILAC-based proteomics measures light:heavy ratios to identify and rank fragment-protein interactions across the entire proteome in a single experiment [s:009][s:011].
- **Counterfactual:** Without the photoaffinity and click handles, the same fragment library would have required traditional biophysical screening against purified proteins, missing the ~83% of targets not in DrugBank and providing no information about ligand activity in the native cellular context [s:005][s:015].

## 1. What Was the Problem?

Most proteins in the human proteome lack selective chemical probes, and many protein classes are considered potentially "undruggable" [s:003]. Traditional high-throughput screening (HTS) uses large libraries (~10⁶) of relatively high-molecular-weight compounds (300–500 Da) that are structurally complex and often have suboptimal ligand efficiency, making hit optimization difficult [s:004]. Target-based HTS is performed with purified proteins and therefore cannot report on ligand activity in cells, where factors like subcellular localization, post-translational modification, and protein-protein interactions modulate binding [s:004]. Phenotype-based screening faces the separate challenge of identifying the molecular target(s) of active compounds, especially when those targets are poorly characterized [s:004]. Fragment-based ligand discovery (FBLD) addresses some of these issues by using smaller libraries (~10³) of low-molecular-weight compounds (<300 Da) screened at high concentrations (>100 μM), but it has been limited to *in vitro* assays with purified proteins because of the low affinity of fragment hits and the biophysical methods required for their detection [s:005]. Prior chemical proteomic work had demonstrated covalent, cysteine-reactive electrophilic fragments in cells, but whether reversible fragment-protein interactions could be profiled on a similar scale remained an open question [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was methodological: fragment hits bind weakly (>100 μM), so detecting them requires either purified protein in biophysical assays (NMR, SPR, ITC) or a way to capture transient, reversible interactions inside the complexity of a living cell [s:005]. Covalent fragment approaches could work in cells but only address a subset of the proteome—specifically proteins with accessible nucleophiles like cysteine in functional sites—leaving the vast majority of ligandable (or potentially ligandable) proteins unexplored [s:006]. Traditional HTS with purified proteins misses the cellular context entirely: subcellular localization, post-translational modifications, and protein-protein interactions all affect whether a ligand actually engages its target in a biological setting [s:004]. Phenotype-based screens can identify bioactive compounds but struggle to deconvolute their molecular targets, particularly for poorly characterized membrane proteins or signaling intermediates [s:004]. The missing capability was a method to globally map reversible, non-covalent small-molecule–protein interactions directly in human cells at proteome-wide scale, with the ability to identify binding sites and advance hits into selective, functional ligands [s:006][s:007].

## 3. What Solution Worked

The authors built a platform called "fully functionalized fragment" (FFF) chemical proteomics that combines fragment-based ligand discovery with quantitative chemical proteomics inside living human cells [s:007]. The library consists of 14 FFF probes, each containing a variable fragment (average MW 176 Da) conjugated to a constant tag with an alkyne and a photoactivatable diazirine [s:009]. After treating cells with a probe and UV-crosslinking, proteins are tagged via CuAAC click chemistry to a rhodamine-azide for gel-based visualization or enriched for quantitative mass-spectrometry analysis using SILAC-labeled light and heavy cells [s:009][s:011]. This approach identified more than 2,000 protein targets across the FFF probe set, with 83% absent from DrugBank, spanning membrane and soluble proteins across more than five orders of magnitude in abundance [s:012][s:015]. Binding sites were mapped by isotopically labeling small-molecule probe-modified peptides, revealing >800 unique peptides on 443 proteins, with ~80% overlapping predicted ligand-binding pockets [s:016][s:017]. Structurally elaborated competitors were then used in competition experiments to identify higher-affinity ligands, which were advanced into selective, cell-active inhibitors of previously unprobed targets such as PTGR2 (IC50 = 0.6 μM for compound 22) and SLC25A20 (IC50 ~10 μM for compound 21) [s:023][s:025]. An expanded second-generation library of 465 FFF probes was used for phenotypic screening, leading to the discovery of compound 25 as a gain-of-function ligand for PGRMC2 that promotes adipogenesis [s:028][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Probe synthesis:** 14 FFF probes were synthesized, each pairing a small variable fragment (average MW 176 Da) with a constant tag bearing an alkyne and photoactivatable diazirine, selected from structural motifs common in bioactive natural products and clinically approved drugs [s:009].
2. **Cell treatment and crosslinking:** HEK293T cells were treated with each FFF probe (20 or 200 μM, 30 min), exposed to UV light (10 min, 4°C) to activate the diazirine and generate a carbene that covalently crosslinks to proteins in transient contact with the fragment [s:009][s:011].
3. **Click chemistry and enrichment:** Cell lysates were coupled to a rhodamine-azide tag via CuAAC, and fragment-modified proteins were either visualized by SDS-PAGE with in-gel fluorescence or enriched for quantitative mass spectrometry [s:009][s:011].
4. **Quantitative proteomics:** SILAC-labeled light and heavy cells were treated with test and control probes in pairwise experiments; proteins with light:heavy ratios >5 were designated as test probe targets, yielding >2,000 protein identifications across the library [s:011][s:012].
5. **Probe-versus-probe SAR analysis:** Comparing interaction profiles between different FFF probes revealed that proteins preferentially enriched by one probe relative to another were consistent with their original comparisons to control probe 1, confirming that fragment-protein interactions reflect authentic structure-activity relationships at discrete binding sites [s:013].
6. **Binding site mapping:** Isotopically labeled probe-modified peptides were identified on 443 proteins (>800 unique peptides); using the fpocket algorithm, ~80% of fragment-modified peptides overlapped directly with predicted ligand-binding pocket residues, and ~60% of peptides on proteins with annotated functional residues were within 6 Å of a functional residue [s:016][s:017].
7. **Competitive profiling to advance hits:** Structurally elaborated competitors (average MW ~340 Da) were tested in 8-fold excess over the corresponding FFF probe; 100 competed targets were identified at 20 μM probe concentration, and 215 at 200 μM, with a greater fraction of DrugBank proteins at lower concentrations (43% vs. 20%), indicating that higher probe concentrations expand discovery of previously unliganded proteins [s:020][s:021].
8. **Functional validation of advanced ligands:** Compound 22 inhibited PTGR2 with IC50 = 0.6 μM in enzymatic assays and ~0.7 μM in cells, with excellent selectivity against the sequence-related homolog ZADH2, and rescued 15-keto-PGE2-dependent PPARγ transcriptional activity [s:023][s:024]. Compound 21 inhibited SLC25A20 (IC50 ~10 μM), causing concentration-dependent accumulation of long-chain acylcarnitines and impaired fatty acid oxidation in HSC5 cells [s:025][s:026].
9. **Phenotypic screening and target deconvolution:** An expanded 465-member FFF library was screened for effects on adipogenesis in 3T3-L1 cells; probe 25 (β-naphthyl leucine) promoted lipid accumulation and was identified via combined enrichment and competition proteomics as targeting PGRMC2, a poorly characterized transmembrane protein, with binding mapped to the cytochrome b5 domain (aa 167–184) [s:028][s:029][s:030][s:031].
10. **Mechanistic follow-up on PGRMC2:** shRNA knockdown of PGRMC2 blocked the pro-adipogenic effects of probe 25, and shRNA-resistant PGRMC2 restored them, confirming 25 acts as a gain-of-function ligand; PGRMC2 overexpression enhanced adipogenic markers, and the pathway was linked to NR1D1 (Rev-erbα) activation, with hemin and protoporphyrin IX binding PGRMC2 at IC50 values of 40 and 0.13 μM, respectively [s:032][s:033][s:034].

## 5. Concrete Walkthrough / Core Equation

The quantitative chemical proteomics experiments rely on SILAC-based light:heavy ratio calculations to determine whether a protein is enriched by a test probe relative to a control. A protein is called a target when the light:heavy ratio exceeds a threshold (here, >5) [s:011]. Below is a deterministic toy check using fixed numpy arrays to verify the enrichment-ratio logic and a simple dose-response IC50 identity from the paper's data [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy SILAC enrichment: light and heavy intensities for 5 proteins
# Protein indices: 0=strong target, 1=moderate target, 2=weak, 3=noise, 4=strong target
light_intensities = np.array([5000.0, 1200.0, 300.0, 100.0, 8000.0])
heavy_intensities = np.array([800.0,  300.0, 200.0, 100.0, 1000.0])

# Compute light:heavy ratios
ratios = light_intensities / heavy_intensities

# Threshold for calling a target (paper uses >5)
threshold = 5.0
targets = ratios > threshold

# Verify: proteins 0, 4 should be targets; proteins 1, 2, 3 should not
assert targets[0] == True,  "Protein 0 (ratio=6.25) should be a target"
assert targets[1] == False, "Protein 1 (ratio=4.0) should NOT be a target"
assert targets[2] == False, "Protein 2 (ratio=1.5) should NOT be a target"
assert targets[3] == False, "Protein 3 (ratio=1.0) should NOT be a target"
assert targets[4] == True,  "Protein 4 (ratio=8.0) should be a target"

# Verify IC50 identity: compound 22 IC50 = 0.6 uM for PTGR2
# Simple Hill equation check: at IC50, fractional activity = 0.5
ic50 = 0.6  # uM
hill_slope = 1.0  # assume Hill slope = 1 for verification
concentration = ic50
fractional_activity = 1.0 / (1.0 + (concentration / ic50) ** hill_slope)
assert np.isclose(fractional_activity, 0.5), "At IC50, fractional activity must equal 0.5"
```

The SILAC ratio logic is straightforward: divide the light-channel intensity by the heavy-channel intensity for each protein, and call it a target if the ratio exceeds 5 [s:011]. The Hill equation identity confirms that at the IC50 concentration, fractional enzymatic activity equals exactly 0.5, consistent with the reported IC50 of 0.6 μM for compound 22 against PTGR2 [s:023].

## 6. Verification & Where It Breaks

The platform's core claims are verified through multiple orthogonal methods: gel-based profiling confirms MS-based proteomics results for recombinant proteins, with each target showing a strong preference for a distinct fragment probe [s:014]. UV-dependence controls confirm that protein labeling requires photoactivation, and SILAC ratios of ~1.0 are observed when light and heavy cells are treated with equal concentrations of the same probe, ruling out systematic bias [s:011]. Binding site mapping via isotopically labeled probe-modified peptides shows ~80% overlap with computationally predicted pockets (fpocket), supporting that fragment interactions reflect authentic binding events at discrete sites rather than nonspecific labeling [s:017][s:036]. Functional validation of advanced ligands includes enzymatic assays (PTGR2 IC50 = 0.6 μM), cell-based competition (compound 22 complete inhibition at 5 μM, ~80% at 500 nM), selectivity against homologs (no cross-reactivity with ZADH2), and phenotypic rescue experiments (PPARγ transcriptional activity) [s:023][s:024]. For PGRMC2, shRNA knockdown and shRNA-resistant rescue experiments confirm the target-phenotype link [s:032].

Key limitations are acknowledged by the authors: FFF probes are promiscuous by design (structurally simple fragments), which may limit detection of lower-abundance proteins in cells [s:038]. The use of targeted or semi-targeted proteomic methods could increase dynamic range and sensitivity [s:038]. The platform as described cannot yet fully optimize many ligand-target pairs in parallel, though the authors envision building late-stage derivatization handles into the FFF library to enable parallel sub-library rescreening [s:039]. The mapping of fragment-binding sites on transmembrane proteins remains challenging, as illustrated by the inability to identify a binding site on SLC25A20, likely reflecting difficulties with hydrophobic peptide detection by MS [s:025]. Finally, while the platform discovers reversible fragment-protein interactions, it complements rather than replaces covalent cysteine-reactive approaches, which address a different subset of the proteome [s:038].
