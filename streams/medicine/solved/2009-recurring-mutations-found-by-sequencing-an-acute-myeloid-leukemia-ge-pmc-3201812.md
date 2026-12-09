---
schema_version: '2.1'
id: PMC-3201812
kind: solved_problem
title: Recurring Mutations Found by Sequencing an Acute Myeloid Leukemia Genome
year: 2009
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b00cbb06c4a86cf34cd8fa785b8e3c9ea7f9c1958caa6f67fc75d514f4b94e84
raw_observation:
  what_was_getting_in_the_way: Every existing AML detection tool — cytogenetics, array CGH, expression
    profiling, candidate-gene resequencing — could only find abnormalities someone already knew to look
    for, leaving thousands of unknown somatic mutations invisible [s:004] [s:005]. When the authors' group
    had previously sequenced one complete AML genome, the approach produced a 96% false-positive rate,
    meaning nearly every putative somatic variant turned out to be wrong upon validation [s:022].
  what_changed: The authors performed massively parallel sequencing at ~98% coverage of both a tumor genome
    and a matched normal skin genome from the same patient, then systematically subtracted inherited variants
    to isolate somatic mutations and binned them into four tiers by functional impact [s:002] [s:012]
    [s:013]. They validated candidates by Sanger sequencing and screened recurrent hits across 187 additional
    AML samples [s:018].
  what_moved: They discovered a previously unreported recurrent IDH1 R132 mutation in 16 of 188 AML genomes,
    reduced the false-positive rate from 96% to 47%, and estimated ~750 true somatic point mutations per
    AML genome [s:003] [s:022].
one_sentence_insight: Subtracting a matched normal genome from a tumor genome and filtering by functional
  tier converts thousands of somatic variants into a short, actionable list of recurrent pathogenesis-relevant
  mutations.
the_trick: Paired tumor-normal sequencing lets you subtract the ~3.4 million inherited SNVs that are present
  in every cell, leaving only the ~87,000 truly somatic candidates. A four-tier functional binning system
  (coding/splice-site → conserved/regulatory → nonrepetitive → remainder) then prioritizes which candidates
  to validate first. Finally, recurrence screening across a cohort acts as the ultimate pathogenicity
  filter, because the probability of two independent patients sharing an identical somatic point mutation
  by chance is on the order of 10⁻⁹.
counterfactual: Without the matched normal skin genome, the 3,377,680 inherited SNVs would have swamped
  the 86,769 candidate somatic SNVs, making it impossible to distinguish the ~12 pathogenesis-relevant
  mutations from the ~750 total somatic changes [s:012] [s:023]. Without recurrence screening, the ~750
  true somatic mutations per genome — most of which are benign passengers — would remain indistinguishable
  from the handful of true drivers.
enabling_conditions:
- Massively parallel sequencing achieving ~98% diploid genome coverage on both tumor and matched normal
  samples from the same patient
- A matched normal genome (skin biopsy from remission) to serve as the inherited-variant subtraction baseline
- A four-tier functional annotation pipeline (coding/splice/RNA-gene, conserved/regulatory, nonrepetitive,
  remainder) to prioritize validation
- Access to a sufficiently large AML cohort (187 additional samples) to test recurrence as a pathogenicity
  filter
- PCR and Sanger sequencing infrastructure for orthogonal validation of computationally identified candidates
problem_structure:
  objects: Whole-genome DNA sequences from a tumor sample and a matched normal sample from the same patient,
    plus a cohort of additional tumor samples for recurrence screening. Each genome is a ~3-billion-base-pair
    string of nucleotides containing a mixture of inherited variants, somatic mutations, and sequencing
    artifacts.
  unknown: The set of somatic point mutations and indels that are truly present in the tumor genome (not
    inherited, not artifacts) and that are causally relevant to AML pathogenesis — as opposed to the vast
    majority that are benign passengers.
  constraints: 'The tumor genome contains ~750 true somatic point mutations buried among ~3.4 million
    inherited SNVs and a large number of sequencing errors. Sequencing coverage is finite (~23× haploid),
    so low-frequency subclonal mutations may be missed. The signal-to-noise ratio is extremely low: only
    ~12 of ~87,000 candidate somatic SNVs are expected to be pathogenesis-relevant.'
  objective: Identify the small subset of somatic mutations that recur independently across patients,
    thereby distinguishing pathogenic drivers from benign passengers, and reduce the false-positive rate
    of somatic variant calling from 96% to a level where validated hits are actionable.
  regime: Single-patient deep-sequencing regime (~98% genome coverage) combined with a cohort-scale recurrence
    screening regime (188 patients). The per-position mutation probability is ~2.5×10⁻⁷, placing the problem
    in a regime where random recurrence is vanishingly rare (~10⁻⁹ per pair) and observed recurrence is
    almost certainly non-random.
  invariants: Inherited variants are present in both tumor and normal genomes and are invariant across
    the subtraction. Somatic mutations are present only in the tumor. Recurrence of an identical mutation
    at the exact same genomic position across independent patients is invariant to clonal expansion —
    it cannot arise by chance at any meaningful probability, making it a robust pathogenicity signal.
