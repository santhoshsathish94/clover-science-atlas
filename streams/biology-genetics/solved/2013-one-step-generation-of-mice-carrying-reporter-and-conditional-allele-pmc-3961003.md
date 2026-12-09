---
schema_version: '2.1'
id: PMC-3961003
kind: solved_problem
title: One-Step Generation of Mice Carrying Reporter and Conditional Alleles by CRISPR/Cas-Mediated Genome
  Engineering
year: 2013
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a6d0209884a360d5b7b152a35a9cbd31a0d4e06f00ca61448d99763693dfa972
raw_observation:
  what_was_getting_in_the_way: Traditional gene targeting in ES cells was complex and time-consuming,
    and while direct injection of nucleases into one-cell embryos could create double-strand breaks, inserting
    larger DNA constructs (reporters, loxP sites) or creating conditional alleles required elaborate multi-component
    designs like ZFNs with double-stranded donor vectors [s:003].
  what_changed: The authors co-injected Cas9 mRNA, sgRNAs, and short single-stranded DNA oligos (or circular
    donor vectors) directly into zygote cytoplasm, letting the cell's own HDR machinery repair the Cas9-induced
    break using the supplied template [s:002].
  what_moved: Targeted insertion efficiency reached 9% (86/936) for Nanog-mCherry and 19% (47/254) for
    Oct4-GFP blastocysts, and 16 out of 98 Mecp2-targeted mice carried two loxP sites flanking exon 3
    on the same allele—previously requiring months of ES cell work [s:010][s:011][s:014].
one_sentence_insight: CRISPR/Cas9 converts sophisticated mouse engineering into a single injection step
  by replacing protein-engineered nucleases with RNA-guided Cas9 and replacing elaborate vector construction
  with short synthetic oligos [s:019].
the_trick: Co-inject three components—Cas9 mRNA, sgRNA, and a short HDR template—into the cytoplasm of
  one-cell zygotes; Cas9 cuts the target locus and the cell's own homology-directed repair machinery uses
  the supplied template to integrate the desired sequence. For larger insertions like fluorescent reporters,
  circular double-stranded donor vectors with 2–3 kb homology arms replace short oligos, scaling the same
  mechanism to kilobase-scale cargo. Mosaicism in founder mice is manageable because they can be crossed
  to isolate clean germline-transmitted alleles.
counterfactual: Without CRISPR, generating conditional Mecp2 floxed alleles would have required traditional
  ES cell homologous recombination with targeting vectors, a process taking many months per allele with
  low efficiency [s:003]. Even with nucleases, inserting larger constructs demanded laborious ZFN design
  and multi-vector pronuclear injection protocols that did not scale [s:003].
enabling_conditions:
- RNA-guided Cas9 replaces protein-engineered nucleases, making the targeting component a simple 20-nt
  sgRNA plus a PAM requirement rather than a custom protein design effort [s:002][s:033]
- Short single-stranded oligos with 60 bp homology arms serve as HDR templates for small insertions (loxP
  sites, epitope tags), while circular dsDNA vectors with 2–3 kb arms handle larger cargo [s:007][s:010]
- Co-injection of Cas9 mRNA (not DNA) into the cytoplasm of one-cell zygotes provides transient nuclease
  expression, reducing off-target mutations compared to persistent DNA-based delivery [s:012][s:022]
- The cell's endogenous HDR machinery performs the actual integration, so no additional repair-promoting
  factors need to be supplied [s:007]
