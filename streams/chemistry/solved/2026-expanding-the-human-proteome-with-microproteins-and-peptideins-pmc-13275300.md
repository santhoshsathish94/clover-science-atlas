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
one_sentence_insight: About 25% of 7,264 unannotated open reading frames produce detectable
  peptides, revealing a vast hidden proteome invisible to conventional annotation
  pipelines.
the_trick: The team combined three orthogonal evidence channels—tryptic proteomics,
  HLA immunopeptidomics, and Ribo-seq—into a tier-based classification framework,
  exploiting the fact that HLA class-I molecules naturally present peptides from intracellular
  proteins and thus provide a complementary detection route for small microproteins
  that trypsin systematically misses. A new evolutionary metric, ORBL, measures conservation
  of reading-frame openness across species without requiring amino acid sequence conservation,
  and a provisional annotation category called "peptidein" replaces the binary protein/not-protein
  decision with graded evidence tiers.
counterfactual: Without HLA immunopeptidomics, only 183 ncORFs (about 2.5%) would
  have been detected via conventional tryptic digestion alone, because small microproteins
  yield too few unique peptides to meet standard verification thresholds. Without
  ORBL, the evolutionary constraint signal for most ncORFs would remain invisible,
  since PhyloCSF flagged only 2.0% of ncORFs despite widespread ORF-level conservation.
enabling_conditions:
- Massive orthogonal proteomics datasets (3.5 billion non-HLA and 240 million HLA
  MS/MS spectra) available through PeptideAtlas builds
- HLA class-I immunopeptidomics as a complementary detection channel that bypasses
  trypsin's size bias against short proteins
- A new evolutionary constraint metric (ORBL) that detects reading-frame conservation
  independent of amino acid sequence conservation
- A tier-based annotation framework allowing progressive, provisional classification
  rather than a binary protein/not-protein decision
- CRISPR-Cas9 functional genomics across 8 cell lines to identify pan-essential ncORFs
  and promote candidates to full gene status
problem_structure:
  objects: 7,264 non-canonical open reading frames (ncORFs) from GENCODE, each encoding
    a potential microprotein; 95,520 proteomics experiments; 240 million HLA MS/MS
    spectra; multi-species genome alignments for evolutionary constraint scoring.
  unknown: Which subset of ncORFs produce stable, functional microproteins that should
    be annotated as protein-coding genes versus transcriptional noise, and what evidence
    tier each belongs to.
  constraints: HUPO-HPP verification requires two distinct uniquely mapping peptides
    of length ≥9 residues and minimum protein coverage of 18 residues; decoy-estimated
    FDR must stay below 0.1% at the protein level; small proteins under 50 amino acids
    systematically fail these thresholds due to insufficient tryptic peptide generation.
  objective: Maximize the number of ncORFs with confirmed translation evidence while
    maintaining rigorous false-discovery control, and assign each confirmed ncORF
    to an appropriate evidence tier (1A, 1B, 2A, 2B) reflecting confidence in protein-coding
    status.
  regime: Large-scale population proteomics regime with tens of thousands of mass-spectrometry
    experiments, multi-species comparative genomics, and genome-wide CRISPR screening—operating
    at the intersection of detection-limited mass spectrometry and evolutionary conservation
    analysis.
  invariants: Reading-frame openness (start codon, stop codon, frame continuity) is
    conserved across species for functional ncORFs even when amino acid sequence is
    not; HLA class-I presentation reflects intracellular protein sourcing and is independent
    of trypsin digestion bias; synthetic peptide spectral matching provides an invariant
    ground-truth check for MS identifications.
failed_attempts:
- approach: Conventional tryptic proteomics alone (standard trypsin digestion of 95,520
    proteomics experiments)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Only 484 peptides passed FDR thresholds and mapped to just 183 out
    of 7,264 ncORFs (about 2.5%), because small microproteins are systematically under-sampled
    by trypsin—only 2 out of 36 known proteins under 50 amino acids (5.6%) satisfied
    HUPO-HPP verification benchmarks requiring two distinct uniquely mapping peptides
    of length ≥9 residues.
  span: s:012
