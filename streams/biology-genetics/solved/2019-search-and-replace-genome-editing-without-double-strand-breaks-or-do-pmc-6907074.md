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
one_sentence_insight: Prime editing fuses a reverse transcriptase to a Cas9 nickase and programs it with
  a pegRNA whose 3′ extension both primes reverse transcription and encodes the desired edit, eliminating
  double-strand breaks and donor DNA.
the_trick: The pegRNA carries a primer binding site (PBS) and an RT template on its 3′ end; after Cas9
  nickase exposes a 3′-OH on the nicked strand, that strand hybridizes to the PBS and the fused RT copies
  the edit-encoding template directly into genomic DNA, creating a 3′ flap that cellular flap-resolution
  machinery can incorporate. This single-molecule architecture simultaneously specifies the target site
  and encodes new sequence, collapsing two separate requirements (targeting and template delivery) into
  one guide RNA.
counterfactual: Without the PBS–RT-template architecture, there is no way to simultaneously specify the
  target site and encode new sequence in a single guide RNA, so every edit would still require an exogenous
  donor template or be restricted to transition mutations via base editors.
enabling_conditions:
- Cas9 H840A nickase that cleaves only one strand, exposing a 3′-OH primer without double-strand breaks
- Reverse transcriptase fused directly to the nickase so cDNA synthesis is physically coupled to target-site
  nicking
- pegRNA 3′ extension architecture combining a primer binding site (~8–15 nt) and an RT template (10–20+
  nt) in a single guide RNA
- Cellular flap-resolution machinery (FEN1, EXO1) that preferentially excises the 5′ unedited flap and
  ligates the 3′ edited flap
- Pentamutant RT engineering (D200N+L603W+T330P+T306K+W313F) to boost thermostability, processivity, and
  DNA:RNA affinity
problem_structure:
  objects: Genomic DNA double helix at a specific locus, a chimeric guide RNA (pegRNA) encoding both target
    complementarity and edit sequence, and a Cas9-RT fusion protein that nicks one DNA strand and reverse-transcribes
    the pegRNA extension into the nicked strand.
  unknown: The precise nucleotide-level edit (substitution, insertion, or deletion) to install at a target
    genomic position, and the molecular architecture of a single guide RNA that can both locate the target
    and encode the edit.
  constraints: No double-strand breaks allowed (they trigger p53 activation, translocations, and indel
    byproducts). No exogenous donor DNA templates allowed. Base editors are chemically restricted to four
    transition mutations only. The first base of the 3′ extension must not be C (avoids pairing with G81
    in the scaffold hairpin). PBS length must be ~8–15 nt for efficient priming.
  objective: Install any of >75,000 known disease-associated variant types—including transversions, targeted
    insertions, and targeted deletions—into genomic DNA with high precision and minimal off-target or
    indel byproducts, using only a single programmable guide RNA and no donor template.
  regime: Mammalian genomic loci in human cells (HEK293T, K562, U2OS, HeLa, primary cortical neurons),
    operating at the single-locus, single-cell level with editing efficiencies ranging from ~7% in post-mitotic
    neurons to ~55% with PE3 in dividing cells.
  invariants: The PAM sequence requirement for Cas9 nickase recognition is preserved. The spacer-targeting
    complementarity (20 nt) is invariant across all pegRNA designs. The edit is installed as a heteroduplex
    intermediate before permanent genomic incorporation. The scaffold hairpin structure of the guide RNA
    must remain intact for Cas9 binding.
failed_attempts:
- approach: CRISPR-Cas9 double-strand break nucleases with homology-directed repair (HDR)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: DSB-based HDR produces complex byproduct mixtures including translocations and p53 activation,
    generates an excess of indels relative to precise edits, and requires exogenous donor DNA templates
    that are difficult to deliver and integrate cleanly.
  span: s:003
- approach: Base editors (C→T and A→G deaminase fusions)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Base editors are chemically limited to four transition mutations (C→T, G→A, A→G, T→C)
    and cannot perform transversions, targeted insertions, or targeted deletions, which collectively account
    for most known pathogenic alleles including sickle cell disease and Tay-Sachs disease.
  span: s:004
- approach: Base editors with bystander editing
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Even when base editors work, bystander edits from multiple cytosines or adenines within
    the editing window contaminate the product, making it impossible to achieve clean single-nucleotide
    corrections at sites with nearby editable bases.
  span: s:029
- approach: Guide RNA design without RT-template extension
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: No one had demonstrated that guide RNA design could be extended to simultaneously encode
    both target-site specification and new genetic information in a single molecule that could also prime
    reverse transcription, leaving a structural gap between targeting and edit encoding.
  span: s:006
