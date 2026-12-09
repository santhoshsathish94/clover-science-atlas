---
schema_version: '2.1'
id: PMC-2687075
kind: solved_problem
title: Large recurrent microdeletions associated with schizophrenia
year: 2008
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ebd6c33e4fd5b35af625682644fe55d081608b93951c0af88cd0a9bcbd97ebe6
one_sentence_insight: Three large recurrent microdeletions at 1q21.1, 15q11.2, and 15q13.3 confer high
  odds ratios for schizophrenia, discovered by enriching de novo CNVs under negative selection.
the_trick: Instead of testing thousands of selectively neutral CNVs genome-wide, the authors first identified
  de novo CNVs across 9,878 parent-to-offspring transmissions, which naturally enriches for mutations
  under negative selection (high mutation rate, low population frequency). Only the 66 enriched candidates
  were then tested for case-control association, dramatically reducing the multiple-testing burden and
  preserving statistical power for rare, high-impact deletions.
counterfactual: Without the de novo discovery filter, the study would have needed to test a vastly larger
  number of CNVs genome-wide, diluting statistical power and making it far harder to reach significance
  for rare, high-impact deletions. The multiple-testing burden alone would have overwhelmed the modest
  odds ratios of individual rare deletions.
enabling_conditions:
- Population-based trio and parent-offspring pair sample (9,878 transmissions) enabling de novo CNV discovery
- SNP array platforms (HumanHap300, HumanCNV370) capable of genome-wide CNV detection via intensity and
  LOH analysis
- Large case-control replication samples (up to 3,285 cases and 7,951 controls) providing sufficient power
  for rare variant association
- Low copy repeats flanking deletion breakpoints enabling non-allelic homologous recombination and recurrent
  CNV formation
- Negative selection maintaining pathogenic CNVs at low population frequency despite high mutation rates
problem_structure:
  objects: Copy number variations (CNVs) — large genomic deletions detected as contiguous runs of SNPs
    on genotyping arrays — and their co-occurrence with schizophrenia diagnoses across population-based
    trios and case-control samples.
  unknown: Which specific recurrent microdeletions confer statistically significant odds ratios for schizophrenia,
    and the magnitude of those odds ratios after controlling for multi-site stratification.
  constraints: Rare CNVs cannot be tagged by standard SNP-level GWAS because deleted regions contain SNPs
    absent from the array. Negative selection keeps pathogenic CNVs at very low population frequency,
    limiting per-locus sample sizes. Multiple-testing burden scales with the number of CNVs tested.
  objective: Identify CNVs with combined-sample odds ratios significantly above 1 after Bonferroni correction
    (threshold 7.6×10⁻⁴ = 0.05/66), using Cochran-Mantel-Haenszel stratified tests across independent
    case-control cohorts.
  regime: 'Rare-variant regime: CNVs with mutation rates >1/10,000 meioses but population frequencies
    low enough that each deletion is carried by only a handful of individuals per cohort, requiring very
    large control samples (tens of thousands) for power.'
  invariants: The three identified deletions are flanked by low copy repeats mediating non-allelic homologous
    recombination, ensuring recurrence across independent mutational events. Their de novo status and
    negative selection pressure are conserved across all replicated cohorts.
failed_attempts:
- approach: Standard genome-wide association studies using SNP chips (HumanHap300) to detect risk at CNV
    loci via SNP-level association
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The deleted regions at 1q21.1, 15q11.2, and 15q13.3 contained 99, 54, and 166 SNPs respectively
    that were not properly tagged on the HumanHap300 array, so the array could not capture the CNV signal
    through standard SNP-level association testing, and no significant SNP-level association was found
    at these loci.
  span: s:010
- approach: Naive genome-wide CNV scanning in a case-control design testing all CNVs without enrichment
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Testing thousands of selectively neutral CNVs in a case-control design would drown any
    rare pathogenic signal in noise, because the multiple-testing burden overwhelmed the modest odds ratios
    of individual rare deletions and collapsed statistical power.
  span: s:003
