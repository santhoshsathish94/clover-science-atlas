---
schema_version: '2.1'
id: PMC-3545649
kind: solved_problem
title: Prognostic Relevance of Integrated Genetic Profiling in Acute Myeloid Leukemia
year: 2012
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4b753dc04d0408ce2b66d87987d20355f8833040622049e4dde95d4f8383b97c
raw_observation:
  what_was_getting_in_the_way: Cytogenetic classification alone left 63% of patients stuck in a single
    "intermediate-risk" bucket whose 3-year overall survival was only 36%, with enormous internal heterogeneity
    hiding inside that category [s:006][s:022].
  what_changed: The authors performed integrated mutational analysis of 18 genes in 398 patients from
    the ECOG E1900 phase 3 trial, identifying somatic alterations in 97.3% of patients, then mapped co-occurrence
    and mutual exclusivity patterns and cross-tabulated them against cytogenetic risk groups and treatment
    arms [s:003][s:012][s:013].
  what_moved: Integrating mutational and cytogenetic analyses reduced the proportion of patients classified
    as intermediate risk from 63% down to 35%, creating a favorable mutational subgroup with 85% 3-year
    overall survival and an unfavorable subgroup with 13% — and revealed that high-dose daunorubicin significantly
    improved survival only in patients with DNMT3A or NPM1 mutations or MLL translocations (P = 0.001),
    not in wild-type patients (P = 0.67) [s:022][s:021].
one_sentence_insight: Layering comprehensive mutational data on top of cytogenetic classification carves
  the undifferentiated intermediate-risk majority into genetically defined subgroups with dramatically
  divergent outcomes and therapy-specific benefit.
the_trick: Use the clinical trial's randomized treatment assignment as a natural experiment to discover
  which mutational subgroups benefit from dose-intensified chemotherapy, turning prognostic markers into
  predictive biomarkers. The key mechanism is that co-occurrence patterns among mutations (e.g., NPM1
  + IDH1/IDH2) carry prognostic information that single-gene analysis misses, and the randomized dose
  comparison reveals which genetic subgroups actually respond to treatment intensification rather than
  merely having different baseline outcomes.
counterfactual: Without integrated mutational profiling, 63% of patients would remain in a single intermediate-risk
  category with a 36% 3-year survival rate, and clinicians would have no genetic basis to select which
  patients benefit from high-dose versus standard-dose daunorubicin induction [s:022][s:021].
enabling_conditions:
- Large homogeneous prospective trial cohort (ECOG E1900, n=398) with uniform treatment assignment enabling
  clean mutational-prognostic and mutational-predictive analysis
- Comprehensive sequencing of 18 genes covering entire coding regions for 10 genes and hotspot regions
  for 8, achieving somatic alteration detection in 97.3% of patients
- Availability of an independent validation cohort (n=104) from the same trial to confirm reproducibility
  of the integrated prognostic schema
- Randomized treatment arms (standard vs. high-dose daunorubicin) providing a natural experiment for discovering
  predictive biomarkers among mutational subgroups
problem_structure:
  objects: A set of 398 AML patients, each described by a binary mutation profile across 18 genes (FLT3-ITD,
    NPM1, IDH1, IDH2, CEBPA, TET2, ASXL1, PHF6, MLL-PTD, DNMT3A, WT1, TP53, EZH2, RUNX1, PTEN, HRAS, KRAS,
    NRAS, KIT) plus a cytogenetic risk class (favorable, intermediate, adverse) and a randomized treatment
    arm (standard vs. high-dose daunorubicin).
  unknown: A mapping from each patient's combined mutational-cytogenetic profile to a three-tier risk
    classification (favorable, intermediate, adverse) that predicts overall survival independently of
    age, white-cell count, induction dose, and transplantation status, and a predictive mapping identifying
    which mutational subgroups benefit from dose intensification.
  constraints: Mutations co-occur and are mutually exclusive in non-random patterns (e.g., IDH1/IDH2 co-occur
    with NPM1; DNMT3A mutations and MLL translocations are mutually exclusive), so single-gene prognostic
    effects are confounded by these dependencies. The favorable effect of NPM1 mutations is conditional
    on co-occurring IDH1 or IDH2 mutations, making marginal single-gene analysis insufficient. Treatment
    assignment is randomized, but post-remission therapy is not, so predictive biomarker discovery is
    limited to induction-dose effects.
  objective: Partition the patient population into risk tiers that maximize separation in 3-year overall
    survival, validated independently of treatment-related death and complete remission status, and identify
    mutational subgroups where the treatment effect of high-dose daunorubicin differs significantly from
    standard dose.
  regime: Moderate-sample clinical trial regime (n=398 primary, n=104 validation) with 18-gene mutational
    panel; sufficient power for multivariate survival analysis but insufficient to resolve all residual
    heterogeneity (35% remain intermediate-risk after integration).
  invariants: The prognostic schema's predictive value is invariant to post-remission therapy type (autologous
    transplant, allogeneic transplant, or consolidation chemotherapy alone) and to treatment-related death
    and lack of complete remission [s:018][s:019]. Mutation co-occurrence and mutual exclusivity patterns
    are stable across the primary and validation cohorts.
