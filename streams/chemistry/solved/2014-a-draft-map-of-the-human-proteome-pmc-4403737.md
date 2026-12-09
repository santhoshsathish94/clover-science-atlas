---
schema_version: '2.1'
id: PMC-4403737
kind: solved_problem
title: A draft map of the human proteome
year: 2014
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: aeadb07b560613d8d3b983b46ef17db4868a22e0fe85c6a190925d2b9d21af1e
one_sentence_insight: Searching unmatched mass spectra against conceptually translated genome databases
  uncovered 808 novel protein-coding annotations invisible to standard proteomics.
the_trick: The authors rescued approximately 16 million unmatched MS/MS spectra by re-searching them against
  six custom databases built by conceptually translating the human genome in six reading frames, RefSeq
  mRNAs in three frames, pseudogenes, non-coding RNAs, and predicted N-terminal and signal peptides. This
  two-tier strategy—standard RefSeq search first, then proteogenomic rescue of the discarded remainder—broke
  the circular dependency between genome annotation and proteomic discovery.
counterfactual: Without the proteogenomic rescue step, 140 translated pseudogenes, 44 novel ORFs, 106
  novel coding exons, and 110 gene/exon extension events would have remained undiscovered, and hundreds
  of existing genome annotations with wrong start sites or missing exons would have gone uncorrected.
enabling_conditions:
- High-resolution Orbitrap mass spectrometers achieving median mass measurement error of ~260 parts per
  billion
- Dual-level fractionation (SDS-PAGE at protein level, basic reversed-phase LC at peptide level) maximizing
  proteome coverage per sample
- 30 histologically normal human tissue samples pooled from three donors each to reduce individual variation
- Availability of complete human genome, pseudogene, and non-coding RNA reference databases for conceptual
  translation
- Computationally tractable search engines (X!Tandem, MASCOT, SEQUEST) capable of processing ~25 million
  tandem mass spectra
problem_structure:
  objects: Tandem mass spectra (fragmentation patterns of peptides), protein sequence databases (RefSeq,
    custom translated genomes), conceptual six-frame translations of genomic DNA, pseudogene and non-coding
    RNA sequences, theoretical N-terminal and signal peptides.
  unknown: The complete set of proteins actually translated from the human genome across 30 tissue types,
    including novel ORFs, alternative start sites, translated pseudogenes, and corrected gene annotations.
  constraints: Mass spectrometry identification is bounded by the completeness of the reference protein
    database; any peptide absent from the search space produces an unmatched spectrum that is discarded.
    Genome annotation errors propagate into protein databases, creating a circular blind spot. False discovery
    rate must be controlled at 1% across all searches.
  objective: Maximize the fraction of annotated protein-coding genes with direct protein-level evidence
    while discovering novel coding regions invisible to computational gene prediction.
  regime: Whole-proteome, multi-tissue discovery regime with ~25 million tandem mass spectra from >2,000
    LC-MS/MS runs across 30 samples, operating at the detection limit where nearly half of identified
    peptides are absent from community databases.
  invariants: Each identified peptide maps to a specific genomic locus; each translational start site
    should conform to Kozak consensus; spectral counts are proportional to protein abundance under label-free
    quantitation assumptions; the human genome sequence itself is fixed and complete.
failed_attempts:
- approach: Standard mass spectrometry searches against predefined RefSeq protein databases only
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Any peptide whose sequence was absent from the reference protein database simply produced
    an unmatched spectrum that was discarded, making it impossible to discover proteins encoded by unannotated
    genomic regions such as translated pseudogenes, non-coding RNAs, or upstream ORFs.
  span: s:003
- approach: Reliance on computational gene prediction and cDNA-based genome annotation to define the protein
    search space
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Computational gene prediction algorithms routinely missed alternative start sites, novel
    exons, and entirely unannotated coding regions, and these annotation errors propagated into the protein
    databases used for spectral searching, creating a circular bottleneck where proteomics could only
    find what annotation had already predicted.
  span: s:017
- approach: Prior proteomic studies with limited tissue coverage and shallow fractionation depth
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Earlier studies covered only a fraction of human tissues and used limited fractionation,
    leaving nearly half of all detectable peptides absent from community databases like PeptideAtlas and
    GPMDB, so the search space itself was incomplete regardless of instrument sensitivity.
  span: s:006
