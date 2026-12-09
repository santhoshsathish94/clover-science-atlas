---
schema_version: '2.1'
id: PMC-13275300
kind: solved_problem
title: Expanding the human proteome with microproteins and peptideins
year: 2026
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: a290ae0ac5715b68e45cf99a36dad35b52e5972346e6203d1de3f996b0b23b8b
one_sentence_insight: About 25% of 7,264 unannotated open reading frames produce detectable peptides,
  revealing a large hidden proteome layer missed by conventional annotation.
the_trick: The TransCODE Consortium combined three complementary evidence streams—conventional tryptic-digest
  mass spectrometry, HLA immunopeptidomics, and Ribo-seq—into a tier-based classification framework that
  bypasses the size bias of standard proteomics. They introduced a new annotation category ("peptidein")
  for confirmed-translated ORFs that lack sufficient evidence for full protein-coding gene status, and
  developed the ORBL metric to measure evolutionary constraint on reading-frame preservation independent
  of amino acid sequence conservation.
counterfactual: Without the HLA immunopeptidomics build, only 183 ncORFs (around 2.5%) would have been
  detected via conventional tryptic digestion alone, because small microproteins are severely under-sampled
  by standard trypsin-based proteomics. The hidden proteome would remain almost entirely invisible.
enabling_conditions:
- Massive proteomics datasets (3.5 billion non-HLA spectra and 240 million HLA spectra) assembled in the
  PeptideAtlas builds
- HLA immunopeptidomics bypasses the tryptic size bias by detecting naturally presented 8–12 residue peptides
  from intracellular translation
- Ribo-seq provides orthogonal ribosome-footprint evidence to validate HLA peptide identifications (88.7%
  concordance)
- ORBL metric measures evolutionary constraint on ORFness (reading-frame preservation) rather than amino
  acid sequence conservation, capturing selection invisible to PhyloCSF
- Stringent FDR thresholds (protein-level < 0.1%) combined with manual spectral inspection eliminate false-positive
  identifications
- Synthetic peptide spectral matching and parallel reaction monitoring provide ground-truth validation
  for mass spectrometry hits
problem_structure:
  objects: 7,264 non-canonical open reading frames (ncORFs) from GENCODE annotation, each representing
    a candidate short coding sequence in the human genome that is not part of a canonical protein-coding
    gene. Each ncORF is associated with proteomics spectra, HLA-presented peptides, Ribo-seq footprints,
    and evolutionary conservation scores.
  unknown: Which subset of ncORFs produce real, biologically meaningful microproteins versus translation
    noise, and what tier of annotation confidence each should receive.
  constraints: Protein-level false-discovery rate must stay below 0.1%. Conventional tryptic digestion
    is inherently biased against proteins under 50 amino acids (only 5.6% of known small proteins pass
    HUPO-HPP benchmarks). Single-peptide identifications are unreliable without manual spectral inspection.
    Evolutionary constraint metrics like PhyloCSF fail to capture ncORF conservation because they measure
    amino acid conservation, not reading-frame preservation.
  objective: Assign each ncORF to a tier-based annotation status (Tier 1A through 2B) reflecting the strength
    and independence of proteomics, immunopeptidomics, Ribo-seq, and evolutionary evidence, while introducing
    the "peptidein" category for confirmed-translated ORFs below full protein-coding gene threshold.
  regime: 'Large-scale human proteomics regime: 95,520 proteomics experiments, 3.74 billion total MS/MS
    spectra, 7,264 candidate ncORFs, spanning 8 cell lines and multiple tissue types. Detection sensitivity
    is dominated by peptide length and RNA expression level (14.3 FPKM for detected vs. 10.7 FPKM for
    undetected microproteins).'
  invariants: 'Reading-frame preservation (measured by ORBL) is conserved across species for functional
    ncORFs even when amino acid sequences diverge. HLA class-I presentation reflects intracellular translation
    origin (94.3% of detected peptides found in HLA class-I alone). The tier-based classification is monotone:
    stronger independent evidence elevates a candidate''s tier but never lowers it without new disconfirming
    data.'
failed_attempts:
- approach: Conventional tryptic-digest proteomics for small protein detection
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Standard trypsin-based digestion is inherently biased against small proteins—only 2 out
    of 36 known proteins under 50 amino acids (5.6%) satisfy HUPO-HPP verification benchmarks—meaning
    the very ncORFs most likely to encode real microproteins are the least detectable by the dominant
    proteomics workflow.
  span: s:014
- approach: Single-peptide mass spectrometry identification without manual spectral inspection
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Many single-peptide identifications were false positives; only 36 out of 141 ncORFs with
    one verified peptide passed manual inspection, making single-peptide evidence unreliable for annotation
    decisions.
  span: s:013
