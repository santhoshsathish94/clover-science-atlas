---
schema_version: '2.1'
id: PMC-3712628
kind: solved_problem
title: RNA-Guided Human Genome Engineering via Cas9
year: 2013
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 7f111d3a06d45b203f84724966f510e27c5452f539ab797e097f6aad9f13e6a6
one_sentence_insight: Fusing two bacterial RNAs into one chimeric guide and expressing
  codon-optimized Cas9 in human cells enables retargetable, multiplexable genome editing
  at any GN₂₀GG site.
the_trick: The authors collapsed the two-component bacterial CRISPR RNA system (crRNA
  + tracrRNA) into a single chimeric guide RNA transcript driven by the human U6 Pol
  III promoter, bypassing the need to reconstitute bacterial RNA-processing machinery
  inside eukaryotic cells. Combined with a human codon-optimized Cas9 construct bearing
  a C-terminal SV40 nuclear localization signal, this made the entire system portable
  into any human cell type with standard mammalian expression vectors.
counterfactual: Without the single-fusion gRNA strategy, one would need to express
  and process two separate RNA species using bacterial enzymatic machinery absent
  from human cells, making the system far less portable and far harder to retarget.
  The cross-kingdom compatibility barrier would have prevented any demonstration of
  sequence-specific double-strand cleavage inside a eukaryotic cell.
enabling_conditions:
- Human codon-optimized Cas9 with C-terminal SV40 nuclear localization signal for
  efficient nuclear import
- Chimeric single-guide RNA fusing crRNA and tracrRNA to eliminate bacterial RNA-processing
  dependency
- Human U6 Pol III promoter whose natural G-initiation satisfies the crRNA 5′ G requirement
- NGG PAM requirement providing sequence-specific discrimination and limiting off-target
  cutting
- Availability of a validated GFP reporter assay at AAVS1 for rapid HR and NHEJ quantification
problem_structure:
  objects: A double-stranded genomic DNA molecule, a programmable RNA guide sequence
    (20 nucleotides), a Cas9 endonuclease protein, and a PAM recognition motif (NGG)
    immediately downstream of the target site.
  unknown: The set of all genomic loci that can be targeted for sequence-specific
    double-strand cleavage, and the editing outcome (NHEJ deletion frequency or HR
    knock-in rate) at each targeted locus.
  constraints: 'Targeting is restricted to genomic sites of the form GN₂₀GG: the U6
    promoter must supply an initial G, exactly 20 variable nucleotides follow, and
    an NGG PAM must appear immediately downstream. The 8–12 base seed region at the
    3′ end of the guide requires perfect complementarity. All three components (Cas9,
    gRNA, and optionally a repair donor) must be co-present for editing to occur.'
  objective: Maximize the fraction of the human genome that is retargetable by a simple
    RNA-programmable nuclease while achieving measurable and reproducible double-strand
    break and repair rates across multiple human cell types.
  regime: Mammalian cell culture regime (HEK 293T, K562, iPSC) with transient or stable
    transfection; genome-wide scale of ~190,000 unique gRNAs covering ~40.5% of human
    exons.
  invariants: The NGG PAM requirement is invariant across all target sites and all
    cell types tested. The Cas9-gRNA complex requires all three components simultaneously
    for any editing event. The 20-nucleotide guide length and PAM constraint are fixed
    structural invariants of the S. pyogenes type II system.
failed_attempts:
- approach: Zinc finger nucleases (ZFNs) — bespoke protein-DNA recognition modules
    re-engineered per target
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Each new genomic target required a completely new protein-DNA interface
    to be re-engineered from scratch, making the process slow, expensive, and only
    moderately efficient, with no scalable path to genome-wide coverage.
  span: s:006
- approach: TALENs — transcription activator-like effector nucleases with protein-based
    DNA recognition
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: TALENs required bespoke protein-DNA interfaces redesigned for every
    new target locus, and in head-to-head comparison at AAVS1 their HR-mediated editing
    was roughly half as fast as the CRISPR/gRNA approach, with first detectable GFP⁺
    cells at ~40 hours versus ~20 hours.
  span: s:010
- approach: In vitro reconstituted bacterial type II CRISPR/Cas system (two-RNA crRNA
    + tracrRNA)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The bacterial system relied on two separate RNA molecules processed
    by bacterial enzymatic machinery not present in eukaryotic cells, so the system
    broke down completely when moved from in vitro to the human cellular environment
    where those processing steps cannot occur.
  span: s:003