operator_interface:
  requires:
  - A large reference annotation set (conceptual translations of a complete underlying sequence database)
    against which observed signals are first matched
  - A high-resolution measurement instrument producing a large volume of raw observations (spectra) with
    sub-ppm mass accuracy
  - A two-tier search architecture where unmatched observations from tier 1 are retained and re-searched
    against expanded custom databases in tier 2
  produces:
  - A comprehensive catalog of observed entities (proteins/peptides) including novel discoveries absent
    from the original annotation
  - Experimentally validated boundary annotations (e.g., translational start sites, novel exons) that
    correct or extend the reference annotation
  - Quantitative per-entity abundance estimates via normalized spectral counting across fractionation
    experiments
  conflicts_with:
  - When the underlying genome/sequence database is incomplete or contains systematic annotation errors,
    the expanded search databases inherit those errors and novel discoveries are biased or missed
  - When signal-to-noise is too low or instrument resolution insufficient, the expanded search space amplifies
    false positives beyond what FDR filtering can control
  - When the quantity of interest requires absolute (not relative) quantification, spectral counting is
    too variable and label-based methods are needed instead
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A two-tier search strategy partitions a large observation set by first matching against
    a known reference database, then re-searching the unmatched residual against a set of expanded custom
    databases derived from conceptual translations of the underlying sequence, thereby breaking the circularity
    between annotation completeness and detection capability.

    '
  before_state: 'A reference annotation set defines a finite search space; observations outside that space
    produce unmatched signals that are discarded, leaving a large fraction of the observation set uninterpreted
    and the annotation set unverifiable.

    '
  obstacle: 'Circular dependency: the search space is bounded by the existing annotation, but the annotation
    cannot be validated or extended without observations from outside the search space—no amount of measurement
    sensitivity helps if the hypothesis space is incomplete.

    '
  transformation: '(1) Match all observations against the standard reference database (tier 1). (2) Collect
    all unmatched observations as a residual set. (3) Construct multiple expanded hypothesis databases
    by conceptually translating the underlying sequence in alternative frames and including non-canonical
    sequence classes. (4) Re-search the residual set against each expanded database with controlled false-discovery-rate
    filtering. (5) Map positive identifications back to the underlying sequence to discover novel annotations.

    '
  invariant_exploited: 'The underlying sequence (genome) is complete and fixed even though its annotation
    is incomplete; conceptual translation in alternative frames is a deterministic, exhaustive enumeration
    that guarantees no coding region is structurally excluded from the hypothesis space, provided the
    sequence itself is correct.

    '
  cost_paid: 'Computational cost of searching ~16 million unmatched spectra against six custom databases
    (each potentially millions of entries); risk of inflated false positives from the vastly expanded
    search space, mitigated by 1% FDR filtering; spectral counting is inherently more variable than label-based
    quantification; tissue-specific detection limits mean absence of evidence is ambiguous.

    '
  preconditions:
  - A complete and accurate underlying sequence (genome) from which alternative-frame translations can
    be exhaustively enumerated
  - High-resolution measurement instrument with sub-ppm mass accuracy to constrain the search space sufficiently
    for meaningful FDR control
  - Sufficient observation volume (millions of spectra) to achieve statistical power for both known and
    novel identifications
  - Orthogonal fractionation (at least two independent separation dimensions) to increase effective coverage
    per sample
  failure_modes:
  - If the underlying sequence database contains systematic errors (wrong gene boundaries, missing segments),
    the expanded search databases inherit those errors and novel discoveries are systematically biased
  - If the measurement instrument lacks sufficient resolution, the expanded search space produces too
    many spurious matches that survive FDR filtering
  - If the observation volume is too low, the residual set after tier 1 is too small for the expanded
    databases to yield statistically significant novel identifications
  - Spectral counting cannot distinguish true tissue-specific absence from detection-limit absence, conflating
    biological and technical zeros
sources:
- id: PMC-4403737
  title: A draft map of the human proteome
  url: https://doi.org/10.1038/nature13302
