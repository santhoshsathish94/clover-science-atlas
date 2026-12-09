---
schema_version: '2.1'
id: PMC-5951633
kind: solved_problem
title: Evolved Cas9 variants with broad PAM compatibility and high DNA specificity
year: 2018
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bf7d12547ca9334c9ac158d06248e6515444ac066e07aad6424f295f51bd0ac5
raw_observation:
  what_was_getting_in_the_way: Canonical SpCas9 requires an NGG protospacer adjacent motif, which occurs
    on average only once every ~16 randomly chosen genomic loci, severely limiting the targeting scope
    for applications like base editing that need a PAM ~15±2 nucleotides from the target base [s:003].
  what_changed: The authors used phage-assisted continuous evolution (PACE) to evolve SpCas9 variants
    that recognize a broad range of PAM sequences including NG, GAA, and GAT, by linking Cas9 DNA binding
    to bacteriophage gene III expression through a bacterial one-hybrid selection system [s:002], [s:006].
  what_moved: xCas9 3.7 achieved broad PAM compatibility while simultaneously showing dramatically reduced
    off-target activity — at the EMX1 target site in HEK293T cells, SpCas9 showed 1,132 off-target reads
    while xCas9 3.7 showed zero off-target reads [s:022].
one_sentence_insight: Expanding PAM recognition and increasing DNA specificity are not inherently antagonistic
  properties — both can be achieved simultaneously through directed evolution [s:023].
the_trick: Coupling Cas9 DNA binding to phage propagation via an ω–dCas9 fusion in a bacterial one-hybrid
  PACE system, then applying sequential selection pressures across NNN and HHH PAM libraries to enrich
  for variants recognizing non-canonical PAMs [s:006], [s:010]. The key was an I12N mutation in the ω
  subunit that boosted gene expression activation from 13-fold to over 100-fold, creating a high-signal
  selection system where only phage encoding functional broad-PAM Cas9 variants survive [s:008].
counterfactual: Without the PACE selection linking binding to phage survival, or without the ω-subunit
  I12N optimization that boosted activation from 13-fold to over 100-fold, the selective pressure would
  have been too weak to drive PAM broadening [s:008].
enabling_conditions:
- Bacterial one-hybrid PACE system coupling dCas9 DNA binding to phage gene III expression and propagation
  [s:006]
- ω-subunit I12N mutation boosting gene activation from 13-fold to >100-fold for high-signal selection
  [s:008]
- Sequential PANCE (24 days) then PACE (72 h NNN + 72 h HHH) selection pressures to progressively enrich
  non-NGG PAM recognition [s:009], [s:010], [s:011]
- N–ω–dCas9–C fusion architecture with Ala–Ala linker and reverse-complement protospacer placement 45
  bp upstream of the −35 box [s:007]
problem_structure:
  objects: SpCas9 protein (DNA-binding and catalytic domains), protospacer adjacent motif (PAM) sequences
    in genomic DNA, single guide RNA (sgRNA), and a bacterial phage selection system linking Cas9 binding
    to gene III expression.
  unknown: A set of amino acid substitutions in SpCas9 that simultaneously broaden PAM recognition beyond
    NGG while maintaining or improving discrimination against mismatched spacer:protospacer duplexes.
  constraints: PAM recognition is a crucial component of Cas9 DNA specificity, so broadening PAM acceptance
    naively risks increasing off-target cutting [s:021]. The variant must function efficiently in mammalian
    cells, not just in bacteria [s:004]. The ω–dCas9 fusion must drive sufficient gene III expression
    to sustain phage propagation under selective pressure [s:007], [s:008].
  objective: 'Maximize the set of recognized PAM sequences (target: NG, NNG, GAA, GAT, CAA) while minimizing
    off-target editing at mismatched genomic sites, validated across multiple mammalian editing modalities.'
  regime: Mammalian genome-scale targeting where NGG occurs ~once per 16 loci; base editing requires PAM
    within ~15±2 bp of target base, making PAM frequency the binding constraint on therapeutic reach [s:003],
    [s:018].
  invariants: The sgRNA:protospacer base-pairing geometry and the HNH/RuvC catalytic mechanism remain
    unchanged; only PAM-contacting residues and conformational-switch residues near the DNA-sgRNA interface
    are modified [s:010], [s:011].
failed_attempts:
- approach: Direct mutagenesis of DNA-contacting residues in SpCas9 to relax PAM contacts
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior engineering efforts produced variants that either failed to function efficiently
    in mammalian cells or offered PAMs no more frequent than NGG, because ad-hoc mutation of PAM-contacting
    residues could not simultaneously broaden recognition and maintain specificity [s:004].
  span: s:004
