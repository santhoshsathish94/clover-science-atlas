---
schema_version: '2.1'
id: PMC-3965103
kind: solved_problem
title: 'miRBase: annotating high confidence microRNAs using deep sequencing data'
year: 2013
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 7a0da2fbccc9373053f1f4a11996c4b094ddfb4cf777939eb3a981d2be4444fc
one_sentence_insight: miRBase v20 maps 305 publicly available deep sequencing data
  sets back to 24 521 annotated hairpin loci and applies five fixed structural and
  read-pattern criteria to automatically flag high confidence microRNAs.
the_trick: The team collated 305 publicly available small RNA deep sequencing data
  sets from 38 species and mapped reads to each annotated hairpin locus, then applied
  five deterministic pass/fail criteria—minimum mismatch-free read counts per arm,
  0–4 nt 3′ overhang pairing, consistent 5′ ends, hairpin folding energy below −0.2
  kcal/mol/nt, and at least 60% base-paired mature bases—to classify each locus as
  high confidence or not. This converted a subjective quality judgment into a uniform,
  automated, reproducible filter grounded in Drosha/Dicer processing signatures.
counterfactual: Without this read-pattern-based confidence system, poorly annotated
  microRNAs would continue to propagate unchecked through the database, degrading
  the quality of the entire microRNA sequence data set for downstream researchers.
  The database would remain unable to distinguish bona fide microRNAs from transcribed
  fragments or weakly supported predictions.
enabling_conditions:
- Large volumes of publicly available small RNA deep sequencing data in repositories
  such as GEO and the Short Read Archive
- A fixed, deterministic set of five structural and read-pattern criteria that mirror
  canonical Drosha/Dicer processing signatures
- Sufficient sequencing depth per species to yield enough mapped reads for statistical
  assessment of each hairpin locus
problem_structure:
  objects: Annotated microRNA hairpin loci (24 521 across 206 species), each with
    predicted 5p and 3p mature arms; publicly available small RNA deep sequencing
    read sets (305 data sets from 38 species); per-locus read-mapping statistics including
    read counts, 5′ end distributions, 3′ overhang lengths, hairpin folding energies,
    and base-pairing fractions.
  unknown: A binary confidence label (high confidence vs. not) for each annotated
    microRNA locus, determined by whether the locus's read-mapping pattern is consistent
    with genuine Drosha/Dicer processing.
  constraints: 'Each locus must satisfy all five criteria simultaneously: at least
    10 mismatch-free reads per mature arm, 0–4 nt 3′ overhang on the mature duplex,
    at least 50% of reads per arm sharing the same 5′ end, hairpin folding free energy
    below −0.2 kcal/mol/nt, and at least 60% of mature bases paired in the predicted
    hairpin. Non-canonical biogenesis pathways (Dicer-independent, Drosha-independent)
    are structurally excluded by these constraints.'
  objective: Maximize the reliability of the microRNA annotation database by identifying
    a high confidence subset whose members are consistent with canonical microRNA
    processing evidence, while making the full collection still available.
  regime: Post-genomic, deep-sequencing era where sequencing cost has dropped and
    depth has increased, enabling detection of microRNAs expressed at very low levels
    or in highly specific tissues, leading to rapid locus growth (~2/3 increase in
    3 years) and heterogeneous annotation quality across research groups.
  invariants: Canonical microRNA biogenesis produces a duplex with 2-nt 3′ overhangs
    from both arms of a hairpin; Drosha and Dicer processing leave characteristic
    read-length and positional signatures; the hairpin must fold into a stable secondary
    structure with sufficient base-pairing in the mature regions.
failed_attempts:
- approach: Peer-review-based submission without systematic post-hoc quality assessment
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: miRBase entries were submitted after publication in peer-reviewed
    journals with no automated, uniform method to assess whether a given annotation
    was consistent with genuine Drosha/Dicer processing patterns, so quality varied
    widely across submissions and no post-hoc correction mechanism existed.
  span: s:003