problem_structure:
  objects: Genomic loci in mouse zygotes, each defined by a 20-nt protospacer adjacent to an NGG PAM;
    HDR donor templates (single-stranded oligos with 60 bp homology arms or circular dsDNA vectors with
    2–3 kb arms); Cas9-sgRNA ribonucleoprotein complexes delivered as mRNA.
  unknown: Whether a given locus can be precisely edited to carry a specified insertion (reporter cassette,
    loxP site, epitope tag) at a useful frequency in founder mice, and whether two independent edits can
    land on the same allele in cis.
  constraints: Each Cas9 cut requires an adjacent NGG PAM; HDR efficiency drops sharply with insertion
    size; mosaicism arises when repair occurs after the one-cell stage; off-target cutting is tolerated
    only at sites with ≥3 mismatches to the sgRNA.
  objective: Maximize the fraction of founder mice carrying the desired targeted allele (HDR-mediated
    insertion) while minimizing off-target mutations and avoiding multi-step ES cell workflows.
  regime: One-cell zygote injection regime where nuclease is transient (mRNA), HDR competes with NHEJ,
    and mosaicism frequency scales inversely with the timing of the editing event relative to first cell
    division.
  invariants: The PAM sequence (NGG) adjacent to the protospacer is invariant and required for Cas9 cleavage;
    homology arms on the donor template must match the genomic sequence flanking the cut site; the loxP
    site sequence (34 bp) is a fixed structural element whose presence or absence defines a conditional
    allele.
failed_attempts:
- approach: Traditional ES cell homologous recombination with targeting vectors
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Each targeting vector required weeks of cell culture, selection, and screening before
    any mouse could be produced, and even then efficiency was low, making the process prohibitively slow
    for generating multiple alleles or conditional constructs [s:003].
  span: s:003
- approach: Pronuclear injection of ZFNs with double-stranded donor vectors
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Designing and generating zinc-finger nucleases was complex and time-consuming, limiting
    scalability, and the requirement for double-stranded donor vectors added further construction overhead
    compared to simple synthetic oligos [s:003].
  span: s:003
- approach: Early CRISPR/Cas9 nuclease injection without HDR templates for larger insertions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: CRISPR/Cas9 achieved high simple mutation rates (up to 90% homozygous mutations) but
    it was unknown whether larger insertions—tens of base pairs for epitope tags or kilobase-scale reporter
    cassettes—could be efficiently integrated via HDR, leaving open whether the method could scale beyond
    simple indels [s:005][s:020].
  span: s:005
operator_interface:
  requires:
  - A programmable recognition element (guide sequence) that specifies a unique target site within a large
    search space via a short address string adjacent to a fixed structural motif
  - An endogenous repair or integration machinery already present in the target system that can use a
    co-delivered template to resolve a targeted disruption
  - A template delivery format (short synthetic oligo or circular vector) whose size scales with the desired
    insertion without requiring redesign of the recognition element
  produces:
  - Site-specific insertion of arbitrary template sequence at a programmable genomic locus in a single
    experimental step, with efficiency proportional to template homology arm length
  - A founder organism carrying a mosaic or germline-transmitted targeted allele that can be propagated
    by standard crossing schemes
  conflicts_with:
  - When the target locus has near-matches (single mismatch at the PAM-distal end) elsewhere in the genome,
    off-target cleavage occurs at those sites
  - When the repair event occurs after the single-cell stage, mosaic chimerism results, complicating clean
    allele isolation
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A programmable recognition module (short address string + fixed motif) directs a nuclease
    to a unique site within a large combinatorial search space, and a co-delivered template with flanking
    homology arms exploits endogenous repair machinery to install arbitrary payload at that site in a
    single step.

    '
  before_state: 'A large target space (genome) where a specific locus must be modified to carry a new
    sequence (reporter, tag, or regulatory element), but the only available tools require either (a) multi-component
    protein engineering for each new target or (b) laborious cell-culture-based selection cycles with
    low throughput.

    '
  obstacle: 'Each new target locus demands de novo design and production of a custom protein-level recognition
    reagent, and inserting larger payloads (tens of bp to kilobases) via double-stranded donor vectors
    requires elaborate multi-vector co-delivery protocols that do not scale across loci.

    '
  transformation: 'Replace the protein-engineered recognition component with a modular two-part system:
    (1) a short programmable address string (20-nt guide) that is re-synthesized per target at trivial
    cost, paired with (2) a fixed catalytic nuclease expressed from universal mRNA. Co-deliver a template
    whose homology arms flank the cut site; endogenous HDR resolves the break using the template, installing
    the payload.

    '
  invariant_exploited: 'Watson-Crick base-pair complementarity between the 20-nt guide and the genomic
    target, combined with the strict requirement for a fixed adjacent structural motif (PAM) that restricts
    cleavage to sites satisfying both address and motif constraints simultaneously, yielding high specificity
    without protein engineering.

    '
  cost_paid: '(1) Mosaic chimerism in 17–40% of founders because HDR can occur post-zygotically, requiring
    additional crosses to isolate clean germline alleles. (2) Rare off-target cleavage at genomic sites
    with a single mismatch at the PAM-distal position. (3) Efficiency ceiling of ~9–19% targeted blastocysts,
    meaning most injected embryos carry wild-type or NHEJ-repaired alleles.

    '
  preconditions:
  - A unique 20-nt address sequence exists in the target space adjacent to the required fixed structural
    motif (NGG PAM)
  - The target system possesses endogenous homology-directed repair machinery capable of using a co-delivered
    template
  - The payload template can be synthesized or cloned with homology arms (60 bp for short inserts, 2–3
    kb for large inserts) flanking the desired insertion
  failure_modes:
  - When no unique address-motif pair exists in the target space, the nuclease cannot be directed to a
    single site
  - When near-matches (single mismatch at PAM-distal end) exist elsewhere, off-target cleavage produces
    unintended mutations
  - When HDR competes poorly with NHEJ in the target cell type, large deletions or indels replace the
    intended precise insertion
  - When the repair event occurs after the first cell division, mosaic chimerism prevents clean genotyping
    without additional breeding rounds
