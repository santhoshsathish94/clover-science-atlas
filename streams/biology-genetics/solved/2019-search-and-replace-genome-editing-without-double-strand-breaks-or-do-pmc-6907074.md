---
schema_version: '2.1'
id: PMC-6907074
kind: solved_problem
title: Search-and-replace genome editing without double-strand breaks or donor DNA
year: 2019
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 16dceeeab24c3c450bd0a444e59c81390b524087be7f8b62c95397b35a3889be
one_sentence_insight: Prime editing fuses a reverse transcriptase to a Cas9 nickase and uses a guide RNA
  that both targets the genome and encodes the edit, enabling all base-to-base conversions, insertions,
  and deletions without double-strand breaks.
the_trick: A catalytically dead or nickase Cas9 is fused to an engineered reverse transcriptase and programmed
  with a prime editing guide RNA (pegRNA) whose 3' extension carries an RT template encoding the desired
  edit alongside a primer binding site. The nickase exposes a 3'-hydroxyl on the target strand that primes
  reverse transcription directly from the pegRNA template, copying new genetic information into the genome
  without requiring a double-strand break or an exogenous donor DNA molecule.
counterfactual: Without the pegRNA's 3' RT template extension, the nicked 3'-hydroxyl would have no template
  to prime reverse transcription, leaving the nick unrepaired or resolved by error-prone pathways. Without
  the reverse transcriptase fused to Cas9, no DNA synthesis from an RNA template could occur at the target
  site, reverting to the pre-existing limitation of transition-only base editing or indel-generating nucleases.
enabling_conditions:
- Catalytically impaired Cas9 (nickase H840A) that nicks only one strand, avoiding double-strand breaks
  and the associated indel and translocation landscape
- Engineered reverse transcriptase (pentamutant M-MLV RT with D200N+L603W+T330P+T306K+W313F) with increased
  thermostability, processivity, and DNA:RNA substrate affinity while lacking RNaseH activity
- pegRNA architecture combining a spacer for target recognition, a primer binding site (8–15 nt), and
  an RT template (7–22 nt) encoding the desired edit in a single RNA molecule
- Cellular structure-specific endonuclease machinery (e.g., FEN1) that preferentially excises 5' flaps,
  biasing repair toward incorporation of the edited 3' flap
- PE3 strategy of nicking the non-edited strand with a second sgRNA to direct DNA repair toward using
  the edited strand as a template, boosting efficiency 1.5- to 4.2-fold
problem_structure:
  objects: Genomic DNA double helix at a specified locus, a Cas9-nickase–reverse transcriptase fusion
    protein, and a prime editing guide RNA (pegRNA) encoding both target complementarity and the desired
    sequence edit in its 3' extension.
  unknown: The precise nucleotide-level sequence of the edited genomic locus after repair, specifically
    whether the desired insertion, deletion, or base substitution has been installed with minimal bystander
    or indel byproducts.
  constraints: No double-strand breaks are permitted at the target site. No exogenous donor DNA template
    is available. The edit must be encoded entirely within the pegRNA's RT template. The PAM sequence
    must be positioned approximately 15±2 nucleotides from the target nucleotide. The primer binding site
    must be complementary to the nicked strand to initiate reverse transcription.
  objective: Maximize the fraction of target alleles carrying the precise desired edit while minimizing
    indel byproducts, bystander edits, scaffold insertions, and off-target editing across all 12 possible
    base-to-base conversions, targeted insertions, and targeted deletions.
  regime: Mammalian somatic cells including rapidly dividing lines (HEK293T) and primary post-mitotic
    cells (mouse cortical neurons); editing outcomes are stochastic per-cell events measured as population-level
    fractions of edited, indel, and unedited products.
  invariants: The pegRNA spacer sequence determines target site specificity. The RT template sequence
    determines the edit identity. The 5'-to-3' flap resolution by structure-specific endonucleases biases
    incorporation toward the edited strand. The PAM-proximal nick position relative to the edit site is
    fixed by pegRNA design.
failed_attempts:
- approach: Homology-directed repair (HDR) stimulated by CRISPR-Cas9 double-strand breaks with exogenous
    donor DNA templates
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: HDR relies on exogenous donor DNA repair templates, typically generates an excess of
    indels at the break site, and is inefficient in many therapeutically relevant cell types, making it
    unreliable for installing precise edits across diverse tissues.
  span: s:003
- approach: Base editing (CBE and ABE) using deaminase enzymes fused to Cas9 nickase
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Base editing is limited to the four transition mutations (C→T, G→A, A→G, T→C) and cannot
    perform the eight transversion mutations, targeted insertions, or targeted deletions, leaving the
    majority of pathogenic alleles uncorrectable.
  span: s:004
