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
one_sentence_insight: Searching unmatched mass-spectrometry spectra against six-frame
  genome translations uncovered 808 novel protein annotations invisible to existing
  databases.
the_trick: The team took roughly 16 million MS/MS spectra that failed to match any
  known protein in RefSeq and re-searched them against six custom databases built
  from six-frame translations of the entire human genome, pseudogenes, and non-coding
  RNAs. This proteogenomic rescue turned discarded noise into a discovery engine,
  revealing translated pseudogenes, novel open reading frames, and exon extensions
  that no pre-existing database could contain.
counterfactual: Without the proteogenomic rescue, the study would have been limited
  to confirming already-annotated RefSeq proteins, missing 140 translated pseudogenes,
  44 novel ORFs, and 110 gene or exon extension events. The ~16 million unmatched
  spectra would have remained uninterpreted noise rather than a source of new gene
  catalog entries.
enabling_conditions:
- High-resolution Fourier transform mass spectrometry (LTQ-Orbitrap Elite/Velos) achieving
  60,000–120,000 resolving power at 400 m/z with ~260 ppb median mass error
- Deep breadth-first sampling of 30 histologically normal human tissues and cell types
  pooled from three donors each
- Availability of the complete human genome sequence to construct six-frame translation
  databases
- Strict false-discovery-rate control (q < 0.01) with decoy database validation to
  keep novel identifications reliable
- Synthetic peptide validation pipeline confirming fragmentation patterns of novel
  identifications
problem_structure:
  objects: Tandem mass spectra (MS/MS fragmentation patterns of tryptic peptides),
    protein sequence databases (RefSeq annotations), six-frame genomic translations,
    pseudogene and non-coding RNA translations, and tissue-specific peptide expression
    profiles.
  unknown: The complete set of proteins expressed across 30 human tissue types, including
    novel coding regions, alternative start sites, translated pseudogenes, and exon
    extensions not present in any existing annotation database.
  constraints: Peptide identification is bounded by database completeness — only peptides
    matching entries in the search database can be identified. Trypsin digestion limits
    peptide length and missed cleavages (max two). False discovery rate must be held
    below 1% to prevent spurious novel annotations. Mass accuracy is bounded by instrument
    resolution (~260 ppb median).
  objective: Maximize the fraction of annotated protein-coding genes detected with
    direct experimental evidence while discovering novel coding annotations, all at
    controlled false-discovery rate.
  regime: 'Whole-proteome scale: ~25 million tandem mass spectra from >2,000 LC-MS/MS
    runs across 30 tissue types, operating at the detection limit of high-resolution
    mass spectrometry for low-abundance and tissue-specific proteins.'
  invariants: Each identified peptide maps to a unique genomic locus. The human genome
    sequence is fixed and complete. Tryptic digestion chemistry and carbamidomethylation
    modification are deterministic. The six-frame translation of any genomic region
    is a fixed, computable object.
failed_attempts:
- approach: Database-dependent peptide identification using predefined protein sequence
    databases (RefSeq)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Any peptide not matching an annotated protein in RefSeq was discarded
    as noise, making proteins encoded by unannotated coding regions, pseudogenes,
    or non-coding RNA translations fundamentally invisible to the search.
  span: s:003
- approach: Computational gene prediction for identifying protein-coding potential
    without direct protein measurement
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Gene prediction algorithms did not routinely incorporate direct detection
    or measurement of proteins and peptides, so predicted coding regions could not
    be experimentally confirmed and translational start sites remained computationally
    guessed rather than observed.
  span: s:017
- approach: Computational prediction of translational start sites (initiation AUG
    codons)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Initiation AUG codons were predicted computationally and the optimal
    Kozak consensus sequence occurred in only half of human genes, making start-site
    annotation imprecise and prone to errors in gene boundaries and extensions.
  span: s:023