- approach: PhyloCSF evolutionary constraint scoring for ncORF conservation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: PhyloCSF measures amino acid sequence conservation rather than reading-frame preservation,
    so only 143 of 7,264 ncORFs (2.0%) scored above 10, yet many ncORFs showed clear purifying selection
    to preserve their reading frame when measured by the new ORBL metric.
  span: s:027
operator_interface:
  requires:
  - A large candidate set of unannotated sequence elements (ORFs) with known genomic coordinates
  - At least two independent, mechanistically orthogonal detection channels with complementary sensitivity
    profiles (e.g., one biased against small entities, one unbiased)
  - A null distribution of the same entity class under chance-level conservation or signal, enabling quantile-based
    constraint scoring
  - Stringent false-discovery-rate thresholds calibrated per detection channel
  produces:
  - A tiered annotation status (multi-level confidence) for each candidate entity, replacing binary annotated/unannotated
    classification
  - A per-entity constraint score normalized against a matched null distribution, enabling cross-entity
    comparability regardless of length or biotype
  - A validated subset of candidates with concordant evidence across >=2 independent channels
  conflicts_with:
  - When only a single detection channel is available, size or expression bias in that channel dominates
    and false-positive rates become uncontrolled
  - When the candidate entity class has no meaningful null distribution (e.g., no biotype-matched background),
    quantile constraint scoring degenerates
  - When detection channels are correlated rather than orthogonal, fusion provides no additional sensitivity
    gain over the best single channel
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Multiple detection channels with complementary, non-overlapping sensitivity

    biases are fused into a unified tiered classification framework, reducing the

    problem of annotating a heterogeneous candidate set (where no single channel

    achieves sufficient sensitivity or specificity) to a multi-evidence concordance

    problem with calibrated per-channel thresholds and a novel intermediate

    annotation category for entities that clear some but not all evidence bars.

    '
  before_state: 'A large set of candidate entities exists with no reliable annotation framework.

    The dominant detection channel has a structural sensitivity bias (size-dependent)

    that systematically misses a large fraction of true positives. Single-channel

    identifications have high false-positive rates. No intermediate annotation

    category exists between "confirmed" and "unconfirmed," forcing a binary decision

    that either discards real but weakly-evidenced entities or admits noise.

    '
  obstacle: 'The primary detection channel''s sensitivity is structurally anti-correlated with

    a key property of the target entities (small size), creating a detection gap

    where the most important candidates are the least detectable. Secondary channels

    exist but are mechanistically different and cannot be naively pooled due to

    different error profiles, peptide/entity length ranges, and biological meaning

    of each signal.

    '
  transformation: '(1) Identify complementary detection channels whose sensitivity biases are

    mechanistically orthogonal (one biased against small entities, one unbiased for

    them). (2) Apply per-channel stringent FDR and quality filters independently.

    (3) Cross-validate identifications across channels (concordance requirement).

    (4) Introduce a tiered classification lattice with an explicit intermediate

    category for entities passing some but not all evidence thresholds.

    (5) Develop a null-distribution-normalized constraint metric (quantile of

    observed conservation against a matched background) to provide a continuous

    evidence axis independent of any single detection channel.

    '
  invariant_exploited: 'Orthogonality of detection-channel error profiles: the entities missed by

    channel A (due to size bias) are preferentially detected by channel B (due to

    a different biochemical mechanism), so the union of high-confidence hits from

    both channels has far greater coverage than either alone, while per-channel FDR

    control prevents noise inflation from the union.

    '
  cost_paid: 'Massive data aggregation cost (billions of spectra across multiple builds).

    HLA-based detection captures only short fragments (8–12 residues) rather than

    full-length entity evidence, so full-length confirmation requires additional

    orthogonal assays. The tiered framework introduces provisional categories that

    require future re-evaluation. The constraint metric requires a well-matched

    null distribution, which must be constructed per biotype and length bin.

    '
  preconditions:
  - At least two detection channels with mechanistically orthogonal sensitivity profiles exist or can
    be constructed for the candidate entity class
  - Per-channel false-discovery rates can be calibrated with sufficient statistical power (large enough
    dataset)
  - A biotype- and length-matched null distribution of the constraint metric can be constructed from background
    (non-functional) entities
  - Candidate entities have known genomic or structural coordinates enabling cross-channel mapping
  failure_modes:
  - If all available detection channels share the same dominant bias (e.g., all are size-sensitive), orthogonality
    is illusory and fusion provides no coverage gain
  - If the null distribution is poorly matched (wrong biotype, wrong length bin), the constraint metric
    produces misleading quantile scores
  - If the intermediate annotation category is not maintained with explicit provisional status, it becomes
    a permanent grey zone that accumulates unvalidated entries
  - Tissue-specific or expression-level biases in any single channel can create systematic detection gaps
    that concordance filtering cannot recover