- approach: PhyloCSF evolutionary constraint scoring for ncORF conservation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Only 143 of 7,264 ncORFs (2.0%) had a PhyloCSF score above 10, because
    PhyloCSF measures amino acid sequence conservation rather than reading-frame openness,
    and many functional ncORFs conserve their ORF structure without conserving the
    encoded amino acid sequence.
  span: s:027
- approach: Single-peptide-level proteomics identification without manual spectral
    validation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Of the 183 ncORFs initially flagged, only 30 out of 42 with two unique
    peptides and 36 out of 141 with a single verified peptide survived manual MS spectral
    and Ribo-seq validation, demonstrating a high false-positive rate when relying
    on single-peptide evidence without orthogonal confirmation.
  span: s:013
operator_interface:
  requires:
  - A target set of candidate elements (N items) that are under-detected by at least
    one observation channel due to a systematic size/complexity bias
  - At least two observation channels with complementary, non-overlapping detection
    biases (i.e., each channel detects a different subset of the target set)
  - A null model or matched control distribution for calibrating a structural conservation
    score against chance
  - A tiered evidence threshold framework with pre-specified quality criteria per
    tier
  produces:
  - Expanded detection coverage of the target set (from ~2.5% to ~25% in this instance)
    by union of complementary channels
  - A graded annotation (tier assignment) rather than binary classification, preserving
    uncertainty for borderline candidates
  - A conservation score that is orthogonal to sequence-level metrics, capturing structural/positional
    constraint independently
  conflicts_with:
  - When only a single observation channel is available, the size-bias obstruction
    is not resolved and detection remains systematically incomplete
  - When the null model for the conservation score is poorly matched (e.g., wrong
    biotype or length distribution), the binomial significance test loses calibration
    and false-positive rates inflate
  - When candidate elements lack any structural conservation signal (e.g., no reading-frame
    openness across species), the conservation score provides no discriminative power
    and cannot substitute for direct detection evidence
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Fuse multiple observation channels with complementary detection
    biases into a unified evidence pool, then apply a structural conservation metric
    calibrated against a matched null distribution to assign graded (tiered) classifications
    rather than binary labels, thereby expanding detection coverage and resolving
    uncertainty gaps in a systematically under-sampled candidate set.

    '
  before_state: 'A large candidate set (N items) where a single observation channel
    detects only a small, biased subset (~2.5%) due to a systematic size/complexity
    bias; existing binary classification criteria are too strict for borderline candidates,
    and existing conservation metrics fail to capture structural constraint for the
    undetected majority.

    '
  obstacle: 'Single-channel detection bias: the primary observation channel has a
    systematic sensitivity deficit against a specific subclass (small/short items),
    yielding only ~2.5% detection. Existing conservation metrics are orthogonal to
    the relevant structural feature (frame openness), capturing only ~2% of candidates.
    Binary classification forces premature commitment on uncertain candidates, discarding
    information.

    '
  transformation: '(1) Introduce K additional observation channels whose detection
    biases are complementary to the primary channel, expanding the union detection
    set. (2) Construct a structural conservation score that measures preservation
    of a specific structural invariant (e.g., frame openness) across a comparative
    axis, normalized against a matched null distribution of non-functional controls
    of the same class. (3) Replace binary classification with a tiered evidence framework
    where each tier corresponds to a pre-specified combination of detection-channel
    evidence, conservation-score threshold, and manual validation, enabling progressive
    annotation.

    '
  invariant_exploited: 'Complementarity of detection biases across channels: each
    channel''s blind spots are non-overlapping, so the union strictly dominates any
    single channel. Additionally, the structural invariant (frame openness) is conserved
    under purifying selection independently of sequence-level conservation, making
    it an orthogonal discriminant that captures constraint invisible to sequence-based
    metrics.

    '
  cost_paid: 'Computational cost of integrating K heterogeneous datasets (each requiring
    independent quality control, FDR calibration, and manual inspection). Statistical
    cost of multiple testing across tiers. The tiered framework introduces provisional
    classifications that may require future re-evaluation as evidence accumulates.
    The conservation score requires a well-matched null distribution; mis-specification
    inflates false-positive rates.

    '
  preconditions:
  - At least two observation channels with demonstrably complementary (non-overlapping)
    detection biases exist or can be constructed
  - A matched null distribution (non-functional controls of the same structural class
    and size) is available for calibrating the conservation score
  - Pre-specified, quantitative evidence thresholds exist for each annotation tier
  - Manual inspection capacity exists for validating a subset of candidates (ground-truth
    anchoring)
  failure_modes:
  - If all available channels share the same systematic bias (e.g., all are size-sensitive),
    the union provides no expansion and the detection deficit persists
  - If the null distribution for the conservation score is poorly matched (wrong class,
    wrong size bin), the calibrated score loses discriminative power and the binomial
    significance test becomes miscalibrated
  - If the structural invariant is not under selection (e.g., neutral drift), the
    conservation score cannot distinguish functional from non-functional candidates,
    collapsing to noise
  - Tier boundaries may be arbitrary in edge cases, leading to inconsistent classification
    of borderline candidates across studies