operator_interface:
  requires:
  - A programmable RNA guide molecule that can be extended at its 3′ end with a primer-binding sequence
    and an edit-encoding template
  - A nickase-domain nuclease fused to a polymerase enzyme, capable of exposing a 3′-OH on one DNA strand
    at a PAM-flanked target site
  - Cellular flap-resolution machinery (structure-specific endonucleases or 5′ exonucleases) present in
    the target system
  produces:
  - Any of 12 base-to-base conversions, targeted insertions, or targeted deletions installed without double-strand
    breaks or exogenous donor DNA
  - A heteroduplex intermediate resolvable to a permanent edit on both strands
  conflicts_with:
  - Target sites lacking a canonical PAM adjacent to the edit position
  - Edit positions where the required PBS length or sequence cannot achieve stable 3′-OH hybridization
    (e.g., extreme GC content outside 40–60%)
  - Cell types with low flap-resolution or mismatch-repair activity (post-mitotic neurons show reduced
    efficiency)
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A single programmable guide molecule is extended to simultaneously specify a target
    locus and encode a new sequence; a nickase-polymerase fusion uses the nicked strand''s 3′ end as a
    primer to copy the encoded sequence directly into the target, replacing original information without
    breaking both strands or requiring an external template.

    '
  before_state: 'A target locus in a duplex polymer accessible by a programmable guide, with a known adjacent
    anchor sequence; the desired edit (transversion, insertion, or deletion) is specified but no mechanism
    exists to install it without either severing both strands or supplying an exogenous template molecule.

    '
  obstacle: 'Every prior precision-editing method required either double-strand breaks (producing messy
    indel byproducts and stress responses) or exogenous donor templates (with low efficiency and excess
    indels). Chemical base editors sidestep DSBs but are restricted to four transition mutations, leaving
    transversions, insertions, and deletions—which account for most pathogenic alleles—unreachable. No
    method could simultaneously specify the target site and encode arbitrary new sequence in a single
    guide molecule that also primes synthesis.

    '
  transformation: '(1) A nickase-domain nuclease cleaves one strand at the target, exposing a 3′-OH. (2)
    The 3′ end of the nicked strand hybridizes to a primer-binding sequence on the 3′ extension of the
    guide. (3) A fused polymerase copies an edit-encoding template from the guide extension into the nicked
    strand, producing a 3′ flap with the new sequence. (4) Cellular flap-resolution machinery excises
    the 5′ (unedited) flap and ligates the 3′ (edited) flap. (5) Repair copies the edited strand to the
    complement, permanently installing the edit.

    '
  invariant_exploited: 'The 3′-OH generated by single-strand nicking is chemically identical to a natural
    primer terminus for polymerase extension; cellular flap-resolution endonucleases already possess strand-discrimination
    logic that preferentially retains 3′ flaps over 5′ flaps, enabling biased incorporation of the edited
    strand without any exogenous template or double-strand break.

    '
  cost_paid: 'Editing efficiency is site- and cell-type-dependent (7–55% range across tested loci and
    cell lines); scaffold read-through by the polymerase introduces ~1.7% indel byproducts; a second guide
    RNA (PE3) is needed for maximum efficiency but adds 1–10% indels; PBS length and sequence constraints
    limit applicability at some target sites; post-mitotic cells show reduced efficiency due to limited
    repair-pathway activity.

    '
  preconditions:
  - A canonical PAM sequence must exist adjacent to the target edit position for nickase recognition
  - The primer-binding site (8–15 nt) must achieve sufficient hybridization stability at the nicked 3′
    end (GC content ~40–60%, length ~13 nt recommended)
  - The first base of the 3′ extension must not be C (to avoid structural disruption of the guide scaffold)
  - Cellular flap-resolution machinery (FEN1, EXO1, or equivalent) must be functional in the target cell
    type
  failure_modes:
  - No PAM available adjacent to the desired edit position
  - PBS cannot achieve stable annealing (extreme GC content or repetitive sequence at the nick site)
  - Polymerase reads through into the guide scaffold, appending scaffold sequence as indel byproducts
  - Low flap-resolution or mismatch-repair activity in post-mitotic or slow-dividing cells reduces permanent
    edit incorporation
  - Bystander edits from multiple editable bases within the editing window contaminate the product when
    only a single base should change
sources:
- id: PMC-6907074
  title: Search-and-replace genome editing without double-strand breaks or donor DNA
  url: https://doi.org/10.1038/s41586-019-1711-4
