---
schema_version: '2.1'
id: ARXIV-2003.13655
kind: solved_problem
title: Structural analysis of SARS-CoV-2 and prediction of the human interactome
year: 2020
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: b6dcb6643c7eb12c022ba11bd78cff52ca579ec7e760876c3d4ada70adc81cb3
one_sentence_insight: The SARS-CoV-2 genome's most double-stranded regions, especially
  the 5′ end and spike S locus, preferentially recruit specific human RNA-binding
  proteins whose functions converge on antiviral defense.
the_trick: The authors partitioned the viral genome into 30 non-overlapping 1000-nucleotide
  fragments and screened each against 3340 human RNA-binding proteins using catRAPID
  omics, which estimates binding propensity from secondary structure, hydrogen bonding,
  and van der Waals contributions. This proteome-scale interaction screen was coupled
  with CROSS structural profiling and CROSSalign conservation analysis across ~2800
  coronaviruses, producing over 100,000 predicted interactions ranked by Z-score and
  linking structural stability to functional annotation.
counterfactual: Without the structural profiling step to identify which genomic regions
  are double-stranded and therefore likely to recruit proteins, the interaction screen
  would lack spatial resolution to pinpoint the 5′ and spike S regions as the most
  protein-recruiting elements. The conservation analysis connecting structural stability
  to ACE2-binding function would also be impossible.
enabling_conditions:
- Complete SARS-CoV-2 genome sequence available (Wuhan strain MN908947.3)
- CROSS algorithm capable of single-nucleotide-resolution structural profiling without
  sequence-length restrictions
- catRAPID omics able to scale binding prediction across 3340 human RBPs simultaneously
- Large coronavirus sequence database (~2800 genomes) enabling cross-species structural
  conservation analysis via Dynamic Time Warping
- Independent experimental datasets (Gordon et al.) available for partial validation
  of computational predictions
problem_structure:
  objects: A viral RNA genome (~29,903 nucleotides) partitioned into 30 fixed-length
    fragments of 1000 nt each, and a set of 3340 human RNA-binding proteins, each
    characterized by amino-acid sequence and predicted secondary structure.
  unknown: The full map of which human RNA-binding proteins bind to which genomic
    regions of SARS-CoV-2, ranked by binding propensity (Z-score), and the structural
    conservation profile of each genomic region across coronaviruses.
  constraints: Interactions must be predicted from sequence and structure alone (no
    experimental binding data available in real time). Structural predictions must
    operate at single-nucleotide resolution without sequence-length restrictions.
    Interaction scores must be normalized against a reference RBP background distribution
    to enable cross-fragment comparison.
  objective: Identify the genomic regions with highest structural propensity for protein
    recruitment, rank all predicted protein–RNA interactions by statistical significance
    (Z-score), and functionally annotate the predicted interactors via Gene Ontology
    enrichment.
  regime: Genome-scale structural profiling (~30,000 nt) crossed with proteome-scale
    interaction prediction (3340 proteins × 30 fragments = 100,200 pairwise predictions),
    operating in a regime where no experimental ground truth exists for the novel
    virus.
  invariants: The secondary structure of spike S nucleotides 23000–24000 is conserved
    across ~2800 coronaviruses by both structural (CROSSalign DTW) and sequence (Clustal
    W) measures. The 5′ end and spike S regions consistently show the highest double-stranded
    density. The Z-score normalization formula Z = (raw − μ_ref) / σ_ref remains fixed
    across all fragment–protein pairs.
failed_attempts:
- approach: Experimental protein–RNA interaction mapping via CLIP-based methods
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: CLIP-based methods are low-throughput, require specific antibodies
    for each protein, and cannot scale to screen the full human RBP proteome (>3000
    proteins) against a novel viral genome in real time, making exhaustive interaction
    mapping infeasible during an emerging pandemic.
  span: s:008
- approach: Sequence-based conservation analysis alone (without structural profiling)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Two sequences can be divergent yet maintain the same secondary structure,
    or conserved in sequence yet differ in structural propensity, so sequence-only
    conservation analysis misses the structural dimension needed to identify which
    regions are competent to recruit proteins.
  span: s:012
- approach: Prior structural prediction tools applied at genome scale
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Existing structural prediction tools imposed sequence-length restrictions
    or were too computationally slow for genome-scale profiling of a ~30,000-nucleotide
    viral genome at single-nucleotide resolution, preventing the structural profiling
    step from being performed at the required scale.
  span: s:029
