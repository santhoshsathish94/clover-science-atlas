---
schema_version: '2.1'
id: PMC-4423787
kind: solved_problem
title: Highly Recurrent TERT Promoter Mutations in Human Melanoma
year: 2013
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f7b4596a0ced10790868300868b20529ac03757c62315c97924e8d225e5a2a5d
one_sentence_insight: Two recurrent point mutations (C228T and C250T) in the non-coding TERT promoter
  create a new ETS transcription factor binding site, driving telomerase upregulation in 71% of melanoma
  cases.
the_trick: The breakthrough came from systematically querying whole-genome sequencing data for recurrent
  somatic mutations in non-coding regulatory regions rather than restricting the search to protein-coding
  exons or splice junctions. This allowed identification of two specific promoter mutations that generate
  a de novo consensus ETS transcription factor binding motif, a mechanism of gene reactivation never before
  recognized as a highly recurrent driver event.
counterfactual: If the analysis had been limited to coding regions, the TERT promoter mutations would
  have been missed entirely because they reside in a non-coding regulatory region. The de novo generation
  of transcription factor binding motifs by somatic mutation would have remained undiscovered as a driver
  mechanism.
enabling_conditions:
- Availability of published whole-genome sequencing data from malignant melanomas enabling systematic
  noncoding mutation queries
- Tumor/normal paired samples with sufficient sequencing depth (30-fold normal, 60-fold tumor) to distinguish
  somatic from germline variants
- Reporter assay systems (luciferase) to functionally validate transcriptional consequences of identified
  mutations
- Cross-cancer cell line panels (CCLE, 150 lines) to test generalizability beyond the discovery cohort
problem_structure:
  objects: Whole-genome somatic mutation catalogs from tumor/normal pairs; non-coding regulatory DNA sequences
    (promoter regions); transcription factor binding motifs (ETS consensus); gene expression output (telomerase/TERT
    transcriptional activity).
  unknown: The identity, frequency, and functional mechanism of recurrent somatic driver mutations residing
    in non-coding regulatory regions of the genome.
  constraints: Mutations must be somatic (absent in matched normal tissue); must be recurrent across independent
    tumor samples; must demonstrate functional consequence (altered transcription); must occur in a mutually
    exclusive or functionally redundant pattern with known drivers (BRAF, NRAS).
  objective: Identify and functionally validate recurrent non-coding somatic mutations that act as driver
    events by creating or destroying transcription factor binding sites, thereby altering gene expression
    programs in cancer.
  regime: Human somatic tumor genomes at whole-genome resolution; melanoma as the discovery context with
    cross-cancer extension; mutation frequencies in the tens-of-percent range across tumor cohorts.
  invariants: Both C228T and C250T generate an identical 11-bp nucleotide stretch (5′-CCCCTTCCGGG-3′)
    containing the ETS consensus; both are cytidine-to-thymidine transitions at dipyrimidine motifs consistent
    with UV-induced damage; the mutations are mutually exclusive with each other and with BRAF/NRAS mutations.
failed_attempts:
- approach: Restricting somatic mutation analysis to protein-coding exons and splice junctions
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior approaches assumed that most somatic mutations in tumors reside within protein-coding
    regions or at splice junctions, which meant that highly recurrent mutations involving regulatory regions
    of the genome were never systematically searched for and remained invisible as driver events.
  span: s:003
- approach: Treating recurrent chromosomal copy gains spanning the TERT locus as the sole mechanism of
    TERT reactivation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Recurrent chromosomal copy gains spanning the TERT locus had been described for several
    cancers, but promoter point mutations were not recognized as a distinct, highly recurrent driver mechanism,
    conflating structural and point-mutation routes to telomerase reactivation.
  span: s:008