- approach: Base editing with bystander edit constraints
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The presence of multiple cytidine or adenine bases within the base editing activity window
    causes unwanted bystander edits, and the absence of a suitably positioned PAM (~15±2 nt from the target
    nucleotide) can make the target inaccessible, limiting applicability.
  span: s:029
- approach: CRISPR-Cas9 nuclease generating double-strand breaks for gene disruption
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Double-strand breaks induce complex mixtures of insertions and deletions, chromosomal
    translocations, and p53 activation, producing unpredictable and often destructive outcomes rather
    than precise edits.
  span: s:003
operator_interface:
  requires:
  - A programmable guide RNA scaffold capable of sequence-specific hybridization to a target locus
  - A nickase-capable DNA-binding domain fused to a reverse transcriptase enzyme
  - A guide RNA with a 3' extension encoding both a primer-binding site and a template carrying the desired
    edit
  - Access to the cell's endogenous flap-processing and mismatch-repair machinery for heteroduplex resolution
  produces:
  - Site-specific installation of arbitrary base substitutions (all 12 types), small insertions, small
    deletions, or combinations thereof at a programmable genomic locus
  - A heteroduplex intermediate with one edited strand and one unedited strand, resolvable to a homozygous
    edit by second-strand nicking or endogenous repair
  - Editing-to-indel ratios exceeding 4:1 without double-strand breaks or exogenous donor templates
  conflicts_with:
  - Target loci lacking a suitable PAM within the required spacing window (~15 ± 2 nt of the target nucleotide)
  - Edit types requiring large insertions (>~50 nt) beyond the practical RT template length
  - Cell types with deficient mismatch repair or flap-processing machinery, which prevent heteroduplex
    resolution
  - Targets where bystander bases within the RT template editing window would be co-edited undesirably
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A programmable guide molecule simultaneously specifies a target locus and encodes a
    desired modification in its own 3'' extension; a fused catalytic domain nicks one strand to expose
    a reactive terminus that primes local synthesis from the guide''s embedded template, copying new information
    directly into the target without a double-strand break or external template.

    '
  before_state: 'A target locus in a duplex polymer with a known sequence, flanked by a recognition motif,
    and a guide molecule whose spacer region is complementary to one strand at the target site but whose
    3'' extension carries a template encoding a sequence change not yet present in the target.

    '
  obstacle: 'Prior precise-editing methods require either a double-strand break (triggering error-prone
    repair pathways that produce heterogeneous byproducts) or an exogenous donor template (inefficient
    in many contexts). Existing template-free methods are restricted to a subset of possible substitutions
    and cannot perform transversions, insertions, or deletions.

    '
  transformation: 'Fuse a catalytically impaired nickase to a reverse transcriptase; program a guide RNA
    with a 3'' extension containing a primer-binding site and an RT template encoding the desired edit;
    nick the target strand to expose a 3''-hydroxyl; prime reverse transcription from the guide''s template
    to synthesize a 3'' flap carrying the edit; exploit structure-specific endonuclease preference for
    5''-flap excision to bias incorporation of the edited strand; optionally nick the complementary strand
    to bias repair toward the edited strand as template.

    '
  invariant_exploited: 'The cell''s endogenous structure-specific flap-processing machinery preferentially
    excises 5'' flaps over 3'' flaps, creating a directional bias that channels repair toward the edited
    strand; additionally, the 3''-hydroxyl generated by nicking is a natural primer terminus for reverse
    transcriptase, exploiting an existing biochemical compatibility without requiring new enzymatic machinery.

    '
  cost_paid: 'A second nick of the non-edited strand (PE3) increases the risk of stochastic double-strand
    breaks when both nicks occur in close proximity, though at lower frequency than nuclease-induced DSBs;
    scaffold sequence insertion contributes ~1.7% unintended insertions; editing efficiency varies substantially
    across cell types (lower in post-mitotic cells); the RT template length is practically limited to
    ~80 nt, constraining maximum edit size.

    '
  preconditions:
  - A PAM recognition motif must be present at the correct spacing (~15 ± 2 nt) relative to the target
    nucleotide to enable nickase positioning
  - The guide RNA spacer must achieve sufficient hybridization specificity to the target locus to minimize
    off-target nicking
  - The reverse transcriptase must retain catalytic activity in the target cellular environment (temperature,
    cofactor availability)
  - The cell must possess functional flap endonuclease and mismatch repair machinery to resolve the heteroduplex
    intermediate
  failure_modes:
  - Absence of a suitably positioned PAM prevents nickase engagement and thus primes no reverse transcription
  - Multiple bystander bases within the RT template editing window are co-edited, producing unintended
    secondary mutations
  - In cell types with low expression of flap-processing or mismatch-repair factors, the heteroduplex
    is resolved in favor of the unedited strand, reducing net editing efficiency
  - Large desired edits exceeding the practical RT template length cannot be fully encoded in the guide's
    3' extension
  - Both strands nicked simultaneously (PE3 stochastic DSB) can trigger error-prone repair, producing
    indels despite the DSB-free design intent