- approach: Heterogeneous per-group annotation stringency without cross-group calibration
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Different research groups used different stringencies of criteria
    to annotate loci as microRNAs, leading to variable quality data sets where a single
    poorly annotated microRNA could degrade the overall quality of the sequence data
    set, and there was no way to distinguish real microRNAs from fragments of other
    transcripts.
  span: s:006
- approach: Uncurated accumulation of publicly available deep sequencing data without
    mapping back to annotations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Large numbers of deep sequencing data sets were publicly available
    in databases such as GEO and the Short Read Archive, but these had not been systematically
    collated and mapped back to miRBase annotations to provide post-hoc confidence
    assessments, leaving a critical evidence source unexploited.
  span: s:008
operator_interface:
  requires:
  - A large corpus of raw observational read data mapped to candidate loci
  - A known generative processing model with characteristic structural signatures
    (e.g., overhang length, arm pairing)
  - A reference annotation set of candidate entities to be scored
  produces:
  - A binary high-confidence classification per candidate entity based on multi-criteria
    pass/fail
  - A filtered subset of entities meeting all predefined quality thresholds
  conflicts_with:
  - Entities generated by non-canonical pathways that violate the assumed processing
    signature
  - Cases where read coverage is too sparse to satisfy minimum-count thresholds despite
    true signal
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Apply a fixed set of deterministic, multi-criteria filters derived
    from a known generative model to classify each candidate entity as high-confidence
    or not, reducing heterogeneous quality assessments to a uniform pass/fail decision.

    '
  before_state: 'A heterogeneous collection of candidate entities annotated under
    variable, non-uniform criteria, with no systematic post-hoc quality assessment
    based on raw observational evidence.

    '
  obstacle: 'The absence of a uniform, automated method to evaluate whether each candidate
    entity is consistent with the expected generative processing pattern, leading
    to uncontrolled propagation of low-quality annotations.

    '
  transformation: 'Map raw observational reads to each candidate locus, then apply
    a conjunction of five fixed structural and read-pattern criteria (minimum read
    count, signature overhang pairing, 5′-end consistency, folding energy threshold,
    base-pairing fraction) to produce a binary high-confidence classification per
    entity.

    '
  invariant_exploited: 'The generative processing model produces characteristic, invariant
    signatures (e.g., 2-nt 3′ overhang, dual-arm read pairing, consistent 5′ ends)
    that are preserved across genuine instances and absent in noise or artifacts.

    '
  cost_paid: 'Requires collation of a large external corpus of raw observational data;
    excludes non-canonical instances that violate assumed signatures; coverage is
    uneven and dependent on data availability per entity; minimum-count thresholds
    may reject true positives with sparse coverage.

    '
  preconditions:
  - A known generative model with identifiable structural signatures for genuine instances
  - Sufficient raw observational data mapped to each candidate entity to evaluate
    all criteria
  - Candidate entities are discrete, enumerable loci amenable to per-locus read mapping
  failure_modes:
  - Non-canonical instances generated by alternative pathways fail one or more criteria
    despite being genuine
  - Well-established instances with naturally variable signatures (e.g., variable
    5′ ends) are incorrectly excluded
  - Entities in species or conditions with insufficient observational data coverage
    cannot be evaluated and remain unclassified
sources:
- id: PMC-3965103
  title: 'miRBase: annotating high confidence microRNAs using deep sequencing data'
  url: https://doi.org/10.1093/nar/gkt1181
