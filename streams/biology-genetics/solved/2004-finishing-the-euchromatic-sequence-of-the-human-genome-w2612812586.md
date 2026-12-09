---
schema_version: '2.1'
id: W2612812586
kind: solved_problem
title: Finishing the euchromatic sequence of the human genome
year: 2004
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: adf192b02a6e73149d27dfd20afaae226cc79f4a15608bf5477a302adf2bba8c
one_sentence_insight: Targeted laboratory protocols—shatter libraries, transposon
  insertions, and alternative chemistries—closed 341 euchromatic gaps by attacking
  secondary structures and repeats that standard shotgun sequencing could not penetrate.
the_trick: Instead of simply increasing shotgun coverage depth, the team deployed
  a battery of specialized wet-lab protocols—shatter libraries with 100–300 bp inserts,
  transposon insertion sequencing, primer walking with alternative buffers and enzymes,
  and PCR-based adjacency inference—each designed to bypass a specific physical or
  chemical barrier that blocked standard sequencing. Independent quality assessment
  via re-sequencing random clone samples and cross-checking against cDNA and fosmid
  links provided a second layer of validation that caught residual errors.
counterfactual: Without these specialized gap-closing strategies, the euchromatic
  genome would have remained fragmented with far more gaps and error rates too high
  for reliable gene annotation. The 2.85-billion-nucleotide reference with only 341
  gaps would not have been achievable, crippling downstream biomedical research that
  depends on a contiguous, high-accuracy sequence.
enabling_conditions:
- Availability of BAC and fosmid clone libraries providing physical tiling of the
  genome
- Ability to construct shatter libraries with very small inserts (100–300 bp) that
  bypass secondary structures
- Transposon-based random insertion into plasmids to create alternative sequencing
  start points
- PCR and linking information (fosmid end-pairs, cDNA alignments) to infer adjacency
  across unspanned gaps
- Independent re-sequencing of random clone samples for error-rate estimation
- Comparison with chimpanzee draft genome to distinguish true deletions from sequencing
  errors
problem_structure:
  objects: BAC and fosmid clone assemblies, shotgun sequence reads, small-insert plasmid
    libraries, transposon insertion libraries, cDNA/EST alignments, and fosmid end-pair
    links forming a physical tiling path across each chromosome.
  unknown: The complete, high-accuracy nucleotide sequence of the euchromatic genome
    with minimal gaps and quantified error rates per 100 kb.
  constraints: Certain DNA regions form secondary structures (inverted repeats, hairpins)
    that block polymerase progression; highly repetitive elements (alpha satellites,
    TTAGGG hexamers, segmental duplications up to 300 kb) prevent unambiguous overlap
    detection; human polymorphism confounds error detection since genuine variation
    mimics sequencing errors.
  objective: Maximize the fraction of euchromatic sequence closed with gaps while
    minimizing per-100-kb error rates, validated by independent re-sequencing and
    cross-species comparison.
  regime: Finite-sample finishing regime on a ~3-billion-base genome where 6–10-fold
    shotgun coverage is sufficient for initial assembly but insufficient for gap closure
    in structurally difficult regions.
  invariants: The physical tiling path of BAC clones along each chromosome is fixed;
    each base's quality score reflects its underlying shotgun data; the euchromatic/heterochromatic
    boundary defines the scope; total euchromatic length is approximately 2.85 billion
    nucleotides.
failed_attempts:
- approach: Standard shotgun sequencing with 6–10-fold coverage
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Standard shotgun coverage produced assemblies with gaps and low-quality
    regions in sequences that were difficult to clone or highly repetitive, because
    the physical barriers (secondary structures, repeats) were not overcome by simply
    adding more reads of the same type.
  span: s:004
- approach: Primer walking from contig ends
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Primer walking failed abruptly when no suitable primer could be found
    due to repetitive sequence near contig ends, or when sequencing chemistries could
    not penetrate secondary structures such as inverted repeats, creating hard discontinuities
    in the assembly process.
  span: s:005
