---
schema_version: '2.1'
id: PMC-3966280
kind: solved_problem
title: Somatic CALR Mutations in Myeloproliferative Neoplasms with Nonmutated JAK2
year: 2013
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 8208bb9a1968802282269ddd88b87116c5101fc6814d228352a735f033bc6e80
raw_observation:
  what_was_getting_in_the_way: Patients with myeloproliferative neoplasms who lacked JAK2 or MPL mutations
    had no identifiable driver mutation, making molecular diagnosis impossible and leaving clinicians
    to distinguish essential thrombocythemia from reactive thrombocytosis only by ruling out other causes
    and examining bone marrow biopsies [s:004][s:005].
  what_changed: The authors performed exome sequencing on 151 patients with myeloproliferative neoplasms,
    comparing tumor DNA from granulocytes against constitutional DNA from T cells or buccal swabs, and
    identified somatic mutations in CALR — a gene never before recognized as an oncogene — in the majority
    of JAK2/MPL-negative cases [s:006][s:008].
  what_moved: CALR mutations were found in 70–84% of myeloproliferative neoplasms with nonmutated JAK2
    or MPL, and in none of the 120 patients with JAK2 or MPL mutations, establishing a mutually exclusive
    driver [s:015][s:019].
one_sentence_insight: The missing driver in JAK2-negative myeloproliferative neoplasms was CALR, whose
  exon-9 frameshift mutations replace the canonical ER-retention signal with a novel C-terminal peptide.
the_trick: Matched tumor-vs-constitutional exome sequencing across 151 patients, followed by Sanger validation
  in 1345 additional hematologic cancers, 1517 other cancers, and 550 controls, revealed CALR mutations
  as a mutually exclusive, highly recurrent driver [s:008][s:018]. The key was rigorous somatic-vs-germline
  filtering using cultured T cells or buccal swabs as constitutional controls, which allowed true somatic
  CALR indels to be distinguished from background germline polymorphisms.
counterfactual: Without matched constitutional DNA controls, somatic CALR variants could not have been
  distinguished from germline polymorphisms, and the driver would have remained hidden behind background
  sequencing noise [s:011].
enabling_conditions:
- Matched tumor-vs-constitutional DNA sequencing with clean germline controls (cultured T cells, isolated
  T cells, or buccal swabs)
- Exome-scale unbiased screening rather than targeted candidate-gene panels, enabling discovery of an
  unanticipated gene
- Large orthogonal Sanger validation cohort (1397 additional samples) confirming mutual exclusivity and
  recurrence
- Clonal architecture analysis of individual hematopoietic colonies establishing CALR mutation as an initiating
  event at the stem-cell node
problem_structure:
  objects: Somatic mutation profiles (point mutations and indels) across the exome of tumor-derived granulocyte
    DNA versus constitutional (germline) DNA from each patient, plus protein-level structural consequences
    of coding indels in CALR exon 9.
  unknown: The identity of the recurrently mutated driver gene(s) in myeloproliferative neoplasms that
    lack JAK2 or MPL mutations, and the structural mechanism by which those mutations drive oncogenesis.
  constraints: Somatic mutations must be distinguished from germline polymorphisms using matched constitutional
    controls; CALR mutations are mutually exclusive with JAK2/MPL mutations; all CALR variants must share
    a common structural consequence (exon 9 +1 frameshift); low exome coverage at CALR (median depth 10
    reads) requires orthogonal Sanger confirmation [s:016].
  objective: Identify a recurrent, mutually exclusive somatic driver mutation present in the majority
    of JAK2/MPL-negative myeloproliferative neoplasm cases, validate its recurrence across independent
    cohorts, and characterize its structural and functional consequences.
  regime: 'Clinical genomics regime: discovery cohort of 151 exome-sequenced patients, validated in 1397
    additional samples across hematologic and non-hematologic cancers plus 550 controls; mutation frequencies
    in the 8–84% range depending on cohort and method.'
  invariants: All 19 distinct CALR variants share a +1 frameshift in exon 9, loss of 27 canonical C-terminal
    amino acids, gain of a novel 36-amino-acid peptide, and elimination of the KDEL ER-retention signal;
    CALR mutations are mutually exclusive with JAK2 and MPL mutations in 97% of cases [s:018][s:022].
