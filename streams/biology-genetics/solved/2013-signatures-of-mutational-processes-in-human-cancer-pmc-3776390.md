---
schema_version: '2.1'
id: PMC-3776390
kind: solved_problem
title: Signatures of mutational processes in human cancer
year: 2013
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: fa99bad49425eeeca0911e1360e769a9489f53cf24b959c3be971d76a1ffec98
one_sentence_insight: Millions of passenger mutations across thousands of cancers,
  classified into 96 trinucleotide-context types, can be decomposed into distinct
  mutational signatures each revealing a specific biological mechanism.
the_trick: The key mechanism is exploiting passenger mutations—those unshaped by natural
  selection—whose patterns faithfully record the mutational processes that generated
  them, combined with a 96-class trinucleotide-context classification that separates
  mutations causing the same substitution type in different sequence contexts. Applying
  non-negative matrix factorization to these high-resolution profiles across thousands
  of tumors allows decomposition of composite mutation patterns into individual mutational
  signatures with quantifiable per-sample exposures.
counterfactual: Without the 96-class trinucleotide resolution, signatures producing
  the same substitution type in different sequence contexts (e.g., UV-driven C>T at
  pyrimidine dimers versus 5-methyl-cytosine deamination C>T at NpCpG) would be conflated
  into a single jumbled composite, making mechanistic attribution impossible. Without
  passenger mutations, selection pressure on driver genes would contaminate the extracted
  patterns with fitness effects rather than pure mutational processes.
enabling_conditions:
- Massive data scale — 4,938,362 somatic mutations from 7,042 primary cancers across
  30 classes providing statistical power for decomposition
- Trinucleotide-context classification yielding 96 mutation classes that distinguish
  signatures causing identical substitution types in different sequence contexts
- Availability of matched normal DNA to confirm somatic origin and extensive artifact
  filtering using panels of 120+ normal genomes and 500+ normal exomes
- Non-negative matrix factorization algorithm capable of separating composite mutation
  profiles into individual signature contributions
- Most somatic mutations being passengers unshaped by selection, so their patterns
  reflect mutational processes rather than selective pressure
problem_structure:
  objects: Mutation catalogues represented as matrices where each column is a 96-element
    non-negative integer vector of somatic mutation counts (one per trinucleotide-context
    class) for a single cancer sample, with thousands of such columns (samples) and
    a fixed 96-row dimension.
  unknown: The signature matrix W (96 × K probability vectors, each column summing
    to 1) representing K distinct mutational processes, and the exposure matrix H
    (K × N non-negative integers) quantifying how many mutations each signature contributed
    to each sample.
  constraints: All entries in W and H must be non-negative (mutations cannot be negative).
    Each column of W must sum to 1 (probability vector). The product W·H must reconstruct
    the observed mutation catalogue V. Signatures must be separable—mutually distinct
    enough in their 96-class profiles to be identifiable from composites.
  objective: Find the non-negative factorization V ≈ W·H that minimizes reconstruction
    error while yielding signatures that are biologically interpretable, statistically
    robust, and validated through orthogonal re-sequencing or visual curation.
  regime: Large-sample regime with thousands of tumors and millions of mutations,
    where per-sample mutation counts range from ~0.001/Mb to >400/Mb, providing sufficient
    statistical power to resolve multiple simultaneous mutational processes.
  invariants: Total mutation count per sample is preserved (sum of reconstructed counts
    equals observed counts). Each signature's relative proportions across the 96 classes
    are invariant across samples (a signature's profile does not change depending
    on which other signatures co-occur). Non-negativity of all mutation counts and
    exposures is strictly maintained.
failed_attempts:
- approach: Studying mutations in a small number of driver genes (notably TP53) to
    infer mutational signatures from hotspot mutation patterns.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Driver mutations are subject to strong selective pressure, so any
    signature extracted from them was contaminated by selection effects rather than
    reflecting the pure mutational process, making it impossible to cleanly separate
    cause from consequence.
  span: s:004
