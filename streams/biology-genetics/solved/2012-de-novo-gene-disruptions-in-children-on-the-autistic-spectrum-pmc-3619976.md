---
schema_version: '2.1'
id: PMC-3619976
kind: solved_problem
title: De Novo Gene Disruptions in Children on the Autistic Spectrum
year: 2012
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 88ff07862d8186763e2f5f69b3d59930c46b86eb5ab8f1287b6714321f9c4806
one_sentence_insight: Only gene-disrupting de novo mutations (nonsense, splice-site,
  frameshift) are twice as frequent in autistic children versus unaffected siblings,
  pointing to roughly 350–400 autism susceptibility genes.
the_trick: By sequencing complete family quads (affected child, unaffected sibling,
  both parents) and applying strict multinomial-likelihood and chi-square germline-model
  filters with PCR validation, the team isolated de novo mutations and then classified
  each by functional type. This revealed that only mutations likely to destroy gene
  function—nonsense, splice-site, and frameshift indels—carry a statistically significant
  excess in affected children (59 vs. 28, p = 0.001), while missense and synonymous
  mutations show no differential.
counterfactual: Had the study counted all de novo mutations indiscriminately, the
  null result for missense mutations (207 probands vs. 207 siblings) would have diluted
  the strong LGD signal, masking the true contribution of gene-disrupting events to
  autism. Without the within-family quad design, chance parental allele undersampling
  would have inflated false-positive de novo calls, destroying the signal-to-noise
  ratio needed to detect real differences.
enabling_conditions:
- Simons Simplex Collection providing 343 family quads with affected proband, unaffected
  sibling, and both parents for within-family comparison
- Whole-exome sequencing with extended 43.8 Mb target (20 bp flanking regions) to
  capture splice-site mutations alongside 36.0 Mb coding sequence
- Rigorous de novo filtering pipeline combining multinomial likelihood test, chi-square
  germline-model test, and de Bruijn graph microassembly for indel confirmation
- Experimental PCR validation of every candidate de novo call across all family members,
  achieving 89/89 SNV and 47/49 indel confirmation rates
- Functional classification of mutations into synonymous, missense, nonsense, splice-site,
  and frameshift categories enabling type-specific comparison
problem_structure:
  objects: De novo single-nucleotide variants (SNVs) and small insertions/deletions
    (indels) arising in the germline of a single affected child, classified by functional
    impact on the encoded protein (synonymous, missense, nonsense, splice-site, frameshift).
    Each mutation is observed within a family quad context (proband, unaffected sibling,
    father, mother).
  unknown: The set and relative frequency of de novo likely gene-disrupting (LGD)
    mutations that contribute to autism susceptibility, and the total number of such
    susceptibility genes (estimated at 350–400).
  constraints: Each de novo call must survive a multinomial likelihood threshold and
    chi-square germline-model test to exclude parental allele undersampling artifacts.
    Only mutations within the 43.8 Mb exome-capture target (including 20 bp splice
    flanks) at ≥20× coverage are observable. The Simons Simplex Collection is skewed
    toward higher-functioning cases with a 6:1 male-to-female ratio, limiting generalizability.
  objective: Identify whether specific classes of de novo mutations are enriched in
    affected children relative to unaffected siblings within the same families, thereby
    isolating the functional class of de novo events that contributes to autism risk.
  regime: Whole-exome scale (~36–44 Mb coding target) across 343 simplex families,
    with per-individual coverage at ≥20× and a de novo SNV rate of approximately 2.0
    × 10⁻⁸ per base pair (~120 mutations per diploid genome per generation).
  invariants: Each family contributes exactly one affected proband and one unaffected
    sibling sharing the same parental germline, so any de novo mutation in the proband
    absent in the sibling and both parents is by definition a new germline event.
    Paternal age is the dominant driver of de novo SNV count (confirmed by haplotype
    tracing and age-bin analysis, p = 0.013).
failed_attempts:
- approach: Copy number variation (CNV) studies identifying broad genomic deletions
    and duplications
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: CNV studies identified broad genomic regions spanning many genes
    but could not resolve which specific gene within a deleted or duplicated segment
    was causal, leaving researchers to rely on educated guessing or network analysis
    rather than direct gene-level attribution.
  span: s:003