solves:
- P-mirbase-annotating-high-confidence-micrornas-using-deep-
uses:
- high-throughput-read-mapping
- structural-folding-energy-evaluation
breaks_obstacle:
- annotation-quality-degradation-from-heterogeneous-criteria
- inability-to-distinguish-signal-from-noise-in-large-scale-data
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 72.72
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** miRBase v20 contains 24 521 microRNA loci from 206 species, processed to produce 30 424 mature microRNA products, and the database addresses quality by collating >300 publicly available small RNA deep sequencing data sets to assign confidence levels to each annotation [s:002][s:005].
- **The Trick:** Map publicly available deep sequencing reads to each annotated hairpin locus and apply a fixed set of structural and read-pattern criteria—such as requiring reads from both arms to pair with a 2-nt 3′ overhang—to automatically classify a locus as high confidence or not [s:007][s:009].
- **Counterfactual:** Without this read-pattern-based confidence system, poorly annotated microRNAs would continue to propagate through the database unchecked, degrading the quality of the entire microRNA sequence data set for downstream researchers [s:006][s:017].

## 1. What Was the Problem?
The rate of deposition of novel microRNAs in miRBase continued to increase rapidly, driven largely by small RNA deep sequencing experiments, with the number of microRNA loci growing by approximately two-thirds in just 3 years—from 15 172 loci in 142 species (release 16, October 2010) to 24 521 loci in 206 species (release 20, June 2013) [s:004]. As sequencing cost decreased and depth increased, researchers were annotating microRNAs expressed at lower and lower levels, or in more specific tissues, temporal stages, or cell types, making it increasingly challenging to distinguish real microRNAs from fragments of other transcripts [s:006]. Different research groups used different stringencies of criteria to annotate loci as microRNAs, leading to variable quality data sets, and a single poorly annotated microRNA could degrade the overall quality of the sequence data set [s:006]. Maintaining the quality of the microRNA sequence data set in the face of these increases became a significant challenge [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Before this work, miRBase entries were submitted after publication in peer-reviewed journals, with no systematic post-hoc quality assessment based on sequencing evidence [s:003]. The vast majority of novel microRNAs had been discovered by small RNA deep sequencing over the preceding 5–6 years, but the technologies that accelerated discovery also introduced noise: increasing availability and decreasing cost of sequencing led to more research groups annotating microRNAs with varying stringency [s:006]. The core bottleneck was that no automated, uniform method existed to assess whether a given annotation was consistent with genuine Drosha/Dicer processing patterns. Large numbers of deep sequencing data sets were publicly available in databases such as the Gene Expression Omnibus and the Short Read Archive, but these had not been systematically collated and mapped back to miRBase annotations to provide post-hoc confidence assessments [s:008]. Without such a system, the database could not distinguish bona fide microRNAs from transcribed fragments or poorly supported predictions [s:007].

## 3. What Solution Worked
The miRBase team collected 305 deep sequencing data sets from 38 species and mapped reads to miRBase microRNA sequences to assess confidence in each annotation [s:008]. They defined a high confidence subset based on five concrete criteria: at least 10 reads must map with no mismatches to each of the two possible mature microRNAs; the most abundant reads from each arm must pair in the mature duplex with 0–4 nt 3′ overhang; at least 50% of reads mapping to each arm must share the same 5′ end; the predicted hairpin must have a folding free energy of <−0.2 kcal/mol/nt; and at least 60% of bases in the mature sequences must be paired in the predicted hairpin structure [s:009]. Applying these criteria, they annotated 1761 high confidence microRNA loci, representing 22% of the microRNAs in those 38 species [s:012]. The high confidence data set was made available alongside the complete collection at miRBase [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Collate deep sequencing data sets:** The team collected 305 publicly available small RNA deep sequencing data sets from 38 species from repositories such as the Gene Expression Omnibus and the Short Read Archive, and mapped reads to miRBase microRNA sequences [s:008].
2. **Assess read patterns per hairpin locus:** For each annotated microRNA hairpin, the pattern of mapped reads was examined to determine whether it provided evidence for processing by Drosha and Dicer, was inconsistent with microRNA processing, or had insufficient reads to judge [s:008].
3. **Apply five fixed criteria for high confidence:** A locus must meet all five criteria—minimum 10 mismatch-free reads per mature arm, 0–4 nt 3′ overhang pairing, ≥50% consistent 5′ end per arm, hairpin folding free energy <−0.2 kcal/mol/nt, and ≥60% base-paired mature bases—to be classified as high confidence [s:009][s:010].
4. **Validate against known examples:** For instance, mmu-mir-3072 passed because reads mapped to both mature sequences with a 2-nt 3′ overhang, while mmu-mir-184 failed because reads mapped to only one arm, and mmu-mir-1940 was refuted because reads did not pair with the 2-nt 3′ overhang characteristic of microRNA processing [s:007].
5. **Deliver the high confidence subset:** The resulting 1761 high confidence loci (22% of microRNAs in the 38 species) were clearly marked on entry web pages and made available alongside the full collection, with plans to make the high confidence set the default view as data coverage increases [s:012][s:017].

## 5. Concrete Walkthrough / Core Equation
Consider a toy hairpin locus with two mature arms (5p and 3p). We model the five high confidence criteria as a deterministic pass/fail check on fixed arrays representing read counts, overhang lengths, 5′ end consistency, folding energy, and base-pairing fraction [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy hairpin: two mature arms with read statistics
reads_5p = 15          # reads mapping to 5p arm (no mismatches)
reads_3p = 12          # reads mapping to 3p arm (no mismatches)
overhang_5p = 2        # 3' overhang on 5p mature (nt)
overhang_3p = 2        # 3' overhang on 3p mature (nt)
frac_5prime_5p = 0.70  # fraction of 5p reads with same 5' end
frac_5prime_3p = 0.65  # fraction of 3p reads with same 5' end
folding_energy_per_nt = -0.35  # kcal/mol/nt
bp_fraction = 0.72     # fraction of mature bases paired in hairpin

# Criterion checks (from [s:009])
c1 = (reads_5p >= 10) and (reads_3p >= 10)
c2 = (0 <= overhang_5p <= 4) and (0 <= overhang_3p <= 4)
c3 = (frac_5prime_5p >= 0.50) and (frac_5prime_3p >= 0.50)
c4 = folding_energy_per_nt < -0.2
c5 = bp_fraction >= 0.60

high_confidence = all([c1, c2, c3, c4, c5])
assert high_confidence == True, "Toy locus should pass all five criteria"
```
This toy locus passes all five criteria and would be classified as high confidence, mirroring the pattern observed for mmu-mir-3072 where reads mapped to both arms with a 2-nt 3′ overhang [s:007][s:009][d:toy_check].

## 6. Verification & Where It Breaks
The high confidence criteria were validated against known examples: mmu-mir-3072 passed because reads mapped to both mature sequences pairing with a 2-nt 3′ overhang, while mmu-mir-184 failed because reads mapped to only one arm of the hairpin, and mmu-mir-1940 was refuted because reads did not pair with the expected 2-nt 3′ overhang [s:007]. However, the system has clear limitations. Non-canonical microRNAs such as mir-451 (processed by a Dicer-independent pathway) and mirtrons (processed in a Drosha-independent manner by the splicing machinery) may fail one or more criteria and are currently under-represented in the high confidence set [s:014]. Even well-established microRNAs like hsa-mir-126 fail the automatic high confidence classification because reads mapping to both arms have somewhat variable 5′ ends, despite showing the correct processing pattern and being extensively studied [s:013]. The criterion requiring consistent 5′ ends excluded the most sequences among those with sufficient read coverage [s:013]. Furthermore, the high confidence set covers only 22% of microRNAs in the 38 species with available data, and coverage is uneven—two-thirds of D. melanogaster microRNAs are high confidence (aided by 50 individual data sets and >100 million reads), while <20% of human microRNAs (278) pass all criteria, largely due to insufficient reads in collated data sets [s:012][s:013]. The team plans to integrate prediction tools like miRDeep scores and assign multiple confidence levels in the future [s:018].
