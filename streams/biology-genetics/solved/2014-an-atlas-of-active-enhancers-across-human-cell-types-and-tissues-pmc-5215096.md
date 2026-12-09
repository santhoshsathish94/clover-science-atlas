---
schema_version: '2.1'
id: PMC-5215096
kind: solved_problem
title: An atlas of active enhancers across human cell types and tissues
year: 2014
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cbb9de4df5a4c89e26f61fb1e57160aea66f2a715ee71b16db655bc3c05bf435
one_sentence_insight: Active enhancers are identified by balanced bidirectional short
  unspliced RNA detected via CAGE, a transcription-based signature absent from silent
  chromatin-marked candidates.
the_trick: 'The authors used CAGE tag directionality scores to distinguish enhancers
  from promoters: enhancers produce balanced bidirectional transcription (|D| < 0.8)
  of short, unspliced, non-polyadenylated, exosome-sensitive RNAs, while promoters
  produce unidirectional, spliced, polyadenylated transcripts. This transcription-based
  readout was applied genome-wide across 808 human CAGE libraries, yielding 43,011
  enhancer candidates validated by reporter assays, ChIP-seq co-localization, and
  zebrafish transgenesis.'
counterfactual: Without the bidirectional transcription filter, the atlas would have
  been dominated by chromatin-marked but transcriptionally silent loci, since only
  20–33.3% of untranscribed candidate regulatory regions showed significant reporter
  activity versus 67.4–73.9% of CAGE-defined enhancers.
enabling_conditions:
- Large-scale CAGE data (808 libraries covering 432 primary cells, 135 tissues, 241
  cell lines) providing genome-wide transcription start site coverage
- Existence of a computable directionality score D = (F−R)/(F+R) that cleanly separates
  bidirectional enhancer transcription from unidirectional promoter transcription
- Exosome-mediated degradation keeping enhancer RNAs short and unstable, creating
  a distinct molecular signature from stable mRNAs
- Availability of orthogonal validation assays (reporter assays, ChIP-seq, zebrafish
  transgenesis) to confirm functional activity
problem_structure:
  objects: Genomic loci represented as bidirectional CAGE tag clusters with forward
    and reverse strand tag counts, directionality scores, and genomic coordinates
    relative to annotated TSSs and exons.
  unknown: The set of actively transcribed enhancer loci across diverse human cell
    types and tissues, and their pairwise linkage to target gene promoters.
  constraints: Enhancer loci must be distant from annotated TSSs and exons, exhibit
    balanced bidirectional transcription (|D| < 0.8), and produce short unspliced
    non-polyadenylated exosome-sensitive RNAs distinct from mRNA promoters.
  objective: Identify a genome-wide set of transcriptionally active enhancer candidates
    validated by functional reporter activity and cross-validated against chromatin
    marks and transgenesis.
  regime: Genome-wide scale across 808 human CAGE libraries spanning 808 distinct
    cellular states, with tag counts per locus in the range of tens to hundreds of
    normalized CAGE tags.
  invariants: Enhancer RNAs are consistently short (median ~346 nt), unspliced (~95%),
    nuclear (>80%), non-polyadenylated (~90%), and exosome-sensitive across all cell
    types, providing a stable molecular signature independent of cellular context.
failed_attempts:
- approach: ChIP-seq for histone marks H3K4me1 and H3K27ac to identify candidate enhancer
    regions
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Chromatin marks identify candidate regulatory regions but cannot
    determine whether those regions are actively transcribed in a given cell type;
    only 11% of H3K4me1/H3K27ac loci overlapped CAGE-defined enhancers, and reporter
    assays confirmed only 20–33.3% of untranscribed candidates showed significant
    enhancer activity.
  span: s:003
- approach: DNase I hypersensitive site (DHS) mapping to locate open chromatin regions
    as enhancer candidates
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: DHSs mark accessible chromatin but do not measure transcriptional
    output; only 4% of DHSs overlapped CAGE-defined enhancers, indicating that chromatin
    accessibility alone cannot distinguish actively used enhancers from pre-marked
    or poised regulatory regions.
  span: s:013
- approach: ENCODE-predicted 'strong enhancers' based on chromatin state combinatorics
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Computational predictions from chromatin mark combinations could
    not resolve which candidate regions were transcriptionally active in a specific
    cellular state, as many chromatin-marked enhancers are pre-marked for future activity
    rather than actively functioning, making it impossible to infer actual enhancer
    usage from chromatin data alone.
  span: s:027