operator_interface:
  requires:
  - A large set of raw observational signals (spectra) that were previously discarded
    because they failed to match any entry in a predefined reference database
  - A complete generative hypothesis space (six-frame translations of the full genome)
    that can be enumerated and searched exhaustively
  - A strict false-discovery-rate control mechanism (decoy database validation) to
    prevent overfitting when searching against a vastly expanded hypothesis space
  - Independent synthetic validation channel (synthesized peptides matched against
    observed fragmentation patterns) to confirm novel identifications
  produces:
  - A substantially expanded reference catalog (from ~20K to ~21K+ gene products)
    with novel annotations including translated pseudogenes, novel ORFs, and exon
    extensions
  - Quantitative expression profiles across 30 tissue types for each identified gene
    product via spectral counting
  - A validated set of novel peptide sequences not present in any prior database,
    each confirmed by synthetic peptide fragmentation matching
  conflicts_with:
  - When the hypothesis space is so large that even at 1% FDR the number of false
    positives exceeds acceptable bounds for downstream curation
  - When target signals are too low-abundance to generate sufficient spectral counts
    for statistically reliable identification above noise
  - When the generative hypothesis space (genome translation) does not encompass the
    true signal-generating process (e.g., extensive post-translational modifications
    or non-canonical amino acids)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a discovery problem (unknown signal identification) to a
    search problem against an exhaustively enumerated hypothesis space derived from
    a complete generative model, then validate each novel identification through an
    independent synthetic reproduction channel.

    '
  before_state: 'A large set of raw observational signals exists, but identification
    is gated by a predefined reference database. Signals that do not match any database
    entry are discarded as noise, creating systematic blind spots proportional to
    the incompleteness of the reference.

    '
  obstacle: 'Circular dependency: the reference database is built from computational
    predictions, and signal identification relies on that same incomplete database.
    Any entity absent from the database is structurally invisible, regardless of signal
    strength. ~16 million signals were unmatched and discarded.

    '
  transformation: 'Replace the incomplete predefined reference with an exhaustive
    generative hypothesis space (all possible six-frame translations of the complete
    underlying code), search all previously unmatched signals against this expanded
    space under strict FDR control with decoy validation, then manually curate and
    synthetically validate each novel identification to separate true discoveries
    from false positives.

    '
  invariant_exploited: 'Completeness of the generative hypothesis space: the full
    set of possible translations of the underlying code is finite and enumerable,
    guaranteeing that any genuinely existing entity will be representable in at least
    one frame. The decoy database provides a calibrated null distribution enabling
    rigorous FDR control even over the vastly expanded search space.

    '
  cost_paid: 'Computational cost of searching ~16 million spectra against six custom
    databases (including a six-frame genome translation ~3× larger than the original
    reference). Manual curation cost for each novel annotation via genome browser
    inspection. Synthetic peptide validation cost (98 peptides synthesized and tested).
    Residual false-positive risk from the six-frame approach requiring post-hoc filtering.

    '
  preconditions:
  - A complete, finite generative hypothesis space exists and can be exhaustively
    enumerated (e.g., full genome sequence available for six-frame translation)
  - Raw observational signals are preserved (not discarded) even when they fail to
    match the predefined reference, enabling retrospective rescue
  - A statistical framework (decoy database + FDR threshold) exists to control false
    discovery rates over the expanded hypothesis space
  - An independent validation channel (synthetic reproduction) is available to confirm
    novel identifications beyond statistical filtering
  failure_modes:
  - If the generative hypothesis space is incomplete (e.g., missing post-translational
    modifications, non-canonical processing), novel entities outside the hypothesis
    space remain invisible
  - If signal abundance is too low, even a perfect hypothesis space cannot yield statistically
    reliable identifications above noise
  - If the expanded hypothesis space is too large relative to signal count, FDR control
    becomes too conservative and true positives are lost, or too lenient and false
    positives dominate
  - If no independent validation channel exists, novel identifications remain unconfirmed
    and cannot be distinguished from systematic artifacts of the expanded search
sources:
- id: PMC-4403737
  title: A draft map of the human proteome
  url: https://doi.org/10.1038/nature13302
solves:
- P-a-draft-map-of-the-human-proteome
uses:
- high-resolution-spectral-acquisition
- six-frame-genome-translation-search
- fisher-z-correlation-averaging
- synthetic-peptide-validation
breaks_obstacle:
- predefined-database-blindness
- circular-annotation-dependency
- unmatched-signal-discarded-as-noise
depends_on:
- id: PMC-2765544
  span: s:024