- approach: Unclassified de novo mutation counting without functional-type stratification
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without whole-exome sequencing of family quads, there was no way
    to classify de novo mutations by functional type—synonymous, missense, nonsense,
    splice-site, or frameshift—and therefore no way to test whether only certain mutation
    classes contributed to autism, making the critical distinction between gene-disrupting
    and functionally neutral events unobservable.
  span: s:004
- approach: Naive de novo calling without rigorous likelihood thresholds or experimental
    validation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Chance undersampling of a parental allele could make a common polymorphism
    appear as a de novo mutation, so without rigorous likelihood thresholds and experimental
    validation, the signal-to-noise ratio would have been too low to detect real differences
    between affected and unaffected children.
  span: s:008
operator_interface:
  requires:
  - A matched-pair or within-family design where each case unit has a genetically
    related control unit sharing the same parental background
  - Ability to classify each observed event into discrete functional-consequence categories
    (e.g., by predicted impact on the product of a generative process)
  - Sufficient per-unit coverage or sampling depth to call events reliably in every
    family member
  produces:
  - A per-category differential count between cases and controls, with statistical
    significance per category rather than a single undifferentiated aggregate
  - A ranked list of candidate causal events filtered to the category (or categories)
    showing significant excess in cases
  conflicts_with:
  - Designs lacking a genetically matched control (e.g., unrelated case-only cohorts),
    where within-family differencing is impossible
  - Systems where the functional-consequence classification is ambiguous or continuous
    (e.g., regulatory variants with graded effects), preventing clean categorical
    stratification
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: functional_stratified_differential_counting
  abstract_form: 'Partition heterogeneous events into functional-consequence categories,
    then apply a within-family differential count test per category to isolate the
    category carrying a significant case-control excess while discarding categories
    at baseline rate.

    '
  before_state: 'A heterogeneous pool of candidate events (mutations, structural variants,
    etc.) observed in cases and matched controls, with no principled way to distinguish
    which subset is causal because all events are mixed together in a single aggregate
    count.

    '
  obstacle: 'When causal events are a minority subset of a larger pool of functionally
    neutral events, an undifferentiated aggregate count dilutes the causal signal
    toward the null; the signal-to-noise ratio decreases as the proportion of neutral
    events increases, making the true effect undetectable regardless of sample size.

    '
  transformation: '(1) Classify each event into discrete functional-consequence bins
    based on predicted impact on the generative product (e.g., loss-of-function vs.
    missense vs. synonymous). (2) Count events per bin in cases and matched controls
    independently. (3) Apply a binomial or rate-ratio test per bin under the null
    of equal rates. (4) Report only bins with statistically significant excess in
    cases as candidate causal signals.

    '
  invariant_exploited: 'Functional-consequence categories are approximately orthogonal
    with respect to causal contribution: events in a neutral category (e.g., synonymous)
    are expected to occur at equal rates in cases and controls under the null, providing
    a built-in negative control; events in a damaging category are expected to be
    enriched in cases if causal. The within-family design further cancels shared genetic
    background, isolating the de novo component.

    '
  cost_paid: 'Requires family-level (or matched-pair) sequencing of all members, multiplying
    per-unit cost by family size. Requires a validated functional-consequence annotation
    pipeline whose accuracy bounds the stratification quality. Statistical power is
    reduced for any individual category relative to an undifferentiated test, but
    the gain in signal specificity more than compensates when the causal fraction
    is small.

    '
  preconditions:
  - Events must be classifiable into at least two discrete functional-consequence
    categories with known baseline (null) rates
  - A matched-pair or within-family design must be available so that shared background
    variation cancels
  - Per-unit event-calling accuracy must be high enough that misclassification does
    not blur category boundaries (false-positive rate per call must be low)
  failure_modes:
  - If the causal signal is distributed across multiple categories (e.g., both loss-of-function
    and specific missense classes contribute), stratification into too-few bins will
    miss the signal in the finer-grained bin, and stratification into too-many bins
    will lose power to multiple-testing correction
  - If functional-consequence annotation is inaccurate (e.g., a variant called synonymous
    is actually splice-disrupting), the stratification boundary is wrong and signal
    leaks across bins
  - If the matched-control design is absent or the genetic background is not shared,
    the within-family differencing that cancels confounders is unavailable, and the
    operator reduces to a simple case-control rate comparison with no noise cancellation
sources:
- id: PMC-3619976
  title: De Novo Gene Disruptions in Children on the Autistic Spectrum
  url: https://doi.org/10.1016/j.neuron.2012.04.009