operator_interface:
  requires:
  - Strand-resolved signal counts (forward and reverse) at each candidate locus across
    multiple independent samples
  - A scalar asymmetry metric computable from strand-resolved counts that separates
    balanced from unidirectional behavior
  - Sufficient sample diversity to establish context-specific activity patterns rather
    than constitutive signals
  - A secondary exclusion filter to remove loci confounded by known overlapping functional
    elements
  produces:
  - A classified set of active regulatory loci distinguished by balanced bidirectional
    signal, with a continuous activity score per locus per sample
  - Pairwise linkage between active loci and downstream expression targets via cross-sample
    correlation
  conflicts_with:
  - When the signal of interest is inherently unidirectional (e.g., a process producing
    only sense-strand output), the balanced-bidirectionality filter will discard true
    positives
  - When the signal is too weak or too unstable for detection in the measurement modality,
    active loci fall below the detection floor and are missed
  - When the exclusion filter (e.g., removing known-element overlaps) is too aggressive,
    it may eliminate genuine novel regulatory loci that partially overlap annotated
    features
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'A bidirectional signal asymmetry metric is computed from strand-resolved
    observations; loci exhibiting near-symmetric (balanced) signal are retained as
    active candidates, while asymmetric (unidirectional) loci are annihilated from
    the candidate set by a threshold on the asymmetry score, yielding a purified set
    of functionally active elements.

    '
  before_state: 'A large set of candidate loci, each annotated with strand-resolved
    signal counts across many independent samples, where the candidate set is a mixture
    of genuinely active elements and inactive or pre-marked-but-silent elements that
    cannot be distinguished by available proxy measurements.

    '
  obstacle: 'Proxy measurements (chromatin accessibility, histone marks) identify
    candidate regions but cannot discriminate which are actively used in a given state;
    the inactive fraction dominates the candidate set, making it impossible to infer
    actual activity from proxies alone.

    '
  transformation: 'For each candidate locus, compute a directionality score D = (F
    − R)/(F + R) from normalized strand-resolved signal counts in flanking windows.
    Retain only loci with |D| < threshold (balanced bidirectional signal), then apply
    a secondary exclusion filter to remove loci overlapping known functional elements,
    yielding a purified set of active candidates.

    '
  invariant_exploited: 'Active regulatory elements produce a characteristic symmetric
    (balanced) bidirectional transcription signature that is structurally distinct
    from the asymmetric unidirectional signature of constitutive promoters; this symmetry
    is an invariant of the activation mechanism and is preserved across diverse cellular
    contexts, enabling clean separation by a single scalar asymmetry metric.

    '
  cost_paid: '(1) Loci with inherently unidirectional activity are discarded even
    if genuinely active (false-negative cost of the symmetry filter). (2) The secondary
    exclusion filter may remove novel elements that partially overlap annotated features.
    (3) The method requires strand-resolved signal data, which is a stricter measurement
    requirement than total-signal-only assays. (4) Unstable or low-abundance signals
    may fall below detection, causing missed active loci.

    '
  preconditions:
  - Strand-resolved signal measurements (forward and reverse strand counts) are available
    at each candidate locus
  - The phenomenon of interest produces a characteristic bidirectional transcription
    signature that is distinguishable from unidirectional background
  - Multiple independent samples are available to establish context-specific activity
    patterns
  - A known set of confounding element annotations exists for the secondary exclusion
    filter
  failure_modes:
  - If the signal of interest is inherently unidirectional, the balanced-bidirectionality
    filter discards all true positives (symmetry assumption violated)
  - If signal abundance is too low relative to detection threshold, active loci are
    missed (detection floor failure)
  - If the threshold |D| < 0.8 is too permissive, promoter-like loci with moderate
    strand bias leak into the active set (threshold mis-calibration)
  - If the secondary exclusion filter is too aggressive, genuinely novel regulatory
    loci overlapping annotated features are eliminated (over-exclusion)
  - Cross-sample correlation for target linkage is indirect and may produce spurious
    associations in the absence of direct physical interaction data
sources:
- id: PMC-5215096
  title: An atlas of active enhancers across human cell types and tissues
  url: https://doi.org/10.1038/nature12787