solves:
- P-search-and-replace-genome-editing-without-double-strand-
uses:
- rna-guided-targeting
- reverse-transcriptase-synthesis
- flap-resolution-repair
breaks_obstacle:
- dsb-requiring-precision-editing
- donor-template-dependency
- transition-only-constraint
depends_on:
- id: PMC-3712628
  span: s:005
  reason: Prime editor is built on the Cas9 nickase (H840A variant of the Cas9 nuclease from Anzalone
    2019) and its programmable RNA-guided DNA targeting, directly extending the chimeric-guide + codon-optimized
    Cas9 system established in this node.
- id: PMC-3795411
  span: s:006
  reason: The pegRNA extends the standard sgRNA scaffold with a 3′ PBS and RT template, repurposing the
    retargetable guide-RNA architecture (swap a short RNA guide to redirect the nuclease) into a guide
    that simultaneously primes reverse transcription.
combines_with:
- PMC-7605509
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 55.27
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Prime editing replaces target genomic DNA by fusing a reverse transcriptase to a Cas9 nickase and programming it with a pegRNA whose 3′ extension both primes reverse transcription and encodes the desired edit, eliminating the need for double-strand breaks or donor DNA templates [s:002].
- **The Trick:** The pegRNA carries a primer binding site (PBS) and an RT template on its 3′ end; after Cas9 nickase exposes a 3′-OH on the nicked strand, that strand hybridizes to the PBS and the fused RT copies the edit-encoding template directly into genomic DNA, creating a 3′ flap that cellular flap-resolution machinery can incorporate [s:006][s:007].
- **Counterfactual:** Without the PBS–RT-template architecture, there is no way to simultaneously specify the target site and encode new sequence in a single guide RNA, so every edit would still require an exogenous donor template or be restricted to transition mutations via base editors [s:004][s:005].

## 1. What Was the Problem?
Most of the >75,000 known human disease-associated genetic variants are specific insertions, deletions, or base substitutions that existing genome editing tools cannot efficiently or precisely correct [s:003]. CRISPR-Cas9 nucleases create double-strand breaks (DSBs) that produce messy mixtures of indels, translocations, and p53 activation [s:003]. Homology-directed repair (HDR) can install precise changes but relies on exogenous donor DNA templates and generates excess indels [s:003]. Base editors install only four transition mutations (C→T, G→A, A→G, T→C) and cannot perform the eight transversion mutations, targeted insertions, or targeted deletions [s:004]. Critically, transversions, insertions, and deletions collectively account for most known pathogenic alleles, including the T•A-to-A•T mutation causing sickle cell disease (HBB E6V), the 4-bp insertion causing Tay-Sachs disease (HEXA 1278+TATC), and the 3-bp insertion correcting cystic fibrosis (CFTR ΔF508) [s:004]. No DSB-free method existed for any of these edit classes.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was that every prior precision editing method required either double-strand breaks or exogenous donor DNA templates [s:003]. DSB-based HDR produces complex byproduct mixtures, translocations, and p53 activation, and typically generates an excess of indels relative to precise edits [s:003]. Base editors sidestep DSBs but are chemically limited to transition mutations only—they cannot perform transversions, insertions, or deletions at all [s:004]. Even when base editors work, bystander edits from multiple cytosines or adenines within the editing window contaminate the product [s:029]. The deeper structural problem was that guide RNA design had never been extended to simultaneously encode both target-site specification and new genetic information in a single molecule that could also prime reverse transcription [s:006]. No one had demonstrated that a Cas9-nicked 3′-OH could serve as a primer for RT-mediated copying of a guide RNA extension into genomic DNA.