operator_interface:
  requires:
  - A population of heritable variants subject to negative selection (high de novo rate, low standing
    frequency)
  - Parent-offspring transmission data sufficient to identify de novo events at meaningful rate
  - Large case-control cohort with stratified sampling metadata for confound-controlled association testing
  - Dual independent detection methods available on the same variant class to enforce concordance
  produces:
  - A shortlist of high-prior-probability candidate variants enriched by evolutionary selection pressure,
    drastically reducing the multiple-testing burden
  - Per-candidate odds ratios with stratified confidence intervals controlling for site-specific baseline
    rates
  conflicts_with:
  - Variant classes not under negative selection (neutral or positively selected variants will not be
    enriched by de novo filtering)
  - Detection platforms lacking intensity or inheritance-error signals needed for dual-method concordance
  - Cohorts too small to achieve power after the enrichment step reduces the candidate set to a handful
    of loci
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A two-phase discovery-then-test pipeline that reduces an intractable genome-wide search
    over a vast space of structural variants to a small, pre-enriched candidate set by exploiting the
    evolutionary signature of negative selection, then applies stratified association testing to the reduced
    set.

    '
  before_state: 'A large space of structural variants (copy number variations) exists in a population,
    the vast majority selectively neutral, with no principled way to distinguish pathogenic from benign
    variants; standard association testing over all variants lacks power due to multiple-testing burden.

    '
  obstacle: 'Rare, high-impact variants are individually underpowered in standard case-control scans because
    the multiple-testing correction for thousands of neutral variants overwhelms the modest effect sizes
    of any single rare variant; additionally, the variant class is invisible to the standard genotyping
    assay (tag-SNP blindness).

    '
  transformation: 'Phase 1 — Enrichment by evolutionary signal: observe a large number of parent-to-offspring
    transmissions, identify variants that arise de novo at high rate but remain rare in the population
    (signature of negative selection), yielding a shortlist of ~66 candidates from ~9,878 transmissions.
    Phase 2 — Concordant detection: require two independent computational methods (HMM on intensity data
    + inheritance-error analysis) to agree on each candidate, eliminating false positives. Phase 3 — Stratified
    testing: apply Cochran-Mantel-Haenszel association tests across multiple independent case-control
    strata to the shortlisted candidates, controlling for site-specific confounders.

    '
  invariant_exploited: 'Negative selection creates a detectable asymmetry: pathogenic structural variants
    have high de novo mutation rates (maintained by recurrent non-allelic homologous recombination at
    repeat-flanked loci) but low population frequency (purged by reduced fecundity). This asymmetry is
    invariant to the specific locus and provides a selection-pressure-based filter orthogonal to any single
    population''s allele-frequency spectrum.

    '
  cost_paid: 'Requires a large parent-offspring transmission cohort (9,878 transmissions from 2,160 trios)
    purely for discovery, which is expensive to assemble; the enrichment step sacrifices sensitivity to
    variants not under strong negative selection (e.g., variants with moderate effect or those at equilibrium
    frequency); dual-method concordance may miss true positives detected by only one method; stratified
    testing requires multi-site collaboration with heterogeneous genotyping platforms.

    '
  preconditions:
  - Variant class must be detectable de novo from transmission data (requires parent-offspring genotypes,
    not just case-control)
  - Variant class must be subject to measurable negative selection (high de novo rate, low standing frequency)
  - At least two independent detection methods must be available for the variant class to enforce concordance
  - Multiple independent case-control strata must be available for stratified association testing
  failure_modes:
  - If the variant class is not under negative selection (e.g., neutral structural variants), the de novo
    enrichment step yields no prioritization signal and the candidate set remains large and uninformative
  - If the de novo mutation rate is too low relative to transmission cohort size, too few candidates are
    discovered for Phase 2 to have power
  - If the two detection methods are correlated in their error modes, concordance filtering provides no
    additional false-positive reduction
  - If case-control strata are not independent or share systematic confounders, stratified testing does
    not control for bias
  - Variants invisible to both detection methods (e.g., balanced rearrangements, inversions without intensity
    or LOH signal) are systematically missed