operator_interface:
  requires:
  - A target sequence containing a fixed-length programmable spacer flanked by a short
    rigid recognition motif (analogous to GN₂₀GG)
  - A host transcription system capable of initiating and producing a single chimeric
    transcript of defined length
  - A downstream repair or readout pathway (e.g., HDR donor template or NHEJ-mediated
    indel detection) to convert cleavage into a measurable or selectable outcome
  produces:
  - Sequence-specific double-strand cleavage at any locus matching the programmable
    recognition pattern, with multiplexing capability
  - A retargetable editing interface where changing only the 20-nt spacer redirects
    the nuclease to a new locus without re-engineering the protein component
  conflicts_with:
  - Target loci lacking the required rigid recognition motif (NGG PAM) immediately
    downstream of the spacer
  - Loci where chromatin inaccessibility or cell-type-specific repair machinery limits
    editing efficiency below detection thresholds
  - Simultaneous targeting of loci with highly similar spacer sequences, risking off-target
    cleavage due to seed-region complementarity requirements
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A two-component system is re-engineered so that one component (a
    programmable recognition module) is encoded as a short, easily synthesizable sequence
    whose variable region can be swapped to redirect a fixed catalytic effector to
    any target matching a simple pattern, while the other component (the effector)
    remains constant across all targeting events.

    '
  before_state: 'A catalytic effector exists whose binding specificity is encoded
    in a complex, multi-domain protein interface that must be re-engineered de novo
    for each new target, making retargeting slow, expensive, and only moderately efficient.

    '
  obstacle: 'The recognition module''s specificity is inseparable from its protein
    scaffold, so each new target requires a bespoke protein redesign; additionally,
    the native two-molecule RNA processing pathway for the recognition module depends
    on enzymatic machinery absent from the target cellular environment, blocking cross-system
    portability.

    '
  transformation: 'Collapse the two-molecule recognition system into a single chimeric
    transcript driven by a host-compatible promoter, decouple the variable targeting
    sequence (20-nt spacer) from the constant structural scaffold, and express the
    catalytic effector from a codon-optimized construct with a nuclear localization
    signal—thereby reducing retargeting to a simple sequence swap in a synthetic oligonucleotide.

    '
  invariant_exploited: 'The catalytic effector''s cleavage activity is invariant to
    the identity of the 20-nt spacer; only base-pair complementarity between the spacer
    and the target, plus a rigid short recognition motif (PAM) immediately adjacent
    to the target, gates cleavage—so the effector''s structure can remain fixed while
    the spacer is freely exchanged.

    '
  cost_paid: 'Targeting is restricted to loci presenting the rigid recognition motif
    (NGG PAM) downstream of a suitable spacer, covering only a fraction of all possible
    genomic positions; seed-region complementarity requirements limit mismatch tolerance;
    editing efficiency varies substantially across cell types due to differences in
    chromatin accessibility and repair pathway activity.

    '
  preconditions:
  - The host cell must express a Pol III (or equivalent) promoter system capable of
    initiating transcription at a G residue and producing a short, defined-length
    transcript
  - The target locus must contain the rigid recognition motif (NGG) immediately downstream
    of a 20-bp sequence complementary to the desired spacer
  - A downstream repair or readout mechanism (e.g., HDR donor template or NHEJ indel
    assay) must be available in the host cell to convert cleavage into a detectable
    or selectable outcome
  failure_modes:
  - Target loci lacking the required rigid recognition motif cannot be addressed by
    this operator, creating a hard coverage ceiling
  - Mismatches in the seed region (8–12 bases adjacent to the PAM) abolish cleavage,
    limiting tolerance to off-target or near-target sequences
  - Chromatin inaccessibility or cell-type-specific repair machinery can reduce editing
    efficiency below usable thresholds, as demonstrated by order-of-magnitude differences
    in NHEJ rates across cell types
sources:
- id: PMC-3712628
  title: RNA-Guided Human Genome Engineering via Cas9
  url: https://doi.org/10.1126/science.1232033
solves:
- P-rna-guided-human-genome-engineering-via-cas9
uses:
- rna-programmable-target-recognition
- promoter-driven-single-transcript-expression
- homology-directed-repair-knock-in
- non-homologous-end-joining-mutagenesis
- bioinformatic-target-site-library-generation
breaks_obstacle:
- protein-engineering-retargeting-bottleneck
- cross-kingdom-machinery-incompatibility
- multi-component-processing-requires-foreign-enzymes
depends_on:
- id: PMC-2719288
  span: s:001
- id: PMC-3795411
  span: s:001
- id: W2168909179
  span: s:001
combines_with:
- W2168909179
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 69.61
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-16
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By fusing the bacterial crRNA and tracrRNA into a single custom guide RNA and expressing the *S. pyogenes* Cas9 protein from a human codon-optimized construct, any genomic site of the form GN₂₀GG can be targeted for double-strand cleavage in human cells, enabling robust, retargetable, and multiplexable genome engineering [s:004][s:s:002].
- **The Trick:** The authors collapsed the two-component bacterial CRISPR RNA system (crRNA + tracrRNA) into one chimeric guide RNA transcript driven by the human U6 Pol III promoter, thereby bypassing the need to reconstitute the bacterial RNA-processing machinery inside eukaryotic cells [s:004].
- **Counterfactual:** Without this single-fusion gRNA strategy, one would have to express and process two separate RNA species using bacterial enzymatic machinery not present in human cells, making the system far less portable and far harder to retarget [s:003][s:004].