operator_interface:
  requires:
  - A linear sequence of discrete subunits (length ≥ fragment_size × n_fragments)
    that can be partitioned into fixed-length non-overlapping windows
  - A reference background distribution of the target interaction type (e.g., a curated
    set of known binders) from which mean and standard deviation can be estimated
    for normalization
  - A computational predictor of pairwise interaction propensity that accepts (protein_sequence,
    nucleic_acid_sequence) pairs and returns a scalar binding score decomposable into
    physical contributions
  - An independent structural or thermodynamic validation method applicable at the
    same resolution as the primary profiler
  produces:
  - A ranked list of candidate pairwise interactions per fragment, normalized by Z-score
    against the reference background, filterable at tunable stringency thresholds
  - A per-position structural density profile of the input sequence, comparable across
    sequences via alignment of structural profiles (not just raw sequences)
  - Functional enrichment annotations for each fragment's interactor set, linking
    predicted binders to known biological process categories
  conflicts_with:
  - When the reference background distribution is itself contaminated with the interaction
    class under study, Z-score normalization loses discriminative power
  - When subunit-level sequence variability is so high that fixed-length fragments
    span structurally incoherent regions, fragment-wise screening produces false negatives
    at fragment boundaries
  - When the interaction predictor's intrinsic accuracy (e.g., AUC) is too low for
    the chosen Z-score threshold to yield a meaningful positive predictive value
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A long sequential input is partitioned into fixed-length non-overlapping
    fragments; each fragment is independently screened against a large reference set
    of candidate partners using a physics-based propensity predictor, and raw scores
    are normalized against a reference background distribution to produce a ranked,
    thresholdable interaction map at fragment resolution, which is then aggregated
    with a coarser structural profile of the full sequence to identify regions of
    highest interaction propensity.

    '
  before_state: 'A single long sequential input (e.g., a genome-length string) with
    no known partition into functionally coherent interaction domains, and a large
    uncharacterized set of candidate partner molecules with no pre-computed affinity
    scores against any sub-region of the input.

    '
  obstacle: 'Exhaustive pairwise screening of every sub-region against every candidate
    partner is combinatorially infeasible at full resolution; moreover, sequence-level
    similarity alone does not guarantee structural or functional equivalence, so conservation
    in one representation may miss the relevant interaction landscape captured in
    another.

    '
  transformation: '(1) Partition the input sequence into fixed-length non-overlapping
    fragments. (2) Independently profile each fragment''s structural propensity at
    single-element resolution using a physics-based folding predictor, producing a
    per-position structural density profile. (3) Align structural profiles across
    multiple input sequences via dynamic time warping to identify structurally conserved
    (not merely sequence-conserved) regions. (4) Screen each fragment against the
    full candidate partner set using a propensity predictor decomposable into physical
    interaction terms, yielding a raw score matrix. (5) Normalize each score against
    the mean and standard deviation of a reference partner set to produce Z-scores,
    then filter at tunable thresholds to yield a sparse ranked interaction map per
    fragment. (6) Apply functional enrichment to each fragment''s filtered interactor
    set to assign biological meaning.

    '
  invariant_exploited: 'The assumption that interaction propensity is approximately
    local to each fragment (i.e., that a fragment''s binding behavior is dominated
    by its own structural and sequence content rather than long-range context), and
    that the reference background distribution of interaction scores is stationary
    enough that Z-score normalization is a valid dimensionless ranking criterion across
    different fragments and different partner sets.

    '
  cost_paid: 'Fixed-length partitioning introduces boundary artifacts: true interaction
    sites spanning fragment boundaries are split and may be missed or diluted. The
    propensity predictor has finite accuracy (AUC ~0.78 in the source domain), so
    a non-trivial fraction of high-Z-score predictions are false positives. The reference
    background distribution must be representative; if it is biased toward or against
    the interaction class under study, normalization compresses or inflates the dynamic
    range. Computational cost scales linearly in (n_fragments × n_candidates), which
    is tractable only because each fragment is screened independently and in parallel.

    '
  preconditions:
  - The input sequence must be long enough to be meaningfully partitioned into multiple
    fixed-length fragments (length ≫ fragment_size).
  - A reference background set of candidate partners must exist with known or estimable
    interaction propensity scores, enabling mean and standard deviation computation
    for Z-score normalization.
  - The interaction propensity predictor must accept arbitrary (partner, fragment)
    pairs and return a scalar score; it need not be exact but must be monotone with
    respect to true binding affinity for Z-score ranking to be informative.
  - The structural profiling method must operate without sequence-length restrictions
    and produce comparable profiles across different input sequences for alignment.
  failure_modes:
  - If the true interaction landscape is dominated by long-range structural contacts
    spanning multiple fragments, the fixed-length partition severs the relevant signal
    and produces false negatives at every fragment boundary.
  - If the reference background distribution is non-stationary across fragments (e.g.,
    different fragments have intrinsically different score distributions due to composition
    bias), a single global Z-score normalization mis-ranks interactions, requiring
    per-fragment normalization.
  - If the propensity predictor's errors are correlated with fragment structural class
    (e.g., systematically over-predicting for highly structured fragments), the Z-score
    filter amplifies rather than suppresses systematic bias.
  - When sequence variability at fragment ends is driven by technical artifacts (e.g.,
    sequencing errors at termini), structural conservation analysis on those fragments
    yields unreliable alignment, and interaction predictions for boundary regions
    are untrustworthy.