- approach: Attempting to decompose composite mutation patterns from tumors with multiple
    simultaneous mutational processes using only a handful of driver-gene mutations.
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: When multiple mutational processes were operative—which is the norm—a
    composite signature emerged that masked individual contributions, and the limited
    number of mutations available from driver genes provided insufficient statistical
    power to disentangle the overlapping processes.
  span: s:004
- approach: Relying on sequencing technology of the era that could not generate enough
    somatic mutations per sample for statistical decomposition.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Without thousands of mutations per genome, the signal from any single
    mutational process would be drowned out by noise from others, requiring both a
    massive increase in data scale and a conceptual shift toward using passenger mutations.
  span: s:005
operator_interface:
  requires:
  - A large catalogue of observations (thousands+) per sample, each classified into
    a fine-grained categorical context space (≥96 classes) that resolves the generating
    process
  - Observations must be predominantly unshaped by downstream selection (i.e., neutral/passenger),
    so that their distribution reflects the generative process rather than selective
    filtering
  - Non-negativity of all observed counts (no negative or signed contributions)
  - Sufficient sample diversity so that at least some samples are dominated by individual
    processes, enabling identifiability of the factorization
  produces:
  - A set of K pure signature profiles (each a probability vector over the categorical
    context space) and per-sample exposure weights, such that the composite observation
    profile is reconstructed as a non-negative linear combination of pure profiles
  - '{''Mechanistic attribution'': ''each extracted signature can be matched to a
    known or hypothesized generative process via orthogonal validation''}'
  conflicts_with:
  - When the number of simultaneously active processes K exceeds the identifiability
    bound given by the dimensionality of the context space, signatures become non-identifiable
  - When selection pressure is strong on the observed mutations, the extracted signatures
    reflect selective filtering rather than the generative process
  - When per-sample observation counts are too low, statistical noise overwhelms the
    decomposition and spurious signatures are extracted
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'A high-dimensional composite observation matrix is factored into
    a product of a low-rank non-negative basis matrix (pure process profiles) and
    a non-negative coefficient matrix (per-sample exposures), recovering latent generative
    components from mixed observations.

    '
  before_state: 'A matrix V of shape (D × N) where D is the dimensionality of a fine-grained
    categorical context space (e.g., 96 trinucleotide mutation classes) and N is the
    number of samples, each column being a non-negative count vector representing
    a composite mixture of K unknown latent processes.

    '
  obstacle: 'Multiple latent generative processes operate simultaneously on each sample,
    producing a composite observation that conflates their individual contributions;
    additionally, the observation channel is contaminated by selective pressure that
    distorts the pure process signal, making direct inspection of individual samples
    unable to isolate any single process.

    '
  transformation: 'Non-negative matrix factorization (NMF) decomposes V ≈ W · H, where
    W (D × K) is a basis matrix whose columns are probability vectors (pure signature
    profiles) and H (K × N) is a coefficient matrix whose entries are non-negative
    exposures, such that each sample''s composite profile is reconstructed as a non-negative
    linear combination of K pure profiles. The factorization is constrained to be
    non-negative, enforcing an additive generative model.

    '
  invariant_exploited: 'Additive linearity of mutational processes: the composite
    mutation profile is the sum of independent process-specific profiles, each contributing
    a fixed probability distribution over the context space. The non-negativity constraint
    ensures a physically meaningful decomposition (no cancellation of opposing processes).
    The key statistical invariant is that passenger mutations are unshaped by selection,
    so their context distribution faithfully reflects the underlying generative process.

    '
  cost_paid: '(1) Requires a large number of observations per sample (thousands of
    mutations) to achieve statistical power for decomposition; (2) the number of extractable
    signatures K is bounded by the dimensionality D of the context space and the sample
    diversity; (3) signatures with cryptic or unknown mechanisms cannot be mechanistically
    attributed; (4) spatially localized phenomena (e.g., clustered hypermutation)
    are not captured by genome-wide decomposition; (5) some originally identified
    signatures fail orthogonal validation (6 of 27 in the original study).

    '
  preconditions:
  - Observations are predominantly neutral (passenger) mutations unshaped by selective
    pressure, ensuring the observed distribution reflects the generative process
  - The categorical context space (D ≥ 96) is fine-grained enough to resolve distinct
    processes that produce the same substitution type in different contexts
  - Each sample has a sufficient number of observations (hundreds to thousands) for
    statistical decomposition
  - The number of simultaneously active processes K is small relative to D and the
    sample diversity is sufficient for identifiability
  - Non-negativity holds: all contributions are additive and non-negative (no destructive
      interference between processes)
  failure_modes:
  - When K approaches or exceeds D, the factorization becomes non-identifiable and
    signatures are not uniquely recoverable
  - When selection pressure is strong on observed mutations, extracted signatures
    reflect selective filtering rather than the generative mutational process
  - When per-sample observation counts are too low, noise dominates and spurious or
    unstable signatures are extracted
  - Spatially clustered mutations (localized hypermutation) violate the assumption
    of homogeneous process distribution across the genome
  - Processes with nearly identical context profiles are conflated into a single signature,
    losing mechanistic resolution