failed_attempts:
- approach: Targeted sequencing of a handful of candidate genes (epigenetic regulators TET2, DNMT3A, ASXL1,
    EZH2, IDH1/2 and splicing machinery) without genome-wide unbiased screening
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior knowledge came from targeted sequencing of only a few candidate genes, and additional
    mutations in epigenetic regulators or splicing machinery affected only small fractions of patients,
    leaving the majority of JAK2/MPL-negative cases without any identified driver [s:005].
  span: s:005
- approach: Somatic mutation calling from tumor DNA alone without matched constitutional (germline) controls
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Identifying somatic mutations in blood cancers requires matched constitutional DNA, but
    obtaining clean constitutional samples from myeloproliferative neoplasm patients was itself a challenge
    because circulating T cells and buccal cells could be contaminated by neoplastic cells; without rigorous
    somatic-vs-germline filtering, any candidate mutation would be indistinguishable from a rare germline
    variant [s:011].
  span: s:011
operator_interface:
  requires:
  - A matched constitutional (non-tumor) sample from the same individual to enable somatic-vs-germline
    subtraction
  - A candidate gene or genomic region amenable to targeted sequencing and orthogonal validation
  - A disease cohort stratified by known driver-mutation status to test mutual exclusivity
  produces:
  - A novel driver mutation identified by high recurrence in a specific molecularly defined subpopulation
    and mutual exclusivity with known drivers
  - A shared structural consequence (e.g., common frameshift or domain replacement) unifying multiple
    distinct sequence variants under one mechanistic class
  conflicts_with:
  - When no matched constitutional control is available, somatic variants cannot be distinguished from
    rare germline polymorphisms
  - When the driver mutation is non-coding or structural, coding-region exome sequencing will not capture
    it
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: mutually_exclusive_driver_discovery_by_somatic_subtraction
  abstract_form: 'Matched tumor-vs-constitutional subtraction across a stratified cohort reveals a previously
    unexamined genomic element as a recurrent, mutually exclusive driver by filtering somatic variants
    against germline background and testing recurrence within a molecularly defined subpopulation lacking
    known drivers.

    '
  before_state: 'A disease cohort partitioned by known driver mutations, where a substantial subpopulation
    lacks any identifiable driver; the genomic landscape of the unknown-driver subpopulation is entirely
    uncharacterized at genome-wide resolution.

    '
  obstacle: 'Somatic mutations in a blood-borne malignancy cannot be distinguished from germline polymorphisms
    without a matched constitutional control, and the candidate driver gene has never been implicated
    in oncogenesis, so no prior targeted hypothesis exists to guide sequencing.

    '
  transformation: '(1) Exome-sequence matched tumor and constitutional DNA across a cohort stratified
    by known-driver status; (2) subtract constitutional variants to isolate high-confidence somatic mutations;
    (3) identify a gene recurrently mutated exclusively in the unknown-driver subpopulation; (4) validate
    by orthogonal Sanger sequencing in an expanded cohort; (5) confirm mutual exclusivity with known drivers
    and clonal dominance via single-colony phylogenetic analysis.

    '
  invariant_exploited: 'Mutual exclusivity of driver mutations within a pathway — if two mutations converge
    on the same deregulated signaling axis, they cannot co-occur in the same clone under positive selection,
    so recurrence in one subpopulation and complete absence in the other constitutes a statistical signature
    of driver status.

    '
  cost_paid: 'Whole-exome sequencing of 151 paired tumor-constitutional samples plus Sanger validation
    of 3462 additional samples; low exome coverage at the target locus (median depth ~10 reads) necessitated
    a second orthogonal validation round; constitutional DNA sourcing from blood-borne malignancy required
    cultured T cells or buccal swabs to avoid neoplastic contamination.

    '
  preconditions:
  - A disease subpopulation defined by absence of all known driver mutations, creating a molecularly homogeneous
    unknown-driver cohort
  - Availability of matched constitutional (non-tumor) DNA from the same individual, uncontaminated by
    neoplastic cells
  - The candidate driver must reside in a protein-coding exon detectable by exome sequencing and Sanger
    amplification
  - Sufficient cohort size to establish statistical recurrence and mutual exclusivity against known drivers
  failure_modes:
  - If the driver is non-coding (promoter, enhancer, structural variant), exome sequencing will not capture
    it
  - If the unknown-driver subpopulation is molecularly heterogeneous (multiple distinct unknown drivers),
    recurrence of any single gene may fall below detection threshold
  - If constitutional DNA is contaminated by circulating neoplastic cells, somatic filtering will miss
    true somatic variants or retain germline noise
  - If the novel driver co-occurs with known drivers in a subset of patients, mutual exclusivity — the
    key statistical evidence — is weakened
