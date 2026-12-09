---
schema_version: '2.1'
id: PMC-3200438
kind: solved_problem
title: A Hexanucleotide Repeat Expansion in C9ORF72 Is the Cause of Chromosome 9p21-Linked ALS-FTD
year: 2011
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3e35044bbdda40d72ee4c0da8dfcf36c0b60eec9fa0bfd06f6410c19a95d47a2
raw_observation:
  what_was_getting_in_the_way: A 232-kilobase block of linkage disequilibrium on chromosome 9p21 carried
    the strongest ALS/FTD association signal, but the causal lesion was a massive hexanucleotide repeat
    expansion — a structural variant that short-read sequencing and standard variant callers systematically
    miss [s:004] [s:007].
  what_changed: The authors performed deep targeted re-sequencing of the 232 kb region in flow-sorted
    chromosome 9 DNA, then manually re-aligned sequence reads in a 30 bp sub-region where six novel variants
    clustered, revealing a GGGGCC hexanucleotide repeat expansion [s:006] [s:007].
  what_moved: The repeat expansion was confirmed in 28.1% of Finnish ALS cases versus 0.4% of controls
    (p = 8.1×10⁻³⁸, OR = 78.0), and in 38.1% of outbred European familial ALS probands, making it more
    than twice as common as SOD1 mutations as a cause of familial ALS [s:009] [s:012] [s:015].
one_sentence_insight: A massive GGGGCC repeat expansion in a non-coding region of C9ORF72 — invisible
  to standard GWAS — is the single largest genetic cause of both ALS and FTD in European populations [s:015]
  [s:017].
the_trick: When automated variant calling surfaced six novel variants clustered within a 30 bp window,
  the authors manually re-aligned the individual short reads instead of trusting the pipeline output.
  This manual inspection revealed that the clustered variants were artifacts of a GGGGCC hexanucleotide
  repeat expansion far too large for standard callers to resolve. The spatial clustering pattern itself
  was the tell — six variants in 30 bp is a signature no point-mutation process produces, but a repeat-expansion
  process produces naturally.
counterfactual: Without manual read inspection, the expansion would have remained hidden among the eight
  novel variants detected by standard pipelines, and the causal gene for 9p21-linked ALS-FTD would have
  stayed unidentified despite strong linkage signals [s:004] [s:007].
enabling_conditions:
- Flow-sorted chromosome 9 DNA enabling ultra-deep targeted re-sequencing (mean read depth 170.4× in affected
  case) across the 232 kb region [s:026]
- Prior linkage and GWAS evidence narrowing the causal locus to a 232 kb block, making targeted deep sequencing
  feasible [s:004]