solves:
- P-a-draft-map-of-the-human-proteome
uses:
- high-resolution-mass-dispersion
- orthogonal-fractionation
- spectral-counting-normalization
- multi-frame-conceptual-translation
breaks_obstacle:
- incomplete-search-space-circularity
- unmatched-signal-discarded-as-noise
depends_on: []
combines_with:
- W2168909179
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 55.3
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By profiling 30 histologically normal human tissues with high-resolution Fourier transform mass spectrometry, the authors identified proteins encoded by 17,294 genes (~84% of annotated protein-coding genes) and discovered 808 novel annotations of the human genome through a proteogenomic strategy that searches unmatched spectra against conceptually translated genome databases [s:001][s:017].
- **The Trick:** The key trick is a two-tier database search strategy: first, a standard RefSeq protein database search to catalog known proteins, then a proteogenomic search of ~16 million unmatched MS/MS spectra against six custom databases (six-frame translated genome, three-frame translated RefSeq mRNAs, pseudogenes, non-coding RNAs, N-terminal peptides, and signal peptides) to discover novel protein-coding regions invisible to annotation pipelines [s:017][s:033].
- **Counterfactual:** Without the proteogenomic rescue of unmatched spectra, 140 translated pseudogenes, 44 novel ORFs, 106 novel coding exons, and 110 gene/exon extension events would have remained undiscovered, and hundreds of existing genome annotations (wrong start sites, missing exons) would have gone uncorrected [s:017][s:003].