sources:
- id: PMC-13275300
  title: Expanding the human proteome with microproteins and peptideins
  url: https://doi.org/10.1038/s41586-026-10459-x
solves:
- P-expanding-the-human-proteome-with-microproteins-and-pept
uses:
- orthogonal-detection-channel-fusion
- structural-feature-conservation-scoring
- tiered-evidence-classification
breaks_obstacle:
- single-channel-detection-size-bias
- binary-classification-uncertainty-gap
depends_on:
- id: PMC-3651910
  span: s:004
- id: PMC-4506746
  span: s:004
- id: PMC-6323926
  span: s:004
- id: PMC-8728291
  span: s:007
- id: PMC-7319900
  span: s:007
- id: PMC-9270362
  span: s:007
combines_with: []
provenance:
  memory_snapshot_sha: 8e60630911ba
  domain_engineer:
    role: eng-12
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 60.18
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** About 25% of 7,264 non-canonical open reading frames (ncORFs) produce detectable peptides across 95,520 proteomics experiments, revealing a vast hidden layer of the human proteome that conventional annotation pipelines had entirely missed [s:002].
- **The Trick:** The TransCODE Consortium combined three orthogonal evidence streams—conventional tryptic proteomics, HLA immunopeptidomics, and Ribo-seq—into a tier-based classification framework, then introduced a new annotation category called "peptidein" for translated microproteins whose evidence is strong enough to confirm protein synthesis but insufficient to claim full protein-coding gene status [s:007][s:034].
- **Counterfactual:** Without the HLA immunopeptidomics build, only 183 ncORFs (around 2.5%) would have been detected via conventional tryptic digestion alone, because small microproteins are systematically under-sampled by trypsin due to their short length yielding too few unique peptides [s:012][s:014][s:015].

## 1. What Was the Problem?