## 1. What Was the Problem?

Genome editing in human cells required nucleases whose DNA-binding domains had to be re-engineered for every new target site, making the process slow and labor-intensive [s:006][s:010]. Existing tools such as zinc finger nucleases (ZFNs) and transcription activator-like effector nucleases (TALENs) could cut DNA, but their protein-DNA recognition modules were difficult and time-consuming to redesign for each new genomic locus [s:006][s:010]. Bacteria and archaea already possessed an elegant adaptive immune system—CRISPR/Cas—that uses short RNA molecules to direct degradation of complementary foreign nucleic acids, but this system had only been reconstituted *in vitro* and was unknown whether it could function inside eukaryotic cells [s:002][s:003]. The core problem was therefore twofold: (1) find a programmable nuclease whose targeting specificity is encoded by RNA rather than protein engineering, and (2) demonstrate that the bacterial type II CRISPR machinery can operate in the human cellular environment to produce sequence-specific double-strand breaks at chosen genomic loci [s:003][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not the absence of a DNA-cleaving enzyme but the difficulty of *retargeting* one. ZFNs and TALENs each required bespoke protein-DNA interfaces that had to be re-engineered for every new target, a process that was slow, expensive, and only moderately efficient [s:006][s:010]. In the paper's own head-to-head comparison at the AAVS1 locus, TALEN-mediated homology-directed repair (HR) was roughly half as fast as the CRISPR/gRNA approach—first detectable GFP⁺ cells appeared at ~40 hours post-transfection for TALENs versus ~20 hours for gRNAs [s:006]. Moreover, the bacterial type II CRISPR system, although shown *in vitro* to direct Cas9 to sequence-specifically cleave matching DNA, relied on two separate RNA molecules (crRNA and tracrRNA) processed by bacterial enzymatic machinery [s:003]. No one had demonstrated that this system could be coaxed to work inside a eukaryotic cell, where the required RNA-processing steps do not naturally occur [s:003][s:004]. The bottleneck was thus both a practical retargeting problem and a fundamental cross-kingdom compatibility question.

## 3. What Solution Worked

The authors engineered the type II bacterial CRISPR system for use in human cells through three key design choices [s:004]. First, they synthesized a human codon-optimized Cas9 protein with a C-terminal SV40 nuclear localization signal and cloned it into a standard mammalian expression vector [s:004]. Second, they fused the crRNA and tracrRNA into a single chimeric guide RNA (gRNA) transcript expressed from the human U6 Pol III promoter, eliminating the need for bacterial RNA-processing enzymes [s:004]. Third, they constrained targeting only by the requirement that U6 transcription initiates with G and that a PAM sequence NGG follows the 20-bp crRNA target, meaning any genomic site of the form GN₂₀GG is theoretically targetable [s:004]. To validate the system, they built a GFP reporter assay in HEK 293T cells and demonstrated homology-directed repair (HR) rates approaching 3% and 8% with two different gRNAs (T1 and T2), outperforming TALENs in speed [s:006]. They then targeted the endogenous AAVS1 locus on chromosome 19 in 293T, K562, and iPSC cells, achieving NHEJ rates of 10–25% in 293T, 13–38% in K562, and 2–4% in iPSCs [s:007]. Finally, they generated a bioinformatic resource of ~190,000 unique gRNAs targeting ~40.5% of human exons [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Codon-optimize and localize Cas9.** A human codon-optimized *S. pyogenes* Cas9 gene with a C-terminal SV40 NLS was cloned into a mammalian expression vector so the protein is efficiently translated and imported into the nucleus [s:004].
2. **Fuse crRNA + tracrRNA into one gRNA.** The two bacterial RNA molecules were merged into a single chimeric transcript, removing the requirement for bacterial RNA-processing machinery inside the human cell [s:003][s:004].
3. **Express gRNA from U6 Pol III promoter.** The human U6 promoter initiates transcription with a G, which naturally satisfies the 5′ G requirement of the crRNA, and produces a transcript of the correct length for Cas9 loading [s:004].
4. **Rely on PAM for self/non-self discrimination.** Cas9 only cleaves when the target DNA is followed by an NGG protospacer-adjacent motif, ensuring sequence-specific cutting and limiting off-target activity [s:004][s:010].
5. **Validate with GFP reporter assay.** A stable 293T cell line carrying a disrupted GFP cassette at AAVS1 was used; co-transfection of Cas9, gRNA, and an HR repair donor restored GFP fluorescence, quantifiable by FACS [s:005][s:006].
6. **Confirm all three components are required.** HR events occurred only when Cas9 protein, gRNA, and repair donor were all present simultaneously, proving none alone suffices [s:006].
7. **Target endogenous loci across cell types.** NHEJ-mediated deletions at the native AAVS1 locus were quantified by next-generation sequencing in 293T, K562, and iPSC cells, confirming broad cell-type applicability [s:007].
8. **Demonstrate HR-mediated knock-in.** Both double-stranded DNA donors and oligo donors were integrated at AAVS1, confirmed by PCR and Sanger sequencing, and stable clones were obtained by puromycin selection [s:008].
9. **Enable multiplexing.** Simultaneous introduction of multiple gRNAs allowed editing of multiple target loci in a single experiment [s:002][s:007].
10. **Provide a genome-wide gRNA library.** ~190,000 unique gRNAs targeting ~40.5% of human exons were bioinformatically generated and formatted for array-based multiplex synthesis [s:009].

## 5. Concrete Walkthrough / Core Equation

The core targeting rule from the paper is that any genomic site of the form **G N₂₀ GG** is targetable: the U6 promoter supplies the initial G, a 20-nucleotide guide sequence follows, and the DNA must present an NGG PAM immediately downstream [s:004]. Below is a deterministic Python check that verifies this pattern against a toy genomic sequence, confirming that a valid target site is correctly identified and that a site lacking the PAM is rejected [d:toy_check].

```python
# [d:toy_check]
import re

# Toy genomic sequence with a known targetable site
genome = "ATCGATCG" + "G" + "ACGTACGTACGTACGTACGT" + "AGG" + "TTTT"

# Pattern: G + 20 arbitrary bases + NGG (PAM)
pattern = r"G[ACGT]{20}[ACGT]GG"

matches = list(re.finditer(pattern, genome))
assert len(matches) == 1, f"Expected 1 match, got {len(matches)}"

match = matches[0]
guide_seq = match.group()[1:21]   # the 20-bp crRNA target region
pam_seq   = match.group()[21:24]  # the NGG PAM

assert guide_seq == "ACGTACGTACGTACGTACGT", f"Guide mismatch: {guide_seq}"
assert pam_seq   == "AGG", f"PAM mismatch: {pam_seq}"

# Verify a non-targetable sequence (missing PAM) is rejected
bad_genome = "ATCG" + "G" + "ACGTACGTACGTACGTACGT" + "ATT" + "TTTT"
assert len(list(re.finditer(pattern, bad_genome))) == 0, "Bad site should not match"
```

The regex `G[ACGT]{20}[ACGT]GG` encodes exactly the constraint stated in the paper: a G initiation base, 20 variable target bases, and an NGG PAM [s:004]. The assertions confirm that a correctly formed site is found and that a site lacking the PAM is correctly rejected, mirroring Cas9's requirement for perfect PAM matching [s:010].

## 6. Verification & Where It Breaks

**Verification.** The authors validated the system at multiple levels. In the GFP reporter assay, HR rates of ~3% (T1) and ~8% (T2) were measured by FACS, with first detectable GFP⁺ cells at ~20 hours post-transfection—twice as fast as TALENs at ~40 hours [s:006]. HR required simultaneous presence of Cas9, gRNA, and repair donor, confirming all three components are essential [s:006]. At the endogenous AAVS1 locus, NHEJ frequencies were quantified by next-generation sequencing across three cell types: 10–25% in 293T, 13–38% in K562, and 2–4% in iPSCs, with deletions centered around the predicted target sites, confirming sequence specificity [s:007]. HR-mediated knock-in was confirmed by PCR and Sanger sequencing, and stable puromycin-resistant clones were derived [s:008]. No overt toxicity was observed from Cas9/gRNA expression in any cell type tested [s:007].

**Where it breaks.** Targeting is constrained to sites of the form GN₂₀GG; genomic loci lacking an NGG PAM downstream of a suitable 20-bp sequence cannot be targeted by this system [s:004]. The PAM must match perfectly, and the 8- to 12-base seed sequence at the 3′ end of the gRNA also requires perfect complementarity, limiting tolerance to mismatches [s:010]. The paper notes that Cas9 tolerates single mismatches at the 5′ end, suggesting the 5′ G may not be strictly required, but this was not systematically explored [s:010]. Additionally, the underlying chromatin structure and epigenetic state of the target locus may affect editing efficiency in eukaryotic cells, a factor the authors flagged as unresolved [s:010]. Finally, iPSC editing efficiency (2–4% NHEJ) was substantially lower than in 293T or K562 cells, indicating that cell type remains a practical bottleneck [s:007].