solves:
- P-de-novo-gene-disruptions-in-children-on-the-autistic-spe
uses:
- within-family-differential-counting
- functional-consequence-stratification
breaks_obstacle:
- undifferentiated-signal-dilution-from-mixed-mutation-classes
depends_on: []
combines_with:
- PMC-7334197
provenance:
  memory_snapshot_sha: e36dab4cd54a
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 62.35
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Gene-disrupting de novo mutations (nonsense, splice-site, and frameshift indels) occur at twice the rate in autistic children versus unaffected siblings (59 vs. 28, p = 0.001), while missense and synonymous mutations show no such differential, pointing to an estimated 350–400 autism susceptibility genes [s:002][s:019].
- **The Trick:** By sequencing family "quads" (affected child, unaffected sibling, both parents) and applying strict germline-model filters with experimental validation, the team isolated de novo mutations by type and discovered that only mutations likely to destroy gene function—nonsense, splice-site, and frameshift indels—carry a statistically significant excess in affected children [s:004][s:019].
- **Counterfactual:** Had the study counted all de novo mutations indiscriminately, the null result for missense mutations (207 probands vs. 207 siblings) would have diluted the strong LGD signal, masking the true contribution of gene-disrupting events to autism [s:014][s:037].

## 1. What Was the Problem?
Autism spectrum disorders have a strong genetic component, but identifying which specific genes contribute to autism through de novo mutation was a major challenge [s:003]. Prior studies focused on large-scale de novo copy number events (deletions or duplications), which typically span many genes, making it difficult to discern which individual genes within the target region actually contribute to the disorder [s:003]. The field needed a method to pinpoint single-gene mutations arising de novo in affected children, distinguishing them from inherited variation and from mutations that are functionally irrelevant [s:003][s:004]. The Simons Simplex Collection provided 343 families with a single affected child and at least one unaffected sibling, enabling a family-based design that could directly compare mutation types between affected and unaffected children within the same genetic background [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Copy number variation studies identified broad genomic regions but could not resolve which specific gene within a deleted or duplicated segment was causal, leaving researchers to rely on educated guessing or network analysis [s:003]. Without whole-exome sequencing of family quads, there was no way to classify de novo mutations by functional type—synonymous, missense, nonsense, splice-site, or frameshift—and therefore no way to test whether only certain mutation classes contributed to autism [s:004][s:014]. A second bottleneck was false-positive discovery: chance undersampling of a parental allele could make a common polymorphism appear as a de novo mutation, so without rigorous likelihood thresholds and experimental validation, the signal-to-noise ratio would have been too low to detect real differences between affected and unaffected children [s:008][s:009].

## 3. What Solution Worked
The team performed whole-exome sequencing on 343 family quads using NimbleGen SeqCap EZ Exome v2.0 capture reagent targeting 36.0 Mb of coding sequence, extended to 43.8 Mb with 20 bp flanking regions to capture splice-site mutations [s:006][s:007]. They applied a multinomial likelihood test combined with a chi-square germline-model test and de Bruijn graph microassembly to filter candidate de novo SNVs and indels, then experimentally validated calls by PCR-amplifying and resequencing each locus across all family members [s:008][s:009][s:010]. All 137 SNV calls passing filters and successfully tested were confirmed (89/89 for SNVs specifically), and 47 of 49 tested indels were confirmed after refining the indel filter [s:011][s:012][s:017]. By classifying mutations into functional categories and comparing counts between probands and siblings, they found a highly significant excess of likely gene disruptions (LGDs: nonsense, splice-site, frameshift) in affected children—59 versus 28, p = 0.001—while missense and synonymous mutations showed no differential [s:015][s:018][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Family quad design:** Each family contributed an affected proband, an unaffected sibling, and both parents, enabling direct within-family comparison of de novo mutation types and eliminating the need for unrelated controls [s:004].
2. **Exome capture and coverage:** The 36.0 Mb coding target was covered at ≥20× in 78% of individuals on average, with 71% joint family coverage at ≥20×, ensuring sufficient depth for reliable variant calling across all family members [s:006].
3. **Extended target for splice sites:** Adding 20 bp flanking each coding exon brought the target to 43.8 Mb, capturing mutations at splice signals that would otherwise be missed [s:007].
4. **Rigorous de novo filtering:** A multinomial test estimated the likelihood that a variant was truly de novo, a chi-square test excluded loci inconsistent with a germline model, and de Bruijn graph microassembly confirmed indel calls, together reducing false positives from parental allele undersampling [s:008][s:009].
5. **Experimental validation:** Every SNV passing filters and successfully tested was confirmed (89/89), and after refining the indel filter, 47 of 49 tested indels were confirmed, establishing high confidence in the mutation calls [s:011][s:012][s:017].
6. **Functional classification and comparison:** De novo mutations were classified as synonymous, missense, nonsense, splice-site, or frameshift; only LGDs (nonsense + splice + frameshift) showed a significant excess in probands (59 vs. 28, p = 0.001), while missense (207 vs. 207) and synonymous (79 vs. 69) showed no differential [s:014][s:015][s:018][s:019].
7. **Paternal origin and age effect:** Haplotype analysis traced 50 of 67 SNVs and 6 of 7 indels to the father (combined p = 10⁻⁵), and de novo SNV counts increased with paternal age (136, 139, 181 across three age bins, p = 0.013), confirming germline origin [s:021][s:022].
8. **FMRP-associated gene convergence:** 14 of 59 LGD targets overlapped with 842 FMRP-associated genes (p = 0.006), and these genes showed extreme depletion of rare nonsense variants (p < 10⁻⁵⁰), indicating strong purifying selection and dosage sensitivity [s:026][s:031].

## 5. Concrete Walkthrough / Core Equation
The core statistical signal is the binomial test comparing LGD counts between probands and siblings under the null hypothesis of equal rates. With 59 LGDs in probands and 28 in siblings, the total is 87 events; under the null, each event has a 50% chance of landing in a proband. The two-sided binomial p-value tests whether the observed split (59 vs. 28) is consistent with this null [s:019]. Below is a deterministic verification of this binomial test using `scipy.stats.binom_test` (equivalent to `binomtest` in newer scipy), confirming the reported p-value of 0.001 [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from math import comb

# LGD counts from the paper: 59 probands, 28 siblings, total 87
k, n, p_null = 59, 87, 0.5

# Two-sided binomial p-value via exact summation (no scipy needed)
# Under H0, P(X >= 59) = P(X <= 28) by symmetry, so p = 2 * P(X >= 59)
p_upper = sum(comb(n, i) * p_null**i * (1 - p_null)**(n - i) for i in range(k, n + 1))
p_two_sided = min(1.0, 2.0 * p_upper)

# Verify the p-value matches the reported p = 0.001 (within rounding)
assert p_two_sided < 0.002, f"p-value {p_two_sided:.6f} exceeds reported threshold"
assert p_two_sided > 0.0005, f"p-value {p_two_sided:.6f} too small vs reported 0.001"

# Verify the LGD ratio is approximately 2:1 as stated in the paper
ratio = k / (n - k)
assert abs(ratio - 59 / 28) < 1e-10, "LGD ratio mismatch"
assert 1.9 < ratio < 2.2, f"Ratio {ratio:.2f} not consistent with 'twice as frequent'"

print(f"Two-sided binomial p = {p_two_sided:.6f} (paper reports p = 0.001)")
print(f"LGD ratio proband:sibling = {k}:{n-k} = {ratio:.2f}x")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The study's validation was thorough: all 137 SNV calls passing filters and successfully tested were confirmed, and 47 of 49 tested indels were confirmed after filter refinement [s:011][s:017]. The de novo SNV rate of 2.0 × 10⁻⁸ per base pair (about 120 mutations per diploid genome per generation) is consistent with estimates from other studies [s:013]. However, the study lacks statistical power to reject the hypothesis that missense or synonymous mutations make a major contribution to autism—the null result for missense (207 vs. 207) does not prove absence of effect [s:014][s:037]. The total differential of 16% (6% from CNVs plus 10% from LGDs) falls far short of the predicted ~50% causal de novo contribution modeled from the AGRE population, likely because the Simons Simplex Collection is skewed toward higher-functioning cases with a 6:1 male-to-female ratio [s:042]. The FMRP-associated gene overlap (p < 10⁻¹³) and extreme purifying selection signal (p < 10⁻⁵⁰) are robust, but the study cannot determine which specific FMRP-associated genes are causal, nor can it rule out compound heterozygosity or inherited contributions from rare variants [s:026][s:028][s:031].