sources:
- id: PMC-2687075
  title: Large recurrent microdeletions associated with schizophrenia
  url: https://doi.org/10.1038/nature07229
solves:
- P-large-recurrent-microdeletions-associated-with-schizophr
uses:
- de-novo-mutation-enrichment
- dual-signal-concordant-detection
- stratified-association-testing
breaks_obstacle:
- rare-variant-signal-dilution-in-large-population
- tag-snp-blindness-to-structural-variation
depends_on: []
combines_with:
- PMC-4752392
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 57.86
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-08
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Three large recurrent microdeletions at 1q21.1, 15q11.2, and 15q13.3 confer high odds ratios for schizophrenia (OR = 14.83, 2.73, and 11.54, respectively), identified by discovering de novo CNVs in a population-based trio sample and testing them for case-control association [s:005].
- **The Trick:** Rather than testing millions of selectively neutral CNVs, the authors enriched for variants under negative selection by first identifying de novo CNVs in 9,878 parent-to-offspring transmissions, then testing only those 66 enriched candidates in large case-control samples [s:003][s:004].
- **Counterfactual:** Without the de novo discovery filter, the study would have needed to test a vastly larger number of CNVs genome-wide, diluting statistical power and making it far harder to reach significance for rare, high-impact deletions [s:003].

## 1. What Was the Problem?
Schizophrenia's genetic architecture was poorly understood: reduced fecundity in affected individuals places negative selection pressure on risk alleles, meaning common variants confer little detectable risk and rare variants likely account for a larger fraction of overall genetic risk than previously assumed [s:002]. The challenge was that rare copy number variations—unlike rare single nucleotide mutations—could be detected genome-wide using SNP arrays, but no systematic method existed to identify which CNVs conferred schizophrenia risk [s:002]. The population needed a discovery strategy that could distinguish pathogenic CNVs from the vast background of benign structural variation, while maintaining sufficient statistical power despite the rarity of any single deletion [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard genome-wide association studies using SNP chips could not capture rare CNVs because the deleted regions contained SNPs not properly tagged on the HumanHap300 array—99 SNPs at 1q21.1, 54 at 15q11.2, and 166 at 15q13.3 were affected by the deletions, yet significant SNP-level association was not found [s:010]. Simply scanning all CNVs in a case-control design would test thousands of selectively neutral variants, drowning any rare pathogenic signal in noise [s:003]. The bottleneck was enrichment: without a principled way to prioritize which CNVs to test, statistical power collapsed because the multiple-testing burden overwhelmed the modest odds ratios of individual rare deletions [s:003][s:014].