failed_attempts:
- approach: Cytogenetic karyotyping
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Cytogenetics could only reveal large chromosomal rearrangements visible under a microscope,
    making it blind to the thousands of point mutations and small indels that constitute the bulk of somatic
    variation in an AML genome [s:005].
  span: s:005
- approach: Array CGH and SNP arrays
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Array-based methods could detect subcytogenetic copy-number changes but found few recurrent
    acquired alterations in AML genomes, leaving point mutations entirely undetected [s:005].
  span: s:005
- approach: Gene-expression profiling
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Expression profiling could stratify patients into prognostic subgroups but could not
    identify the underlying DNA mutations causing the disease, creating a gap between clinical observation
    and molecular mechanism [s:005].
  span: s:005
- approach: Candidate-gene resequencing
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Candidate-gene resequencing was circular — it could only find mutations in genes someone
    had already thought to test, so truly novel driver mutations in unsuspected genes were structurally
    invisible [s:005].
  span: s:005
- approach: Prior whole-genome sequencing of a single AML genome (without matched normal subtraction and
    tiered filtering)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a matched normal genome to subtract inherited variants and without functional-tier
    filtering to prioritize candidates, the approach produced a 96% false-positive rate, meaning nearly
    every putative somatic variant called from the data turned out to be wrong upon validation [s:022].
  span: s:022
operator_interface:
  requires:
  - A paired observation from the same source under a "diseased" and a "baseline" condition, enabling
    direct subtraction of the shared (inherited/background) component
  - A functional annotation schema that can rank candidate differences into discrete tiers of likely impact
  - A sufficiently large independent cohort to test whether surviving candidates recur above chance
  produces:
  - A short, prioritized list of candidate drivers whose recurrence rate is statistically incompatible
    with random coincidence
  - A quantified false-positive rate for the candidate set, derived from the validation-to-candidate ratio
  conflicts_with:
  - No matched baseline is available, making inherited/background subtraction impossible
  - The cohort is too small for recurrence to serve as a meaningful pathogenicity filter (chance-collision
    probability is non-negligible)
  - The signal-to-noise ratio is so low that even tier-1 candidates are dominated by artifacts (as in
    the pre-matched-normal 96% false-positive regime)
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Subtract a matched baseline observation from a target observation to cancel the shared
    (inherited) component, then apply a multi-tier functional filter and a cross-sample recurrence test
    to isolate a small set of candidates whose co-occurrence probability is vanishingly small under a
    null model.

    '
  before_state: 'A target observation contaminated by a large, known-structure background component (inherited
    variants) that is identical in both target and baseline, plus a vast undifferentiated set of candidate
    differences of which only a tiny fraction are causally relevant.

    '
  obstacle: 'The background component (3,377,680 inherited SNVs) is ~39× larger than the candidate signal
    (86,769 somatic SNVs), and the candidate signal itself is ~96% false positives without matched subtraction;
    no prior-knowledge-constrained method can discover truly novel members of the signal set.

    '
  transformation: '(1) Paired subtraction: remove all positions where target and baseline agree, yielding
    a residual candidate set. (2) Four-tier functional binning: sort residuals by annotated functional
    impact into descending priority tiers. (3) Experimental validation of the top tier by an orthogonal
    assay. (4) Recurrence screening: genotype validated candidates across an independent cohort and retain
    only those whose cross-sample recurrence probability under a uniform-random null is < 10⁻⁸.

    '
  invariant_exploited: 'The inherited (germline) component is identical in tumor and matched normal by
    definition, so subtraction is exact (zero-variance cancellation, no 1/sin²θ inflation). The recurrence
    filter exploits the multiplicative independence of somatic mutation positions: the probability of
    two independent samples sharing a mutation at the same site is p² ≈ 6.25×10⁻¹⁴, making chance recurrence
    negligible.

    '
  cost_paid: 'Requires sequencing two full genomes per patient (2× cost), a matched baseline tissue that
    may be clinically difficult to obtain, and a large independent cohort (187+ samples) for the recurrence
    filter to achieve statistical power. Tier 3–4 candidates (~19,400) are discarded unvalidated, so the
    method sacrifices sensitivity to low-impact or rare mutations for specificity on high-impact ones.

    '
  preconditions:
  - A matched baseline sample from the same source is available and is free of the signal of interest
  - A functional annotation schema exists that can meaningfully rank candidate differences by likely impact
  - The null model for recurrence (uniform random mutation probability) is approximately correct given
    the estimated mutation rate and genome size
  - Sequencing depth is sufficient to call heterozygous variants at ~98% of sites in both target and baseline
  failure_modes:
  - No matched baseline exists, so the inherited background cannot be subtracted and the signal is irrecoverably
    swamped
  - The cohort is too small for the recurrence filter, so the chance-collision probability is non-negligible
    and false positives survive
  - The pathogenic mutation is unique to a single patient (not recurrent), so the recurrence filter discards
    a true positive
  - The functional annotation schema mis-ranks a pathogenic mutation into a low tier, causing it to be
    deprioritized below the validation cutoff
  - The baseline tissue is itself clonally contaminated with the signal (e.g., circulating tumor cells
    in blood), corrupting the subtraction step