## 1. What Was the Problem?
The human genome sequence had been available for over a decade, identifying ~20,687 protein-coding genes, but no equivalent comprehensive map of the human proteome existed based on direct protein measurements [s:002]. Gene annotation alone cannot confirm whether a predicted gene is actually translated into a protein, where translation starts, or which isoforms are expressed in which tissues [s:001]. Current proteomics methods depended on predefined protein sequence databases, meaning any protein-coding region not already annotated—such as translated pseudogenes, non-coding RNAs, or upstream ORFs—would be invisible to standard mass spectrometry searches [s:003]. The result was a massive blind spot: thousands of predicted genes lacked protein-level evidence, and the true complexity of the proteome (splice isoforms, alternative start sites, novel coding regions) remained unmapped [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was that mass spectrometry-based proteomics relies on matching observed spectra against a reference protein sequence database [s:003]. Any peptide whose sequence is absent from that database simply produces an unmatched spectrum that is discarded—no amount of instrument sensitivity helps if the search space is incomplete [s:003]. Prior proteomic studies had covered only a fraction of human tissues and used limited fractionation depth, leaving nearly half of all detectable peptides absent from community databases like PeptideAtlas and GPMDB [s:006]. Furthermore, genome annotation itself was incomplete: computational gene prediction algorithms and cDNA-based annotation routinely missed alternative start sites, novel exons, and entirely unannotated coding regions, and these errors propagated into the protein databases used for spectral searching [s:017][s:003]. The bottleneck was therefore circular—proteomics could only find what annotation had already predicted, and annotation could not confirm what proteomics had not yet found.

## 3. What Solution Worked
The authors broke this circularity with a comprehensive two-phase strategy [s:001][s:017]. Phase one was deep, breadth-first proteomic profiling: 30 histologically normal human samples (17 adult tissues, 7 fetal tissues, 6 purified hematopoietic cell types) were fractionated by SDS-PAGE at the protein level and basic reversed-phase liquid chromatography at the peptide level, then analyzed on high-resolution Orbitrap mass spectrometers, yielding ~25 million tandem mass spectra from >2,000 LC-MS/MS runs [s:005]. Phase two was proteogenomic rescue: the ~16 million spectra that did not match RefSeq proteins were re-searched against six custom databases built by conceptually translating the human genome in six reading frames, RefSeq mRNAs in three frames, pseudogene sequences, non-coding RNA sequences, theoretical N-terminal peptides, and predicted signal peptides [s:017][s:033][s:035]. This combined approach identified proteins from 17,294 genes (~84% of annotated protein-coding genes), discovered 808 novel annotations, and provided the largest catalog of experimentally validated translational start sites (4,105 N-termini) [s:001][s:017][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Sample collection and pooling:** 30 histologically confirmed normal human tissue/cell types were collected, with pooled samples from three donors per tissue type to reduce individual variation [s:005][s:025].
2. **Dual-level fractionation:** Proteins were first separated by SDS-PAGE (protein level), then peptides from each gel lane were further fractionated by basic reversed-phase liquid chromatography (peptide level), dramatically increasing proteome coverage per sample [s:005][s:026].
3. **High-resolution mass spectrometry:** Peptides were analyzed on LTQ-Orbitrap Elite/Velos instruments at mass resolutions of 120,000 and 60,000 at 400 m/z, with both precursor and HCD fragment ions measured at high accuracy, achieving a median mass measurement error of ~260 parts per billion [s:005][s:027].
4. **Standard database search:** ~25 million tandem mass spectra were searched against NCBI RefSeq using MASCOT and SEQUEST, rescored with Percolator, yielding ~293,000 non-redundant peptides at q < 0.01 [s:005][s:028].
5. **Proteogenomic rescue of unmatched spectra:** The ~16 million unmatched spectra were searched against six custom databases (six-frame genome translation, three-frame RefSeq mRNA, pseudogenes, non-coding RNAs, N-terminal peptides, signal peptides) using X!Tandem with 1% FDR filtering [s:017][s:033][s:036].
6. **Novel annotation discovery:** Peptides from proteogenomic searches were mapped to the genome via UCSC browser, enabling identification of 140 translated pseudogenes, 44 novel ORFs, 106 novel coding exons, 110 gene/exon extensions, and 28 upstream ORFs [s:017][s:018][s:019][s:020][s:021].
7. **Validation:** 98 randomly chosen synthetic peptides were independently synthesized and confirmed by LC-MS/MS, verifying fragmentation patterns matched proteogenomic identifications [s:038].

## 5. Concrete Walkthrough / Core Equation
The paper uses spectral counting as a label-free quantitation method: spectral counts per gene per experiment are summed across all peptides mapped to each gene, normalized by total acquired tandem mass spectra, then averaged across fractionation experiments per sample [s:030]. A concrete toy example: suppose Gene A produces peptides P1, P2, P3 with spectral counts of 12, 8, and 5 in experiment 1, and 10, 6, and 4 in experiment 2. The total spectra acquired are 50,000 and 40,000 respectively. We normalize each experiment's counts by its total, sum per gene, then average across experiments. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Spectral counts for peptides of Gene A in two experiments
counts_exp1 = np.array([12, 8, 5])   # peptides P1, P2, P3
counts_exp2 = np.array([10, 6, 4])

# Total acquired tandem mass spectra per experiment
total_exp1 = 50000
total_exp2 = 40000

# Step 1: Normalize spectral counts by total spectra per experiment
norm_exp1 = counts_exp1 / total_exp1
norm_exp2 = counts_exp2 / total_exp2

# Step 2: Sum normalized counts across peptides per gene per experiment
gene_sum_exp1 = norm_exp1.sum()  # = (12+8+5)/50000 = 25/50000
gene_sum_exp2 = norm_exp2.sum()  # = (10+6+4)/40000 = 20/40000

# Step 3: Average across experiments
gene_avg = (gene_sum_exp1 + gene_sum_exp2) / 2

# Verify the formula: avg of (sum/total) across experiments
expected = ((12+8+5)/50000 + (10+6+4)/40000) / 2
assert np.isclose(gene_avg, expected), f"Expected {expected}, got {gene_avg}"
assert np.isclose(gene_avg, (25/50000 + 20/40000) / 2)
```

This implements the normalization-then-averaging procedure described in the paper: spectral counts are divided by total acquired spectra per experiment, summed per gene, then averaged across fractionation experiments [s:030].

## 6. Verification & Where It Breaks
The authors validated their proteogenomic discoveries by synthesizing 98 randomly chosen novel peptides and confirming their fragmentation patterns by LC-MS/MS on Orbitrap instruments [s:038]. They also confirmed 4,105 annotated N-termini and identified 195 cases of downstream and 3 cases of upstream alternative start sites whose surrounding nucleotide sequences matched the Kozak consensus pattern, strongly suggesting true translational start sites [s:023]. The dataset's quality is underscored by a median mass measurement error of ~260 parts per billion and nearly half of identified peptides being absent from both PeptideAtlas and GPMDB [s:005][s:006]. However, the approach has clear limitations: spectral counting is more variable than label-based methods [s:009]; proteins detected in only one of 30 samples may reflect tissue specificity or simply the limit of detection [s:009]; the study did not aim for complete splice isoform coverage, detecting isoform-specific peptides for only 2,861 isoforms from 2,450 genes [s:013]; and the proteogenomic database search strategy, while powerful, depends on the completeness and accuracy of the underlying genome, pseudogene, and non-coding RNA databases used to build the custom search spaces [s:035][s:036].