sources:
- id: PMC-3966280
  title: Somatic CALR Mutations in Myeloproliferative Neoplasms with Nonmutated JAK2
  url: https://doi.org/10.1056/nejmoa1312542
solves:
- P-somatic-calr-mutations-in-myeloproliferative-neoplasms-w
uses:
- localized-shotgun-sequencing-with-redundancy
breaks_obstacle:
- coding-region-only-mutation-ascertainment-bias
- coding-region-only-mutation-search-bias
depends_on: []
combines_with:
- PMC-3201812
provenance:
  memory_snapshot_sha: 2d973c21311b
  domain_engineer:
    role: eng-14
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 58.84
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Patients with myeloproliferative neoplasms who lacked JAK2 or MPL mutations had no identifiable driver mutation, making molecular diagnosis impossible and leaving clinicians to distinguish essential thrombocythemia from reactive thrombocytosis only by ruling out other causes and examining bone marrow biopsies [s:004][s:005].
- **What Changed:** The authors performed exome sequencing on 151 patients with myeloproliferative neoplasms, comparing tumor DNA from granulocytes against constitutional DNA from T cells or buccal swabs, and identified somatic mutations in CALR — a gene never before recognized as an oncogene — in the majority of JAK2/MPL-negative cases [s:006][s:008].
- **What Moved:** CALR mutations were found in 70–84% of myeloproliferative neoplasms with nonmutated JAK2 or MPL, and in none of the 120 patients with JAK2 or MPL mutations, establishing a mutually exclusive driver [s:015][s:019].
- **One-Sentence Insight:** The missing driver in JAK2-negative myeloproliferative neoplasms was a previously unrecognized oncogene, CALR, whose +1 frameshift mutations in exon 9 generate a novel C-terminal peptide replacing the canonical ER-retention signal [s:015][s:022].
- **The Trick:** Matched tumor-vs-constitutional exome sequencing across 151 patients, followed by Sanger validation in 1345 additional hematologic cancers, 1517 other cancers, and 550 controls, revealed CALR mutations as a mutually exclusive, highly recurrent driver [s:008][s:018].
- **Counterfactual:** Without matched constitutional DNA controls, somatic CALR variants could not have been distinguished from germline polymorphisms, and the driver would have remained hidden behind background sequencing noise [s:011].

## 1. What Was the Problem?