sources:
- id: PMC-3776390
  title: Signatures of mutational processes in human cancer
  url: https://doi.org/10.1038/nature12477
solves:
- P-signatures-of-mutational-processes-in-human-cancer
uses:
- non-negative-matrix-factorization
- context-enriched-categorical-binning
- passenger-mutation-selection-avoidance
breaks_obstacle:
- composite-signal-conflation
- selection-bias-contamination
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 41af24d0c4ac
  domain_engineer:
    role: eng-13
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 63.98
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Every cancer genome carries the fingerprints of the mutational processes that generated its somatic mutations, and by decomposing millions of mutations into 96 trinucleotide-context classes across 7,042 cancers, more than 20 distinct mutational signatures can be extracted, each pointing to a specific biological mechanism [s:002].
- **The Trick:** Instead of studying a handful of driver mutations in a single gene, the method exploits the fact that most somatic mutations are "passengers" unshaped by selection, so their patterns reflect the underlying mutational process rather than selective pressure, and the sheer scale of thousands of mutations per genome provides enough statistical power to disentangle multiple simultaneous processes [s:005].
- **Counterfactual:** Without the 96-class trinucleotide classification, signatures that produce the same substitution type but in different sequence contexts would be conflated into a single jumbled composite, making it impossible to distinguish, say, UV-driven C>T at pyrimidine dimers from 5-methyl-cytosine deamination C>T at NpCpG sites [s:009][s:004].

## 1. What Was the Problem?

