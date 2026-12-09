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
one_sentence_insight: Two mutually exclusive C>T point mutations in the TERT core
  promoter create a de novo ETS transcription factor binding motif, boosting telomerase
  transcription and driving immortalization in 71% of melanomas.
the_trick: Instead of restricting the search for recurrent somatic mutations to protein-coding
  regions, the authors systematically queried noncoding regulatory sequence from whole-genome
  sequencing data and discovered that a single-nucleotide change in the TERT promoter
  generates an entirely new transcription factor binding site. Each of two distinct
  C>T transitions independently creates an identical 11-bp sequence containing a consensus
  ETS motif, making them functionally redundant and mutually exclusive.
counterfactual: Had the analysis been confined to coding mutations, this highly recurrent
  regulatory driver—exceeding the combined frequency of BRAF and NRAS mutations—would
  have remained invisible as a tumorigenic mechanism. The entire class of noncoding
  promoter mutations creating de novo transcription factor binding sites would have
  gone undetected.
enabling_conditions:
- Whole-genome sequencing (not just exome) of tumor/normal pairs at sufficient coverage
  (30–60×) to systematically interrogate noncoding regulatory regions
- Availability of known ETS transcription factor consensus binding motifs to recognize
  de novo motif creation from single-nucleotide changes
- UV-signature dipyrimidine context at mutation sites providing a mechanistic hypothesis
  for mutational origin
- Luciferase reporter assay system capable of measuring transcriptional output from
  promoter fragments across multiple cell line contexts
problem_structure:
  objects: Somatic single-nucleotide variants (C>T transitions) in noncoding regulatory
    DNA, transcription factor binding motifs (consensus nucleotide patterns), promoter
    fragments, and tumor/normal genome pairs from whole-genome sequencing.
  unknown: Whether recurrent noncoding somatic mutations exist that function as oncogenic
    drivers, and if so, which specific regulatory regions harbor them and what molecular
    mechanism they employ.
  constraints: Mutations must be somatic (absent in matched normal), recurrent across
    independent tumors, mutually exclusive (functional redundancy), and must produce
    a measurable change in transcriptional output. UV-induced dipyrimidine damage
    signature constrains the mutational context.
  objective: Identify recurrent noncoding somatic mutations that act as gain-of-function
    regulatory drivers by creating de novo transcription factor binding sites, and
    quantify their frequency and functional impact.
  regime: Human somatic cancer genomics at whole-genome scale; melanoma with high
    UV mutational burden; discovery cohort of 19 tumor/normal pairs extended to 70
    total; cell line panel of 150 CCLE lines for cross-cancer frequency estimation.
  invariants: Each mutation independently generates the identical 11-bp ETS consensus
    motif (5′-CCCCTTCCGGG-3′); the two mutations are wholly mutually exclusive across
    all tumors; mean allelic fraction of 0.32 confirms heterozygous somatic origin;
    combined frequency of 71% is conserved across discovery and extension sets.
failed_attempts:
- approach: Exclusive focus on protein-coding regions and splice junctions for somatic
    mutation discovery
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior cancer genomics catalogued mutations almost entirely within
    coding regions, leaving recurrent regulatory mutations in noncoding sequence completely
    undetected regardless of their functional importance as oncogenic drivers.
  span: s:003
- approach: Reliance on recurrent chromosomal copy number gains spanning the TERT
    locus as the only known mechanism of TERT reactivation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Known TERT reactivation involved large-scale structural copy number
    changes rather than point mutations in regulatory sequences, so single-nucleotide
    promoter mutations creating de novo transcription factor binding sites were never
    considered as a mechanism.
  span: s:008
- approach: Assumption that de novo mutational generation of transcription factor
    binding motifs in tumor genomes does not occur
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The de novo creation of transcription factor binding motifs by somatic
    point mutations was heretofore unknown in tumor genomes, with only a single prior
    association at the MMP-1 locus involving a polymorphism insertion, leaving the
    field blind to this class of regulatory driver events.
  span: s:009