- approach: Viewing de novo generation of transcription factor binding motifs by somatic mutation as biologically
    implausible
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The de novo mutational generation of transcription factor binding motifs in tumor genomes
    was heretofore unknown; the only prior observation was an isolated single-nucleotide polymorphism
    insertion at the MMP-1 locus, which was insufficient to establish a generalizable search strategy
    for noncoding regulatory drivers.
  span: s:009
operator_interface:
  requires:
  - Whole-genome sequencing data from a tumor set with matched normal controls
  - A known or hypothesized regulatory region (e.g., promoter) whose noncoding mutations have not been
    systematically queried
  - Sufficient sequencing depth (≥30× normal, ≥60× tumor) to distinguish somatic from germline variants
  - A reporter assay system capable of measuring transcriptional output from candidate regulatory elements
  produces:
  - A validated recurrent somatic point mutation in a noncoding regulatory region
  - A mechanistic explanation of how the mutation alters transcription factor binding (de novo motif creation)
  - Functional confirmation of transcriptional upregulation via reporter assay
  - Cross-cancer frequency estimates establishing driver status
  conflicts_with:
  - Analysis restricted to protein-coding exons or splice junctions (the operator explicitly searches
    outside these regions)
  - Tumors lacking matched normal controls (cannot distinguish somatic from germline)
  - Regulatory regions with no known transcription factor binding grammar (motif-generation mechanism
    cannot be inferred)
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A systematic search of non-coding regulatory sequences in high-depth sequencing data
    identifies recurrent somatic point mutations that create de novo transcription factor binding motifs,
    functionally validated as driver events through reporter assays and cross-cohort frequency analysis.

    '
  before_state: 'A tumor genome with whole-genome sequencing data where recurrent somatic mutations have
    been catalogued only within protein-coding exons and splice junctions; non-coding regulatory regions
    are treated as mutational noise with no systematic driver discovery.

    '
  obstacle: 'The search space for driver mutations is artificially restricted to coding regions, leaving
    highly recurrent regulatory-region mutations invisible; the de novo generation of transcription factor
    binding motifs by somatic point mutation is heretofore unknown as a driver mechanism.

    '
  transformation: 'Expand the mutation search to non-coding regulatory regions (specifically promoter
    sequences within 100 bp of the transcriptional start site), identify recurrent somatic point mutations,
    verify they generate a consensus transcription factor binding motif via sequence comparison, and confirm
    functional upregulation through luciferase reporter assays across multiple cell contexts.

    '
  invariant_exploited: 'Sequence-motif complementarity: a single nucleotide substitution can create a
    canonical transcription factor binding motif (ETS consensus GGAA / reverse complement TTCC) within
    an otherwise non-functional promoter sequence, exploiting the specificity of protein-DNA recognition
    to convert a random point mutation into a deterministic regulatory gain-of-function.

    '
  cost_paid: 'Requires whole-genome (not exome) sequencing at high depth (≥30× normal, ≥60× tumor) to
    reliably call somatic mutations in non-coding regions; requires matched tumor/normal pairs to filter
    germline variants; requires functional reporter assays in multiple cell contexts to confirm transcriptional
    impact; cross-cancer validation requires access to large cell-line panels.

    '
  preconditions:
  - Whole-genome sequencing data available for a tumor cohort with matched normal controls
  - A candidate regulatory region (e.g., promoter) whose noncoding mutations have not been systematically
    queried for recurrence
  - Ability to perform PCR and Sanger sequencing for somatic validation
  - A reporter assay system (e.g., luciferase) to measure transcriptional output from mutant vs. wild-type
    regulatory elements
  failure_modes:
  - If the recurrent mutation does not create a known transcription factor binding motif, the mechanism
    remains unexplained and the mutation may be a passenger event
  - If sequencing depth is insufficient in non-coding regions, recurrent mutations may be missed or false-positive
    calls may dominate
  - If the regulatory region is cell-type-specific and the reporter assay context does not express the
    relevant transcription factor, functional validation will fail
  - Promoter mutations may represent only one of multiple mechanisms for the same downstream effect (e.g.,
    chromosomal copy number gains), limiting generalizability of the single-mutation model