solves:
- P-an-atlas-of-active-enhancers-across-human-cell-types-and
uses:
- bidirectional-strand-asymmetry-detection
- threshold-based-signal-classification
- cross-sample-correlation-linkage
breaks_obstacle:
- chromatin-marked-but-transcriptionally-silent-candidates
- indirect-proxy-cannot-distinguish-active-from-poised
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 9015ae58a67a
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 61.57
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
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
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Active enhancers in human cells are identified by their signature of bidirectional, capped, exosome-sensitive short unspliced RNAs detected via CAGE, a feature absent from untranscribed chromatin-defined enhancer candidates [s:002][s:006].
- **The Trick:** Rather than relying on histone marks or chromatin accessibility alone, the authors used the presence of balanced bidirectional CAGE tag clusters (directionality score |D| < 0.8) as a direct, transcription-based readout of enhancer activity, yielding 43,011 enhancer candidates across 808 human CAGE libraries [s:006][s:042].
- **Counterfactual:** Without the bidirectional transcription filter, the atlas would have been dominated by chromatin-marked but transcriptionally silent loci; only 20–33.3% of untranscribed candidate regulatory regions showed significant reporter activity, versus 67.4–73.9% of CAGE-defined enhancers [s:007].

## 1. What Was the Problem?
Precise regulation of gene expression in time and space is essential for development, differentiation, and homeostasis in higher organisms [s:003]. Enhancers—remote regulatory elements that increase transcription independent of orientation, position, and distance to a promoter—were known to be critical for cell type specificity, but their genomic locations and usage across the vast diversity of human cell types and tissues had never been systematically mapped [s:003]. Prior detection methods relied on chromatin marks (H3K27ac, H3K4me1) and DNase I hypersensitive sites (DHSs) from ChIP-seq assays, which identify candidate regulatory regions but cannot distinguish which are actively used in a given cellular state [s:003][s:027]. The bottleneck was that many chromatin-defined enhancers are not regulatory active in a particular cellular state, yet may be pre-marked for fast regulatory activity upon stimulation, making it impossible to infer actual enhancer usage from chromatin data alone [s:027]. Understanding the regulatory programs underlying differentiation, homeostasis, and disease-associated variants required a comprehensive, activity-based atlas of enhancers across human tissues [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Chromatin-based methods (ChIP-seq for H3K4me1/H3K27ac, DHS mapping) identified candidate enhancer regions but could not determine whether those regions were actively transcribed in a given cell type [s:003][s:027]. Only 4% of DHSs overlapped CAGE-defined enhancers, and only 11% of H3K4me1/H3K27ac loci overlapped CAGE-defined enhancers, indicating that a large fraction of chromatin-marked candidate regions are not transcriptionally active [s:013]. Reporter assays confirmed this gap: only 20–33.3% of untranscribed candidate regulatory regions (DHSs, ENCODE-predicted "strong enhancers") showed significant enhancer reporter activity in HeLa-S3 cells, while 67.4–73.9% of CAGE-defined enhancers were active [s:007]. The fundamental bottleneck was the absence of a direct, transcription-based measurement of enhancer activity that could be applied genome-wide across a large panel of diverse human cell types and tissues [s:003][s:027].

## 3. What Solution Worked
The authors leveraged the FANTOM5 CAGE dataset—covering 432 primary cell, 135 tissue, and 241 cell line samples—to identify enhancers by their unique transcriptional signature: bidirectional pairs of capped RNAs with low directionality scores [s:006][s:031]. Active enhancers produce short (~median 346 nt), unspliced (~95%), nuclear (>80%), non-polyadenylated (~90%), exosome-sensitive RNAs in both directions, distinguishing them from mRNA promoters whose sense-strand transcripts are longer, spliced, and polyadenylated [s:009][s:028]. The pipeline identified 43,011 bidirectional loci with |D| < 0.8, located distant from annotated TSSs and exons, across 808 human CAGE libraries [s:006][s:042]. This transcription-based approach was validated by reporter assays (67.4–73.9% activity rate), ChIP-seq co-localization (71% supported by proximal H3K4me1/H3K27ac peaks, 87% by DHSs), and zebrafish transgenesis (3 of 5 conserved enhancers drove tissue-specific expression) [s:007][s:013][s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Bidirectional CAGE tag cluster identification:** From 1,714,047 forward and 1,597,186 reverse strand CAGE tag clusters, 1,261,036 divergent (reverse-forward) pairs separated by at most 400 bp were identified and merged into 200,171 bidirectional loci [s:039].
2. **Directionality filtering:** Each bidirectional locus was assigned a directionality score D = (F−R)/(F+R) computed from normalized CAGE tag counts in 200 bp flanking windows; loci with |D| < 0.8 (non-promoter-like, balanced bidirectional transcription) were retained [s:034][s:041][s:042].
3. **Promoter exclusion:** Loci overlapping TSSs and exons of protein-coding and non-coding genes were removed, yielding a final set of 43,011 putative enhancers [s:042].
4. **Validation by reporter assay:** Randomly selected CAGE-defined enhancers (46 strong, 41 moderate, 36 low activity) were tested in HeLa-S3 and HepG2 cells; 67.4–73.9% showed significant reporter activity, compared to only 20–33.3% of untranscribed candidate regulatory regions [s:007].
5. **Exosome sensitivity confirmation:** siRNA-mediated depletion of hMTR4 (SKIV2L2), a co-factor of the exosome complex, resulted in a median 3.14-fold increase of capped enhancer-RNA abundance, confirming that enhancer RNAs are exosome-sensitive like PROMPTs [s:011].
6. **Enhancer–target gene linkage:** Pair-wise expression correlation between enhancer CAGE expression and TSS expression across 808 libraries linked 64% of enhancers to at least one correlated TSS within 500 kb; 10,260 (15.3%) associations were supported by ChIA-PET interaction data, a fraction 4.8-fold higher than predictions from DNase hypersensitivity correlations [s:022].
7. **Enhancer redundancy and expression strength:** On average, a RefSeq TSS was associated with 4.9 enhancers and an enhancer with 2.4 TSSs; model shrinkage showed that typically only 1–3 enhancers are necessary to explain the expression variance of a linked gene, and the number of redundant enhancers near a TSS increased with maximal TSS expression, implying redundancy confers additive expression strength rather than distinct spatial patterns [s:023][s:024].

## 5. Concrete Walkthrough / Core Equation
The directionality score D = (F − R) / (F + R) quantifies strand bias at a bidirectional locus, where F and R are the sums of CAGE tags on the forward and reverse strands, respectively [s:034][s:041]. A value of D = 0 indicates perfectly balanced bidirectional transcription (enhancer-like), while |D| close to 1 indicates unidirectional behavior (promoter-like) [s:034]. The paper filters for |D| < 0.8 to retain enhancer candidates [s:042]. Below is a deterministic numpy check verifying this formula on fixed tag counts. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fixed CAGE tag counts for a putative enhancer locus
F = 120  # forward strand tags
R = 100  # reverse strand tags

# Directionality score: D = (F - R) / (F + R)
D = (F - R) / (F + R)

# Verify the formula
assert D == 20 / 220, f"Expected 20/220, got {D}"

# Verify enhancer filter: |D| < 0.8
assert abs(D) < 0.8, "Should pass enhancer filter"

# Verify a promoter-like locus fails the filter
F_prom = 200
R_prom = 10
D_prom = (F_prom - R_prom) / (F_prom + R_prom)
assert abs(D_prom) >= 0.8, "Promoter-like locus should fail enhancer filter"

# Verify D=0 for perfectly balanced transcription
F_bal = 80
R_bal = 80
D_bal = (F_bal - R_bal) / (F_bal + R_bal)
assert D_bal == 0.0, "Balanced locus should have D=0"
```

## 6. Verification & Where It Breaks
The CAGE-based enhancer atlas was validated through multiple independent lines of evidence: reporter assays confirmed 67.4–73.9% activity for CAGE-defined enhancers versus 20–33.3% for untranscribed candidates [s:007]; ChIP-seq co-localization showed 71% of CAGE-defined enhancers were supported by proximal H3K4me1/H3K27ac peaks and 87% by DHSs from the same cell type [s:013]; and zebrafish transgenesis confirmed tissue-specific enhancer activity for 3 of 5 evolutionarily conserved CAGE-defined human enhancers [s:016]. Disease-associated SNP enrichment was demonstrated for traits including Graves' disease (thyroid-specific enhancers) and chronic lymphocytic leukemia (lymphocyte-specific enhancers) [s:026]. However, the method has limitations: given the relative instability of enhancer RNAs, some chromatin-defined sites may be active but fall below the limits of CAGE detection [s:027]. The enhancer-to-target-gene linkage relies on expression correlation, which is indirect; while 15.3% of associations are supported by ChIA-PET data, the majority remain computationally inferred [s:022]. Additionally, differential exosome activity between cell types might affect the number of detected enhancers, though no correlation between hMTR4 mRNA expression and enhancer detection was found [s:018].