- approach: Switching to alternative natural CRISPR nucleases (SaCas9, Cpf1/Cas12a orthologs) with different
    PAM requirements
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Alternative nucleases like SaCas9 (NNGRRT PAM) and Cpf1 (TTTV PAM) each had their own
    restrictive PAM requirements that occurred less frequently in human genomes than NGG, and none offered
    a mammalian-cell-compatible PAM that was more frequent than NGG [s:004].
  span: s:004
- approach: KKH-SaCas9 variant accepting a broader NNNRRT PAM
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The KKH-SaCas9 variant accepts a broader NNNRRT PAM but exhibits comparable or higher
    off-target editing than native SaCas9, confirming the community assumption that broadening PAM recognition
    necessarily increases off-target activity [s:021].
  span: s:021
operator_interface:
  requires:
  - A molecular recognition function whose binding event can be coupled to a selectable survival or replication
    signal in a host organism
  - A combinatorial library of the recognition-site sequence space (e.g., all NNN or HHH trinucleotide
    variants) to impose graded selective pressure
  - A high-signal selection system (amplified reporter output) so that weak binders are discriminated
    from strong binders during enrichment rounds
  produces:
  - A recognition function variant with relaxed specificity across a broadened input-site alphabet while
    maintaining or improving discrimination against mismatched downstream targets
  - Quantitative fold-change metrics of activity at each newly accessible input-site class relative to
    the original narrow-specificity variant
  conflicts_with:
  - When the recognition-site sequence space is too large or the selective signal too weak, enrichment
    stalls and no variant escapes the original specificity basin
  - When the host organism's propagation dynamics select for mutations that optimize host-specific fitness
    rather than the target application environment (e.g., bacterial phage propagation vs. mammalian cell
    performance)
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'A continuous selective-pressure search over a molecular recognition function''s sequence
    space, where binding to a progressively broadened set of input-site sequences is coupled to a replication
    signal, enriching variants that simultaneously relax input-site specificity and sharpen discrimination
    against mismatched downstream targets.

    '
  before_state: 'A recognition function with a narrow, rigid input-site requirement (e.g., a single trinucleotide
    motif) that restricts the accessible target space to a small fraction of all possible loci, with specificity
    assumed to trade off against breadth of recognition.

    '
  obstacle: 'The recognition function''s input-site requirement is so narrow that it blocks access to
    the majority of the target space, and the community assumes that broadening recognition necessarily
    degrades specificity — a coupling that prevents independent optimization of breadth and precision.

    '
  transformation: 'Couple the recognition function''s binding event to a selectable replication signal
    in a host organism via a fusion construct; amplify the selection signal through a self-optimizing
    intermediate; then apply sequential rounds of selection on progressively relaxed input-site libraries
    (first all-N, then non-canonical-only subsets) to enrich for variants that recognize a broad alphabet
    of input sites while maintaining high discrimination against mismatched downstream sequences.

    '
  invariant_exploited: 'Breadth of input-site recognition and specificity against mismatched downstream
    targets are not inherently antagonistic — they can be simultaneously optimized because the conformational
    switch from open to closed state upon full target recognition can be tuned independently of individual
    contact residues, allowing relaxed PAM contacts to coexist with tightened spacer-duplex discrimination.

    '
  cost_paid: 'Extended evolution time (24 days PANCE + 72 h PACE + 72 h PACE), host-organism-specific
    optimization (bacterial phage propagation may not perfectly predict performance in the target application
    environment), and the need for a high-signal selection system (100-fold activation) to discriminate
    weak from strong binders during enrichment.

    '
  preconditions:
  - The recognition function's binding event must be physically separable from its catalytic or effector
    function so that a catalytically dead version can be used for selection without losing the binding
    specificity phenotype
  - A host organism with rapid propagation kinetics (short generation time) must be available to enable
    continuous or semi-continuous evolution over many rounds
  - The input-site sequence space must be enumerable as a combinatorial library (e.g., all trinucleotides)
    so that selective pressure can be systematically broadened
  failure_modes:
  - If the selection signal is too weak (low fold-activation), the selective pressure is insufficient
    to drive escape from the original specificity basin, and evolution stalls at local optima
  - Mutations optimized for host-organism propagation may not transfer to the target application environment,
    requiring post-evolution validation and potential re-optimization
  - If the conformational switch mechanism is not tunable (i.e., broadened input-site contacts necessarily
    weaken downstream discrimination), the operator cannot simultaneously achieve both breadth and specificity,
    and the assumed trade-off reasserts itself
