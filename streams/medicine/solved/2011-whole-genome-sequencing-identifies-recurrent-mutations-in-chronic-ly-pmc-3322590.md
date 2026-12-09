---
schema_version: '2.1'
id: PMC-3322590
kind: solved_problem
title: Whole-genome sequencing identifies recurrent mutations in chronic lymphocytic leukaemia
year: 2011
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: a8a5064893b630d71e1818593568d78ce09fe9f01acd3b420cc7ba9cd5fdcd11
raw_observation:
  what_was_getting_in_the_way: CLL is the most frequent leukaemia in adults in Western countries, yet
    its molecular changes were poorly understood and the disease's heterogeneity with variable clinical
    presentation made it hard to pin down specific driver mutations [s:003].
  what_changed: The authors performed whole-genome sequencing of four CLL cases representative of different
    disease forms, combining whole-genome sequencing, exome sequencing, and long-insert paired-end libraries
    to detect variants in chromosomal structure [s:004].
  what_moved: They detected about 1,000 somatic mutations per tumour, identified 46 mutations changing
    protein-coding sequences of 45 genes, and validated four recurrently mutated genes (NOTCH1, XPO1,
    MYD88, KLHL6) across 363 patients [s:004], [s:003].
one_sentence_insight: Whole-genome sequencing of a handful of representative CLL cases, followed by targeted
  validation in a large cohort, can uncover recurrent driver mutations invisible to prior approaches.
the_trick: 'Use whole-genome sequencing on a small, representative set of cases to generate a candidate
  list of protein-altering mutations, then screen a large validation cohort (169 then 363 patients) with
  pooled sequencing to find which candidates recur at statistically meaningful frequencies. The key is
  the two-phase funnel: discovery is broad and unbiased (whole genome), validation is narrow and targeted
  (only expressed genes, pooled for cost efficiency).'
counterfactual: Without the whole-genome discovery step, the recurrent mutations in NOTCH1, XPO1, MYD88,
  and KLHL6 would not have been identified because none of these nucleotide substitutions had been previously
  linked to CLL [s:005]. Targeted approaches limited to known cancer genes would have missed these entirely.
enabling_conditions:
- Whole-genome sequencing with >99.7% concordance to genotyping data, ensuring reliable variant calls
  [s:004]
- Selection of four cases representative of both IGHV-unmutated and IGHV-mutated subtypes to capture disease
  heterogeneity [s:004]
- Filtering to 26 genes expressed at the RNA level in CLL cells to prioritize biologically plausible candidates
  [s:005]
- Pooled-sequencing strategy enabling cost-effective validation across 169 then 363 patients [s:005]
- Combination of whole-genome, exome, and long-insert paired-end libraries to detect both point mutations
  and structural variants [s:004]
problem_structure:
  objects: Somatic mutations (single-nucleotide substitutions and indels) in tumour genomes of CLL patients,
    mapped to protein-coding genes and classified by functional consequence (missense, frameshift, nonsense).
  unknown: Which recurrent somatic mutations act as driver mutations in CLL pathogenesis — i.e., which
    protein-altering mutations appear at frequencies significantly above background across the patient
    population.
  constraints: CLL is highly heterogeneous with two major molecular subtypes (IGHV-mutated vs IGHV-unmutated).
    Somatic mutation burden (~1,000 per tumour) is lower than in melanoma or lung carcinoma, so passenger
    mutations dominate and driver signal is sparse. Only mutations in expressed genes are biologically
    relevant.
  objective: Identify a short list of recurrently mutated genes whose mutations recur at statistically
    meaningful frequencies across a large CLL cohort, distinguishing drivers from the background of ~1,000
    random somatic mutations per tumour.
  regime: 'Discovery regime: very small sample (4 genomes) with maximal breadth (whole genome). Validation
    regime: large sample (169–363 patients) with maximal depth on a narrow candidate set. The mutation
    frequency of true drivers is low (2.9%–12%), requiring large cohorts for statistical power.'
  invariants: The IGHV mutational status defines two subtypes that persist across patients and influences
    which mutations recur (e.g., KLHL6 mutations cluster in IGHV-mutated patients, XPO1 mutations in IGHV-unmutated).
    The somatic hypermutation machinery in IGHV-mutated cases can inadvertently mutate non-IGHV genes
    like KLHL6.
failed_attempts:
- approach: Biological classification using surface markers (IGHV mutational status, cytogenetics, ZAP-70
    expression, CD38 expression) to identify CLL subgroups
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These markers were not fundamental agents in the leukaemic process and could not reveal
    the specific somatic mutations driving CLL pathogenesis, leaving the molecular underpinnings largely
    opaque [s:011].
  span: s:011