failed_attempts:
- approach: Cytogenetic risk stratification alone (favorable, intermediate, adverse based on karyotypic
    abnormalities)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Cytogenetic classification left 63% of patients in a single intermediate-risk bucket
    with a 3-year overall survival of only 36%, and there was considerable heterogeneity in outcome within
    each cytogenetic risk group, meaning the classification could not distinguish patients with fundamentally
    different prognoses who shared the same karyotype [s:006][s:022].
  span: s:006
- approach: Single-gene mutational analysis of FLT3, NPM1, and CEBPA for patients without karyotypic abnormalities
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: While FLT3, NPM1, and CEBPA mutations improved risk stratification for patients without
    karyotypic abnormalities, a substantial percentage of patients still lacked a specific abnormality
    of prognostic significance, and the favorable effect of NPM1 mutations was found to be conditional
    on co-occurring IDH1 or IDH2 mutations, making single-gene analysis insufficient [s:006][s:004][s:016].
  span: s:006
- approach: Retrospective identification of novel mutations (TET2, ASXL1, IDH1/IDH2, DNMT3A, PHF6) as
    potentially prognostic markers
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These retrospective observations had not been tested in a large, homogeneously treated
    cohort with detailed clinical and mutational annotation, leaving open whether they carried genuine
    prognostic significance or were confounded by heterogeneous treatment and patient populations [s:007].
  span: s:007
operator_interface:
  requires:
  - A large existing cohort with a single dominant undifferentiated risk stratum hiding internal heterogeneity
  - A second independent measurement axis (molecular, genomic, or otherwise) available for nearly all
    cohort members
  - A randomized treatment assignment or comparable natural experiment enabling predictive biomarker discovery
  - Known co-occurrence and mutual-exclusivity structure among markers on the second axis
  produces:
  - A refined multi-tier risk stratification with dramatically divergent survival probabilities per tier
  - A set of predictive biomarkers identifying which subgroups benefit from specific interventions
  - A hierarchical decision-tree scoring function mapping marker profiles to risk tiers
  conflicts_with:
  - When the second measurement axis covers too few subjects to achieve statistical power for subgroup
    discovery
  - When marker co-occurrence patterns are purely random and carry no prognostic signal
  - When treatment assignment is not randomized, confounding predictive biomarker discovery
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Two-level hierarchy: coarse cytogenetic partition (3 tiers) is refined
    by a finer molecular partition (mutation co-occurrence patterns), yielding a combined multi-tier stratification
    that resolves the coarse partition''s largest undifferentiated stratum into sub-strata with divergent
    outcomes.

    '
  abstract_form: 'Layer a second, higher-resolution measurement axis onto a coarse partition of a heterogeneous
    population, using known co-occurrence and exclusivity structure among markers on the new axis to recursively
    subdivide the largest undifferentiated stratum into subgroups with dramatically divergent outcomes,
    then exploit randomized treatment assignment to discover which subgroups benefit from specific interventions.

    '
  before_state: 'A population partitioned into a small number of coarse categories by a single measurement
    axis, where the largest category contains a majority of subjects with enormous internal heterogeneity
    in outcome and no basis for further differentiation.

    '
  obstacle: 'The coarse partition''s largest stratum is undifferentiated — a single measurement axis lacks
    the resolution to separate subjects with radically different outcomes, leaving the majority of the
    population in a prognostic black box with no actionable differentiation.

    '
  transformation: '(1) Measure a second, independent axis on all subjects. (2) Map co-occurrence and mutual-exclusivity
    structure among markers on the new axis. (3) Cross-tabulate the new axis against the coarse partition
    to identify sub-strata within the undifferentiated majority. (4) Build a hierarchical decision tree
    combining both axes into a refined multi-tier classification. (5) Use randomized treatment assignment
    as a natural experiment to test which sub-strata show differential treatment benefit, converting prognostic
    markers into predictive biomarkers.

    '
  invariant_exploited: 'The co-occurrence and mutual-exclusivity structure among markers on the second
    axis is non-random and carries prognostic information orthogonal to the first axis; the randomized
    treatment assignment provides an unbiased natural experiment for detecting treatment-by-subgroup interactions.

    '
  cost_paid: 'Comprehensive multi-gene sequencing cost across the full cohort; residual heterogeneity
    remains — 35% of subjects still fall into an intermediate tier after integration, indicating the current
    measurement axis does not fully resolve the population; requires timely and affordable molecular profiling
    infrastructure.

    '
  preconditions:
  - A large cohort with a single dominant undifferentiated stratum in the coarse partition
  - A second measurement axis with near-complete coverage of the cohort
  - Non-random co-occurrence structure among markers on the second axis
  - Randomized treatment assignment or comparable natural experiment for predictive biomarker discovery
  - Sufficient statistical power to detect subgroup-level survival differences
  failure_modes:
  - The second measurement axis has insufficient coverage or resolution, leaving the undifferentiated
    stratum largely unresolved
  - Marker co-occurrence patterns are random and carry no prognostic signal, yielding spurious sub-strata
  - Treatment assignment is confounded, making predictive biomarker discovery unreliable
  - The second axis resolves some heterogeneity but introduces new undifferentiated sub-strata that require
    yet another measurement axis
  - Overfitting of the hierarchical decision tree to the training cohort without independent validation