sources:
- id: PMC-13275300
  title: Expanding the human proteome with microproteins and peptideins
  url: https://doi.org/10.1038/s41586-026-10459-x
solves:
- P-expanding-the-human-proteome-with-microproteins-and-pept
uses:
- orthogonal-evidence-stream-fusion
- tiered-evidence-classification
- null-distribution-quantile-constraint-scoring
breaks_obstacle:
- dominant-detection-channel-size-bias
- single-channel-false-positive-inflation
- binary-classification-gap-for-intermediate-status-entities
depends_on: []
combines_with:
- PMC-5210571
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 55.57
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** About 25% of 7,264 non-canonical open reading frames (ncORFs) produce detectable peptides across 95,520 proteomics experiments, revealing a substantial hidden layer of the human proteome that conventional annotation missed [s:002].
- **The Trick:** The TransCODE Consortium combined three complementary evidence streams—conventional tryptic digest mass spectrometry, HLA immunopeptidomics, and Ribo-seq—into a tier-based classification framework, then introduced a new annotation category ("peptidein") for translated microproteins that lack sufficient evidence for full protein-coding gene status but are clearly real [s:007][s:034].
- **Counterfactual:** Without the HLA immunopeptidomics build, only 183 ncORFs (around 2.5%) would have been detected via conventional tryptic digestion alone, because small microproteins are severely under-sampled by standard trypsin-based proteomics [s:012][s:014].

## 1. What Was the Problem?
The human genome is believed to encode approximately 19,500 canonical protein-coding genes, but thousands of unannotated non-canonical open reading frames (ncORFs) have been observed to produce small polypeptides across human cell types and disease states [s:003][s:004]. The fundamental question was which of these ncORFs actually produce microproteins that contribute meaningfully to the human proteome versus which are translation noise [s:002]. Reference annotation catalogues like GENCODE and UniProt had annotated very few microproteins because their uncertain structure and low evolutionary constraint complicated their classification as conventional proteins [s:005]. There was no standardized framework for evaluating proteomics evidence, no agreed nomenclature for intermediate-status translated ORFs, and no consensus on how to integrate mass spectrometry, immunopeptidomics, and ribosome profiling data into a coherent annotation pipeline [s:007][s:031].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Conventional tryptic-digest proteomics is inherently biased against small proteins: only 2 out of 36 known proteins under 50 amino acids (5.6%) satisfy HUPO-HPP verification benchmarks using standard digestion [s:014]. This means the very proteins most likely to be missed—short microproteins—are the ones least detectable by the dominant proteomics workflow [s:014]. Additionally, reference annotation projects required certainty in proteomic identifications, and manual inspection of mass spectrometry spectra revealed that many single-peptide identifications were false positives—only 36 out of 141 ncORFs with one verified peptide passed manual inspection [s:013]. Evolutionary constraint metrics like PhyloCSF also failed to capture ncORF conservation: only 143 of 7,264 ncORFs (2.0%) had a PhyloCSF score above 10, yet many ncORFs showed clear evidence of purifying selection to preserve their reading frame when measured by the new ORBL metric [s:027].