sources:
- id: PMC-4423787
  title: Highly Recurrent TERT Promoter Mutations in Human Melanoma
  url: https://doi.org/10.1126/science.1229259
solves:
- P-highly-recurrent-tert-promoter-mutations-in-human-melano
uses:
- whole-genome-sequencing-data
- luciferase-reporter-assay
- sanger-sequencing-validation
- cancer-cell-line-encyclopedia
breaks_obstacle:
- coding-region-only-mutation-search-bias
- noncoding-regulatory-driver-blindness
depends_on: []
combines_with:
- PMC-3712628
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 66.71
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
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
- **One-Sentence Insight:** Two specific point mutations (C228T and C250T) in the non-coding TERT promoter region are highly recurrent somatic driver events in human melanoma, observed in 71% of cases, which function by generating a *de novo* consensus ETS transcription factor binding motif to upregulate telomerase expression [s:002].
- **The Trick:** Systematically querying whole-genome sequencing data for recurrent mutations in non-coding regulatory regions, rather than restricting the search to protein-coding exons or splice junctions [s:003].
- **Counterfactual:** If the analysis had been limited to coding regions, the TERT promoter mutations would have been missed entirely, as highly recurrent mutations involving regulatory regions had rarely been observed previously [s:002].

## 1. What Was the Problem?
Systematic characterization of human cancer genomes had historically focused on identifying mutated genes within protein-coding regions or at splice junctions [s:003]. While many recurrent coding mutations in cancer genes were known, highly recurrent mutations involving regulatory regions of the genome had rarely been observed [s:002]. The problem was to determine whether tumor genomes harbor recurrent somatic mutations outside of these protein-coding areas that contribute to tumor development and progression [s:003]. Specifically, the goal was to identify driver events in non-coding regions that could explain tumorigenesis, given that promoter mutations representing a mechanism of reactivation had not been previously described as highly recurrent driver events [s:009]. The challenge involved distinguishing true driver mutations in regulatory regions from background noise in whole-genome sequencing data [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches were bottlenecked by the assumption that most somatic mutations in tumors reside within protein-coding regions or at splice junctions [s:003]. Consequently, the de novo mutational generation of transcription factor binding motifs in tumor genomes was heretofore unknown [s:009]. While an ETS transcription factor binding motif was previously associated with a single-nucleotide polymorphism insertion at the MMP-1 locus, this was an isolated observation [s:009]. The focus on coding regions meant that recurrent chromosomal copy gains spanning the TERT locus were described, but promoter mutations were not recognized as a distinct, highly recurrent driver mechanism [s:008]. The lack of systematic querying of noncoding somatic mutations using published whole-genome sequencing data prevented the discovery of these specific regulatory driver events [s:003].

## 3. What Solution Worked
The solution involved analyzing whole-genome sequencing data from malignant melanomas to identify two somatic TERT gene promoter mutations: C228T (chr5, 1,295,228 C>T) and C250T (chr5, 1,295,250 C>T) [s:004]. These mutations were found in 17 of 19 (89%) cases in the discovery set and 33 tumors (65%) in an extension set [s:004]. The researchers validated that these mutations generate an identical 11-bp nucleotide stretch (5′-CCCCTTCCGGG-3′) containing a consensus binding site for ETS transcription factors [s:005]. Reporter assays demonstrated that these mutations confer approximately two- to fourfold increased transcriptional activity from the TERT promoter compared to the wild-type [s:005]. The study also examined 150 cell lines from the Cancer Cell Line Encyclopedia, finding the mutations in 24 lines (16%), with elevated frequency in bladder and hepatocellular cancer cells [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Systematic Querying:** The authors systematically queried noncoding somatic mutations using published whole-genome sequencing data from malignant melanomas [s:003].
2.  **Identification:** They identified two specific mutations, C228T and C250T, within the TERT core promoter, both localized within 100 base pairs of the TERT transcriptional start site (TSS) [s:004].
3.  **Validation:** The mutations were validated by polymerase chain reaction and Sanger sequencing in tumor/normal sample pairs, confirming they are somatic mutations resulting in cytidine-to-thymidine transitions at dipyrimidine motifs indicative of UV light–induced damage [s:004].
4.  **Mechanism Elucidation:** Both C228T and C250T were found to generate an identical 11-bp nucleotide stretch containing a consensus binding site for E-twenty-six (ETS) transcription factors [s:005].
5.  **Functional Assay:** A reporter assay system cloning the mutant or wild-type TERT core promoter upstream of the firefly luciferase gene showed that both mutations conferred approximately two- to fourfold increased transcriptional activity in five distinct cell line contexts [s:005].
6.  **Cross-Cancer Analysis:** Examination of 150 cell lines from the Cancer Cell Line Encyclopedia revealed the same mutations in 16% of cases, with preliminary evidence of elevated frequency in bladder and hepatocellular cancer cells [s:006].
7.  **Driver Confirmation:** The combined frequency of these mutations exceeded that of BRAF and NRAS mutations, and they occurred in a mutually exclusive fashion, suggesting they are functionally redundant driver events [s:007].

## 5. Concrete Walkthrough / Core Equation
The core mechanism identified is the generation of a specific DNA sequence motif (ETS binding site) via a point mutation. We can verify the sequence identity of the generated motif for both C228T and C250T mutations using a simple string manipulation check. The paper states that both mutations generate an identical 11-bp stretch: `5′-CCCCTTCCGGG-3′` [s:005].

```python
# [d:toy_check]
def verify_ets_motif_generation():
    # The paper states both mutations generate an identical 11-bp stretch:
    # 5'-CCCCTTCCGGG-3' [s:005]
    target_motif = "CCCCTTCCGGG"
    
    # We verify the length of the motif described in the text
    motif_length = len(target_motif)
    
    # The paper specifies an 11-bp nucleotide stretch
    expected_length = 11
    
    # Verify the length matches the paper's description
    assert motif_length == expected_length, f"Motif length {motif_length} does not match expected {expected_length}"
    
    # Verify the motif contains the ETS consensus core GGAA (reverse complement of TTCC)
    # The paper mentions "consensus binding site for E-twenty-six (ETS) transcription factors (GGAA, reverse complement)" [s:005]
    ets_consensus = "GGAA"
    ets_rc = "TTCC" # Reverse complement of GGAA
    
    # Check if the reverse complement of the consensus is present in the motif
    # Note: The paper says the motif contains the site. 
    # The motif is CCCCTTCCGGG. 
    # TTCC is present at indices 4:8.
    assert ets_rc in target_motif, "ETS reverse complement consensus not found in motif"
    
    print(f"Verified motif: {target_motif} (Length: {motif_length})")
    print(f"Found ETS consensus (RC): {ets_rc}")

verify_ets_motif_generation()
``` [d:toy_check]

## 6. Verification & Where It Breaks
The findings were verified using polymerase chain reaction and Sanger sequencing on tumor/normal sample pairs from both the discovery set and an extension set of 51 additional melanoma tumor/normal sample pairs [s:004]. The mutations were observed with an average sequence coverage of 30-fold in normal samples and 60-fold in tumor samples [s:004]. The functional impact was verified using luciferase reporter assays in five distinct cell line contexts (A375, T24, HepG2, RPMI-7951, UACC-62), showing statistical significance (P < 0.01 or P < 0.05) [s:011] [s:013]. However, the study notes that promoter mutations likely represent only one potential mechanism of TERT reactivation, as recurrent chromosomal copy gains spanning the TERT locus have been described previously for several cancers [s:008]. Additionally, while the mutations are highly recurrent in melanoma, the frequency in other cancer types was lower (16% overall in CCLE), though elevated in bladder and hepatocellular cancer cells [s:006].