sources:
- id: PMC-3201812
  title: Recurring Mutations Found by Sequencing an Acute Myeloid Leukemia Genome
  url: https://doi.org/10.1056/nejmoa0903840
solves:
- P-recurring-mutations-found-by-sequencing-an-acute-myeloid
uses:
- matched-paired-subtraction
- functional-tier-binning
- cross-sample-recurrence-filtering
breaks_obstacle:
- signal-swamped-by-inherited-background
- prior-knowledge-constrained-detection
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 996c2d852bcd
  domain_engineer:
    role: eng-14
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 63.22
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** AML classification and prognosis relied on cytogenetics, array CGH, gene-expression profiling, and candidate-gene resequencing, all of which could only detect *known* abnormalities; the genome contained thousands of unknown somatic mutations buried in noise, and prior whole-genome sequencing of one AML genome had a 96% false-positive rate for candidate mutations [s:005] [s:022].
- **What Changed:** The authors performed massively parallel DNA sequencing at ~98% coverage of both a primary AML-M1 tumor genome and a matched normal skin genome from the same patient, then systematically subtracted inherited variants to isolate somatic mutations, binned them into four tiers by functional impact, validated candidates by Sanger sequencing, and screened recurrent hits across 187 additional AML samples [s:002] [s:012] [s:013] [s:018].
- **What Moved:** They discovered a previously unreported recurrent mutation in *IDH1* (present in 15 of 187 additional AML genomes, strongly associated with normal cytogenetics) and a nongenic regulatory mutation on chromosome 10, reducing the false-positive rate from 96% to 47% and estimating ~750 somatic point mutations per AML genome [s:003] [s:022].
- **One-Sentence Insight:** Subtracting a matched normal genome from a tumor genome and then filtering by functional tier converts an undifferentiated mass of thousands of somatic variants into a short, actionable list of recurrent, pathogenesis-relevant mutations [s:012] [s:013] [s:023].
- **The Trick:** Paired tumor-normal sequencing plus a four-tier functional binning system (coding/splice-site → conserved/regulatory → nonrepetitive → remainder) combined with recurrence screening across a cohort, so that only mutations appearing in multiple independent patients survive as candidates [s:013] [s:024].
- **Counterfactual:** Without the matched normal skin genome, the 3,377,680 inherited SNVs would have swamped the 86,769 candidate somatic SNVs, making it impossible to distinguish the ~12 pathogenesis-relevant mutations from the ~750 total somatic changes [s:012] [s:023].

## 1. What Was the Problem?

