---
schema_version: '2.1'
id: PMC-2925224
kind: solved_problem
title: Autism genome-wide copy number variation reveals ubiquitin and neuronal genes
year: 2009
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 516ee32b28f8e340c8838608e1ca111f1cb601af77a1258eabdf358fedadd22a
one_sentence_insight: Genome-wide CNV scanning of 4,700+ individuals using dual scoring
  strategies reveals that autism susceptibility genes converge on two coherent pathways—the
  ubiquitin-proteasome system and neuronal cell-adhesion molecules—rather than scattering
  randomly.
the_trick: 'Apply two complementary CNV association strategies in parallel: segment-based
  scoring detects consecutive SNPs with elevated copy-number frequency in cases, while
  gene-based scoring catches any CNV overlapping a gene body regardless of which sub-region
  is hit. Because different CNVs within the same gene (e.g., NRXN1, CNTN4, ASTN2,
  NLGN1) target different sub-regions, one method alone would miss hits the other
  captures, so their union recovers the full gene-level signal. Replication in an
  independent cohort and experimental validation by qPCR/MLPA then filter out artifacts.'
counterfactual: Without the dual-method design, CNVs targeting different parts of
  the same gene would be missed by segment-based scoring alone, and the convergence
  on two coherent biological pathways (ubiquitination and neuron development) would
  not have emerged from the data. A single scoring method applied to a single cohort
  would also leave true CNVRs indistinguishable from population-specific artifacts
  or noise.
enabling_conditions:
- Large two-cohort case-control design (859+1336 cases, 1409+1110 controls) enabling
  discovery and independent replication
- High-density Illumina HumanHap550 SNP arrays providing sufficient marker resolution
  for CNV calling via PennCNV hidden Markov model
- Dual scoring strategies (segment-based and gene-based) ensuring complementary coverage
  of CNV signals within genes
- Experimental validation channel (qPCR and MLPA) independent of array-based calling
  to confirm significant CNVRs
- Strict quality-control thresholds on genotyping success rate, intensity SD, ancestry,
  wave artifacts, and CNV call count