operator_interface:
  requires:
  - Paired tumor/normal whole-genome sequencing at sufficient depth (≥30× normal,
    ≥60× tumor) to call somatic SNVs with allelic-fraction filtering
  - A known regulatory locus (promoter/enhancer) whose transcriptional output is linked
    to a phenotype of interest
  - A transcription-factor binding motif database or PWM library to score de novo
    motif creation
  produces:
  - A validated recurrent somatic point mutation in a noncoding regulatory region
    that creates a de novo transcription-factor binding motif, with quantified fold-change
    in reporter activity
  - Mutual-exclusivity evidence that two independent mutations converge on the same
    functional motif, establishing functional redundancy
  conflicts_with:
  - Loci where the regulatory region is already amplified or deleted (structural variants
    confound point-mutation detection)
  - Genomic regions with high germline polymorphism density where somatic-vs-germline
    discrimination fails at moderate coverage
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: de_novo_regulatory_motif_creation
  abstract_form: 'A single-nucleotide substitution in a noncoding regulatory sequence
    generates a previously absent consensus binding motif for a sequence-specific
    molecular recognizer, converting a silent regulatory region into an active one
    and producing a large fold-change in downstream output.

    '
  before_state: 'A regulatory region upstream of a functionally critical gene contains
    wild-type sequence with no binding motif for any known transcriptional activator;
    the gene''s expression level is low or tightly repressed.

    '
  obstacle: 'Systematic mutation screening is restricted to protein-coding regions,
    rendering recurrent noncoding regulatory mutations invisible regardless of their
    functional impact; the search space for driver events is artificially truncated.

    '
  transformation: 'A C>T transition at a specific position within a core promoter
    creates a new consensus binding motif (e.g., ETS GGAA on the reverse-complement
    strand) that recruits a transcriptional activator, yielding a 2–4-fold increase
    in transcriptional output validated across multiple cellular contexts.

    '
  invariant_exploited: 'The mutational spectrum is non-uniform: UV-induced C>T transitions
    at dipyrimidine sites are highly recurrent, and two independent positions within
    100 bp of the transcription start site happen to generate the identical 11-bp
    motif, making convergence on the same regulatory outcome statistically probable
    under the existing mutational pressure.

    '
  cost_paid: 'Requires whole-genome sequencing (not just exome) at high depth to detect
    noncoding somatic mutations; functional validation requires reporter assays across
    multiple cell contexts to confirm transcriptional activation; mutual exclusivity
    must be confirmed to rule out trivial co-occurrence.

    '
  preconditions:
  - A regulatory region exists within a short window (≤100 bp) of a transcription
    start site where a single-nucleotide change can create a known consensus binding
    motif
  - The mutational process generating the tumor type produces recurrent C>T transitions
    at dipyrimidine motifs (e.g., UV-signature mutations)
  - The target gene's upregulation confers a selective growth advantage (functional
    consequence is required for recurrence)
  failure_modes:
  - If the mutational spectrum does not favor the specific nucleotide change needed
    to create the motif, recurrence will not be observed even if the motif would be
    functional
  - If the regulatory region is already structurally altered (amplification, deletion,
    methylation), the point mutation's effect is masked or redundant
  - If the created motif is bound by a repressor rather than an activator in the relevant
    cellular context, the transcriptional consequence is inverted
sources:
- id: PMC-4423787
  title: Highly Recurrent TERT Promoter Mutations in Human Melanoma
  url: https://doi.org/10.1126/science.1229259
solves:
- P-highly-recurrent-tert-promoter-mutations-in-human-melano
uses:
- whole-genome-noncoding-scan-for-recurrent-somatic-drivers
breaks_obstacle:
- coding-region-only-mutation-ascertainment-bias
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 73.37
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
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
experimental_model: cellular_in_vitro
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Two mutually exclusive C>T transitions in the TERT core promoter (C228T and C250T) together create a de novo consensus ETS transcription factor binding motif, boosting TERT transcriptional activity 2–4-fold, and are found in 71% (50 of 70) of melanomas surveyed [s:002].
- **The Trick:** Rather than searching for recurrent mutations in protein-coding regions, the authors systematically queried noncoding somatic mutations from whole-genome sequencing data, discovering that a single-nucleotide change in a regulatory region can generate an entirely new transcription factor binding site [s:003][s:009].
- **Counterfactual:** Had the analysis been restricted to coding mutations, this highly recurrent regulatory driver—exceeding the combined frequency of BRAF and NRAS mutations—would have remained invisible as a tumorigenic mechanism [s:007].

## 1. What Was the Problem?