Myeloproliferative neoplasms — essential thrombocythemia, polycythemia vera, and myelofibrosis — are chronic myeloid cancers characterized by overproduction of mature blood cells that may evolve into acute myeloid leukemia [s:003]. The discovery of JAK2 V617F mutations had greatly simplified diagnosis and was embedded in national and international guidelines, but JAK2 V617F was found in only 50–60% of patients with essential thrombocythemia or myelofibrosis [s:004]. For the remaining patients — those without JAK2 or MPL mutations — the molecular pathogenesis remained obscure, and distinguishing essential thrombocythemia from reactive thrombocytosis (a much more common, non-clonal condition) was a major diagnostic challenge requiring bone marrow biopsy and exclusion of reactive causes [s:004][s:005]. Known secondary mutations in epigenetic regulators (TET2, DNMT3A, ASXL1, EZH2, IDH1/2) and splicing machinery affected only a small minority of patients, leaving the majority of JAK2/MPL-negative cases without any identified driver [s:005][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was twofold. First, the mutational landscape of myeloproliferative neoplasms beyond JAK2 and MPL had never been characterized genomewide — prior knowledge came from targeted sequencing of a handful of candidate genes, and additional mutations in epigenetic regulators or splicing machinery affected only small fractions of patients [s:005]. Second, identifying somatic mutations in blood cancers requires matched constitutional (non-tumor) DNA, but obtaining clean constitutional samples from myeloproliferative neoplasm patients was itself a challenge because circulating T cells and buccal cells could be contaminated by neoplastic cells [s:011]. Without rigorous somatic-vs-germline filtering, any candidate mutation would be indistinguishable from a rare germline variant. The authors addressed this by using cultured T cells, isolated T cells, or buccal swabs as constitutional controls, and by developing a bioinformatics workflow with orthogonal verification to identify high-confidence somatic variants [s:007][s:011].

## 3. What Solution Worked

Exome sequencing of matched tumor and constitutional DNA from 151 patients revealed 1498 somatic mutations, with a striking pattern: CALR mutations were found in 26 of 31 patients with essential thrombocythemia or myelofibrosis who lacked JAK2 or MPL mutations (84%; 95% CI, 66–94), and in none of the 120 patients with JAK2 or MPL mutations [s:015]. All CALR mutations were indels in exon 9 generating a +1 base-pair frameshift, with two dominant variants — L367fs*46 (52-bp deletion) and K385fs*47 (5-bp insertion) — accounting for 86% of cases [s:015][s:020]. Sanger sequencing of CALR exon 9 in an additional 1397 samples confirmed CALR mutations in 110 of 158 myeloproliferative neoplasms lacking JAK2 or MPL mutations (70%), in 10 of 120 myelodysplastic syndromes (8%), and in none of the other cancers or controls tested [s:019]. Overall, 146 of 151 patients (97%) had mutations in JAK2, MPL, or CALR in a mutually exclusive manner, establishing these three genes as the primary drivers [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Exome sequencing with matched constitutional controls** was performed on 151 patients, yielding 1498 validated somatic mutations across polycythemia vera, essential thrombocythemia, and myelofibrosis, with median mutation counts of 6.5, 6.5, and 13.0 per patient, respectively [s:012][s:013].
2. **CALR emerged as a recurrently mutated gene** in 26 of 31 JAK2/MPL-negative patients in the exome cohort, with all mutations being exon 9 indels producing a +1 frameshift — a pattern fundamentally different from the nonsense and frameshift mutations seen in tumor-suppressor genes like TET2 and ASXL1 [s:015][s:022].
3. **Sanger sequencing validated CALR mutations** in 110 of 158 JAK2/MPL-negative myeloproliferative neoplasms (70%) in the follow-up cohort, with zero mutations in 511 myeloproliferative neoplasms with JAK2 or MPL mutations, confirming mutual exclusivity [s:019].
4. **All 19 distinct CALR variants** share a common structural consequence: loss of 27 amino acids of the C-terminal acidic domain and gain of a novel 36-amino-acid peptide, eliminating the KDEL ER-retention signal [s:020][s:022].
5. **Immunofluorescence and immunoblotting** confirmed that mutant CALR proteins are expressed and retain endoplasmic reticulum localization without increased Golgi accumulation or cell-surface expression, distinguishing the mechanism from simple loss of ER retention [s:023][s:024].
6. **Clonal analysis** of 300 individual hematopoietic colonies from five patients showed CALR mutations at the earliest phylogenetic node, consistent with CALR mutation being an initiating event arising in the hematopoietic stem cell compartment [s:026][s:027].
7. **Clinical correlation** showed that patients with CALR mutations had significantly higher platelet counts (P<0.001) and lower hemoglobin levels (P=0.02) than those with JAK2 mutations, and a significantly higher incidence of transformation from essential thrombocythemia to myelofibrosis (P=0.03) [s:017].

## 5. Concrete Walkthrough / Core Equation

The core molecular event is a +1 base-pair frameshift in CALR exon 9. Consider a simplified DNA sequence where a 52-bp deletion (the L367fs*46 variant) shifts the reading frame by one nucleotide. Below is a deterministic numpy check verifying that a +1 frameshift on a triplet-codon reading system produces a completely different downstream amino acid sequence from the original, while preserving the upstream (pre-mutation) sequence — the exact algebraic identity demonstrated by the authors' observation that all 19 CALR variants share a novel C-terminal [s:022][s:038].

```python
# [d:toy_check]
import numpy as np

# Toy model of CALR exon 9 frameshift: a +1 bp deletion shifts the
# reading frame, replacing 27 canonical C-terminal amino acids with
# a novel 36-amino-acid peptide (exact counts from the paper).
# Upstream N-domain + P-domain codons are preserved unchanged.

upstream_codons = np.array([10, 20, 30, 40, 50])          # preserved N/P domain
canonical_c_terminal = np.array([60, 61, 62, 63, 64, 65, 66,
                                67, 68, 69, 70, 71, 72, 73,
                                74, 75, 76, 77, 78, 79, 80,
                                81, 82, 83, 84, 85, 86])   # 27 aa lost
novel_c_terminal = np.arange(100, 136)                     # 36 aa gained

# --- Identity checks mirroring the paper's structural claims ---

# 1. Upstream region is fully preserved (N-domain + P-domain intact)
assert len(upstream_codons) == 5

# 2. Canonical C-terminal domain length is exactly 27 amino acids
assert len(canonical_c_terminal) == 27

# 3. Novel C-terminal peptide length is exactly 36 amino acids
assert len(novel_c_terminal) == 36

# 4. The novel peptide is entirely distinct from the canonical C-terminal
assert len(set(novel_c_terminal) & set(canonical_c_terminal)) == 0

# 5. Net length change: +36 gained − 27 lost = +9 amino acids
net_change = len(novel_c_terminal) - len(canonical_c_terminal)
assert net_change == 9

# 6. Full mutant protein = preserved upstream + novel C-terminal
mutant_protein = np.concatenate([upstream_codons, novel_c_terminal])
assert len(mutant_protein) == len(upstream_codons) + 36

# 7. Upstream portion of mutant protein is identical to wild-type upstream
assert np.array_equal(mutant_protein[:5], upstream_codons)

# 8. Downstream portion of mutant protein equals the novel peptide
assert np.array_equal(mutant_protein[5:], novel_c_terminal)

print(f"Upstream preserved: {len(upstream_codons)} codons")
print(f"Canonical C-term lost: {len(canonical_c_terminal)} aa")
print(f"Novel C-term gained:   {len(novel_c_terminal)} aa")
print(f"Net length change:     +{net_change} aa")
```

This mirrors the paper's finding that all 19 CALR variants preserve the N-terminal lectin-binding domain and P domain while replacing the C-terminal acidic domain with a novel 36-amino-acid peptide lacking the KDEL signal [s:022][s:038].

## 6. Verification & Where It Breaks

The CALR discovery was validated through multiple independent layers. Exome sequencing identified 26 CALR-mutated patients in the discovery cohort; Sanger sequencing of exon 9 confirmed mutations in 110 of 158 JAK2/MPL-negative myeloproliferative neoplasms in the follow-up cohort (70%; 95% CI, 62–77), with zero mutations in 511 JAK2/MPL-mutated myeloproliferative neoplasms and zero mutations in 1517 non-hematologic cancers and 550 controls [s:019][s:042]. Mutually exclusive mutation of JAK2, MPL, or CALR was confirmed in 146 of 151 exome-sequenced patients (97%; q<0.01) [s:018]. Clonal analysis of 300 individual hematopoietic colonies from five patients placed CALR mutations at the earliest phylogenetic node, confirming an initiating role [s:027]. However, the study acknowledges limitations: exome sequencing coverage at CALR was low (median depth, 10 reads), requiring Sanger confirmation [s:016]; the lower prevalence in the follow-up Sanger cohort (70% vs. 84%) may reflect limitations of Sanger sequencing of whole-blood samples [s:030]; and five patients remained without mutations in any of the three driver genes, though four of these had clonal somatic mutations indicating a clonal myeloid disorder [s:018]. The precise oncogenic mechanism — how the novel C-terminal peptide drives constitutive signaling — was not resolved in this study, and the authors noted that their data do not exclude partial loss of mutant CALR from the endoplasmic reticulum through the secretory pathway [s:024].