- approach: Hierarchical shotgun strategy for large repetitive regions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: In highly repetitive regions like centromeres, nearly identical alpha
    satellite repeats made accurate overlap detection nearly impossible, rendering
    the hierarchical approach unable to determine the correct arrangement of repeat
    units.
  span: s:013
- approach: Whole-genome shotgun approach for repetitive regions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Whole-genome shotgun compounded the repeat problem by struggling
    to distinguish between similar repeats scattered across the genome, making it
    impossible to correctly place reads originating from different copies of a repetitive
    element.
  span: s:013
operator_interface:
  requires:
  - A fragmented assembly with identified gaps and low-quality regions in an otherwise
    anchored scaffold
  - At least two independent experimental or computational strategies available for
    resolving each gap type
  - An external reference signal (e.g., transcript evidence, comparative data) for
    independent quality validation
  produces:
  - A near-complete assembly with quantified residual error rate and validated coverage
  - A classified gap inventory distinguishing polymorphic variation from assembly
    errors
  conflicts_with:
  - Regions where all available strategies fail due to near-identical long repeats
    exceeding the maximum probe or insert length
  - Contexts where no external reference signal exists for independent quality validation
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Iteratively close gaps in a fragmented assembly by applying a cascade
    of independent, progressively more specialized strategies to each unresolved region,
    then validate the result through orthogonal evidence channels whose agreement
    distinguishes true signal from error.

    '
  before_state: 'A partially assembled representation with identified gaps and low-confidence
    regions, where each gap has resisted at least one standard resolution strategy.

    '
  obstacle: 'Certain regions are structurally recalcitrant to any single strategy—secondary
    structures, near-identical repeats, or cloning incompatibilities cause uniform
    failure of the default protocol, and errors in the assembled output are confounded
    with genuine variation in the underlying system.

    '
  transformation: 'For each unresolved region, escalate through a sequence of independent
    strategies (each with its own failure mode), combining their outputs probabilistically
    so that overall success probability is 1 − ∏(1 − pᵢ). Then validate the assembled
    output by cross-referencing against independent data channels (re-sequencing,
    transcript alignment, comparative analysis) to separate residual errors from genuine
    variation.

    '
  invariant_exploited: 'Statistical independence of failure modes across different
    strategies: when two or more strategies fail on the same region for different
    structural reasons, their combined success probability exceeds any individual
    strategy''s, and agreement across orthogonal evidence channels provides a lower
    bound on true accuracy without requiring ground truth.

    '
  cost_paid: 'Substantial additional experimental throughput (re-sequencing, alternative
    library construction, PCR validation) and computational effort for iterative assembly
    cycles; residual error rate of ~1.1 per 100 kb for small events and ~0.03 per
    100 kb for large events; regions with near-identical repeats exceeding maximum
    probe length remain unclosed.

    '
  preconditions:
  - An existing fragmented assembly with a known gap inventory and quality scores
    per region
  - Multiple experimentally distinct strategies available, each with a different failure
    mode
  - At least one independent external evidence channel (e.g., transcript data, comparative
    sequence) for quality validation
  failure_modes:
  - Regions where all available strategies share a common failure mode (e.g., near-identical
    long repeats exceeding maximum insert or probe length) remain unclosed regardless
    of iteration count
  - When the number of independent strategies is too small, the probabilistic gain
    from combining them is marginal and does not justify the experimental cost
  - Absence of any external reference signal makes it impossible to distinguish residual
    errors from genuine variation, leaving the error floor unquantified
sources:
- id: W2612812586
  title: Finishing the euchromatic sequence of the human genome
  url: https://doi.org/10.1038/nature03001