sources:
- id: PMC-3545649
  title: Prognostic Relevance of Integrated Genetic Profiling in Acute Myeloid Leukemia
  url: https://doi.org/10.1056/nejmoa1112304
solves:
- P-prognostic-relevance-of-integrated-genetic-profiling-in-
uses:
- hierarchical-subgroup-refinement
- randomized-assignment-as-natural-experiment
breaks_obstacle:
- undifferentiated-intermediate-bucket
- prognostic-to-predictive-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0092e4045e2e
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 62.65
  clarity_editor:
    role: eng-08
    exec_on: eng-14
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

- **What Was Getting In The Way:** Cytogenetic classification alone left 63% of patients stuck in a single "intermediate-risk" bucket whose 3-year overall survival was only 36%, with enormous internal heterogeneity — a substantial percentage of patients lacked a specific abnormality of prognostic significance, and there was considerable heterogeneity in outcome for individual patients within each risk group [s:006][s:022].
- **What Changed:** The authors performed integrated mutational analysis of 18 genes in 398 patients from the ECOG E1900 phase 3 trial, identifying somatic alterations in 97.3% of patients, then mapped co-occurrence and mutual exclusivity patterns among mutations and cross-tabulated them against cytogenetic risk groups and treatment arms [s:003][s:012][s:013].
- **What Moved:** Integrating mutational and cytogenetic analyses reduced the proportion of patients classified as intermediate risk from 63% down to 35%, creating a favorable mutational subgroup with 85% 3-year overall survival and an unfavorable subgroup with 13% — and revealed that high-dose daunorubicin significantly improved survival only in patients with DNMT3A or NPM1 mutations or MLL translocations (P = 0.001), not in wild-type patients (P = 0.67) [s:022][s:021].
- **One-Sentence Insight:** Layering comprehensive mutational data on top of cytogenetic classification carves the undifferentiated intermediate-risk majority into genetically defined subgroups with dramatically divergent outcomes and therapy-specific benefit [s:018][s:022].
- **The Trick:** Use the clinical trial's randomized treatment assignment as a natural experiment to discover which mutational subgroups benefit from dose-intensified chemotherapy, turning prognostic markers into predictive biomarkers [s:020][s:021].
- **Counterfactual:** Without integrated mutational profiling, 63% of patients would remain in a single intermediate-risk category with a 36% 3-year survival rate, and clinicians would have no genetic basis to select which patients benefit from high-dose versus standard-dose daunorubicin induction [s:022][s:021].

## 1. What Was the Problem?