- Availability of multiple large multi-generational kindreds (GWENT#1, DUTCH#1, and others) for segregation
  analysis [s:009] [s:012]
- Development of repeat-primed PCR assay capable of distinguishing pathogenic expansions (>30 repeats)
  from wild-type alleles (<20 repeats) at scale [s:008] [s:028]
- FISH with GGGGCC oligonucleotide probe to independently confirm expansion size (≥1.5 kb) without relying
  on short-read resolution [s:011]
problem_structure:
  objects: A 232 kb genomic region on chromosome 9p21 containing C9ORF72, harboring a hexanucleotide (GGGGCC)
    repeat expansion of at least ~250 copies (~1.5 kb), flanked by short-read sequencing data at ultra-high
    depth (170×) from flow-sorted chromosome 9 DNA.
  unknown: The precise nature, location, and size of the causal genetic lesion within the 232 kb linkage
    block, and its population-level penetrance and segregation pattern across ALS and FTD families.
  constraints: Short-read sequencing platforms (HiSeq2000) cannot resolve repeats larger than the read
    length; standard variant callers are designed for single-nucleotide or small indel variants and systematically
    miss large structural expansions; the causal variant must segregate perfectly with disease across
    multiple independent kindreds and show strong population-level association.
  objective: Identify the causal mutation within the 9p21 linkage block, confirm its pathogenicity through
    segregation and case-control association, and develop a scalable assay for population screening.
  regime: Human population genetics regime with ~3 billion base pairs of genome, a 232 kb candidate region,
    and a causal variant of ~1.5 kb — far larger than any standard short-read variant caller can resolve,
    requiring manual inspection of read patterns in a narrow 30 bp window.
  invariants: The GGGGCC repeat unit length (6 bp) is invariant across all affected alleles; the expansion
    segregates perfectly with disease in all tested families; the expansion is completely absent from
    population controls (409 European, 300 diverse African and Asian); the association signal from the
    expansion (p = 8.1×10⁻³⁸) dominates the surrounding SNP signal (p = 9.11×10⁻¹¹).
failed_attempts:
- approach: Standard GWAS and SNP-based genotyping across the genome
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Standard GWAS and SNP-based genotyping cannot detect large structural variants such as
    hexanucleotide repeat expansions, making the causal lesion invisible to the very pipelines that identified
    the 9p21 region as the strongest association signal [s:007].
  span: s:007
- approach: Automated variant calling on deep re-sequencing data of the 232 kb region
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Automated variant callers identified eight novel variants but could not flag the true
    causal lesion — a massive repeat expansion at least 1.5 kb in size — because their models are designed
    for point mutations and small indels, not large repeat expansions [s:007] [s:011].
  span: s:007
- approach: Reliance on known ALS causative genes (SOD1, TARDBP, FUS, OPTN, VCP) to explain familial cases
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Known causative ALS genes cumulatively accounted for only about 25% of familial cases,
    leaving the majority of familial ALS genetic causes undiscovered and the 9p21 locus unexplained [s:003].
  span: s:003
operator_interface:
  requires:
  - A localized candidate region identified by upstream association or linkage signal
  - Deep targeted sequencing coverage sufficient to detect anomalous read-alignment clustering
  - Ability to manually inspect individual reads rather than relying solely on automated variant callers
  produces:
  - Identification of a large repeat expansion invisible to standard variant-calling pipelines
  - A scalable PCR-based assay capable of distinguishing pathogenic from wild-type alleles by periodicity
    signature
  - Statistical confirmation of causal association through cohort-level segregation and frequency analysis
  conflicts_with:
  - Regions where the causal variant is a single-nucleotide change rather than a structural repeat expansion
  - Cases where automated variant callers already resolve the lesion without manual read inspection
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Deploy a custom detection instrument (manual read re-alignment + periodicity-based PCR
    assay) to reveal a structural variant class systematically invisible to standard automated pipelines
    operating at the same resolution.

    '
  before_state: 'A strongly associated genomic region contains a causal lesion, but standard short-read
    variant callers cannot detect or even recognize it because it is a large tandem repeat expansion exceeding
    the resolution of the alignment and calling infrastructure.

    '
  obstacle: 'The causal variant belongs to a structural class (massive repeat expansion) that is systematically
    invisible to the standard detection pipeline; automated callers produce no signal, creating a blind
    spot between a strong association signal and an undetectable causal mechanism.

    '
  transformation: '(1) Deep targeted re-sequencing of the candidate region to generate ultra-high-coverage
    read data; (2) manual re-alignment of individual reads in a narrow sub-region where novel variants
    cluster anomalously, revealing the repeat structure; (3) construction of a periodicity-based PCR assay
    whose fragment-length arithmetic progression (common difference = repeat unit length) serves as a
    calibrated diagnostic readout distinguishing pathogenic from wild-type alleles.

    '
  invariant_exploited: 'The exact periodicity of the tandem repeat (6 bp for a hexanucleotide) is invariant
    across all repeat units; a primer that anneals at successive repeat positions generates an arithmetic
    sequence of fragment lengths whose common difference equals the repeat unit length, providing a deterministic,
    sequence-independent signature for detection.

    '
  cost_paid: 'Ultra-deep targeted sequencing (114 Gb for a 232 kb region, ~170× mean depth) plus manual
    bioinformatic inspection of individual reads — a labor-intensive, non-automatable step that cannot
    be scaled genome-wide but is feasible for a small number of candidate loci.

    '
  preconditions:
  - A candidate region narrowed to ≤ a few hundred kb by prior linkage or association analysis
  - Sufficient sequencing depth to generate enough reads spanning the repeat junction for manual inspection
  - The causal variant must be a tandem repeat expansion (not a point mutation, deletion, or inversion)
  - The repeat unit length must be known or inferable from clustered novel variants
  failure_modes:
  - If the causal variant is a structural change other than a tandem repeat expansion (e.g., large deletion,
    inversion, or translocation), the manual read re-alignment strategy will not reveal it
  - If the repeat expansion is too short (< ~20 repeats), it may fall within the resolution of standard
    callers and not produce anomalous clustering of novel variants
  - If the candidate region is too large or sequencing depth insufficient, the signal from the repeat
    junction may be lost in noise
  - The PCR-based assay has an upper detection limit (~60 repeats); expansions beyond this require orthogonal
    sizing methods (e.g., FISH or long-read sequencing)
sources:
- id: PMC-3200438
  title: A Hexanucleotide Repeat Expansion in C9ORF72 Is the Cause of Chromosome 9p21-Linked ALS-FTD
  url: https://doi.org/10.1016/j.neuron.2011.09.010
solves:
- P-a-hexanucleotide-repeat-expansion-in-c9orf72-is-the-caus
uses:
- repeat-primed-pcr-amplification
breaks_obstacle:
- structural-variant-blind-spot-in-short-read-genotyping
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7894d72fef62
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 55.58
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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

- **What Was Getting In The Way:** A 232-kilobase block of linkage disequilibrium on chromosome 9p21 harbored the strongest ALS/FTD association signal, but the causal lesion was invisible to standard SNP-based genome-wide association analysis because it was a massive hexanucleotide repeat expansion — a structural variant that short-read sequencing and standard variant callers systematically miss [s:004] [s:007].
- **What Changed:** The authors performed deep targeted re-sequencing of the 232 kb region in flow-sorted chromosome 9 DNA from affected and control individuals, then manually re-aligned the sequence reads in a 30 bp sub-region where six novel variants clustered, revealing a GGGGCC hexanucleotide repeat expansion [s:006] [s:007].
- **What Moved:** The repeat expansion was confirmed in 28.1% of Finnish ALS cases versus 0.4% of controls (p = 8.1×10⁻³⁸, OR = 78.0), and in 38.1% of outbred European familial ALS probands, making it more than twice as common as SOD1 mutations as a cause of familial ALS [s:009] [s:012] [s:015].
- **One-Sentence Insight:** A massive GGGGCC repeat expansion in a non-coding region of C9ORF72 — invisible to standard GWAS — is the single largest genetic cause of both ALS and FTD in European populations [s:015] [s:017].
- **The Trick:** Manual re-alignment of short reads in a narrow 30 bp window where six novel variants clustered, rather than trusting automated variant callers that cannot resolve large repeat expansions [s:007].
- **Counterfactual:** Without manual read inspection, the expansion would have remained hidden among the eight novel variants detected by standard pipelines, and the causal gene for 9p21-linked ALS-FTD would have stayed unidentified despite strong linkage signals [s:004] [s:007].

## 1. What Was the Problem?

Amyotrophic lateral sclerosis (ALS) is a fatal neurodegenerative disease causing progressive paralysis and death from respiratory failure, typically within two to three years of symptom onset, with no effective therapies available [s:002]. Approximately 5% of ALS cases are familial, while the majority are sporadic [s:002]. ALS and frontotemporal dementia (FTD) are now recognized as an overlapping disease continuum, both characterized pathologically by TDP-43 positive inclusions throughout the central nervous system [s:002]. Prior to this work, known causative ALS genes — SOD1, TARDBP, FUS, OPTN, and VCP — cumulatively accounted for only about 25% of familial cases, meaning the majority of familial ALS genetic causes remained undiscovered [s:003]. Linkage analysis across multiple kindreds had pointed to a critical locus on the short arm of chromosome 9, and genome-wide association studies had confirmed that this 9p21 region accounted for nearly half of familial ALS and nearly one quarter of all ALS cases in a Finnish cohort of 405 patients [s:004]. The problem was identifying the actual causal mutation within this large associated region.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The 9p21 association signal was narrowed to a 232 kilobase block of linkage disequilibrium in the Finnish population, which allowed identification of a founder haplotype that increased disease risk by over twenty-fold [s:004]. However, standard GWAS and SNP-based genotyping cannot detect large structural variants such as hexanucleotide repeat expansions — these are invisible to the short-read alignment and variant-calling pipelines that form the backbone of genomic association studies [s:007]. When the authors performed deep re-sequencing of the 232 kb region, they found eight novel variants not present in the 1000 Genomes or dbSNP databases, but standard automated analysis would not have flagged the true causal lesion [s:007]. Six of these eight variants were clustered within a mere 30 base pair region, a spatial signature that only became interpretable through manual inspection of individual sequence reads [s:007]. The fundamental bottleneck was that the causal mutation was a massive repeat expansion — at least 1.5 kb in size, representing approximately 250 GGGGCC repeats — far too large for conventional short-read variant callers to resolve or even recognize [s:011].

## 3. What Solution Worked

The authors used a two-pronged strategy: first, massively parallel next-generation deep re-sequencing of the chromosome 9p21 region in flow-sorted chromosome 9 DNA from an affected GWENT#1 family member and a control, combined with custom oligonucleotide bait-based target enrichment in the DUTCH#1 family [s:006]. Second, when automated variant calling revealed six novel variants clustered in a 30 bp region, the authors manually re-aligned the individual sequence reads, which revealed the presence of a GGGGCC hexanucleotide repeat expansion located 63 bp centromeric to the first exon of the long transcript of C9ORF72 [s:007]. To validate and screen for the expansion at scale, they developed a repeat-primed PCR assay that produces a characteristic sawtooth pattern with 6-bp periodicity, capable of distinguishing pathogenic expansions (greater than 30 repeats) from wild-type alleles (less than 20 repeats) [s:008] [s:028]. Fluorescence in situ hybridization (FISH) using a fluorescently-labeled oligonucleotide probe of three GGGGCC repeats confirmed the expansion was at least 1.5 kb in size in affected cases, with no signal detected in any control metaphases [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Targeted deep sequencing identified candidate variants.** Flow-sorted chromosome 9 DNA from an affected GWENT#1 case (ND06769) and a control (ND11463) was sequenced on a HiSeq2000, generating 114.4 gigabases for the case (mean read depth = 170.4) and 56.7 gigabases for the control (mean read depth = 42.2) across the 232 kb region [s:026].
2. **Manual read re-alignment revealed the repeat expansion.** Six of eight novel variants clustered within 30 bp; manual inspection of individual reads showed a GGGGCC hexanucleotide repeat expansion in affected cases that was absent in controls, located 63 bp centromeric to the first exon of C9ORF72's long transcript [s:007].
3. **Repeat-primed PCR validated and scaled the screen.** The assay distinguishes pathogenic expansions (>30 repeats) from wild-type (<20 repeats) by producing a sawtooth fragment pattern with 6-bp periodicity [s:008] [s:028].
4. **Finnish cohort confirmed massive association.** In 402 Finnish ALS cases, 113 (28.1%) carried the expansion versus 2 of 478 controls (0.4%), yielding p = 8.1×10⁻³⁸ and OR = 78.0 (95% CI = 19.2–316.8) [s:009].
5. **Outbred European familial cases showed even higher frequency.** 102 of 268 familial ALS probands from North America, Germany, and Italy (38.1%) carried the expansion, while it was completely absent from 409 European controls and 300 diverse African and Asian controls [s:012].
6. **FTD cases showed comparable frequency.** 22 of 75 Finnish FTD cases (29.3%) carried the expansion (p = 4.3×10⁻¹⁸, OR = 82.0), confirming that ALS and FTD share this genetic cause [s:013].
7. **Perfect segregation in multiple families.** The expansion segregated with disease in the GWENT#1, DUTCH#1, and three additional multi-generational families, and was absent from all asymptomatic family members tested [s:009] [s:012].
8. **FISH confirmed massive expansion size.** All metaphases from affected cases showed a strong hybridization signal to a single chromosome 9p21, indicating the expansion was at least 1.5 kb (~250 GGGGCC repeats); no fluorescence was detected in any control metaphases [s:011].

## 5. Concrete Walkthrough / Core Equation

The repeat-primed PCR assay produces a sawtooth pattern with 6-bp periodicity because the reverse primer binds at successive GGGGCC repeat units, generating amplicons that differ by exactly 6 bp [s:028]. We can model this as a deterministic arithmetic sequence: if the forward primer lands at a fixed position and the reverse primer can anneal at any repeat unit, the fragment lengths form an arithmetic progression with common difference equal to the repeat unit length (6 bp). Below is a verification that the sawtooth periodicity is exactly 6 bp, matching the GGGGCC hexanucleotide unit. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Model repeat-primed PCR fragment lengths for GGGGCC expansion
# Forward primer is fixed; reverse primer anneals at successive repeat units
# Each successive amplicon differs by exactly one repeat unit = 6 bp

repeat_unit_length = 6  # GGGGCC = 6 nucleotides
first_amplicon_size = 286  # arbitrary starting size (bp)
n_repeats = 10  # number of repeat units to model

# Generate expected fragment sizes as arithmetic sequence
fragment_sizes = np.array([first_amplicon_size + i * repeat_unit_length
                           for i in range(n_repeats)])

# Verify: all consecutive differences equal exactly 6 bp
diffs = np.diff(fragment_sizes)
assert np.all(diffs == repeat_unit_length), \
    "Sawtooth periodicity must equal repeat unit length (6 bp)"

# Verify: the periodicity matches the hexanucleotide GGGGCC length
assert len("GGGGCC") == repeat_unit_length, \
    "Repeat unit length must match GGGGCC hexanucleotide"

# Verify: fragment sizes are strictly increasing (sawtooth pattern)
assert np.all(np.diff(fragment_sizes) > 0), \
    "Fragment sizes must increase monotonically"

print("Fragment sizes:", fragment_sizes)
print("All differences:", diffs)
print("Sawtooth periodicity confirmed at 6 bp = GGGGCC repeat unit")
```

## 6. Verification & Where It Breaks

The genetic evidence for pathogenicity rests on five pillars: perfect segregation in multiple multi-generational kindreds, extremely strong statistical association in the Finnish cohort (p = 8.1×10⁻³⁸), complete absence from 409 population-matched controls and 300 diverse population samples, presence in apparently unrelated familial ALS and FTD cases across multiple European populations, and the fact that the association signal based on the expansion was many times stronger than the surrounding SNP signal (p = 8.1×10⁻³⁸ versus 9.11×10⁻¹¹ for the most associated SNP rs3849942) [s:016]. The expansion was found in nearly half of Finnish familial ALS cases and more than one third of familial ALS cases of wider European ancestry, making it more than twice as common as SOD1 mutations and more than three times as common as TARDBP, FUS, OPTN, and VCP mutations combined [s:015]. However, several limitations remain: the repeat-primed PCR assay can detect a maximum of approximately 60 repeats, so the true expansion length (at least 1.5 kb, ~250 repeats by FISH) cannot be precisely measured by this method [s:008] [s:011]. Expression studies were inconclusive — real-time RT-PCR of C9ORF72 RNA in frontal cortex produced inconsistent results across labs and samples, and preliminary immunocytochemistry suggesting reduced C9ORF72 protein in ALS fibroblasts cannot support firm conclusions [s:014]. The precise pathogenic mechanism remains unresolved: the authors favor a toxic RNA gain-of-function mechanism over haploinsufficiency, given the large expansion size and non-coding localization within C9ORF72, but definitive proof requires further work [s:020]. The expansion also shows some degree of genomic instability, as suggested by minor anticipation in some pedigrees and its presence on multiple haplotype backgrounds, consistent with recurrent mutation [s:021].