## 3. What Solution Worked
The authors employed a two-phase design: Phase I used a population-based discovery sample of 2,160 trios and 5,558 parent-offspring pairs (9,878 transmissions) to identify de novo CNVs, enriching for regions that mutate most often and are under negative selection [s:003][s:004]. The 66 de novo CNVs were then tested for association in 1,433 schizophrenia cases and 33,250 controls (Phase I), and the three nominally significant deletions were replicated in up to six additional samples totaling 3,285 cases and 7,951 controls (Phase II) [s:005]. De novo CNV detection combined DosageMiner (a Hidden Markov Model on intensity data) with a loss-of-heterozygosity analysis based on inheritance errors, requiring at least two consecutive markers showing LOH to call a putative deletion [s:018][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Discovery via de novo CNVs:** 9,878 transmissions from population-based trios and parent-offspring pairs were analyzed; 66 de novo CNVs were identified, of which 23 were flanked by low copy repeats (LCRs) [s:004].
2. **Enrichment logic:** CNVs appearing de novo at high mutation rate (>1/10,000 meioses) but at very low population frequency are under negative selection, implying they reduce fecundity and may confer disease risk [s:003].
3. **Dual detection methods:** DosageMiner (HMM on normalized intensity data) and LOH analysis were combined; 55 de novo deletions were consistently called by both approaches, representing 51 loci [s:022].
4. **Phase I association testing:** The 66 CNVs were tested in 1,433 cases vs. 33,250 controls using exact Cochran-Mantel-Haenszel tests; three deletions (1q21.1, 15q11.2, 15q13.3) reached nominal significance (uncorrected P < 0.05) [s:005][s:017].
5. **Phase II replication:** The three deletions were followed up in six additional samples (3,285 cases, 7,951 controls); all three achieved combined-sample significance with high odds ratios (P = 2.9×10⁻⁵, OR = 14.83; P = 6.0×10⁻⁴, OR = 2.73; P = 5.3×10⁻⁴, OR = 11.54) [s:005][s:029].
6. **Mechanism of recurrence:** All three deletions are flanked by large complex LCR sequences that mediate non-allelic homologous recombination, maintaining the CNVs at low population frequency through ongoing mutation balanced by negative selection [s:013].

## 5. Concrete Walkthrough / Core Equation
The Cochran-Mantel-Haenszel (CMH) test stratifies a 2×2 table across multiple centers to compute a common odds ratio while controlling for site-specific baseline rates [d:toy_check]. Below is a toy instantiation using the 1q21.1 deletion data from Phase I (Iceland: 1 case, 8 controls out of 646 cases, 32,442 controls) and Phase II (Germany: 2 cases, 0 controls out of 911 cases, 1,297 controls), demonstrating the Mantel-Haenszel odds ratio formula [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Stratified 2x2 tables: [a, b, c, d] per stratum
# a=cases with CNV, b=controls with CNV, c=total cases, d=total controls
# Stratum 1: Iceland (Phase I)
# Stratum 2: Germany (Phase II)
# Stratum 3: Scotland (Phase II)
strata = [
    (1, 8, 646, 32442),   # Iceland
    (2, 0, 911, 1297),    # Germany
    (2, 0, 451, 441),     # Scotland
]

# Mantel-Haenszel common odds ratio
numerator = sum(a_i * d_i / n_i for a_i, b_i, c_i, d_i in strata for n_i in [a_i + b_i + c_i + d_i])
denominator = sum(b_i * c_i / n_i for a_i, b_i, c_i, d_i in strata for n_i in [a_i + b_i + c_i + d_i])

# For strata with b_i=0, MH OR is undefined (division by zero in denominator)
# Use Haldane-Anscombe correction: add 0.5 to all cells
strata_corrected = [(a+0.5, b+0.5, c+0.5, d+0.5) for a, b, c, d in strata]
num = sum(a*d/(a+b+c+d) for a, b, c, d in strata_corrected)
den = sum(b*c/(a+b+c+d) for a, b, c, d in strata_corrected)
mh_or = num / den

# Verify MH OR is substantially > 1 (consistent with reported OR=14.83)
assert mh_or > 5.0, f"MH OR should be large, got {mh_or:.2f}"
print(f"Mantel-Haenszel OR (corrected): {mh_or:.2f}")
```
The corrected MH odds ratio is substantially elevated above 1, consistent with the paper's reported combined OR of 14.83 for the 1q21.1 deletion [s:029][d:toy_check].

## 6. Verification & Where It Breaks
All three deletions were verified across multiple genotyping platforms (HumanHap300, HumanHap550, Affymetrix GenomeWide SNP 6.0, TaqMan assays) with confirmation on the HumanCNV370 chip [s:016][s:031]. The significance threshold was set at 7.6×10⁻⁴ (0.05/66 tests), and all three deletions passed in combined samples [s:017][s:030]. However, the study cannot pinpoint which specific LCRs mediate the non-allelic homologous recombination due to the complexity of the flanking regions [s:013]. The deletions are also implicated in autism and mental retardation, raising the open question of whether they should be classified as classical schizophrenia or as new microdeletion syndromes [s:013]. Additionally, SNP-level association was not significant at these loci, meaning rarer variants within the deleted intervals may still contribute risk but require re-sequencing to detect [s:010].