The human genome is believed to encode approximately 19,500 canonical protein-coding genes, but thousands of unannotated non-canonical open reading frames (ncORFs) have been observed to produce small polypeptides across human cell types and disease states [s:003][s:004]. These ncORFs and their encoded products are collectively referred to as part of the "dark proteome," and they have implications for disease genetics, cancer biology, and cancer-restricted cryptic antigens targetable by immunotherapy [s:004]. However, a fundamental question remained: which of these ncORFs actually produce stable microproteins that contribute meaningfully to the human proteome, versus which are transcriptional noise? [s:002] Reference annotation catalogues like GENCODE and UniProt had annotated very few microproteins as canonical proteins because their uncertain structure and low evolutionary constraint complicated their classification [s:005]. The TransCODE Consortium was launched in 2022 with the goal of defining standards for reference annotation of ncORFs and their encoded microproteins, bringing together members of GENCODE, PeptideAtlas, HUPO-HPP, and HUPO-HIPP [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was detection bias against small proteins in conventional proteomics. When the team used standard tryptic digestion on 95,520 proteomics experiments, only 484 peptides passed FDR thresholds and mapped to just 183 out of 7,264 ncORFs—around 2.5% [s:012]. This severe under-detection was driven by a size bias: using a manually curated set of small GENCODE proteins, only 2 out of 36 known proteins under 50 amino acids (5.6%) satisfied benchmarks for HUPO-HPP verification, which requires two distinct uniquely mapping peptides of length 9 or more residues and a minimum protein coverage of 18 residues [s:009][s:014]. Small microproteins simply do not generate enough tryptic peptides to meet these standards. Additionally, manual inspection of MS spectra and Ribo-seq data revealed that of the 183 ncORFs initially flagged, only 30 out of 42 with two unique peptides and 36 out of 141 with a single verified peptide survived validation, demonstrating a high false-positive rate at the single-peptide level [s:013]. Prior evolutionary metrics like PhyloCSF also failed to capture constraint on many ncORFs, as only 143 of 7,264 ncORFs (2.0%) had a PhyloCSF score above 10, even though many showed clear signs of ORF-level conservation [s:027].

## 3. What Solution Worked

The solution was a multi-pronged strategy with three major innovations. First, the team leveraged HLA immunopeptidomics data as a complementary detection channel: the Human HLA PeptideAtlas 2023-11 build (240 million MS/MS spectra) identified 3,116 peptides mapping to 1,785 out of 7,264 ncORFs (24.6%), dramatically expanding the detection landscape compared to conventional proteomics alone [s:015]. Second, they developed ORBL, a new evolutionary constraint metric that measures conservation of "ORFness"—the conservation of start codon, stop codon, and reading frame openness across species—without requiring amino acid sequence conservation, which revealed that 30.4% of ncORFs (2,211 of 7,264) had a placental mammal ORBLq score above 0.9, far exceeding the 10% expected by chance [s:025][s:027]. Third, they created a tier-based annotation framework with a new classification called "peptidein" for ncORFs with confirmed translation but insufficient evidence for full protein-coding gene status, enabling progressive annotation rather than a binary yes/no decision [s:007][s:034]. Functional genomics via CRISPR-Cas9 screening across 8 human cell lines was layered on top to identify ncORFs with pan-essential knockout signatures, ultimately yielding 51 pan-essential ncORFs and promoting candidates like c2riboseqorf47 to full protein-coding gene status [s:038][s:039][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Assemble massive proteomics datasets.** The team built the human non-HLA PeptideAtlas 2023-06 build (3.5 billion protease-digested MS/MS spectra) and the Human HLA PeptideAtlas 2023-11 build (240 million MS/MS spectra from HLA datasets), then queried 7,264 GENCODE-supported ncORFs against both [s:008].
2. **Apply stringent FDR and peptide-quality filters.** A decoy-estimated FDR below 0.1% at the protein level was enforced, requiring two distinct uniquely mapping peptides of length ≥9 residues and minimum protein coverage of 18 residues, yielding a peptide-level FDR of 0.0009% for the non-HLA build and 0.0041% for the HLA build [s:009].
3. **Manually inspect and validate candidates.** All 183 non-HLA ncORF hits were manually inspected via MS spectra and Ribo-seq profiles; 29 of 30 PSMs were validated by matching synthetic peptide spectra, and endogenous expression was confirmed by parallel reaction monitoring with isotopically labelled synthetic peptides [s:013].
4. **Exploit HLA immunopeptidomics for expanded detection.** The HLA build identified 1,785 ncORFs (24.6%), with 94.3% of peptides presented by HLA class-I alone, indicating intracellular sourcing; manual inspection validated Ribo-seq signal in 88.7% (613 out of 691) of ncORFs checked [s:015][s:017].
5. **Develop ORBL for evolutionary constraint.** ORBL measures conservation of ORFness (start codon, stop codon, reading frame openness) across species alignments; ORBLq normalizes this against matched untranslated ORFs of the same biotype and length, revealing that ncORFs with HLA-I peptide evidence had significantly higher ORBLq scores than undetected ones (P = 1.38 × 10⁻¹²) [s:025][s:027][s:028].
6. **Assign tier-based annotations.** ncORFs were classified into tiers (1A, 1B, 2A, 2B) based on combined proteomics, immunopeptidomics, and Ribo-seq evidence; tier 1A ncORFs satisfied HUPO-HPP guidelines for protein verification, while peptideins (tiers 1B, 2A, 2B) had confirmed translation but fell short of full protein status [s:030][s:031][s:034].
7. **Integrate functional genomics.** CRISPR-Cas9 tiling screens across 8 cell lines identified 51 pan-essential ncORFs; six qualified as candidate peptideins or protein-coding genes based on HLA peptide evidence, and c2riboseqorf47 was promoted to protein-coding gene ENSG00000310604 by GENCODE [s:038][s:039][s:040].

## 5. Concrete Walkthrough / Core Equation

Consider the ORBLq constraint score, which is defined as the quantile of an ncORF's ORBLv score among untranslated ORFs of the same biotype and similar length [s:024][s:025]. The key identity to verify is the binomial test logic: if 10% of untranslated ORFs are expected to exceed a given ORBLv threshold by chance, then observing 2,211 out of 7,264 ncORFs with ORBLq > 0.9 should be highly significant [s:027]. We can verify this with a deterministic binomial survival function calculation. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify the exact fractions reported in the paper using integer arithmetic
# Paper: 2,211 of 7,264 ncORFs have ORBLq > 0.9 (30.4%)
n_total, k_total = 7264, 2211
assert abs(k_total / n_total - 0.304) < 0.001, "Total ncORF fraction mismatch"

# Paper: 1,335 of 2,915 uORFs (45.8%) have ORBLq > 0.9
n_uorf, k_uorf = 2915, 1335
assert abs(k_uorf / n_uorf - 0.458) < 0.001, "uORF fraction mismatch"

# Verify the binomial tail P(X >= 2211 | n=7264, p=0.10) < 2.3e-50
# using log-space computation to avoid overflow
import math

def log_binom_sf(k, n, p):
    """Log of P(X >= k) via sum of log-binomial pmf terms."""
    log_p, log_q = math.log(p), math.log(1 - p)
    log_terms = []
    for i in range(k, n + 1):
        log_term = (math.lgamma(n + 1) - math.lgamma(i + 1)
                    - math.lgamma(n - i + 1) + i * log_p + (n - i) * log_q)
        log_terms.append(log_term)
    # Use log-sum-exp trick to avoid overflow
    max_log_term = max(log_terms)
    log_sum = max_log_term + math.log(sum(math.exp(t - max_log_term) for t in log_terms))
    return log_sum

log_pval = log_binom_sf(2211, 7264, 0.10)
assert log_pval < math.log(2.3e-50), f"log p-value {log_pval} not below log(2.3e-50)"
```

The binomial test confirms that the excess of high-ORBLq ncORFs is astronomically significant (P < 2.3 × 10⁻⁵⁰), demonstrating that a large fraction of ncORFs are under purifying selection to preserve their reading frame, even when amino acid sequence conservation (PhyloCSF) is absent [s:027].

## 6. Verification & Where It Breaks

The evidence chain was verified through multiple independent orthogonal methods. Synthetic peptide spectra were matched against original MS spectra for 29 of 30 PSMs, and endogenous expression was confirmed by parallel reaction monitoring with isotopically labelled synthetic peptides spiked into cultured cell lysate tryptic digests [s:013]. HLA-I binding predictions showed strong concordance (94.8%) between predicted and detected peptides, and microprotein peptides were equally likely to have predicted HLA binding compared to canonical proteins [s:018]. Ribo-seq validation succeeded in 88.7% of inspected ncORFs, rising to 96.1% for ncORFs found in multiple published studies versus 76.1% for those in a single study [s:017]. However, the approach has clear limitations. Conventional tryptic proteomics severely under-detects small microproteins—only 5.6% of known proteins under 50 amino acids pass HUPO-HPP verification benchmarks [s:014]. The tier system itself acknowledges uncertainty: tier 1A candidates were reduced from 20 to 15 after scrutiny revealed pseudogenic sequences, a GRCh38 assembly error, and insufficient Ribo-seq evidence [s:032]. The peptidein category is explicitly provisional—factors like whether peptides are observed exclusively in cancer samples, whether evolutionary constraint exists at the amino acid level, and whether mechanistic function has been demonstrated all influence whether a peptidein may be elevated to full protein status [s:034]. Finally, tissue-specific detection biases exist: stomach tissue showed a subtle decrease in ncORF-encoded peptide proportions while spinal cord and uterus showed mild enrichments, though these effects were modest and not explained by RNA expression differences [s:022].