- approach: Targeted sequencing of known cancer genes (hypothesis-driven candidate approach)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: None of the 46 protein-coding mutations identified in the four sequenced genomes had
    been previously linked to CLL, meaning prior targeted approaches could not have found these drivers
    because they were not on anyone's candidate list [s:005].
  span: s:005
operator_interface:
  requires:
  - A heterogeneous system with an unknown number of causal components buried among many stochastic background
    events
  - A small, representative set of fully-characterized instances spanning the major subtypes of the system
  - A high-throughput unbiased assay capable of cataloguing all perturbations per instance (not just hypothesized
    ones)
  - A large secondary cohort amenable to targeted pooled screening of candidate components
  produces:
  - A ranked shortlist of recurrently perturbed components with statistically validated recurrence frequencies
    above background
  - Per-component mechanistic annotations (gain-of-function, loss-of-function, dominant-negative) confirmed
    by downstream functional assays
  conflicts_with:
  - Systems where causal drivers are structural or epigenetic rather than point-mutation-based, so that
    coding-sequence screening misses the dominant mechanism
  - Systems with extremely high background mutation burden where the signal-to-noise ratio for recurrence
    testing becomes prohibitive without prior mutational-signature deconvolution
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: deep-discovery-wide-validation-funnel
  abstract_form: 'Apply an unbiased, high-throughput perturbation catalogue to a small representative
    sample spanning all known subtypes, filter candidates by functional relevance, then test recurrence
    of each candidate in a large cohort to separate signal (recurrent drivers) from noise (stochastic
    passengers).

    '
  before_state: 'A heterogeneous system with multiple subtypes, each harboring many stochastic perturbations
    per instance; no component has been identified as causally recurrent across instances; prior hypotheses
    are incomplete or absent.

    '
  obstacle: 'The causal components are buried among a large number of instance-specific stochastic perturbations,
    and the system''s heterogeneity means no single instance or hypothesis-driven screen can reveal the
    full set of drivers.

    '
  transformation: '(1) Unbiased whole-system perturbation profiling on a small, subtype-representative
    discovery set yields a candidate list of all perturbations per instance. (2) Functional-relevance
    filtering (e.g., restrict to expressed components) reduces the candidate set. (3) Targeted pooled
    screening of the reduced candidate set in a large validation cohort identifies which candidates recur
    at frequencies significantly above the stochastic background, yielding a validated shortlist of causal
    components.

    '
  invariant_exploited: 'True causal drivers recur across independent instances at frequencies above the
    stochastic background rate, whereas passenger perturbations are instance-specific and do not recur;
    recurrence frequency is the invariant that separates signal from noise.

    '
  cost_paid: 'High-cost unbiased profiling of the discovery set (whole-system sequencing or equivalent);
    a large secondary cohort is required for statistical power in recurrence testing; the discovery set
    must be representative of all subtypes, risking missed drivers if a subtype is omitted.

    '
  preconditions:
  - The system's major subtypes are known or can be identified a priori to ensure representative sampling
  - A high-throughput assay exists that can catalogue perturbations without prior hypothesis about which
    components matter
  - The causal drivers are detectable as discrete, recurrent perturbations (not purely continuous or epigenetic
    effects invisible to the assay)
  - A sufficiently large validation cohort is accessible for targeted recurrence screening
  failure_modes:
  - If the discovery set is not representative of all subtypes, drivers specific to omitted subtypes are
    missed entirely
  - If causal drivers are structural, epigenetic, or non-coding rather than discrete point perturbations,
    the coding-focused filtering step discards them
  - If the background mutation rate is extremely high, the recurrence signal for low-frequency drivers
    falls below the statistical detection threshold
  - If the system is driven by combinatorial interactions of many low-frequency mutations rather than
    single recurrent drivers, the per-gene recurrence test has no power
sources:
- id: PMC-3322590
  title: Whole-genome sequencing identifies recurrent mutations in chronic lymphocytic leukaemia
  url: https://doi.org/10.1038/nature10113