sources:
- id: PMC-6907074
  title: Search-and-replace genome editing without double-strand breaks or donor DNA
  url: https://doi.org/10.1038/s41586-019-1711-4
solves:
- P-search-and-replace-genome-editing-without-double-strand-
uses:
- rna-programmable-target-recognition
breaks_obstacle:
- dsb-dependent-precision-editing-bottleneck
depends_on:
- id: PMC-3795411
  span: s:003
  reason: CRISPR-Cas9 DSB-based editing is the prior method whose indel byproducts, translocations, and
    p53 activation motivate the DSB-free prime editing approach.
- id: PMC-3712628
  span: s:004
  reason: Cas9-based base editing (transition mutations only) is the closest prior precise-editing method;
    prime editing extends its programmable targeting to all 12 base substitutions plus indels without
    DSBs.
combines_with: []
provenance:
  memory_snapshot_sha: 72adba7359ff
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 59.44
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Prime editing is a "search-and-replace" genome editing technology that mediates targeted insertions, deletions, all 12 possible base-to-base conversions, and combinations thereof in human cells without requiring double-strand breaks or donor DNA templates [s:005].
- **The Trick:** A catalytically impaired Cas9 nickase is fused to an engineered reverse transcriptase and programmed with a prime editing guide RNA (pegRNA) that both specifies the target site and encodes the desired edit in a 3' RT template extension, enabling direct copying of new genetic information into the target genomic locus [s:002][s:005].
- **Counterfactual:** Without the pegRNA's 3' extension encoding the edit, the nicked DNA 3'-hydroxyl would have no template to prime reverse transcription, and without the engineered RT fused to Cas9, no DNA synthesis from the pegRNA template would occur at the target site [s:006][s:008].