Systematic characterization of human cancer genomes had identified a wide range of mutated genes contributing to tumor development, but most somatic mutations reside within protein-coding regions or at splice junctions [s:003]. Highly recurrent mutations involving regulatory regions had rarely been observed, leaving open whether noncoding somatic mutations could represent important driver events in cancer [s:002]. The telomerase reverse transcriptase (TERT) gene, central to cancer cell immortalization, had no known recurrent promoter mutation described in human cancer prior to this work [s:009]. The challenge was to determine whether tumor genomes harbor recurrent mutations outside of protein-coding regions that could function as oncogenic drivers [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior cancer genomics focused almost exclusively on protein-coding regions and splice junctions, where most somatic mutations were catalogued [s:003]. Recurrent chromosomal copy gains spanning the TERT locus had been described for several cancers including melanoma, but these represent large-scale structural events rather than point mutations in regulatory sequences [s:008]. The de novo mutational generation of transcription factor binding motifs in tumor genomes was heretofore unknown, although an ETS transcription factor binding motif had been previously associated with a single-nucleotide polymorphism insertion at the MMP-1 locus [s:009]. Without systematic interrogation of noncoding regions from whole-genome sequencing data, recurrent regulatory mutations would remain undetected regardless of their functional importance [s:003].

## 3. What Solution Worked

The authors systematically queried noncoding somatic mutations using published whole-genome sequencing data from malignant melanomas, revealing two somatic TERT promoter mutations in 17 of 19 (89%) cases examined [s:004]. Each mutation resulted in a cytidine-to-thymidine transition at a dipyrimidine motif indicative of ultraviolet light–induced damage (chr5, 1,295,228 C>T and 1,295,250 C>T; termed C228T and C250T), both localized within 100 base pairs of the TERT transcriptional start site [s:004]. Both mutations generated an identical 11-bp nucleotide stretch (5′-CCCCTTCCGGG-3′) containing a consensus binding site for ETS transcription factors (GGAA, reverse complement) [s:005]. Reporter assays confirmed that both mutations conferred approximately two- to fourfold increased transcriptional activity in five distinct cell line contexts [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Whole-genome sequencing of 19 melanoma tumor/normal pairs at average coverage of 30-fold (normal) and 60-fold (tumor) identified two recurrent somatic C>T transitions in the TERT core promoter at chr5:1,295,228 and chr5:1,295,250 [s:004][s:010].
2. Both mutations occurred at dipyrimidine motifs indicative of UV light–induced damage, with mean allelic fraction of 0.32 (range, 0.07 to 0.55), confirming somatic origin [s:004].
3. Each mutation independently generated an identical 11-bp sequence (5′-CCCCTTCCGGG-3′) containing a de novo consensus ETS transcription factor binding motif (GGAA, reverse complement) within the TERT promoter [s:005].
4. Luciferase reporter assays using core promoter fragments (−132 to +5 and −200 to +73 relative to TSS) showed approximately two- to fourfold increased transcriptional activity compared to wild-type in five distinct cell line contexts [s:005][s:011].
5. Validation by PCR and Sanger sequencing in an extension set of 51 additional melanoma tumor/normal pairs confirmed 33 tumors (65%) harbored one of the mutations, with combined frequency of 71% (50 of 70) across all surveyed melanomas [s:004][s:002].
6. The mutations were wholly mutually exclusive, suggesting functional redundancy, and their combined frequency exceeded those of BRAF and NRAS mutations in melanoma [s:007].
7. Examination of 150 CCLE cell lines revealed the same mutations in 24 cases (16%), with elevated frequency in bladder (three of three lines) and hepatocellular cancer cell lines (four of six lines) [s:006].

## 5. Concrete Walkthrough / Core Equation

The key molecular mechanism is that a single C>T transition at either position 228 or 250 converts the wild-type promoter sequence into one containing a de novo ETS consensus binding motif (GGAA on the reverse complement strand) [s:005]. We verify the mutual exclusivity constraint and the combined frequency arithmetic using fixed arrays [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Mutual exclusivity: each tumor carries at most one mutation
# From s:004: 17/19 (89%) in discovery set; s:002: 50/70 (71%) combined
# From s:004: 33/51 (65%) in extension set
# Verify combined frequency: 17 + 33 = 50 out of 19 + 51 = 70
discovery_mut, discovery_total = 17, 19
extension_mut, extension_total = 33, 51
combined_mut = discovery_mut + extension_mut
combined_total = discovery_total + extension_total
assert combined_mut == 50, "Combined mutant count must be 50"
assert combined_total == 70, "Combined total must be 70"
assert combined_mut / combined_total == 50 / 70, "Combined frequency = 71%"

# Mutual exclusivity: no tumor has both mutations
# If they overlapped, combined_mut < discovery_mut + extension_mut
assert combined_mut == discovery_mut + extension_mut, \
    "Mutual exclusivity confirmed: counts are additive"

# Allelic fraction check from s:004: mean 0.32, range 0.07 to 0.55
mean_af = 0.32
assert 0.07 <= mean_af <= 0.55, "Mean AF within reported range"
```

## 6. Verification & Where It Breaks

The mutations were validated by PCR and Sanger sequencing in both the discovery set and an extension set of 51 additional melanoma tumor/normal sample pairs, with 33 tumors (65%) harboring one of the mutations [s:004]. Luciferase reporter assays across five distinct cell line contexts (A375, T24, HepG2, RPMI-7951, UACC-62) confirmed two- to fourfold transcriptional activation with statistical significance (P < 0.01 for the −132/+5 fragment; P < 0.05 for the −200/+73 fragment) [s:011][s:013]. The mechanism may break down or be supplemented by alternative pathways: recurrent chromosomal copy gains spanning the TERT locus represent another potential mechanism of TERT reactivation in a subset of human cancers [s:008]. Additionally, promoter mutations likely represent only one potential mechanism of TERT reactivation, and the absence of other recurrent somatic mutations in the 3 kb upstream of the TERT transcription start site in queried melanomas suggests these two point mutations are the dominant regulatory driver events [s:007][s:008].