solves:
- P-whole-genome-sequencing-identifies-recurrent-mutations-i
uses:
- localized-shotgun-sequencing-with-redundancy
breaks_obstacle:
- heterogeneous-disease-driver-obscurity
depends_on: []
combines_with:
- PMC-3776390
provenance:
  memory_snapshot_sha: b81a32d9cfb4
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 69.79
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** CLL is the most frequent leukaemia in adults in Western countries, yet the molecular changes leading to its pathogenesis were still poorly understood, and the disease's heterogeneity with variable clinical presentation and evolution made it hard to pin down specific driver mutations [s:003].
- **What Changed:** The authors performed whole-genome sequencing of four CLL cases representative of different disease forms (two IGHV-unmutated, two IGHV-mutated), combining whole-genome sequencing, exome sequencing, and long-insert paired-end libraries to detect variants in chromosomal structure [s:004].
- **What Moved:** They detected about 1,000 somatic mutations per tumour in non-repetitive regions, identified 46 mutations that changed protein-coding sequences of 45 genes, and then validated four recurrently mutated genes (NOTCH1, XPO1, MYD88, KLHL6) across 363 patients [s:004], [s:003].
- **One-Sentence Insight:** Whole-genome sequencing of a handful of CLL cases, followed by targeted validation in a large cohort, can uncover recurrent driver mutations that were invisible to prior approaches [s:003].
- **The Trick:** Use whole-genome sequencing on a small, representative set of cases to generate a candidate list of protein-altering mutations, then screen a large validation cohort (169 then 363 patients) with pooled sequencing to find which candidates recur at statistically meaningful frequencies [s:005].
- **Counterfactual:** Without the whole-genome discovery step, the recurrent mutations in NOTCH1, XPO1, MYD88, and KLHL6 would not have been identified because none of these nucleotide substitutions had been previously linked to CLL [s:005].

## 1. What Was the Problem?