- id: PMC-2864795
  span: s:043
- id: PMC-3651910
  span: s:024
- id: ARXIV-1410.1329
  span: s:024
- id: PMC-4159666
  span: s:015
- id: W1983899252
  span: s:024
combines_with: []
provenance:
  memory_snapshot_sha: e4b46453e5b9
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 58.23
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
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By combining deep, high-resolution mass spectrometry across 30 histologically normal human tissues with a novel proteogenomic search strategy against unannotated genome translations, the human proteome map identified proteins encoded by 17,294 genes, covering ~84% of all annotated protein-coding genes [s:001].
- **The Trick:** The critical methodological leap was searching ~16 million unmatched MS/MS spectra against six-frame translations of the entire human genome, pseudogenes, and non-coding RNAs, rather than relying solely on pre-existing protein databases, which uncovered 808 novel annotations including translated pseudogenes and upstream ORFs [s:017].
- **Counterfactual:** Without this proteogenomic rescue of unmatched spectra, the study would have been limited to confirming existing RefSeq annotations, missing 140 translated pseudogenes, 44 novel ORFs, and 110 gene/protein/exon extension events that revise the human gene catalog [s:017].

## 1. What Was the Problem?
The human genome sequence was available, but no equivalent direct measurement map of the human proteome existed [s:001]. While ~20,687 protein-coding genes were annotated, annotation remained incomplete and error-prone, with initiation AUG codons generally predicted by computation and prone to errors [s:002][s:023]. Current proteomics methods depended on predefined protein sequence databases for identifying proteins, meaning any protein not already in the database was invisible [s:003]. This created a circular problem: genome annotation relied on computational prediction, and proteomics relied on that same incomplete annotation, leaving novel coding regions, pseudogenes, and non-coding RNA translations undiscovered [s:003]. The result was a proteome map with massive blind spots, especially for proteins expressed in specific tissues or at low abundance [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior proteomic studies depended on predefined protein sequence databases like RefSeq for peptide identification [s:003]. This meant any peptide not matching an annotated protein was simply discarded as noise, even if it represented a genuinely novel protein-coding region [s:003]. The bottleneck was not instrument sensitivity but database completeness: ~16 million MS/MS spectra went unmatched against existing databases, representing enormous undiscovered proteomic content [s:017]. Additionally, computational gene prediction algorithms for identifying protein-coding potential did not routinely include direct detection or measurement of proteins and peptides [s:017]. Annotation of translational start sites was imprecise because initiation AUG codons were predicted computationally, and the optimal Kozak consensus sequence occurred in only half of human genes [s:023]. This meant even "known" genes could have incorrect start sites, extensions, or entirely missed coding exons [s:003].

## 3. What Solution Worked
The solution combined two strategies: (1) deep, breadth-first proteomic profiling of 30 histologically normal human samples (17 adult tissues, 7 fetal tissues, 6 purified primary hematopoietic cells) using high-resolution Fourier transform mass spectrometry (LTQ-Orbitrap Elite and Velos), generating ~25 million tandem mass spectra from >2,000 LC-MS/MS runs [s:005]; and (2) a proteogenomic rescue strategy where ~16 million unmatched spectra were searched against six custom databases: six-frame translated human genome, three-frame translated RefSeq mRNAs, three-frame translated pseudogenes, three-frame translated non-coding RNAs, N-terminal peptide databases, and signal peptide databases [s:017][s:033]. This dual approach identified proteins from 17,294 genes (~84% of annotated protein-coding genes) and discovered 808 novel annotations including 140 translated pseudogenes, 44 novel ORFs, 106 novel coding regions/exons, and 110 gene/protein/exon extension events [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Sample preparation and fractionation:** 30 histologically normal human tissue/cell types were pooled from three donors each, lysed in 4% SDS buffer, separated by SDS-PAGE, digested with trypsin, and further fractionated by basic reversed-phase liquid chromatography (bRPLC) to maximize proteome coverage [s:005][s:026].
2. **High-resolution mass spectrometry acquisition:** Peptides were analyzed on LTQ-Orbitrap Velos/Elite instruments with mass resolution of 60,000–120,000 at 400 m/z, acquiring both precursor and HCD fragment ions at high accuracy, yielding ~25 million tandem mass spectra from >2,000 LC-MS/MS runs [s:005][s:027].
3. **Database searching with strict FDR:** Spectra were searched against RefSeq (version 50, 33,833 entries) using SEQUEST and MASCOT with trypsin specificity (max two missed cleavages), carbamidomethylation as fixed modification, and Percolator rescoring, achieving q < 0.01 with median mass error of ~260 ppb [s:005][s:028].
4. **Proteogenomic rescue of unmatched spectra:** ~16 million spectra that did not match RefSeq proteins were searched against six custom databases including six-frame genome translations, pseudogene translations, and non-coding RNA translations, all filtered at 1% FDR with decoy database validation [s:017][s:033][s:036].
5. **Novel annotation discovery:** Peptides from proteogenomic searches were mapped to genomic regions using UCSC Genome Browser, enabling manual curation that identified novel ORFs, alternative start sites, exon extensions, and translated pseudogenes/non-coding RNAs [s:017][s:037].
6. **Validation:** 98 randomly chosen synthetic peptides from novel categories were synthesized and their fragmentation patterns validated by LC-MS/MS, confirming the proteogenomic identifications [s:038].

## 5. Concrete Walkthrough / Core Equation
The paper uses spectral counting as a label-free quantitation method, where protein expression is proportional to the number of MS/MS spectra assigned to its peptides [s:009][s:030]. A key formula is the Fisher's Z transformation used to average Pearson correlations across multiple gene expression datasets for PPI prediction [s:042]. Fisher's Z transforms a correlation $r_n$ into $Z_n = \frac{1}{2}\ln\frac{1+r_n}{1-r_n}$, averages the $Z_n$ values, then inverts back to get the average correlation [s:042]. Below is a deterministic check of this identity:

```python
# [d:toy_check]
import numpy as np

def fisher_z(r):
    return 0.5 * np.log((1 + r) / (1 - r))

def inverse_fisher_z(Z):
    return (np.exp(2 * Z) - 1) / (np.exp(2 * Z) + 1)

# Three Pearson correlations from three experiments for a protein pair
r_values = np.array([0.8, 0.6, 0.7])

# Fisher's Z transform each, average, then invert
Z_values = fisher_z(r_values)
Z_mean = np.mean(Z_values)
r_avg = inverse_fisher_z(Z_mean)

# Verify round-trip identity for each individual r
for r in r_values:
    assert np.isclose(inverse_fisher_z(fisher_z(r)), r, atol=1e-12), "Round-trip failed"

# Verify the averaged Z is between min and max of individual Z values
assert np.min(Z_values) <= Z_mean <= np.max(Z_mean), "Mean Z out of bounds"

# Verify r_avg is between min and max of individual r values (monotonicity)
assert np.min(r_values) <= r_avg <= np.max(r_values), "Averaged r out of bounds"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The study achieved ~84% coverage of annotated protein-coding genes (17,294 out of ~20,687), identifying ~293,000 non-redundant peptides at q < 0.01 with median mass error of ~260 ppb [s:005][s:002]. Almost half of identified peptides were not deposited in PeptideAtlas or GPMDB, and novel peptides constituted 37% of PeptideAtlas and 54% of GPMDB peptide inventories [s:006]. The proteogenomic strategy confirmed 4,105 annotated N-termini and discovered 195 cases mapping downstream of annotated start sites [s:023]. However, the method has clear limitations: proteins detected in only one of 30 samples may reflect tissue-specific expression or simply the limit of detection of mass spectrometry [s:009]. The study did not achieve complete splice isoform coverage, identifying isoform-specific peptides for only 2,861 protein isoforms from 2,450 genes [s:013]. The ~16% of genes not detected likely include low-abundance proteins, tissue-restricted proteins outside the 30 sampled types, and proteins requiring post-translational modification enrichment or alternative fragmentation methods like ETD or top-down mass spectrometry [s:024]. The proteogenomic novel annotations, while validated by synthetic peptides, still require manual genome browser curation and may include false positives from the six-frame translation approach [s:037][s:038].