## 3. What Solution Worked
The TransCODE Consortium assembled the human non-HLA PeptideAtlas 2023-06 build (3.5 billion protease-digested MS/MS spectra) and the Human HLA PeptideAtlas 2023-11 build (240 million MS/MS spectra from HLA datasets) to query 7,264 ncORFs [s:008]. They applied strict quality thresholds—protein-level false-discovery rate below 0.1%, requiring two distinct uniquely mapping peptides of length 9 or more residues and minimum protein coverage of 18 residues for the non-HLA build [s:009]. For the HLA build, they found 3,116 peptides mapping to 1,785 ncORFs (24.6%), dramatically expanding the detectable set [s:015]. They then designed a tier-based classification system integrating proteomics, immunopeptidomics, and Ribo-seq evidence [s:031], introduced the "peptidein" category for confirmed-translated ORFs below protein-coding gene threshold [s:034], and developed the ORBL evolutionary constraint metric to measure conservation of "ORFness" independent of amino acid sequence conservation [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Assemble massive proteomics datasets:** The non-HLA build contained 3.5 billion spectra; the HLA build contained 240 million spectra, both queried against 7,264 GENCODE-supported ncORFs [s:008].
2. **Apply stringent FDR and peptide-quality filters:** Protein-level FDR below 0.1% yielded peptide-level FDR of 0.0009% (non-HLA) and 0.0041% (HLA), ensuring high-confidence identifications [s:009].
3. **Manually inspect spectra and Ribo-seq to eliminate false positives:** Of 183 non-HLA ncORF hits, 30 of 42 with two unique peptides and 36 of 141 with one peptide were validated; 29 of 30 PSMs were confirmed by matching synthetic peptide spectra [s:013].
4. **Leverage HLA immunopeptidomics to bypass tryptic bias:** HLA-I presentation detected 1,785 ncORFs (24.6%), with 94.3% of peptides found in HLA class-I alone, indicating intracellular translation origin [s:015].
5. **Validate HLA identifications with Ribo-seq concordance:** 88.7% (613 out of 691) of ncORFs with at least two uniquely mapping HLA peptides showed validated Ribo-seq signal [s:017].
6. **Develop ORBL to measure evolutionary constraint on ORFness:** 30.4% of ncORFs (2,211 of 7,264) had placental mammal ORBLq > 0.9, far exceeding the 10% expected by chance, demonstrating widespread purifying selection to preserve reading frames [s:027].
7. **Integrate functional genomics:** CRISPR-Cas9 screening across 8 cell lines identified 51 pan-essential ncORFs; six qualified as candidate peptideins or protein-coding genes based on HLA peptide evidence [s:039].
8. **Assign tier-based annotation status:** Tier 1A ncORFs (15 candidates) met HUPO-HPP protein verification criteria; tiers 1B, 2A, and 2B captured peptideins with varying evidence levels [s:032][s:035].

## 5. Concrete Walkthrough / Core Equation
The ORBL constraint score (ORBLq) is defined as the quantile of an ncORF's ORBLv score among untranslated ORFs of the same biotype and similar length [s:024][s:025]. ORBLv itself is the branch length of species having a conserved ORF divided by the branch length of all species in the whole-genome alignment [s:024]. The key identity to verify: if an ncORF has ORBLv = 0.85 and its biotype-matched null distribution of ORBLv scores has a CDF where 0.85 falls at the 92nd percentile, then ORBLq = 0.92, meaning this ncORF is more conserved than 92% of chance-conserved ORFs of the same type [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simulated ORBLv scores for a null distribution of untranslated ORFs
# (same biotype, similar length) — representing chance conservation
null_orblv = np.array([0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40,
                       0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75,
                       0.80, 0.82, 0.84, 0.86, 0.88, 0.90])

# A candidate ncORF's ORBLv score
candidate_orblv = 0.85

# ORBLq = quantile of candidate among null distribution
# i.e., fraction of null scores that are <= candidate
orblq = np.mean(null_orblv <= candidate_orblv)

# Verify: ORBLq should equal the proportion of null values <= 0.85
# Null values <= 0.85: 0.10,0.15,0.20,0.25,0.30,0.35,0.40,0.45,0.50,
#   0.55,0.60,0.65,0.70,0.75,0.80,0.82,0.84 = 17 out of 20
expected_orblq = 17 / 20  # = 0.85

assert abs(orblq - expected_orblq) < 1e-10, f"ORBLq mismatch: {orblq} vs {expected_orblq}"
assert orblq > 0.79, "ORBLq should be high for a conserved ORF"
print(f"ORBLq = {orblq:.2f} — candidate is in the {orblq*100:.0f}th percentile of null ORFs")
```

## 6. Verification & Where It Breaks
The paper validates identifications through multiple independent channels: synthetic peptide spectral matching (29 of 30 PSMs confirmed), parallel reaction monitoring with isotopically labelled peptides, and Ribo-seq concordance (88.7% validation rate for multi-peptide HLA ncORFs) [s:013][s:017]. The ORBL metric was validated by showing that ncORFs encoding HLA-detected microproteins had significantly higher ORBLq scores than undetected ones (P = 1.38 × 10⁻¹²) [s:028]. However, the framework has clear limitations: conventional tryptic proteomics detects only about 2.5% of ncORFs due to size bias [s:012][s:014], and the HLA build, while far more sensitive, captures only presented peptides (mostly 8–12 amino acids) rather than full-length protein evidence [s:015][s:018]. The peptidein category itself is explicitly provisional—further characterization may elevate or eliminate candidates [s:034]. Additionally, tissue-specific detection biases exist (e.g., stomach shows a subtle decrease in ncORF-encoded peptides), and RNA expression levels significantly influence detectability (14.3 FPKM for detected vs. 10.7 FPKM for undetected microproteins) [s:022]. The approach also cannot yet resolve whether many conserved uORFs represent functional regulatory elements versus true protein-coding genes, as the excess of high-ORBLq uORFs (45.8%) may reflect regulatory constraint rather than coding function [s:027].