sources:
- id: PMC-3961003
  title: One-Step Generation of Mice Carrying Reporter and Conditional Alleles by CRISPR/Cas-Mediated
    Genome Engineering
  url: https://doi.org/10.1016/j.cell.2013.08.022
solves:
- P-one-step-generation-of-mice-carrying-reporter-and-condit
uses:
- targeted_molecular_or_genetic_perturbation
breaks_obstacle:
- multi-component-engineering-bottleneck
- low-efficiency-large-insertion-integration
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 42e9706376e1
  domain_engineer:
    role: eng-13
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.68
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-06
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

- **What Was Getting In The Way:** Traditional gene targeting in ES cells was complex and time-consuming, and while direct injection of nucleases into one-cell embryos could create double-strand breaks, inserting larger DNA constructs (reporters, loxP sites) or creating conditional alleles required elaborate multi-component designs like ZFNs with double-stranded donor vectors [s:003].
- **What Changed:** The authors co-injected Cas9 mRNA, sgRNAs, and short single-stranded DNA oligos (or circular donor vectors) directly into zygote cytoplasm, letting the cell's own HDR machinery repair the Cas9-induced break using the supplied template [s:002].
- **What Moved:** Targeted insertion efficiency reached 9% (86/936) for Nanog-mCherry and 19% (47/254) for Oct4-GFP blastocysts, and 16 out of 98 Mecp2-targeted mice carried two loxP sites flanking exon 3 on the same allele—previously requiring months of ES cell work [s:010][s:011][s:014].
- **One-Sentence Insight:** CRISPR/Cas9 converts sophisticated mouse engineering into a single injection step by replacing protein-engineered nucleases with RNA-guided Cas9 and replacing elaborate vector construction with short synthetic oligos [s:019].
- **The Trick:** Co-inject Cas9 mRNA + sgRNA + short HDR template into the cytoplasm of one-cell zygotes; the cell's own repair machinery does the rest, and mosaicism is manageable because founder mice can be crossed to isolate clean alleles [s:012][s:020].
- **Counterfactual:** Without CRISPR, generating conditional Mecp2 floxed alleles would have required traditional ES cell homologous recombination with targeting vectors, a process taking many months per allele with low efficiency [s:003].

## 1. What Was the Problem?