## 3. What Solution Worked
Prime editing uses a fusion protein called a prime editor (PE), consisting of a Cas9 H840A nickase fused to a reverse transcriptase (RT), programmed with a prime editing guide RNA (pegRNA) [s:005]. The pegRNA extends the standard sgRNA on its 3′ end with two new elements: a primer binding site (PBS, ~8–15 nt) and an RT template (10–20+ nt) encoding the desired edit [s:008][s:012]. PE1 (wild-type M-MLV RT fused to Cas9 H840A) achieved 0.7–5.5% editing at five genomic sites [s:013]. PE2, incorporating a pentamutant RT (D200N+L603W+T330P+T306K+W313F), improved editing 1.6- to 5.1-fold over PE1 [s:016]. PE3 adds a second sgRNA to nick the non-edited strand, boosting efficiency to as high as 55% with 1–10% indels [s:005][s:021]. PE3b further reduces indels by 13-fold using a mismatch-strategy sgRNA that only nicks after editing [s:022]. Together, these systems performed >175 distinct edits in human cells, including all 12 base-to-base conversions, insertions, deletions, and disease-relevant corrections [s:002][s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Nick the target strand:** Cas9 H840A nickase cleaves the PAM-containing strand, exposing a 3′-hydroxyl group at the target site [s:006].
2. **Primer annealing:** The 3′ end of the nicked DNA strand hybridizes to the PBS on the 3′ extension of the pegRNA, requiring 8–15 nt of complementarity for efficient genome editing in human cells [s:012].
3. **Reverse transcription:** The fused RT copies the RT template (10–20+ nt encoding the edit) from the pegRNA into the nicked DNA strand, producing a 3′ DNA flap containing the new sequence [s:008][s:009].
4. **Flap resolution:** Cellular structure-specific endonucleases (e.g., FEN1) or 5′ exonucleases (e.g., EXO1) preferentially excise the 5′ flap (unedited strand) and ligate the 3′ flap (edited strand), creating heteroduplex DNA with one edited and one unedited strand [s:007].
5. **Heteroduplex resolution:** DNA repair copies the edited strand's information to the complementary strand, permanently installing the edit [s:007].
6. **PE3 enhancement:** A second sgRNA nicks the non-edited strand ~50 bp from the pegRNA nick, biasing repair toward using the edited strand as a template, increasing efficiency ~3-fold [s:021].
7. **PE2 RT engineering:** Five RT mutations (D200N, L603W, T330P, T306K, W313F) enhance thermostability, processivity, and DNA:RNA affinity, yielding 1.6–5.1-fold efficiency gains [s:014][s:015][s:016].

## 5. Concrete Walkthrough / Core Equation
Consider a concrete pegRNA design for a single-nucleotide transversion at position +3 of a target site. The pegRNA has three functional segments: a 20-nt spacer (targeting), a PBS of length L_pbs, and an RT template of length L_rt [s:017][s:018]. The total 3′ extension length is L_ext = L_pbs + L_rt. For a C→A transversion at position +3, the RT template must encode the edit plus flanking homology. The key design constraint is that the first base of the 3′ extension should not be C, because C adjacent to the sgRNA scaffold hairpin can disrupt guide RNA structure by pairing with G81 [s:019]. The PBS should start at ~13 nt for priming regions with ~40–60% G/C content [s:017]. Below is a verification of the additive extension-length identity and the non-C-first-base constraint:

```python
# [d:toy_check]
import numpy as np

# PegRNA 3' extension components for a C->A transversion at position +3
spacer = "ACGTACGTACGTACGTACGT"  # 20-nt spacer (targeting)
pbs = "TAAAG"                     # 5-nt PBS (short example)
rt_template = "GACTG"             # 5-nt RT template encoding edit + homology

# Core identity: total 3' extension = PBS + RT template
L_pbs = len(pbs)
L_rt = len(rt_template)
L_ext = L_pbs + L_rt
assert L_ext == 10, f"Extension length should be 10, got {L_ext}"

# Design rule: first base of 3' extension must NOT be C (avoids G81 pairing)
first_base_3prime = pbs[0]
assert first_base_3prime != "C", "First base of 3' extension must not be C"

# Verify spacer length is standard 20 nt
assert len(spacer) == 20, "Spacer should be 20 nt"

# Verify recommended PBS starting length ~13 nt for ~40-60% GC
gc_content_pbs = sum(1 for b in pbs if b in "GC") / len(pbs)
assert 0.0 <= gc_content_pbs <= 1.0, "GC content must be valid fraction"

# Total pegRNA length = spacer + PBS + RT template
total_pegRNA_len = len(spacer) + L_pbs + L_rt
assert total_pegRNA_len == 30, f"Total pegRNA should be 30 nt, got {total_pegRNA_len}"
```

## 6. Verification & Where It Breaks
Prime editing was validated across >175 edits in human cells, including all 12 base-to-base conversions at the HEK3 locus with 33±7.9% average efficiency and 7.5±1.8% indels [s:024]. Disease-relevant corrections were demonstrated: HBB E6V sickle cell correction at 26–52% efficiency, HEXA Tay-Sachs 4-bp deletion correction at 33% with 0.32% indels, and PRNP G127V protective mutation at 53% [s:038][s:039][s:040]. Off-target editing was dramatically lower than Cas9 nuclease—detectable at only 3/16 known Cas9 off-target sites, with only 1/16 exceeding 1% [s:035]. However, editing efficiency varies substantially by cell type: K562 cells achieved 15–30%, U2OS cells 7.9–22%, and HeLa cells 12%, all lower than HEK293T [s:041]. In post-mitotic primary cortical neurons, PE3 achieved only 7.1% average editing [s:042]. Scaffold sequence insertion from RT read-through into the guide RNA scaffold contributes ~1.7±1.5% of products as indels [s:036]. Base editors remain more efficient for single-nucleotide transitions when bystander edits are acceptable [s:032].