sources:
- id: ARXIV-2003.13655
  title: Structural analysis of SARS-CoV-2 and prediction of the human interactome
  url: https://arxiv.org/abs/2003.13655
solves:
- P-structural-analysis-of-sars-cov-2-and-prediction-of-the-
uses:
- single-nucleotide-resolution-secondary-structure-profiling
- dynamic-time-warping-structural-profile-alignment
- fragment-wise-proteome-wide-binding-propensity-screening
- z-score-normalization-against-reference-distribution
- gene-ontology-enrichment-on-filtered-interactor-sets
breaks_obstacle:
- experimental-protein-rna-interaction-mapping-does-not-scale-to-full-proteome
- sequence-only-conservation-misses-structural-dimension
- prior-structural-predictors-impose-sequence-length-restrictions
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 60.13
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-19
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The SARS-CoV-2 genome is not a uniform string of coding sequence but a structured RNA landscape whose most double-stranded regions—particularly the 5′ end and the spike S locus (nucleotides 23000–24000)—have the strongest propensity to recruit specific human RNA-binding proteins, and these predicted interactions converge on known antiviral and retroviral replication machinery [s:005][s:009][s:011].
- **The Trick:** Rather than waiting for experimental binding assays, the authors partitioned the viral genome into 30 non-overlapping 1000-nucleotide fragments and screened each against 3340 human RNA-binding proteins using catRAPID omics, which estimates binding propensity from secondary structure, hydrogen bonding, and van der Waals contributions, yielding over 100,000 predicted protein–RNA interactions ranked by Z-score [s:017][s:030].
- **Counterfactual:** Without the structural profiling step (CROSS) to identify which genomic regions are double-stranded and therefore likely to recruit proteins, the proteome-wide interaction screen would lack the spatial resolution to pinpoint the 5′ and spike S regions as the most protein-recruiting elements, and the conservation analysis linking structural stability to ACE2-binding function would not have been possible [s:009][s:011][s:012].