Generating mice with specific genetic modifications—reporters fused to endogenous genes, conditional (floxed) alleles, or defined deletions—was bottlenecked by the complexity and time of traditional ES cell-based gene targeting [s:003]. Direct injection of nucleases into zygotes had accelerated simple mutations, but inserting larger constructs like fluorescent reporters (mCherry, eGFP) or loxP sites for conditional alleles still required either laborious ZFN design or multi-vector pronuclear injection protocols [s:003]. The CRISPR/Cas system had already been shown to generate simple mutations in one step, but three critical questions remained unanswered: (1) could it efficiently insert larger DNA constructs into endogenous genes, (2) could it create conditional mutant mice with two loxP sites on the same allele, and (3) how frequent were off-target mutations in animals derived from injected zygotes [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Traditional ES cell targeting required weeks of cell culture, selection, and screening before any mouse could be produced, and even then efficiency was low [s:003]. Pronuclear injection of ZFNs and double-stranded donor vectors had produced floxed rats, but designing and generating ZFNs was complex and time-consuming, limiting scalability [s:003]. When CRISPR/Cas was first used for mouse engineering, it achieved high mutation rates (up to 90% homozygous mutations in two genes) but left open whether larger insertions—tens of base pairs for epitope tags or kilobase-scale reporter cassettes—could be efficiently integrated via HDR [s:005][s:020]. The authors' own prior work showed that single-stranded oligos with 60 bp homology arms could insert 40 bp loxP sites at Tet1 and Tet2 loci, but scaling to double loxP insertions for conditional alleles and to larger donor vectors for reporters had not been demonstrated [s:007].

## 3. What Solution Worked

The authors co-injected three components into the cytoplasm of one-cell zygotes: Cas9 mRNA, sgRNA(s) targeting the desired locus, and a DNA template for HDR [s:002][s:012]. For short insertions (42 bp V5 tag, 34 bp loxP sites), they used single-stranded Ultramer oligos with 60 bp homology arms flanking the Cas9 cut site [s:007][s:009]. For larger insertions (3 kb Oct4-GFP cassette, Nanog-2A-mCherry), they used circular double-stranded donor vectors with 2–3 kb homology arms [s:010][s:011]. Optimal concentrations were 100 ng/μl Cas9 RNA, 50 ng/μl sgRNA, and 200 ng/μl vector DNA injected simultaneously into the cytoplasm, yielding 9–19% targeted blastocysts [s:012]. For conditional alleles, they co-injected two sgRNAs targeting flanking introns plus two separate loxP-containing oligos, achieving 16/98 mice with both loxP sites on the same allele [s:014]. Off-target analysis across five sgRNAs in 35 mice and ES cell lines found mutations only at sites with one mismatch at the PAM-distal 5′ end (position 20), and no mutations at sites with three or more mismatches [s:018][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **sgRNA design:** A 20-nucleotide sgRNA was designed to target the genomic locus of interest, requiring an adjacent NGG PAM sequence; potential off-targets were identified by searching the mouse genome for matches with up to 3–4 mismatches [s:033].
2. **Cas9 mRNA and sgRNA synthesis:** The px330 plasmid was digested with BbsI, oligos encoding the sgRNA were annealed and ligated, and the linearized vector served as template for in vitro transcription using T7 polymerase kits; products were purified and eluted in RNase-free water [s:023][s:024].
3. **Zygote injection:** Cas9 mRNA, sgRNA, and DNA template (oligo or vector) were mixed and injected into the cytoplasm of one-cell zygotes in M2 medium; injected zygotes were cultured to blastocyst stage in KSOM with amino acids [s:027].
4. **HDR-mediated insertion:** Cas9 creates a double-strand break at the sgRNA target site; the cell's HDR machinery uses the co-injected DNA template (with 60 bp homology arms for oligos, or 2–3 kb arms for vectors) to repair the break, integrating the desired sequence [s:007][s:010].
5. **Genotyping:** PCR genotyping with locus-specific primers identified correctly targeted alleles; Southern blot with restriction digests and probes confirmed large insertions and loxP configurations; RFLP assays detected loxP integration via restriction site changes [s:026][s:028].
6. **Off-target assessment:** All genomic loci with up to 3–4 mismatches to each sgRNA were amplified and tested using Surveyor nuclease assay; mutations were found only at sites with single mismatches at position 20 (PAM-distal end), and no mutations at sites with three or more mismatches [s:018][s:021].
7. **Mosaicism management:** Southern blot analysis revealed mosaicism in 17–40% of targeted mice, indicating that integration events sometimes occurred after the one-cell stage; founder mice with mosaic alleles were crossed to isolate germline-transmitted targeted alleles [s:016][s:019].

## 5. Concrete Walkthrough / Core Equation

Consider the Mecp2 conditional allele generation: two sgRNAs (L2 and R1) target introns flanking exon 3, and two separate loxP-containing oligos are co-injected [s:013]. Each oligo has 60 bp homology on each side of the Cas9 cut site, plus a 34 bp loxP site and a diagnostic restriction site (NheI for L2, EcoRI for R1) [s:013]. When both loxP sites integrate on the same allele, Southern blot with an exon 3 probe detects a 700 bp fragment (instead of the 5.2 kb wild-type band), because the distance between the two loxP sites, when they flank exon 3, produces this specific fragment size after EcoRI/NheI digestion [s:014][s:036]. The probability of both loxP sites integrating on the same allele can be modeled as independent HDR events at each locus, but the observed 16/98 mice with double floxed alleles reflects the combined efficiency of two HDR events plus the requirement for cis integration [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Mecp2 conditional allele: two independent loxP insertions required
# From [s:014]: 45/98 mice had L2-loxP, 25/98 had R1-loxP, 16/98 had both on same allele
# Model: if insertions were independent and random, expected double-floxed fraction
# would be P(L2) * P(R1) = (45/98) * (25/98) ≈ 0.117

p_L2 = 45 / 98
p_R1 = 25 / 98
p_independent = p_L2 * p_R1

# Observed: 16/98 ≈ 0.163
p_observed = 16 / 98

# Verify observed exceeds independent expectation (cis integration favored)
assert p_observed > p_independent, "Observed double-flox rate should exceed independent model"
assert abs(p_independent - 0.117) < 0.01, "Independent model predicts ~11.7%"
assert abs(p_observed - 0.163) < 0.01, "Observed rate is ~16.3%"
```
[d:toy_check]

## 6. Verification & Where It Breaks

**Verification:** Targeted alleles were confirmed by PCR genotyping, Sanger sequencing, and Southern blot analysis [s:026][s:028]. For Sox2-V5, Western blot using V5 antibody detected a protein band at the predicted size in targeted ES cells but not controls [s:009]. For Nanog-mCherry, mCherry fluorescence was observed in the inner cell mass of blastocysts, consistent with Nanog expression pattern [s:010]. For Mecp2 floxed alleles, in vitro Cre recombination confirmed that the loxP sites were functional and could mediate deletion of exon 3 [s:029][s:036]. Off-target analysis using Surveyor assay across 35 mice and ES cell lines found mutations only at three sites (Nanog OT1, Oct4 OT1, Mecp2 R1 OT2), all with single mismatches at position 20 [s:018][s:021].

**Where It Breaks:** Mosaicism occurred in 17–40% of targeted mice, indicating that HDR events sometimes happened after the one-cell stage, producing animals with multiple different alleles [s:016][s:019]. This mosaicism complicates genotyping and requires additional crosses to isolate clean germline transmission. Off-target mutations, while rare, were detected at sites with one mismatch at the PAM-distal end (position 20), suggesting that sgRNA design should avoid such near-matches [s:021]. The authors note that lower off-target rates in animals compared to human cell lines may reflect the transient nature of mRNA injection versus DNA plasmid transfection, or differences in DNA damage response between early embryos and transformed cell lines [s:022]. Large deletions (up to 700 bp) could occur when two sgRNAs were used without oligos, mediated by NHEJ rather than HDR [s:015].