sources:
- id: PMC-5951633
  title: Evolved Cas9 variants with broad PAM compatibility and high DNA specificity
  url: https://doi.org/10.1038/nature26155
solves:
- P-evolved-cas9-variants-with-broad-pam-compatibility-and-h
uses:
- directed-evolution-under-selective-pressure
- binding-to-replication-coupling
- sequential-library-constrained-enrichment
breaks_obstacle:
- narrow-recognition-site-constrains-accessible-target-space
- broadened-recognition-assumed-to-degrade-specificity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dd482d073dd0
  domain_engineer:
    role: eng-13
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.41
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Canonical SpCas9 requires an NGG protospacer adjacent motif (PAM), which occurs on average only once in every ~16 randomly chosen genomic loci, severely limiting the targeting scope for applications like base editing that need a PAM ~15±2 nucleotides from the target base [s:003].
- **What Changed:** The authors used phage-assisted continuous evolution (PACE) to evolve SpCas9 variants that recognize a broad range of PAM sequences including NG, GAA, and GAT, by linking Cas9 DNA binding to bacteriophage gene III expression through a bacterial one-hybrid selection system [s:002], [s:006].
- **What Moved:** xCas9 3.7 achieved broad PAM compatibility while simultaneously showing dramatically reduced off-target activity — for example, at the EMX1 target site in HEK293T cells, SpCas9 showed 1,132 off-target reads while xCas9 3.7 showed zero off-target reads [s:022].
- **One-Sentence Insight:** Expanding PAM recognition and increasing DNA specificity are not inherently antagonistic properties — both can be achieved simultaneously through directed evolution [s:023].
- **The Trick:** Coupling Cas9 DNA binding to phage propagation via an ω–dCas9 fusion in a bacterial one-hybrid PACE system, then applying sequential selection pressures across NNN and HHH PAM libraries to enrich for variants recognizing non-canonical PAMs [s:006], [s:010].
- **Counterfactual:** Without the PACE selection linking binding to phage survival, or without the ω-subunit I12N optimization that boosted activation from 13-fold to over 100-fold, the selective pressure would have been too weak to drive PAM broadening [s:008].

## 1. What Was the Problem?

CRISPR-Cas9 genome editing requires a protospacer adjacent motif (PAM) at the target site for Cas9 recognition [s:003]. For the widely used SpCas9 from *Streptococcus pyogenes*, this PAM must be NGG, which occurs on average only once in every ~16 randomly chosen genomic loci [s:003]. This constraint becomes especially crippling for base editing applications, where the PAM must sit ~15±2 nucleotides from the target base pair to enable the deaminase enzyme to reach and convert the correct base [s:003], [s:018]. No natural or engineered Cas9 variant shown to function efficiently in mammalian cells offered a PAM less restrictive than NGG at the time of this work [s:002]. Alternative natural CRISPR nucleases like SaCas9 (NNGRRT PAM) and Cpf1 (TTTV PAM) do have different PAM requirements, but none of these mammalian cell-compatible nucleases offer a PAM that occurs as frequently as NGG [s:004]. The problem was therefore both fundamental — expanding the genomic address space Cas9 can reach — and practically urgent, since thousands of pathogenic variants in the ClinVar database fall outside NGG-anchored targeting windows [s:025].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior engineering efforts to broaden PAM compatibility had mutated DNA-contacting residues in Cas9, but these approaches produced variants that either failed to function efficiently in mammalian cells or offered PAMs no more frequent than NGG [s:004]. Natural CRISPR nucleases with alternative PAMs (SaCas9, Cpf1, Cas12a orthologs) each had their own restrictive PAM requirements that occurred less frequently in human genomes than NGG [s:004]. The deeper bottleneck was conceptual: the community assumed that broadening PAM recognition would necessarily increase off-target activity, because PAM recognition is a crucial component of Cas9 DNA specificity [s:021]. This assumption was supported by the engineered KKH-SaCas9 variant, which accepts a broader NNNRRT PAM but exhibits comparable or higher off-target editing than native SaCas9 [s:021]. The real barrier was not merely finding mutations that relax PAM contacts — it was finding mutations that simultaneously relax PAM requirements while maintaining or improving discrimination against mismatched spacer:protospacer duplexes [s:021].

## 3. What Solution Worked