Acute myeloid leukemia is a clonal hematopoietic disease caused by both inherited and acquired genetic alterations, but the tools available to find those alterations were fundamentally limited to detecting only what clinicians already knew to look for [s:004]. Cytogenetic karyotyping remained the most powerful predictor of outcome and was the standard clinical tool, but it could only reveal large chromosomal rearrangements visible under a microscope [s:005]. Array CGH and SNP arrays could detect subcytogenetic amplifications and deletions, yet studies suggested there were few recurrent acquired copy-number alterations in each AML genome [s:005]. Gene-expression profiling identified subgroups of patients with normal cytogenetics who had variable outcomes, but it could not explain *why* [s:005]. Candidate-gene resequencing had found recurrent mutations in genes like *FLT3* and *NPM1*, but this approach could only find mutations in genes someone had already thought to test [s:005]. The core problem was that the full complement of somatic mutations driving any given AML genome was essentially unknown, and no unbiased method existed to discover previously unsuspected mutations [s:004] [s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Every existing method was constrained by prior knowledge of what to look for. Cytogenetics could only see large structural changes visible at the chromosome level [s:005]. Array-based methods (CGH, SNP arrays) could detect copy-number changes but found few recurrent ones in AML genomes [s:005]. Expression profiling could stratify patients into prognostic groups but could not identify the underlying mutations causing the disease [s:005]. Candidate-gene resequencing was circular: you could only find mutations in genes you already suspected, so truly novel drivers would be invisible [s:005]. When the authors' group had previously sequenced one complete AML genome, the approach produced a 96% false-positive rate for candidate mutations, meaning nearly every putative somatic variant called from the data turned out to be wrong upon validation [s:022]. The bottleneck was not sequencing throughput but rather the inability to distinguish the small number of truly pathogenic somatic mutations from the enormous background of inherited variants and sequencing artifacts without a matched normal sample and rigorous tiered filtering [s:012] [s:022].

## 3. What Solution Worked

The authors sequenced both the tumor genome (bone marrow at presentation) and a matched normal genome (skin biopsy after remission) from the same AML-M1 patient using massively parallel sequencing on the Illumina Genome Analyzer II, achieving approximately 98% diploid coverage [s:002] [s:011]. They identified 3,872,936 SNVs in the tumor genome, subtracted the 3,377,680 (97.5%) that were also present in the skin genome (inherited variants), and were left with 86,769 potentially novel somatic SNVs [s:012]. They binned these into four tiers by functional consequence: tier 1 (coding exons, splice sites, RNA genes — 113 candidates), tier 2 (conserved or regulatory regions — 749 candidates), tier 3 (nonrepetitive genome — 3,188 candidates), and tier 4 (remainder — 16,206 candidates) [s:013]. They validated tier 1 candidates by PCR and Sanger sequencing, confirming 10 point mutations and 2 insertions (including the *NPM1* frameshift and a *CEP170* insertion) [s:013] [s:014]. They then screened all tier 1 mutations across 187 additional AML samples, discovering that *IDH1* R132 mutations — previously unreported in AML — were present in 16 of 188 samples and strongly associated with normal cytogenetics [s:018] [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Paired tumor-normal sequencing:** The authors generated 69.9 billion base pairs from the tumor sample (23.3× haploid coverage) and 63.9 billion base pairs from the normal skin sample (21.3× haploid coverage), confirming detection of both alleles at 98.5% of ~45,000 high-quality heterozygous SNPs in the tumor [s:011].
2. **Somatic variant subtraction:** Of 3,872,936 tumor SNVs, 3,377,680 (97.5%) were also found in the skin genome and classified as inherited; the remaining 86,769 were potentially somatic, of which 66,513 had been previously described [s:012].
3. **Four-tier functional binning:** The 20,256 remaining novel somatic SNVs were sorted into tiers by functional impact — tier 1 (113 coding/splice/RNA-gene mutations), tier 2 (749 conserved/regulatory), tier 3 (3,188 nonrepetitive), tier 4 (16,206 remainder) — creating a prioritized validation pipeline [s:013].
4. **Sanger validation of tier 1:** All 113 tier 1 candidates were PCR-amplified and Sanger-sequenced from both tumor and skin; the 101 low-confidence calls all failed validation, while 10 of 12 high-confidence point mutations were confirmed as somatic [s:013].
5. **Indel discovery:** A separate algorithm identified 142 potential somatic indels; after validation, only 2 survived — a 4-bp insertion in *NPM1* exon 12 (creating the known *NPMc* frameshift) and a 3-bp insertion in *CEP170* [s:014].
6. **Recurrence screening:** The 12 tier 1 mutations were genotyped in 187 additional AML samples; *IDH1* R132 mutations appeared in 16 of 188 samples (R132C in 8, R132H in 7, R132S in 1), a mutation never before reported in AML [s:018].
7. **Clinical association:** Of the 16 patients with *IDH1* R132 mutations, 13 had normal cytogenetic profiles (16% of 80 cytogenetically normal samples), and the mutation was detected only in patients with intermediate-risk cytogenetics (P<0.001) [s:021].
8. **Recurrence as the pathogenicity filter:** The authors argued that recurrence in independent patients — not clone dominance alone — was the best test of pathogenic relevance, since most high-frequency mutations were likely benign "passengers" carried along in the dominant clone [s:023] [s:024].

## 5. Concrete Walkthrough / Core Equation

The paper's key statistical insight is that the probability of two independent patients sharing an identical somatic point mutation at the exact same genomic position by random chance is vanishingly small, making recurrence a powerful filter for pathogenicity [s:025]. The authors estimate ~750 somatic point mutations per AML genome across ~3 billion base pairs, giving a per-position mutation probability of roughly 750 / 3×10⁹ ≈ 2.5×10⁻⁷. The probability that two patients share an identical mutation at the same position is then approximately (2.5×10⁻⁷)² ≈ 6.25×10⁻¹⁴ per position, and across 188 patients the pairwise probability scales accordingly — the authors report this as 1.1×10⁻⁹ [s:025]. We can verify this arithmetic with a deterministic calculation [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Exact parameters from [s:025]
n_mutations = 750
genome_size = 3e9
n_patients = 188

# Per-position probability that a given patient has a mutation at a given site
p = n_mutations / genome_size  # ~2.5e-7

# Probability that TWO specific patients share a mutation at the SAME position
p_pair_same_site = p * p

# Number of patient pairs
n_pairs = n_patients * (n_patients - 1) / 2  # = 17,578

# Probability that ANY pair of patients shares a mutation at ANY position
# = n_pairs * p^2  (the genome_size cancels: n_pairs * genome_size * p^2 = n_pairs * p^2)
expected_shared = n_pairs * p_pair_same_site

# The paper reports this as 1.1e-9; verify order of magnitude
assert expected_shared < 1e-8, f"Expected <1e-8, got {expected_shared:.2e}"
assert expected_shared > 1e-10, f"Expected >1e-10, got {expected_shared:.2e}"
print(f"Per-position probability p: {p:.2e}")
print(f"Patient pairs: {n_pairs:.0f}")
print(f"Expected shared identical mutations: {expected_shared:.2e}")
```

The calculation confirms that the chance of two AML patients independently acquiring the exact same somatic point mutation is on the order of 10⁻⁹, meaning any observed recurrence (like the chromosome 10 regulatory mutation found in two patients) is almost certainly not random [s:025].

## 6. Verification & Where It Breaks

The authors validated their findings through multiple independent layers. All 10 confirmed tier 1 point mutations were verified by PCR amplification from both tumor and skin DNA followed by Sanger sequencing, with the entire experiment replicated using amplified genomic DNA showing excellent concordance [s:016]. Variant allele frequencies of approximately 50% for most mutations confirmed heterozygosity and presence in nearly all tumor cells, consistent with clonal dominance [s:016] [s:020]. The *IDH1* R132 mutations were independently genotyped in 187 additional AML samples, providing external recurrence validation [s:018]. The false-positive rate dropped from 96% in the first sequenced AML genome to 47% for high-confidence tier 1 and 2 mutations, and the authors estimated approximately 750 true somatic point mutations per genome based on the ratio of tested-to-confirmed variants (61 of 116 confirmed, or 53%) [s:022]. However, the approach has clear limits: tier 3 and tier 4 mutations (3,188 and 16,206 candidates respectively) were not validated, and the authors explicitly caution that most mutations — even those at high frequency in the dominant clone — are likely benign "passengers" irrelevant to pathogenesis [s:013] [s:023]. The *IDH1* mutation's prognostic value was also limited: it did not have independent prognostic value for overall survival in multivariate analysis, though subgroup analysis suggested a possible adverse effect in patients with normal-karyotype AML and wild-type *NPM1* [s:021]. The study covered only a single patient's genome in depth, and the authors acknowledged that sequencing thousands of additional cancer genomes would be required to fully unravel AML's genetic complexity [s:026].