Chronic lymphocytic leukaemia (CLL) is the most frequent leukaemia in adults in Western countries, but it is a heterogeneous disease with variable clinical presentation and evolution [s:003]. Two major molecular subtypes can be distinguished, characterized respectively by a high or low number of somatic hypermutations in the variable region of immunoglobulin genes (IGHV-mutated versus IGHV-unmutated) [s:003]. Despite this classification, the molecular changes leading to the pathogenesis of the disease were still poorly understood [s:003]. Current biological identification of different subgroups of CLL was based on markers such as IGHV mutational status, cytogenetics, ZAP-70 expression, or CD38 expression, which are not fundamental agents in the leukaemic process [s:011]. The authors sought to identify the specific somatic mutations driving CLL pathogenesis by performing whole-genome sequencing of four CLL cases [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The molecular changes leading to CLL pathogenesis were still poorly understood before this study [s:003]. None of the 46 protein-coding mutations identified in the four sequenced genomes had been previously linked to CLL, indicating that prior approaches had not systematically catalogued the somatic mutations in these cases [s:005]. Among the five indel mutations found, only one (in NOTCH1, p.P2515Rfs\*4) had been previously found in various lymphoid malignancies, including CLL [s:005]. The bottleneck was that CLL's heterogeneity and the lack of a systematic whole-genome approach meant that recurrent driver mutations specific to CLL had not been identified, leaving the disease's molecular underpinnings largely opaque [s:003].

## 3. What Solution Worked

The authors performed whole-genome sequencing of four CLL cases representative of different forms of the disease: two IGHV-unmutated cases (CLL1, CLL2) and two IGHV-mutated cases (CLL3, CLL4) [s:004]. They used a combination of whole-genome sequencing, exome sequencing, and long-insert paired-end libraries to detect variants in chromosomal structure, achieving more than 99.7% concordance between whole-genome sequencing calls and genotyping data [s:004]. They detected about 1,000 somatic mutations per tumour in non-repetitive regions and identified 46 mutations that changed protein-coding sequences of 45 genes [s:004], [s:005]. They then focused on the 26 genes expressed at the RNA level in CLL cells and used a pooled-sequencing strategy to validate candidates in an initial set of 169 CLL patients, ultimately identifying four recurrently mutated genes: NOTCH1, XPO1, MYD88, and KLHL6 [s:005], [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Whole-genome sequencing of four representative CLL cases** (two IGHV-unmutated, two IGHV-mutated) was performed using a combination of whole-genome sequencing, exome sequencing, and long-insert paired-end libraries, achieving >99.7% concordance with genotyping data [s:004].
2. **Somatic mutation calling** identified about 1,000 somatic mutations per tumour in non-repetitive regions, with 46 mutations changing protein-coding sequences of 45 genes and five somatic indels causing frameshifts [s:004], [s:005].
3. **Filtering to expressed genes:** The authors focused on 26 genes expressed at the RNA level in CLL cells, because mutations in expressed genes are more likely to have a biological effect than those in non-expressed genes [s:005].
4. **Pooled-sequencing validation in 169 patients** was used to determine whether any of these 45 genes was mutated in more than one CLL case, identifying NOTCH1, XPO1, MYD88, and KLHL6 as recurrently mutated [s:005], [s:003].
5. **NOTCH1 mechanism:** The recurrent CT dinucleotide deletion (p.P2515Rfs\*4) was found in 29 of 255 patients, with two additional mutations in the same region, making NOTCH1 mutated in 12% of CLL patients; these mutations generate a premature stop codon, resulting in a NOTCH1 protein lacking the C-terminal PEST domain, which causes accumulation of an active protein isoform [s:006].
6. **MYD88 mechanism:** A recurrent p.L265P mutation was identified in 9 of 310 CLL patients (2.9%); immunoprecipitation showed co-immunoprecipitation of large amounts of IRAK1 in MYD88-mutated cells, with higher phosphorylation of STAT3, IκBα, and NF-κB p65 subunit, and increased DNA-binding activity of NF-κB [s:007].
7. **XPO1 mechanism:** Four cases with mutations in the same codon (p.E571K and p.E571G) were identified; all four belonged to the IGHV-unmutated subtype and two also had the NOTCH1 p.P2515Rfs\*4 mutation, indicating possible synergic effects [s:008].
8. **KLHL6 mechanism:** Three patients carrying a total of six mutations clustered between residues 49 and 90 were identified; all three patients had CLL with mutated IGHV, suggesting KLHL6 is a target of somatic hypermutation in IGHV-mutated patients [s:009].

## 5. Concrete Walkthrough / Core Equation

The NOTCH1 p.P2515Rfs\*4 mutation is a heterozygous CT dinucleotide deletion that generates a premature stop codon, truncating the protein and removing the C-terminal PEST domain [s:006]. The PEST domain (rich in proline, glutamic acid, serine, and threonine) normally targets the protein for degradation; its removal results in accumulation of an active protein isoform [s:006]. We can model the steady-state protein level as a function of the degradation rate constant, which is proportional to the presence of the PEST domain. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Model: steady-state protein level = synthesis_rate / degradation_rate
# With PEST domain (wild-type): higher degradation rate
# Without PEST domain (mutant): lower degradation rate

synthesis_rate = 1.0  # arbitrary units

# Degradation rate constants (arbitrary but reflecting PEST-mediated turnover)
k_degradation_wt = 0.5    # wild-type NOTCH1 with PEST domain
k_degradation_mut = 0.05  # mutant NOTCH1 lacking PEST domain

# Steady-state protein levels
steady_state_wt = synthesis_rate / k_degradation_wt
steady_state_mut = synthesis_rate / k_degradation_mut

# Fold increase in mutant vs wild-type
fold_increase = steady_state_mut / steady_state_wt

# The mutant should accumulate to a much higher level
# fold_increase = k_degradation_wt / k_degradation_mut = 0.5 / 0.05 = 10
assert np.isclose(fold_increase, 10.0), f"Expected 10x, got {fold_increase}"
assert steady_state_mut > steady_state_wt, "Mutant should exceed wild-type"
print(f"Wild-type steady state: {steady_state_wt:.2f}")
print(f"Mutant steady state: {steady_state_mut:.2f}")
print(f"Fold increase: {fold_increase:.1f}x")
```

This toy model captures the key principle: removal of the PEST domain reduces the degradation rate, leading to accumulation of the active NOTCH1 isoform, as observed by Western blot in the paper [s:006]. [d:toy_check]

## 6. Verification & Where It Breaks

The study achieved more than 99.7% concordance between whole-genome sequencing calls and genotyping data, indicating that the coverage and parameters used were sufficient to detect most sequence variants in these samples [s:004]. The four recurrently mutated genes were validated in a large cohort of 363 patients, with NOTCH1 mutated in 12% of CLL patients (29 of 255 for the p.P2515Rfs\*4 mutation alone) [s:006], MYD88 p.L265P in 9 of 310 patients (2.9%) [s:007], XPO1 mutations in four cases [s:008], and KLHL6 mutations in three patients [s:009]. Functional verification included Western blot confirmation of NOTCH1 protein accumulation in mutated cases [s:006], co-immunoprecipitation of IRAK1 with MYD88 p.L265P [s:007], and gene expression analysis showing 542 differentially expressed genes in NOTCH1-mutated versus unmutated CLL cases (false discovery rate <0.05) [s:006]. The study's findings are limited to the four genes identified and the four genomes sequenced; additional studies will be necessary to translate these findings to the clinic [s:011]. The somatic mutation burden (~1,000 per tumour) was lower than in melanoma and lung carcinoma [s:004], suggesting that CLL may be less driven by point mutations and more by other mechanisms such as the large genomic alterations (13q14 deletion, 6q14–q22 deletion) also identified [s:010].