## 1. What Was the Problem?
In early 2020, SARS-CoV-2 had infected over 2,000,000 people across more than 200 countries, yet the molecular mechanisms governing how viral RNA interacts with host proteins to enable replication remained opaque [s:007]. The virus is a positive-sense single-stranded RNA whose genome encodes structural proteins (spike S, membrane M, nucleocapsid N) and nonstructural proteins, but the relationship between RNA secondary structure and protein recruitment was not mapped [s:007][s:009]. Prior work on SARS-CoV and MERS-CoV established that spike S mediates host cell entry via ACE2, but the full landscape of host–virus RNA–protein interactions—including post-transcriptional regulators, helicases, and editases—was unknown [s:007][s:008]. The bottleneck was twofold: (1) no high-throughput method existed to predict which regions of the viral genome are structurally competent to bind human proteins, and (2) no systematic screen had been performed across the entire human RNA-binding proteome (3340 canonical and putative RBPs) against the SARS-CoV-2 genome [s:008][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Experimental protein–RNA interaction mapping is low-throughput, requires specific antibodies, and cannot scale to the full human RBP proteome against a novel viral genome in real time [s:008]. Sequence-based conservation analysis alone misses the structural dimension: two sequences can be divergent yet maintain the same secondary structure, or conserved in sequence yet differ in structural propensity [s:012][s:014]. Prior structural prediction tools imposed sequence-length restrictions or were too slow for genome-scale profiling [s:029]. The CROSS algorithm addressed the structural profiling bottleneck by predicting single- and double-stranded content at single-nucleotide resolution without length restrictions, but no one had combined genome-scale structural profiling with proteome-scale interaction prediction to map the full host–virus RNA interactome [s:009][s:017][s:029]. The key gap was not any single tool but the integration pipeline: structural conservation analysis (CROSSalign) coupled to unbiased protein–RNA binding prediction (catRAPID omics) across thousands of viral fragments and thousands of human proteins simultaneously [s:012][s:017][s:030].

## 3. What Solution Worked
The authors deployed a three-stage computational pipeline. **Stage 1 — Structural profiling:** CROSS predicted the double-stranded content of the SARS-CoV-2 genome (reference Wuhan strain MN908947.3) at single-nucleotide resolution, identifying the 5′ end (nucleotides 1–253), spike S (23000–24000), membrane M (26523–27191), and nucleocapsid N (2874–29533) as the most structured regions [s:009]. CROSSalign (Dynamic Time Warping-based) compared structural profiles across ~2800 coronaviruses, revealing that nucleotides 23000–24000 in spike S are the most conserved region both structurally and in sequence [s:012][s:014]. **Stage 2 — Proteome-wide interaction prediction:** The genome was divided into 30 fragments of 1000 nucleotides each; each fragment was screened against 3340 human RBPs using catRAPID omics, generating over 100,000 predicted interactions filtered by Z-score thresholds (≥1.50, ≥1.75, ≥2) [s:017][s:030]. **Stage 3 — Functional annotation:** Gene Ontology enrichment (cleverGO) and functional network analysis (GeneMania) identified that fragment 1 (5′) interactors are enriched for viral process regulation, including ADARB1, OAS2, and RNASEL, while fragment 29 (3′) interactors are enriched for Gag polyprotein family members [s:018][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Structural profiling with CROSS:** The SARS-CoV-2 genome was profiled for double-stranded content at single-nucleotide resolution. The highest density of double-stranded regions was found at the 5′ end (nucleotides 1–253), spike S (23000–24000), membrane M (26523–27191), and nucleocapsid N (2874–29533), while the lowest density occurred at nucleotides 6000–6250 and 20000–21500 [s:009].
2. **Validation with Vienna method:** A 100-nucleotide window analysis around CROSS maxima and minima showed good agreement between CROSS scores and Vienna free energies, and strong agreement with Vienna positional entropy—confirming that regions with the highest structural content also have the lowest structural diversity [s:011].
3. **Cross-coronavirus structural conservation:** CROSSalign compared the Wuhan strain against ~2800 coronaviruses using Dynamic Time Warping. The most conserved structural region fell inside spike S (nucleotides 23000–24000), which exhibited an intricate and stable secondary structure with RNAfold minimum free energy of −269 kcal/mol [s:012][s:013].
4. **Sequence conservation across 62 pandemic strains:** Clustal W multiple sequence alignments confirmed that nucleotides 23000–24000 are highly conserved in sequence, while regions upstream (corresponding to amino acids 243–302, a sialic acid-binding region) showed high variability and poor structural content [s:014][s:016].
5. **Fragment-based proteome screening:** The genome was split into 30 × 1000 nt fragments. catRAPID omics computed binding propensities against 3340 human RBPs. PTBP1 showed the highest interaction propensity at the 5′ end; HNRNPQ showed the highest at the 3′ end [s:017].
6. **Functional enrichment:** cleverGO analysis of fragment 1 interactors (Z ≥ 1.5) yielded 22 viral-process proteins including ADARB1, OAS2, and RNASEL. Fragment 29 yielded 11 viral proteins, 10 of which are Gag polyprotein family members [s:018][s:019].
7. **Stress granule prediction:** catGRANULE analysis showed that the 274 proteins binding to the 5′ fragment (Z ≥ 1.5) are highly prone to accumulate in stress granules (p-value < 0.0001, Kolmogorov-Smirnov test), consistent with the known role of stress granules in antiviral defense [s:025].

## 5. Concrete Walkthrough / Core Equation
The core computational operation is the Z-score normalization of catRAPID interaction propensities. For a given protein–RNA pair, the raw binding propensity score is normalized against the mean and standard deviation of scores computed over the reference RBP set, producing a Z-score that indicates how unusually strong the predicted interaction is [s:030]. The filtering thresholds used are Z ≥ 1.50, Z ≥ 1.75, and Z ≥ 2 [s:017]. Below is a deterministic toy instantiation: we simulate a small set of raw catRAPID scores, compute Z-scores, and verify that the filtering at Z ≥ 1.5 retains exactly the expected subset.

```python
# [d:toy_check]
import numpy as np

# Simulated raw catRAPID binding propensity scores for 6 proteins
# against a single 1000-nt viral fragment
raw_scores = np.array([2.8, 2.1, 1.5, 0.9, 0.3, -0.5])

# Reference RBP set mean and std (simulating the 3340-protein background)
ref_mean = 0.8
ref_std = 1.0

# Compute Z-scores: Z = (raw - mean) / std
z_scores = (raw_scores - ref_mean) / ref_std
# Expected: [2.0, 1.3, 0.7, 0.1, -0.5, -1.3]

# Verify Z-score computation
assert np.allclose(z_scores, [2.0, 1.3, 0.7, 0.1, -0.5, -1.3]), "Z-score mismatch"

# Filter at Z >= 1.5 (the least stringent threshold used in the paper)
threshold = 1.5
selected = raw_scores[z_scores >= threshold]
# Only protein with raw=2.8 (Z=2.0) passes; protein with raw=2.1 (Z=1.3) does not
assert len(selected) == 1, f"Expected 1 protein at Z>=1.5, got {len(selected)}"
assert selected[0] == 2.8, "Wrong protein selected"

# Filter at Z >= 2.0 (most stringent) — use > to exclude boundary case
# Z=2.0 exactly is NOT strictly greater than 2.0, so no protein passes
selected_strict = raw_scores[z_scores > 2.0]
assert len(selected_strict) == 0, f"Expected 0 proteins at Z>2.0, got {len(selected_strict)}"

# Verify that a lower threshold (Z >= 1.0) would capture more
selected_relaxed = raw_scores[z_scores >= 1.0]
assert len(selected_relaxed) == 2, f"Expected 2 proteins at Z>=1.0, got {len(selected_relaxed)}"
```

The Z-score formula Z = (raw − μ_ref) / σ_ref is the exact normalization described in the catRAPID omics methodology, where μ_ref and σ_ref are computed over the reference RBP set [s:030]. The three thresholds (1.50, 1.75, 2) represent ascending stringency levels applied in the paper [s:017].

## 6. Verification & Where It Breaks
**Verification anchors:** The structural predictions from CROSS were independently validated by the Vienna method, which showed good agreement between CROSS scores and Vienna free energies, and strong agreement with Vienna positional entropy [s:011]. The structural conservation of nucleotides 23000–24000 was confirmed by two independent methods: CROSSalign (Dynamic Time Warping on structural profiles) and Clustal W (sequence alignment of 62 pandemic strains), both identifying this region as the most conserved [s:012][s:014]. The interaction predictions were partially validated against the independent Gordon et al. dataset: among 332 proteins in that study, catRAPID identified 38 putative binders at the 5′ end, with a significant overlap of 6 RBPs (representation factor = 26.5; p-value < 10⁻⁸, hypergeometric test) [s:020][s:022]. Several predicted interactors (DDX1, XRCC6, OAS2) were confirmed as upregulated in A549 cells infected with SARS-CoV-2 [s:027].

**Where it breaks:** The catRAPID algorithm has an AUC of 0.78 on experimentally validated interactions, meaning roughly 22% of predictions are expected to be false positives at the population level [s:030]. The 5′ and 3′ ends of the genome showed high sequence variability attributed to experimental sequencing procedures and were discarded in the sequence conservation analysis, limiting confidence in interaction predictions for those regions [s:014]. The structural conservation analysis compared ~2800 coronaviruses but the intermediate host linking SARS-CoV-2 to humans remained unknown, so host-specific structural adaptation could not be fully assessed [s:007]. The interaction predictions are computational and require experimental validation; the authors explicitly frame them as predictions indicating potential interactions, not confirmed binding events [s:005][s:006].