solves:
- P-finishing-the-euchromatic-sequence-of-the-human-genome
uses:
- independent-probabilistic-strategy-escalation
- orthogonal-evidence-convergence-validation
- iterative-gap-closure-with-quality-feedback
breaks_obstacle:
- recalcitrant-regions-resistant-to-single-strategy
- error-vs-genuine-variation-ambiguity
- coverage-validation-of-assembled-output
depends_on:
- id: W2168909179
  span: s:001
  reason: Span s:001 explicitly states the finishing phase converted the draft sequence
    produced by the initial sequencing effort into a near-complete reference, directly
    building on that prior work.
combines_with:
- W2168909179
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 63.42
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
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
    exec_on: eng-00
    box: BoxA
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The finishing phase converted a draft human genome sequence into a near-complete, high-accuracy reference by iteratively closing gaps in clone assemblies, validating quality through independent re-sequencing, and cross-checking against cDNA and plasmid data, yielding Build 35 with 2.85 billion nucleotides and only 341 gaps [s:001].
- **The Trick:** Rather than relying solely on deeper shotgun coverage, the team used targeted laboratory protocols—shatter libraries, transposon insertions, primer walking, and alternative chemistries—to resolve recalcitrant secondary structures and repetitive regions that standard sequencing could not penetrate [s:005].
- **Counterfactual:** Without these specialized gap-closing strategies and independent quality assessment, the euchromatic genome would have remained fragmented with far more gaps, and error rates would have been too high for reliable gene annotation and biomedical research [s:006].