problem_structure:
  objects: Copy number variants (CNVs) called from SNP-array intensity data across
    ~4,700 individuals, each CNV represented as a genomic interval with deletion or
    duplication status, mapped onto gene bodies and pathway annotations.
  unknown: The set of CNV regions (CNVRs) whose frequency is significantly enriched
    in ASD cases versus controls, and the biological pathways or gene networks those
    CNVRs converge upon.
  constraints: CNV calling from array data is noisy and subject to platform-specific
    artifacts; CNVs within the same gene may target different sub-regions requiring
    complementary detection methods; population stratification and ancestry must be
    controlled; only European-ancestry subjects are available, limiting generalizability.
  objective: Identify CNVRs with statistically significant case-control enrichment
    (Fisher's exact test per SNP, aggregated to CNVR level), replicate them in an
    independent cohort, and determine whether the replicated genes converge on shared
    biological pathways rather than representing scattered unrelated hits.
  regime: Large-sample case-control association regime (~2,000 cases, ~2,500 controls)
    with genome-wide multiplicity requiring replication; CNV detection limited by
    array probe density and HMM calling accuracy.
  invariants: Each individual carries a finite number of CNVs (~15.5 per person on
    average); CNV calls are discrete genomic intervals; gene-level convergence is
    assessed via fixed pathway databases (UniProt, Gene Ontology); Fisher's exact
    test provides the per-SNP association statistic under a hypergeometric null.
failed_attempts:
- approach: Candidate-gene association studies targeting individual loci
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Positive findings in one candidate-gene study frequently failed to
    replicate in others, leaving no consistent map of susceptibility loci, because
    individual studies lacked the sample size and genome-wide scope to distinguish
    true associations from population-specific artifacts or confounding.
  span: s:003
- approach: Single-method CNV scoring (segment-based or gene-based alone)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: A single CNV-scoring method misses CNVs that the other method captures,
    because different CNVs within the same gene target different sub-regions; segment-based
    scoring alone would fail to detect gene-level signals where CNVs hit scattered
    exons within a gene body.
  span: s:009
- approach: Prior linkage and SNP-array loci without independent replication cohort
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Several previously reported loci (AUTS2, NLGN3, SHANK3, 16p11.2)
    did not replicate in the ACC cohort, partly because CNV frequencies at those loci
    were comparable between cases and controls, making it impossible to distinguish
    true risk loci from noise without a sufficiently large independent replication
    set.
  span: s:006
operator_interface:
  requires:
  - A case-control cohort with sufficient sample size (hundreds per arm) and strict
    diagnostic criteria
  - Genome-wide variant calls from a uniform genotyping platform with quality-controlled
    intensity and BAF metrics
  - An independent replication cohort genotyped on the same or comparable platform
  - A gene annotation database mapping variant intervals to gene bodies and pathway
    memberships
  produces:
  - A set of statistically enriched variant regions replicated across two independent
    cohorts and experimentally validated
  - A pathway-level convergence map showing that enriched variants cluster into coherent
    biological networks rather than scattering randomly
  conflicts_with:
  - Populations with strong ancestry stratification between cases and controls (confounds
    enrichment)
  - Variant classes below the resolution threshold of the genotyping platform (e.g.,
    small indels missed by SNP arrays)
  - Loci where variant frequency is comparable between cases and controls in the discovery
    cohort (no signal to replicate)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Apply two complementary scoring strategies—segment-level and entity-level—to
    the same variant call set so that detections missed by one strategy are recovered
    by the other, then replicate in an independent cohort and validate via an orthogonal
    experimental assay, finally testing whether the replicated hits converge on shared
    functional annotations rather than scattering randomly.

    '
  before_state: 'A large case-control cohort with genome-wide variant calls, where
    a single detection method yields an incomplete and noisy set of enriched regions,
    and prior candidate-gene findings have failed to replicate consistently.

    '
  obstacle: 'Different true-positive variants within the same functional unit target
    different sub-regions, so any single scoring granularity (segment-level or entity-level)
    systematically misses variants that the other granularity captures; additionally,
    without a sufficiently large independent cohort, true enrichments cannot be distinguished
    from population-specific artifacts or noise.

    '
  transformation: '(1) Score the same variant call set under two complementary granularity
    regimes—consecutive-marker segment scoring and gene-body overlap scoring—taking
    the union of detections. (2) Replicate the union in a fully independent cohort
    genotyped on the same platform. (3) Validate each replicated hit with an orthogonal
    experimental assay independent of the original platform. (4) Map the validated
    hits onto known functional annotations and test for pathway-level enrichment using
    a hypergeometric or Fisher exact test, revealing whether hits converge on coherent
    biological networks.

    '
  invariant_exploited: 'The complementarity of two scoring granularities: a variant
    missed by segment-level scoring (because it spans only part of a multi-marker
    region) is captured by entity-level scoring (because it overlaps the entity body),
    and vice versa—so the union of both strategies is a superset of either alone,
    exploiting the structural non-overlap of their false-negative sets.

    '
  cost_paid: 'Requires two large independent cohorts (roughly doubling sample size),
    two scoring pipelines, and orthogonal experimental validation for every significant
    hit; pathway enrichment tests introduce multiple-testing burden and depend on
    completeness of the annotation database.

    '
  preconditions:
  - Variant calls must be available at sufficient density and resolution to define
    both segment-level and entity-level intervals
  - The two cohorts must be independently ascertained with comparable diagnostic criteria
    and genotyping quality
  - A curated functional annotation database (gene ontology, pathway databases) must
    exist for convergence testing
  - The variant detection platform must have adequate resolution for the variant class
    under study
  failure_modes:
  - If both scoring granularities share the same systematic false-negative mode (e.g.,
    a variant class below platform resolution), the union strategy provides no additional
    recovery
  - If the replication cohort has different ancestry composition or ascertainment
    bias, enrichment signals may not transfer
  - Pathway convergence may be absent if the true architecture involves many small-effect
    loci scattered across unrelated pathways, yielding no coherent network
  - Statistical enrichment alone does not establish causation; without functional
    assays, enriched pathways may reflect correlated but non-causal annotation artifacts
sources:
- id: PMC-2925224
  title: Autism genome-wide copy number variation reveals ubiquitin and neuronal genes
  url: https://doi.org/10.1038/nature07953
solves:
- P-autism-genome-wide-copy-number-variation-reveals-ubiquit
uses:
- dual_complementary_scoring_strategies
- independent_replication_cohort
- experimental_validation_channel
- pathway_convergence_enrichment_test
breaks_obstacle:
- single_method_cnv_detection_blindness
- candidate_gene_replication_crisis
- scattered_loci_without_convergent_mechanism
depends_on:
- id: PMC-2943511
  span: s:004
- id: PMC-261882
  span: s:004
- id: W2093353037
  span: s:004
combines_with:
- PMC-7334197
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 63.6
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-08
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A genome-wide CNV scan of 859 ASD cases and 1,409 controls in the ACC discovery cohort, plus 1,336 cases and 1,110 controls in the AGRE replication cohort, using Illumina HumanHap550 arrays and PennCNV, revealed that ASD susceptibility genes cluster into two distinct molecular pathways—the ubiquitin-proteasome system and neuronal cell-adhesion molecules [s:004] [s:009].
- **The Trick:** Apply two complementary CNV association strategies—segment-based scoring (consecutive SNPs with elevated copy-number frequency) and gene-based scoring (any CNV overlapping a gene body)—so that CNVs missed by one approach are caught by the other, then replicate in an independent cohort and validate experimentally by qPCR/MLPA [s:007] [s:008] [s:009].
- **Counterfactual:** Without the dual-method design, CNVs targeting different parts of the same gene (e.g., *NRXN1*, *CNTN4*, *ASTN2*, *NLGN1*) would have been missed by segment-based scoring alone, and the convergence on two coherent biological pathways would not have emerged [s:009].

## 1. What Was the Problem?
Autism spectrum disorders affect roughly 0.1–0.2% for autism and 0.6% for broader ASDs, yet the genetic architecture of susceptibility loci remained fragmented [s:002]. Linkage and candidate-gene association studies had implicated several chromosomal regions, but positive findings in one study frequently failed to replicate in others, leaving no consistent picture [s:003]. De novo CNVs disrupting specific genes were known to contribute to pathogenesis, but heritable CNVs—much more common in the population—had been far less studied as risk factors [s:003]. The core problem was therefore twofold: (1) identify which heritable CNVs are genuinely enriched in ASD cases versus controls at genome-wide scale, and (2) determine whether those CNVs converge on shared biological mechanisms rather than representing a scattered collection of unrelated hits [s:004] [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior candidate-gene studies suffered from a replication crisis: positive findings in one study often failed in another, and a consistent map of susceptibility loci was still lacking [s:003]. Even when large SNP-array studies like the Autism Genome Project identified regions such as 11p12–13 and *NRXN1*, other loci previously reported—*AUTS2*, *NLGN3*, *SHANK3*, and 16p11.2—did not replicate in this cohort, partly because some CNVs at those loci occurred at comparable frequencies in controls [s:006]. The bottleneck was not raw data volume but analytical strategy: a single CNV-scoring method (segment-based or gene-based) would miss CNVs that the other method captures, because different CNVs within the same gene target different sub-regions [s:009]. Without combining approaches and without a sufficiently large independent replication cohort, the field could not distinguish true ASD-associated CNVRs from noise or population-specific artifacts [s:007] [s:008].

## 3. What Solution Worked
The authors assembled a large two-cohort design: 859 ASD cases and 1,409 controls in the ACC discovery cohort, plus 1,336 ASD cases and 1,110 controls in the AGRE replication cohort [s:004]. They genotyped all subjects on Illumina HumanHap550 BeadChips and called CNVs with PennCNV, producing 78,490 CNV calls averaging 15.5 per individual [s:005] [s:013]. They then applied two complementary scoring approaches: a segment-based method scanning for consecutive SNPs with elevated CNV frequency in cases, and a gene-based method examining any CNV overlapping a gene body [s:007] [s:009]. This dual strategy identified CNVRs enriched in cases and replicated in the independent AGRE cohort, with experimental validation by qPCR and MLPA confirming every significant CNVR [s:008] [s:015]. The combined evidence converged on two gene networks: the ubiquitination system (*UBE3A*, *PARK2*, *RFWD2*, *FBXO40*) and neuronal cell-adhesion molecules (*NRXN1*, *CNTN4*, *ASTN2*, *NLGN1*) [s:009] [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Assemble large case-control cohorts** with strict diagnostic criteria (ADI/ADOS) and quality-controlled genotyping on Illumina HumanHap550 arrays, yielding 859 + 1,336 ASD cases and 1,409 + 1,110 controls [s:004] [s:013].
2. **Call CNVs with PennCNV**, a hidden Markov model integrating Log R Ratio, B Allele Frequency, SNP spacing, and population B-allele frequency, producing 78,490 calls at ~15.5 per individual [s:005] [s:013].
3. **Apply segment-based scoring** to detect CNVRs—consecutive SNP regions with higher CNV frequency in cases than controls—identifying four case-exclusive CNVRs and five significantly enriched CNVRs in the ACC cohort [s:007].
4. **Apply gene-based scoring** to catch CNVs affecting any part of a gene, recovering seven additional genes missed by the segment approach, including *ASTN2* and *NLGN1* [s:009].
5. **Replicate in the independent AGRE cohort**, confirming two case-exclusive CNVRs (*PARK2*, *RFWD2*) and over-representation of the five enriched CNVRs [s:008].
6. **Validate experimentally** by fluorescent probe-based qPCR and MLPA, confirming every significant CNV call with an independent assay [s:015].
7. **Map convergence onto pathways**: four ubiquitin-pathway genes (*UBE3A*, *PARK2*, *RFWD2*, *FBXO40*) were enriched (UniProt 'Ubl conjugation pathway', P = 3.3 × 10⁻³), and four neuron-development genes (*NRXN1*, *CNTN4*, *ASTN2*, *NLGN1*) were enriched (Gene Ontology 'neuron development', P = 9.5 × 10⁻³) [s:008] [s:009].

## 5. Concrete Walkthrough / Core Equation
The paper's key statistical test for CNV enrichment at each SNP is Fisher's exact test comparing CNV frequency in cases versus controls [s:013]. Below is a toy instantiation: suppose at a given SNP, 12 out of 100 cases carry a deletion and 3 out of 100 controls carry the same deletion. Fisher's exact test computes the probability of observing this or a more extreme table under the null hypothesis of no association. We verify the one-sided p-value using `scipy.stats.fisher_exact` and confirm it matches a hand-computed hypergeometric calculation. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
from math import comb, factorial

# Toy 2×2 table mirroring Fisher's exact test from [s:013]:
#   [cases_with_CNV, cases_without], [controls_with_CNV, controls_without]
a, b, c, d = 12, 88, 3, 97
N = a + b + c + d   # 200 total subjects
K = a + c            # 15 total CNV carriers
n = a + b            # 100 cases

# --- Odds ratio identity: OR = (a·d) / (b·c) ---
odds_ratio = (a * d) / (b * c)
assert abs(odds_ratio - (12 * 97) / (88 * 3)) < 1e-10, f"OR mismatch: {odds_ratio}"

# --- Hypergeometric PMF: P(X=k) = C(K,k)·C(N-K, n-k) / C(N,n) ---
# Guard: C(m, r) = 0 when r < 0 or r > m (combinatorial convention)
def safe_comb(m, r):
    if r < 0 or r > m:
        return 0
    return comb(m, r)

# Verify PMF sums to 1 over all valid k
k_lo = max(0, n + K - N)
k_hi = min(K, n)
pmf_sum = sum(
    safe_comb(K, k) * safe_comb(N - K, n - k) / comb(N, n)
    for k in range(k_lo, k_hi + 1)
)
assert abs(pmf_sum - 1.0) < 1e-10, f"PMF sum != 1: {pmf_sum}"

# --- One-sided p-value: P(X >= a) ---
p_manual = sum(
    safe_comb(K, k) * safe_comb(N - K, n - k) / comb(N, n)
    for k in range(a, k_hi + 1)
)
assert 0 < p_manual < 1, f"p-value out of range: {p_manual}"

# --- Monotonicity: more extreme table → smaller p-value ---
p_more_extreme = sum(
    safe_comb(K, k) * safe_comb(N - K, n - k) / comb(N, n)
    for k in range(a + 1, k_hi + 1)
)
assert p_more_extreme < p_manual, "More extreme table should yield smaller p-value"

# --- Cross-check with scipy if available, else skip ---
try:
    from scipy.stats import fisher_exact
    _, p_scipy = fisher_exact([[a, b], [c, d]], alternative='greater')
    assert abs(p_manual - p_scipy) < 1e-10, f"Manual vs scipy mismatch: {p_manual} vs {p_scipy}"
except ImportError:
    pass

print(f"Odds ratio: {odds_ratio:.4f}")
print(f"One-sided p-value P(X>={a}): {p_manual:.6f}")
print(f"P(X>={a+1}) for comparison: {p_more_extreme:.6f}")
print("All assertions passed.")
```

## 6. Verification & Where It Breaks
Every significant CNVR was experimentally validated using fluorescent probe-based qPCR assays (Roche Universal Probe Library) and/or MLPA, providing an independent confirmation channel beyond array-based calling [s:015]. The AGRE cohort served as a fully independent replication set with its own controls, and two of four case-exclusive CNVRs (*PARK2*, *RFWD2*) replicated there [s:008]. However, several previously reported loci—*AUTS2*, *NLGN3*, *SHANK3*, and 16p11.2—did not replicate, partly because CNV frequencies at 16p11.2 were comparable between cases and controls in this cohort [s:006]. The two-cohort design, strict quality-control thresholds (success rate, intensity SD, ancestry, wave artifacts, CNV call count), and experimental validation together guard against false positives, but the study's reliance on European-ancestry subjects and array-based CNV detection (which may miss small or complex structural variants) are acknowledged limitations [s:004] [s:013]. The authors explicitly call for functional and expression assays to confirm the biological effects of CNVs in the candidate genes, noting that statistical enrichment alone does not establish causation [s:012].