## 1. What Was the Problem?
The majority of the >75,000 known human genetic variants associated with diseases remain difficult to correct or install in most therapeutically relevant cell types [s:003]. Programmable nucleases such as CRISPR-Cas9 make double-strand DNA breaks (DSBs) that can disrupt genes by inducing mixtures of insertions and deletions (indels) at target sites, and DSBs are associated with undesired outcomes including complex mixtures of products, translocations, and p53 activation [s:003]. The vast majority of pathogenic alleles arise from specific insertions, deletions, or base substitutions that require more precise editing technologies to correct [s:003]. Base editing can efficiently install the four transition mutations (C→T, G→A, A→G, and T→C) but cannot perform the eight transversion mutations (C→A, C→G, G→C, G→T, A→C, A→T, T→A, and T→G), such as the T•A-to-A•T mutation needed to directly correct the most common cause of sickle cell disease (HBB E6V) [s:004]. No DSB-free method had been reported to perform targeted deletions, such as the removal of the 4-base duplication that causes Tay-Sachs disease (HEXA 1278+TATC), or targeted insertions, such as the 3-base insertion required to directly correct the most common cause of cystic fibrosis (CFTR ΔF508) [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Homology-directed repair (HDR) stimulated by DSBs has been widely used to install precise DNA changes, but HDR relies on exogenous donor DNA repair templates, typically generates an excess of indels, and is inefficient in many cell types [s:003]. Base editing is limited to transition mutations only and cannot perform transversions, insertions, or deletions [s:004]. The application of base editing can also be limited by unwanted bystander edits from the presence of multiple cytidine or adenine bases within the base editing activity window, or by the absence of a PAM positioned ~15±2 nt from the target nucleotide [s:029]. Targeted transversions, insertions, and deletions collectively account for most known pathogenic alleles, yet they were difficult to install or correct efficiently and without excess byproducts in most cell types [s:004]. The fundamental bottleneck was the lack of any method that could write arbitrary new genetic information directly into a specified DNA site without DSBs or donor DNA templates [s:003][s:004].

## 3. What Solution Worked
Prime editing uses a reverse transcriptase (RT) fused to an RNA-programmable nickase and a prime editing guide RNA (pegRNA) to directly copy genetic information from an extension on the pegRNA into the target genomic locus [s:005]. PE1 was constructed by fusing wild-type M-MLV RT to the C-terminus of Cas9 H840A nickase [s:012]. PE2 incorporates a pentamutant RT (D200N+L603W+T330P+T306K+W313F) that improved editing efficiency 1.6- to 5.1-fold over PE1 [s:015][s:016]. PE3 adds a second sgRNA to nick the non-edited strand, increasing editing efficiency by 1.5- to 4.2-fold compared to PE2, to as high as 55% [s:021]. PE3b uses an sgRNA with spacers that match the edited strand but not the original allele, resulting in 13-fold lower average indels (0.74%) compared to PE3 without any evident decrease in editing efficiency [s:022]. The system performed >175 edits in human cells including targeted insertions, deletions, and all 12 types of point mutations without requiring double-strand breaks or donor DNA templates [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The pegRNA is designed with a spacer sequence that hybridizes to the target DNA site, a primer binding site (PBS) of 5–6 nucleotides (extended to 8–15 nt for genome editing), and an RT template of 7–22 nt containing the desired edit [s:008][s:012].
2. The Cas9 nickase domain nicks the PAM-containing strand, exposing a 3'-hydroxyl group that primes reverse transcription of the pegRNA's 3' RT template extension directly into the target site [s:006][s:009].
3. Reverse transcription from the 3'-extended pegRNA produces a 3' flap containing the edited sequence copied from the pegRNA template, while a 5' flap contains the unedited DNA sequence [s:007].
4. Structure-specific endonucleases such as FEN1 preferentially excise 5' flaps, and 3' flap ligation drives incorporation of the edited DNA strand, creating heteroduplex DNA containing one edited strand and one unedited strand [s:007].
5. DNA repair resolves the heteroduplex by copying the information in the edited strand to the complementary strand, permanently installing the edit [s:007].
6. PE3 nicking the non-edited strand directs DNA repair to use the edited strand as a template, increasing editing efficiency by 1.5- to 4.2-fold compared to PE2 [s:021].
7. The pentamutant RT in PE2 (D200N+L603W+T330P+T306K+W313F) increases thermostability, processivity, and DNA:RNA substrate affinity while inactivating RNaseH activity, yielding 1.6- to 5.1-fold improvement over PE1 [s:014][s:015][s:016].

## 5. Concrete Walkthrough / Core Equation
Consider a concrete toy example of prime editing at a genomic site where a single transversion edit is installed. We model the editing outcome as a partition of total products into three categories: desired prime-edited products, indels (undesired), and unedited products. From the paper, PE3 at the HEK3 locus achieved all 24 single-nucleotide substitutions with editing efficiencies averaging 33±7.9% and 7.5±1.8% average indels [s:024]. We verify that the three outcome fractions sum to 1.0 using the mean values, and confirm the editing-to-indel ratio. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Mean editing efficiency and indel rate from PE3 at HEK3 (24 edits) [s:024]
editing_eff = 0.33
indel_rate = 0.075

# Unedited fraction = 1 - editing - indels
unedited = 1.0 - editing_eff - indel_rate

# Verify all fractions are positive and sum to 1.0
assert unedited > 0, "Unedited fraction must be positive"
assert abs(editing_eff + indel_rate + unedited - 1.0) < 1e-10, "Fractions must sum to 1"

# Verify editing-to-indel ratio (should be > 1 for productive editing)
ratio = editing_eff / indel_rate
assert ratio > 1.0, "Editing should exceed indels"

# Verify ratio matches expected ~4.4x (33/7.5)
assert abs(ratio - 4.4) < 0.01, f"Ratio should be ~4.4, got {ratio}"

# Verify HBB E6V correction with PAM-modifying silent mutation: 58% correction, 1.4% indels [s:038]
hbb_correction = 0.58
hbb_indels = 0.014
hbb_unedited = 1.0 - hbb_correction - hbb_indels
assert hbb_unedited > 0, "HBB unedited fraction must be positive"
assert abs(hbb_correction / hbb_indels - 41.43) < 0.1, "HBB ratio check"

print("All assertions passed.")
```

## 6. Verification & Where It Breaks
Prime editing was validated across >175 edits in human cells including all 12 types of point mutations, targeted insertions, deletions, and combinations thereof [s:002]. The 156 distinct edits tested established the versatility, precision, and targeting flexibility of PE3 systems, with combination edits averaging 55% editing with 6.4% indels [s:028]. Off-target editing was dramatically reduced: PE3 or PE2 with 16 pegRNAs targeting four genomic loci resulted in detectable off-target editing at only 3/16 off-target sites, with only 1/16 showing off-target editing efficiency ≥1% [s:035]. Average off-target prime editing for pegRNAs targeting HEK3 was <0.1% at the top four known Cas9 off-target sites [s:035]. Scaffold sequence insertion contributed 1.7±1.5% average total insertion of any number of pegRNA scaffold nucleotides across 66 PE3 editing experiments [s:036]. In primary post-mitotic mouse cortical neurons, PE3 achieved 7.1% average prime editing of DNMT1 with 0.58% average indels, while Cas9 nuclease in the same system resulted in 31% average indels [s:042]. Editing efficiencies vary by cell type and are generally less efficient than in HEK293T cells, though editing-to-indel ratios remained favorable in all tested human cell lines [s:041].