## 1. What Was the Problem?
The 2001 draft sequence of the human genome was incomplete and contained numerous gaps, particularly in heterochromatic and highly repetitive regions [s:001]. The euchromatic portion—the gene-rich, accessible parts of the genome—still had 341 gaps totaling approximately 28 Mb, with 33 gaps (about 198 Mb) in heterochromatin that were not targeted by the Human Genome Project [s:002]. These gaps arose because certain DNA sequences were recalcitrant to standard sequencing protocols due to secondary structures, repetitive elements, or cloning difficulties [s:004]. The challenge was to close these gaps while maintaining high accuracy, as errors in assembly or concatenation of clones could propagate through the final sequence [s:006]. Additionally, polymorphism in the human population complicated quality assessment, since differences between sequence clones could reflect either sequencing errors or genuine genetic variation [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard shotgun sequencing with 6–10-fold coverage produced assemblies with gaps and low-quality regions, especially in sequences that were difficult to clone or highly repetitive [s:004]. Primer walking failed when no suitable primer could be found due to repetitive sequence near contig ends, or when sequencing chemistries could not penetrate secondary structures such as inverted repeats [s:005]. The hierarchical shotgun strategy faced particular challenges in assembling large, highly repetitive regions like centromeres, where nearly identical sequences made accurate overlap detection nearly impossible [s:013]. Whole-genome shotgun approaches compounded these problems by struggling to distinguish between similar repeats [s:013]. Heterochromatic regions, including centromeres composed of alpha satellite repeats and telomeric regions with TTAGGG hexamer repeats, were largely refractory to current cloning and sequencing strategies [s:009]. The bottleneck was not computational power but rather the physical inability to generate sequence data from these problematic regions using standard protocols [s:005].

## 3. What Solution Worked
The finishing phase employed iterative cycles of computational analysis and laboratory work to close gaps [s:004]. For gaps caused by secondary structure, researchers created shatter libraries—small insert libraries with tiny inserts of 100–300 bp—or sequenced from transposon insertions in plasmids [s:005]. When primer walking failed, they used PCR to other contigs and analyzed various types of linking information to infer adjacency [s:005]. Independent quality assessment involved re-sequencing random samples of finished clones and generating new assemblies, which found an error rate of 1.1 per 100 kb for small events and 0.03 per 100 kb for larger events [s:006]. The team also analyzed discrepant fosmid links to detect potential deletions, finding that roughly two-thirds of candidate deletions were polymorphic in the human population while one-third represented actual errors [s:007]. Coverage was validated by analyzing paired end-sequences from 5,000 small-insert plasmids, finding that 99.3% of reads could be reliably aligned to the finished sequence [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initial assembly from shotgun data:** For each BAC clone, generate 6–10-fold coverage in paired end-sequences from random small-insert plasmid clones, then use computer programs to assemble data into sequence contigs connected by linking information [s:004].
2. **Quality scoring:** Assign each base a quality score reflecting its predicted accuracy based on the underlying shotgun sequence data [s:004].
3. **Gap identification and targeted sequencing:** Identify gaps and low-quality regions, then apply specialized protocols including alternative buffers, enzymes, and temperature conditions to obtain missing sequence [s:005].
4. **Shatter libraries for recalcitrant regions:** Create small insert libraries with 100–300 bp inserts to overcome secondary structure problems that prevented standard sequencing [s:005].
5. **Transposon insertion sequencing:** Use transposon insertions in plasmids as alternative starting points when standard primers failed [s:005].
6. **Adjacency inference:** For unspanned gaps where contig ends were not linked, use PCR to other contigs and analyze various linking information to infer adjacency and extend sequence [s:005].
7. **Independent quality assessment:** Examine random samples of finished clones by generating additional data and new assemblies to detect errors [s:006].
8. **Deletion detection:** Analyze discrepant fosmid links and compare with chimpanzee genome draft sequence to identify potential deletions, then test by PCR analysis of genomic DNA from multiple individuals [s:007].
9. **Coverage validation:** Analyze paired end-sequences from 5,000 small-insert plasmids to verify that reads align reliably to the finished sequence [s:008].
10. **cDNA alignment check:** Compare expressed sequence tags and transcripts to the genomic sequence to identify missing or incorrectly ordered exons [s:014].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified model of gap closure probability. Suppose a gap region has a probability $p$ of being closed by standard sequencing, and if it fails, a shatter library has an independent probability $q$ of closing it. The overall closure probability is $1 - (1-p)(1-q)$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy example: standard sequencing closes 70% of gaps, shatter library closes 60% of remaining
p_standard = 0.70
q_shatter = 0.60

# Probability of closure after both attempts
closure_prob = 1 - (1 - p_standard) * (1 - q_shatter)

# Verify the formula
expected_closure = 1 - (0.30 * 0.40)  # = 1 - 0.12 = 0.88
assert np.isclose(closure_prob, expected_closure), f"Expected {expected_closure}, got {closure_prob}"

# For 100 independent gaps, expected number closed
n_gaps = 100
expected_closed = n_gaps * closure_prob
assert np.isclose(expected_closed, 88.0), f"Expected 88 gaps closed, got {expected_closed}"

print(f"Gap closure probability: {closure_prob:.2%}")
print(f"Expected gaps closed out of {n_gaps}: {expected_closed:.0f}")
```

This demonstrates how combining two independent strategies increases overall success rate from 70% to 88%, mirroring the paper's approach of using multiple protocols to close recalcitrant gaps [s:005].

## 6. Verification & Where It Breaks
Quality assessment revealed an error rate of 1.1 per 100 kb for small events (≤50 bp, average size 1.3 bp) and 0.03 per 100 kb for larger events [s:006]. Analysis of potential deletions found that roughly two-thirds of 242 candidate regions represented polymorphic deletions in the human population, while one-third were actual errors, suggesting the genome sequence likely contains 50–100 erroneous deletions averaging 5 kb [s:007]. Coverage analysis showed 99.3% of plasmid reads aligned reliably, but 0.6% of reads did not align, indicating remaining gaps [s:008]. The approach breaks down in highly repetitive heterochromatic regions: centromeres consist of alpha satellite repeats arranged in higher-order arrays that are highly polymorphic in length [s:009], and subtelomeric regions contain mosaic patchworks of segmentally duplicated DNA tracts ranging from 10 kb to over 300 kb [s:010]. The most extreme case is chromosome 9, where the proximal 9 Mb (0.3% of the genome) accounts for 12% of euchromatic gaps due to 98.7% sequence identity between pericentric regions [s:012]. These regions remain largely unclosed even after finishing [s:013].