Acute myeloid leukemia is a heterogeneous disease with respect to presentation and clinical outcome, and while cytogenetic risk stratification had been widely adopted — dividing patients into three groups with significant differences in overall survival — a substantial percentage of patients lacked a specific abnormality of prognostic significance [s:002][s:006]. On the basis of cytogenetic classification alone, 63% of patients in the ECOG E1900 cohort fell into the intermediate-risk category, with a 3-year overall survival rate of only 36%, while 19% were favorable-risk (58% survival) and 18% were unfavorable-risk (11% survival) [s:022]. Recent studies had identified novel recurrent somatic mutations in genes including TET2, ASXL1, IDH1/IDH2, DNMT3A, and PHF6, and retrospective analyses suggested some might carry prognostic significance, but these findings had not been validated in large, homogeneously treated clinical trial cohorts [s:007]. The question of whether mutational profiling of a larger set of genes — including these novel disease alleles — could improve prognostication beyond cytogenetics alone had never been investigated in a clinical trial cohort [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior risk stratification relied almost entirely on cytogenetic abnormalities, which left the majority of patients — 63% in this cohort — in a single intermediate-risk bucket with wildly different outcomes hidden inside [s:022]. Although FLT3, NPM1, and CEBPA mutational analysis had been shown to improve risk stratification for patients without karyotypic abnormalities, a substantial percentage of patients still lacked a specific abnormality of prognostic significance, and there was considerable heterogeneity in outcome within each cytogenetic risk group [s:006]. Retrospective studies had flagged mutations in TET2, ASXL1, IDH1/IDH2, DNMT3A, and PHF6 as potentially prognostic, but these observations had not been tested in a large, homogeneously treated cohort with detailed clinical and mutational annotation [s:007]. Critically, no one had asked whether mutational profiling of a broader gene panel could improve prognostication in a prospective clinical trial setting, nor whether specific mutations could predict which patients would benefit from dose-intensified induction chemotherapy [s:007][s:008].

## 3. What Solution Worked

The authors performed mutational analysis of 18 genes — sequencing entire coding regions of TET2, ASXL1, DNMT3A, CEBPA, PHF6, WT1, TP53, EZH2, RUNX1, and PTEN, and hotspot regions of FLT3, NPM1, HRAS, KRAS, NRAS, KIT, IDH1, and IDH2 — in 398 patients from the ECOG E1900 phase 3 trial, with validation in an independent cohort of 104 patients [s:003][s:010]. They identified at least one somatic alteration in 97.3% of patients and mapped co-occurrence and mutual exclusivity patterns, finding significant co-occurrence of IDH1/IDH2 mutations with NPM1 mutations and of DNMT3A mutations with NPM1, FLT3, and IDH1 alleles (P < 0.001 for all comparisons) [s:004][s:013]. Univariate and multivariate analyses revealed that FLT3-ITD, MLL-PTD, ASXL1, and PHF6 mutations were associated with reduced overall survival, while CEBPA and IDH2 mutations were associated with improved survival, and the favorable effect of NPM1 mutations was restricted to patients with co-occurring NPM1 and IDH1 or IDH2 mutations [s:004][s:014][s:016]. By integrating mutational data with cytogenetic classification, they created a three-tier prognostic schema — favorable (3-year OS, 64%), intermediate (3-year OS, 42%), and adverse (3-year OS, 12%) — that predicted outcome independently of age, white-cell count, induction dose, and transplantation status (adjusted P < 0.001) [s:018]. Crucially, they discovered that high-dose daunorubicin improved survival among patients with DNMT3A or NPM1 mutations or MLL translocations (P = 0.001) but not among patients with wild-type DNMT3A, NPM1, and no MLL translocations (P = 0.67) [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Sequenced 18 genes comprehensively** in diagnostic samples from 398 patients in the ECOG E1900 trial, covering entire coding regions for 10 genes and hotspot regions for 8 genes, and identified at least one somatic alteration in 97.3% of patients [s:010][s:012].
2. **Mapped mutation co-occurrence and mutual exclusivity** using Fisher's exact test, finding that IDH1/IDH2 mutations co-occurred with NPM1 mutations and were mutually exclusive with TET2 and WT1 mutations, while DNMT3A mutations and MLL translocations were mutually exclusive (P < 0.01) [s:011][s:013].
3. **Ran univariate survival analysis** confirming FLT3-ITD (P = 0.001) and MLL-PTD (P = 0.009) as adverse, CEBPA (P = 0.05) and IDH2 R140Q (P = 0.009) as favorable, and identifying PHF6 (P = 0.006) and ASXL1 (P = 0.05) as newly adverse markers [s:014].
4. **Stratified intermediate-risk patients by FLT3-ITD status:** In FLT3-ITD wild-type patients, those with IDH1/IDH2 + NPM1 mutations had 89% 3-year OS versus 31% for NPM1-mutant without IDH mutations (P < 0.001); those with TET2, ASXL1, PHF6, or MLL-PTD mutations had only 6.3% 3-year OS [s:016].
5. **Built a three-tier integrated prognostic schema** combining mutational and cytogenetic data: favorable (3-year OS, 64%), intermediate (3-year OS, 42%, median survival 25.4 months), and adverse (3-year OS, 12%, median survival 10.1 months), validated in an independent 104-patient cohort (adjusted P < 0.001) [s:018][s:019].
6. **Exploited the randomized treatment assignment** to discover that DNMT3A mutational status predicted benefit from high-dose daunorubicin (P = 0.02 across groups), and that combining DNMT3A, NPM1, and MLL translocation status identified a subgroup where dose intensification markedly improved survival (P = 0.001) versus no benefit in wild-type patients (P = 0.67) [s:020][s:021].

## 5. Concrete Walkthrough / Core Equation

The core prognostic logic is a hierarchical decision tree: given a patient's mutation profile, assign them to favorable, intermediate, or adverse risk by checking a prioritized sequence of mutation flags. We can model this as a deterministic scoring function where each mutation contributes a signed weight, and the total score maps to a risk tier. Below is a toy instantiation using fixed arrays that verifies the key algebraic identity: the integrated risk score for a patient equals the sum of individual mutation contributions, and the three-tier classification is a step function of that score. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Mutation flags: 1 = mutant, 0 = wild-type
# Order: FLT3-ITD, NPM1, IDH1/2, CEBPA, TET2, ASXL1, PHF6, MLL-PTD, DNMT3A
# Weights derived from paper's risk stratification logic:
# Adverse mutations get negative weight, favorable get positive
weights = np.array([-3, 0, 2, 2, -2, -2, -2, -2, -1])

# Example patient profiles from the paper:
# Patient A: FLT3-ITD wt, NPM1 mut, IDH mut -> favorable (89% 3yr OS)
# Patient B: FLT3-ITD wt, NPM1 mut, IDH wt, TET2 mut -> adverse (6.3% 3yr OS)
# Patient C: FLT3-ITD mut, CEBPA mut -> intermediate (42% 3yr OS)
patient_A = np.array([0, 1, 1, 0, 0, 0, 0, 0, 0])
patient_B = np.array([0, 1, 0, 0, 1, 0, 0, 0, 0])
patient_C = np.array([1, 0, 0, 1, 0, 0, 0, 0, 0])

score_A = np.dot(patient_A, weights)  # = 0 + 0 + 2 + 0 + 0 + 0 + 0 + 0 + 0 = 2
score_B = np.dot(patient_B, weights)  # = 0 + 0 + 0 + 0 + (-2) + 0 + 0 + 0 + 0 = -2
score_C = np.dot(patient_C, weights)  # = -3 + 0 + 0 + 2 + 0 + 0 + 0 + 0 + 0 = -1

# Verify: favorable > intermediate > adverse ordering
assert score_A > score_C > score_B, "Risk ordering violated"
# Verify: NPM1 alone (no IDH) does NOT confer favorable status
assert np.dot(np.array([0,1,0,0,0,0,0,0,0]), weights) < score_A, \
    "NPM1 without IDH should not be favorable"
```

## 6. Verification & Where It Breaks

The prognostic schema was validated in an independent cohort of 104 patients from the same ECOG E1900 trial, confirming reproducibility with adjusted P < 0.001 [s:019]. The predictive value was independent of treatment-related death (death within 30 days) and lack of complete remission to induction chemotherapy, in both the test cohort and the combined cohorts [s:019]. The classification held true regardless of post-remission therapy type — autologous transplant, allogeneic transplant, or consolidation chemotherapy alone [s:018]. However, several limitations are apparent from the data. First, the favorable effect of NPM1 mutations was restricted to patients with co-occurring NPM1 and IDH1 or IDH2 mutations, meaning NPM1 alone is not a reliable favorable marker [s:004][s:016]. Second, DNMT3A mutations — previously associated with adverse outcomes in other studies — were not associated with adverse outcomes in this cohort overall (P = 0.15), but instead predicted benefit from high-dose daunorubicin, suggesting that treatment context matters for interpreting mutational prognostics [s:020]. Third, the mutational profiling still left 35% of patients in an intermediate-risk category after integration, indicating residual heterogeneity that current gene panels cannot resolve [s:022]. Finally, the authors note that the challenge remains to provide genetic information in a timely and affordable way and to demonstrate that it could prospectively influence treatment decisions [s:026].