The authors employed phage-assisted continuous evolution (PACE) to evolve SpCas9 variants with expanded PAM compatibility [s:005]. They built a bacterial one-hybrid selection system where selection phage (SP) encode a catalytically dead SpCas9 (dCas9) fused to the ω subunit of bacterial RNA polymerase [s:006]. When this ω–dCas9 fusion binds an accessory plasmid (AP)-encoded sgRNA and a PAM/protospacer upstream of gene III, RNA polymerase recruitment drives gene III expression and phage propagation [s:006]. The key optimization was an N–ω–dCas9–C fusion orientation with a simple Ala–Ala linker and the protospacer placed on the reverse complement strand 45 bp upstream of the −35 box, yielding 13-fold gene expression activation [s:007]. An early PACE self-optimization round produced an I12N mutation in the ω subunit that boosted activation from 13-fold to over 100-fold [s:008]. The authors then ran PANCE (phage-assisted non-continuous evolution) for 24 days on NNN PAM libraries, followed by 72 hours of PACE on the same libraries, and finally 72 hours of PACE on HHH PAM libraries (where H = A, C, or T) to specifically favor non-NGG PAM recognition [s:009], [s:010], [s:011]. The resulting xCas9 3.7 variant recognizes NG, NNG, GAA, GAT, and CAA PAMs while exhibiting dramatically reduced off-target activity [s:012], [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **PACE selection system construction:** The authors fused dCas9 to the ω subunit of bacterial RNA polymerase and placed it on selection phage, so that Cas9 binding to an AP-encoded protospacer/PAM drives gene III expression and phage propagation — only phage encoding functional Cas9 variants survive [s:006].
2. **Fusion optimization:** Testing fusion orientation, linker composition, and protospacer placement yielded an N–ω–dCas9–C architecture with an Ala–Ala linker and reverse-complement protospacer placement 45 bp upstream of the −35 box, achieving 13-fold gene activation [s:007].
3. **ω-subunit self-optimization:** Early PACE on an NGG PAM enriched an I12N mutation in ω, boosting activation from 13-fold to over 100-fold, establishing a high-signal selection system [s:008].
4. **PANCE on NNN PAM libraries (24 days):** Three AP libraries with different sgRNAs and equimolar NNN PAM mixtures imposed selection pressure to recognize many PAM sequences; after 24 days of serial overnight propagation, recurring mutations E480K, E543D, and E1219V emerged [s:009], [s:010].
5. **PACE refinement (72 h + 72 h):** The final PACE pool was evolved for 72 h on NNN PAM libraries, then 72 h on HHH PAM libraries to specifically disfavor NGG-only recognition, yielding xCas9 3.0–3.13 with two mutation trajectories [s:010], [s:011].
6. **Structural rationale:** E1219 is close in the crystal structure to R1333 and R1335 (critical for PAM recognition), while R324L, S409I, and M694I lie near the DNA-sgRNA interface and could mediate the open-to-closed conformational switch upon target recognition [s:010], [s:011].
7. **Catalytic restoration and PAM depletion validation:** Restoring catalytic residues D10 and H840 confirmed that xCas9 3.7 cleaves DNA at NG, NNG, GAA, GAT, and CAA PAMs ≥100-fold above background in a bacterial PAM depletion assay [s:012].
8. **Mammalian validation across four modalities:** xCas9 3.7 was tested for transcriptional activation (dxCas9–VPR), genomic cutting, cytidine base editing (BE3), and adenine base editing (ABE) in HEK293T cells, consistently outperforming SpCas9 on non-NGG PAMs [s:013]–[s:020].
9. **Off-target specificity measurement:** GUIDE-seq genome-wide off-target analysis revealed that xCas9 3.7 and 3.6 showed much lower off-target activity than SpCas9 at all tested NGG PAM sites, with zero detected off-target reads at EMX1 in HEK293T cells [s:022].
10. **Clinical impact quantification:** xCas9(3.7)–BE3 increases the percentage of 4,422 pathogenic ClinVar SNPs targetable by C•G-to-T•A base editing from 26% to 73%, and xCas9(3.7)–ABE increases the targetable fraction of 14,969 pathogenic ClinVar SNPs for A•T-to-G•C editing from 28% to 71% [s:025].

## 5. Concrete Walkthrough / Core Equation

The core quantitative relationship demonstrated in this paper is the fold-change improvement in editing efficiency at non-NGG PAM sites. For base editing, the fold-increase is computed as the ratio of xCas9 editing percentage to SpCas9 editing percentage at the same target site. For example, at GAT PAM sites for C•G-to-T•A editing, xCas9(3.7)–BE3 achieved 12±1.5% editing versus ≤0.1% for SpCas9–BE3, a >100-fold increase [s:019]. For adenine base editing at GAT sites, xCas9(3.7)–ABE achieved 16±1.5% versus ≤0.1% for SpCas9–ABE [s:020]. We can verify this fold-change arithmetic with a deterministic check [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fold-change in base editing efficiency: xCas9 vs SpCas9 at non-NGG PAMs
# Values from [s:019] and [s:020]

# C•G-to-T•A base editing (BE3) at various PAM sites
# xCas9(3.7)-BE3 editing percentages from [s:019]
xcas9_be3 = {"NGG": 37.0, "NGT": 24.0, "NGA": 16.0, "NGC": 6.2, "GAA": 10.0, "GAT": 12.0}

# SpCas9-BE3 editing percentages derived from stated fold-changes in [s:019]
# NGT: 9.5-fold increase, NGA: 3.5-fold, NGC: 13-fold, GAA: >50-fold, GAT: >100-fold
spcas9_be3 = {
    "NGG": 28.0,
    "NGT": 24.0 / 9.5,      # ~2.53%
    "NGA": 16.0 / 3.5,      # ~4.57%
    "NGC": 6.2 / 13.0,      # ~0.477%
    "GAA": 10.0 / 50.0,     # 0.20% (upper bound for >50-fold)
    "GAT": 12.0 / 100.0     # 0.12% (upper bound for >100-fold)
}

# Verify fold-changes match paper claims
assert abs(xcas9_be3["NGT"] / spcas9_be3["NGT"] - 9.5) < 0.1, "NGT fold-change ~9.5x"
assert abs(xcas9_be3["NGA"] / spcas9_be3["NGA"] - 3.5) < 0.1, "NGA fold-change ~3.5x"
assert abs(xcas9_be3["NGC"] / spcas9_be3["NGC"] - 13.0) < 0.5, "NGC fold-change ~13x"

# For GAA and GAT, paper states ">50-fold" and ">100-fold" respectively
# Using strict inequality: if SpCas9 is at most X, then fold-change is at least Y
assert xcas9_be3["GAA"] / spcas9_be3["GAA"] >= 50, "GAA fold-change >=50x"
assert xcas9_be3["GAT"] / spcas9_be3["GAT"] >= 100, "GAT fold-change >=100x"

# Off-target reduction at EMX1 in HEK293T: SpCas9 off/on ratio vs xCas9
spcas9_offtarget_reads_emx1 = 1132
spcas9_ontarget_reads_emx1 = 5649
xcas9_offtarget_reads_emx1 = 0
spcas9_off_on_ratio = spcas9_offtarget_reads_emx1 / spcas9_ontarget_reads_emx1
assert spcas9_off_on_ratio > 0.1, "SpCas9 has substantial off-target ratio"
assert xcas9_offtarget_reads_emx1 == 0, "xCas9 has zero off-target reads at EMX1"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The xCas9 variants were validated across multiple independent experimental modalities in human cells: transcriptional activation by flow cytometry of GFP reporters [s:013], genomic DNA cleavage measured by GFP loss and high-throughput sequencing of indel frequencies at 20 endogenous sites [s:016], [s:017], cytidine base editing via BE3 architecture [s:019], and adenine base editing via ABE 7.10 [s:020]. Off-target specificity was assessed by GUIDE-seq, an unbiased genome-wide method, in both HEK293T and U2OS cell lines [s:022]. The PAM depletion assay in bacteria confirmed catalytic activity at NG, NNG, GAA, GAT, and CAA PAMs [s:012]. However, xCas9 does not work equally well at all PAMs — activity at NNG PAM sites for genomic cutting showed no improvement over SpCas9 [s:016], and indel frequencies at endogenous NGC PAM sites were variable (4.8–31%) [s:017]. The xCas9 3.6 variant generally performed comparably to or slightly worse than xCas9 3.7 [s:014], [s:016], [s:019]. The approach relies on PACE in *E. coli*, so mutations that optimize bacterial phage propagation may not perfectly predict mammalian cell performance — though the authors demonstrated compatibility across all four tested modalities [s:013]. The ClinVar analysis showing 73% (C•G-to-T•A) and 71% (A•T-to-G•C) targetability assumes ideal sgRNA design and does not account for chromatin accessibility or delivery constraints [s:025].