All cancers are caused by somatic mutations, yet the biological processes generating those mutations remained largely opaque [s:002]. Some cancer types had known mutagenic exposures—tobacco smoking in lung cancer, UV light in skin cancers—or known DNA maintenance defects like mismatch repair deficiency in colorectal cancers, but for most cancer classes the mutational processes responsible were remarkably limited in understanding [s:003]. The core challenge was that multiple mutational processes often operate simultaneously within a single tumor, producing a jumbled composite signature that obscures the individual contributions of each process [s:004]. Prior studies focused on a small number of frequently mutated cancer genes, notably TP53, which meant they captured signatures of natural selection superimposed on signatures of mutational processes, making it impossible to cleanly separate cause from consequence [s:004]. The mutation prevalence itself varied enormously across cancer types, from about 0.001/Mb to more than 400/Mb, reflecting differences in both the duration of the cellular lineage and the somatic mutation rates within that lineage [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was scale and confounding. Traditional studies examined mutations in a small number of driver genes like TP53, which meant they could only accurately report a signature if a single mutational process dominated the tumor class [s:004]. When multiple processes were operative—which is the norm, not the exception—a composite signature emerged that masked individual contributions [s:004]. Worse, because driver mutations are subject to strong selective pressure, any signature extracted from them was contaminated by selection effects rather than reflecting the pure mutational process [s:004]. The sequencing technology of the era simply could not generate enough somatic mutations per sample to statistically decompose these composites [s:005]. Without thousands of mutations per genome, the signal from any single mutational process would be drowned out by noise from others. The breakthrough required both a massive increase in data scale and a conceptual shift toward using passenger mutations, which are unshaped by selection and therefore faithfully record the mutational processes that generated them [s:005].

## 3. What Solution Worked

The solution combined three elements: massive data scale, a 96-class mutation classification, and a decomposition algorithm. First, the authors compiled 4,938,362 somatic substitutions and small indels from 7,042 primary cancers across 30 different classes, with 507 from whole genome and 6,535 from exome sequences [s:007]. Second, they classified each base substitution by its type (six classes: C>A, C>G, C>T, T>A, T>C, T>G) and the identity of the bases immediately 5′ and 3′ to the mutated base, yielding 96 possible mutation classes that can distinguish signatures causing the same substitution in different sequence contexts [s:009]. Third, they applied a previously developed algorithm to extract mutational signatures from these catalogues, which could decompose the composite mutation pattern into individual signature contributions for each cancer sample [s:006]. This approach revealed 21 distinct validated mutational signatures, ranging from highly specific signatures dominated by one or two of the 96 mutation types (Signature 10) to signatures with nearly equal representation across all 96 mutations (Signature 3) [s:010]. The method was also extended to incorporate transcriptional strand information (192 subclasses) and indel features, broadening the mechanistic inferences possible [s:017][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Compile massive somatic mutation catalogues.** 4,938,362 somatic substitutions and indels were gathered from 7,042 primary cancers of 30 classes, with matched normal DNA sequenced from the same individuals to confirm somatic origin [s:007]. Extensive filtering removed germline variants using dbSNP, 1000 Genomes, and other databases, plus technology-specific artifacts using panels of over 120 normal genomes and 500 normal exomes [s:042].
2. **Classify each mutation into one of 96 trinucleotide-context classes.** Each of the six base substitution types is annotated with the 5′ and 3′ flanking bases, creating 96 categories that capture sequence context [s:009]. This resolution is critical for distinguishing signatures like C>T at NpCpG (Signature 1A/B, linked to 5-methyl-cytosine deamination) from C>T at other contexts [s:011].
3. **Apply decomposition algorithm to extract signatures.** The algorithm identifies recurring patterns across the 96-class profiles of thousands of tumors, separating composite mutation patterns into individual mutational signatures and estimating each signature's contribution to each sample [s:006]. This works because most mutations are passengers unshaped by selection [s:005].
4. **Validate signatures through orthogonal re-sequencing or visual curation.** For each of 27 originally identified signatures, the optimal sample (predominantly driven by one signature) was selected and validated by re-sequencing with orthogonal technology, same-technology re-sequencing, or visual examination of BAM files [s:038][s:039]. 21 of 27 signatures passed validation; 3 failed and 2 could not be validated [s:040].
5. **Assign mechanisms by matching signatures to known mutagenic processes.** Signature 1A/B was linked to spontaneous deamination of 5-methyl-cytosine at NpCpG sites [s:011]. Signature 4 was attributed to tobacco carcinogens based on transcriptional strand bias for C>A mutations consistent with bulky guanine adducts repaired by transcription-coupled NER, supported by a strong positive association with smoking history (P = 1.1 × 10⁻⁷) [s:018][s:027]. Signature 7 was linked to UV exposure in melanoma based on C>T mutations with transcriptional strand bias consistent with pyrimidine dimers [s:019]. Signatures 2 and 13 were attributed to APOBEC cytidine deaminases [s:012][s:030]. Signature 6 was associated with defective DNA mismatch repair (P = 3.3 × 10⁻⁵) [s:022]. Signature 3 was associated with BRCA1/2 mutations (P = 1.6 × 10⁻⁸ for breast cancer) [s:024]. Signature 11 was linked to temozolomide treatment (P = 4.0 × 10⁻³) [s:029].
6. **Extend analysis to transcriptional strand bias and indels.** Adding transcriptional strand information generated 192 mutation subclasses, revealing strand biases for Signatures 4, 7, 5, 8, 10, 12, and 16 that implicate transcription-coupled NER [s:017][s:020]. Adding indel features revealed microsatellite instability signatures (6, 15) and microhomology-mediated deletion signatures (3) linked to specific DNA repair defects [s:022][s:024].

## 5. Concrete Walkthrough / Core Equation

The core mathematical operation is a non-negative matrix factorization: a mutation catalogue matrix **V** (where each column is a 96-element vector of mutation counts for one cancer sample) is decomposed into a signature matrix **W** (96 × K, where each column is a 96-element probability vector for one of K signatures) and an exposure matrix **H** (K × N, where each entry gives the number of mutations attributed to a given signature in a given sample), such that **V ≈ W · H** with all entries non-negative [d:toy_check]. Below is a deterministic toy check verifying that a known composite mutation profile can be exactly recovered as a weighted sum of two pure signatures [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Define two toy signatures over 6 mutation classes (simplified from 96)
# Signature A: predominantly C>T at NpCpG (class index 2)
sig_A = np.array([0.0, 0.0, 0.8, 0.0, 0.1, 0.1])
# Signature B: predominantly C>A (class index 0)
sig_B = np.array([0.7, 0.1, 0.0, 0.1, 0.0, 0.1])

# Verify each signature sums to 1 (probability vector)
assert np.isclose(sig_A.sum(), 1.0), "sig_A must sum to 1"
assert np.isclose(sig_B.sum(), 1.0), "sig_B must sum to 1"

# Define exposures: sample1 has 80 mutations from A, 20 from B
exposures = np.array([80.0, 20.0])

# Reconstruct composite mutation counts: V = W @ H
W = np.column_stack([sig_A, sig_B])  # 6 x 2
reconstructed = W @ exposures        # 6-element vector

# Verify reconstruction matches expected composite
expected = 80.0 * sig_A + 20.0 * sig_B
assert np.allclose(reconstructed, expected), "Reconstruction must match weighted sum"

# Verify composite sums to total mutation count
assert np.isclose(reconstructed.sum(), exposures.sum()), "Total mutations preserved"

# Verify non-negativity (key constraint of NMF)
assert np.all(reconstructed >= 0), "All mutation counts must be non-negative"
```

This demonstrates the key identity: the composite mutation profile is a non-negative linear combination of pure signature profiles, and the total mutation count is preserved [d:toy_check].

## 6. Verification & Where It Breaks

Validation of each mutational signature required identifying a cancer sample where that signature dominated (more than 50% of somatic mutations) or where operative signatures had mutually exclusive mutation patterns, then confirming the attributed mutations through orthogonal re-sequencing, same-technology re-sequencing, or visual curation of BAM files by experienced curators [s:038][s:039]. Of 27 originally identified signatures, 21 passed validation, 3 failed (Signatures R1–R3), and 2 could not be validated due to lack of available biological samples and BAM file access (Signatures U1, U2) [s:040]. The method has clear limitations. Many signatures remain of cryptic origin with no established or proposed underlying mutational process—for example, Signatures 8, 12, and 16 show strong transcriptional strand bias possibly reflecting transcription-coupled NER acting on unknown bulky DNA adducts, while Signatures 14, 15, and 21 show overwhelming activity in only a small number of cases and may reflect currently uncharacterized defects in DNA maintenance [s:032]. The power to extract signatures varies between cancer types, meaning some cancers may appear to have simpler mutational repertoires simply because fewer mutations were available for decomposition [s:013]. Kataegis foci—localized hypermutation clusters often near genomic rearrangements—represent a spatially distinct phenomenon that the genome-wide signature decomposition does not fully capture, though they are linked to APOBEC enzymes based on their substitution types and sequence context [s:033][s:034]. The authors note that more signatures will likely be extracted as whole-genome sequencing of cancers increases and analytic methods are refined [s:036].
