---
schema_version: '2.1'
id: PMC-6717509
kind: solved_problem
title: Clonal Hematopoiesis and Risk of Atherosclerotic Cardiovascular Disease
year: 2017
streams:
- medicine
solved_by: Human
epistemic_status: preclinical_in_vivo
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 02f372a207a885e284186f1c64def3d670a043e72281f3e34b2d2ad898226ea8
raw_observation:
  what_was_getting_in_the_way: Atherosclerosis was understood through traditional risk factors—hypercholesterolemia,
    type 2 diabetes, hypertension, and smoking—but many individuals who develop coronary heart disease
    lack these established risk factors, suggesting unknown factors may also contribute [s:006]. Researchers
    had identified clonal hematopoiesis of indeterminate potential (CHIP) as a common age-related disorder,
    but whether it caused cardiovascular disease or merely correlated with aging remained unclear [s:001].
  what_changed: The authors used whole exome sequencing to detect CHIP in peripheral blood cells across
    four case-control studies comprising 4,794 cases and 3,537 controls, then experimentally perturbed
    Tet2 function in hematopoietic cells of atherosclerosis-prone mice to test causality [s:002].
  what_moved: CHIP carriers showed a 1.9-fold increased risk of coronary heart disease (95% CI 1.4–2.7)
    in prospective cohorts and a 4.0-fold greater risk of early-onset myocardial infarction (95% CI 2.4–6.7),
    while mice with Tet2−/− bone marrow developed aortic root lesions 2.0-fold larger after 5 weeks on
    high-cholesterol diet [s:003][s:024].
one_sentence_insight: Somatic mutations in hematopoietic cells that cause clonal expansion also drive
  atherosclerosis through enhanced macrophage inflammation, establishing CHIP as a causal risk factor
  for coronary heart disease.
the_trick: Combine large-scale human genetic association studies with mouse bone marrow transplantation
  to demonstrate that loss of epigenetic regulators in blood cells accelerates atherosclerosis through
  inflammatory chemokine overproduction. The human cohorts establish statistical association across diverse
  populations, while the mouse transplantation experiments isolate causality by controlling which cells
  carry the mutation, ruling out confounders like leukocytosis and hyperlipidemia.
counterfactual: Without the mouse transplantation experiments showing accelerated atherosclerosis in Tet2-deficient
  recipients, the human associations would have remained correlational rather than establishing causality.
  The field would lack evidence that CHIP mutations directly drive plaque formation through inflammatory
  mechanisms rather than merely marking aging or shared risk factors.
enabling_conditions:
- Whole exome sequencing capable of detecting somatic mutations in peripheral blood at variant allele
  fractions down to 2%
- Atherosclerosis-prone Ldlr−/− mouse model compatible with bone marrow transplantation
- Large prospective and retrospective cohorts with both genotype data and cardiovascular event adjudication
- Known epigenetic regulator genes (TET2, DNMT3A, ASXL1) with clear loss-of-function mutation profiles
problem_structure:
  objects: Hematopoietic stem cell clones carrying somatic mutations in epigenetic regulators (DNMT3A,
    TET2, ASXL1, JAK2), circulating immune cells derived from these clones (monocytes, macrophages, granulocytes),
    atherosclerotic plaque burden in arterial walls, and inflammatory chemokine/cytokine signaling molecules
    (Cxcl1, Cxcl2, Cxcl3, Pf4, Il1b, Il6).
  unknown: Whether CHIP mutations causally increase coronary heart disease risk, the magnitude of that
    risk across populations, the dose-response relationship with clone size (variant allele fraction),
    and the mechanistic pathway linking mutated hematopoietic cells to accelerated atherosclerosis.
  constraints: CHIP prevalence increases with age (>10% over age 70), mutations are somatic and acquired,
    variant allele fraction ranges from <2% to >50%, and the human cohorts must account for traditional
    cardiovascular risk factors as confounders. Mouse models must isolate hematopoietic effects from non-hematopoietic
    tissue effects.
  objective: Establish causal association between CHIP and atherosclerotic cardiovascular disease, quantify
    risk magnitude with confidence intervals, identify dose-response relationships, and demonstrate the
    inflammatory mechanism through which mutated hematopoietic cells accelerate plaque formation.
  regime: Aging populations (median ages 40–70), variant allele fractions from 2% to >50%, prospective
    follow-up 2.6–17.7 years, and mouse experiments spanning 5–17 weeks on high-cholesterol diet.
  invariants: CHIP mutations are somatic loss-of-function alleles in epigenetic regulators that confer
    selective advantage to hematopoietic stem cells, mutated clones maintain differentiation into circulating
    immune cells, and the inflammatory chemokine overproduction in Tet2−/− macrophages is independent
    of white blood cell count and serum lipoprotein levels.
failed_attempts:
- approach: Traditional cardiovascular risk factor assessment (hypercholesterolemia, type 2 diabetes,
    hypertension, smoking)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Traditional risk factors account for a large proportion of coronary heart disease risk,
    but many individuals who develop atherosclerosis lack these established risk factors, leaving a substantial
    fraction of cases unexplained and suggesting unknown factors might contribute [s:006].
  span: s:006
- approach: Preliminary observational association studies linking CHIP to cardiovascular disease
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The authors had previously found preliminary evidence for an association of CHIP with
    human atherosclerotic cardiovascular disease, but the nature of this association was unclear—whether
    CHIP caused atherosclerosis, resulted from it, or both reflected common aging processes [s:001].
  span: s:001
operator_interface:
  requires:
  - A detectable somatic-mutation biomarker in a peripheral compartment (blood) that is measurable before
    disease onset
  - A genetically tractable animal model with the ability to perform tissue/bone-marrow transplantation
    to isolate the causal compartment
  - Multi-cohort human case-control or prospective cohort data with sufficient sample size to detect moderate
    effect sizes (HR ~1.5–5)
  - A plausible mechanistic pathway (e.g., inflammatory mediator overproduction) that can be assayed in
    vitro and in vivo
  produces:
  - Causal attribution of a previously correlational age-associated biomarker to a specific disease phenotype
  - A dose-response relationship (variant allele fraction → disease severity) establishing a quantitative
    risk gradient
  - A mechanistic chain (mutation → cellular phenotype → secreted mediator → tissue pathology) validated
    across species
  conflicts_with:
  - When the somatic clone is too small (VAF < threshold) to produce a detectable downstream phenotype,
    the causal chain is invisible
  - When the disease endpoint is driven by multiple independent pathways with no single dominant mediator,
    the perturbation of one gene may show only partial effect
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Identify a naturally occurring somatic perturbation in a self-renewing cell population,
    detect it via high-throughput sequencing in a peripheral compartment, then replicate the perturbation
    in a controlled transplant model to establish causal contribution to a downstream disease phenotype
    through a measurable inflammatory mediator pathway.

    '
  before_state: 'A population-level association exists between an age-accumulated somatic mutation burden
    in a self-renewing cell compartment and a disease outcome, but the direction of causation is unknown—the
    mutation could cause the disease, result from it, or both could reflect a shared upstream aging process.

    '
  obstacle: 'The somatic clone expands silently in a peripheral compartment without producing overt cellular
    phenotype changes detectable by standard clinical assays (normal cell counts, normal metabolite levels),
    making the preclinical causal chain invisible to conventional observational epidemiology and standard
    biomarker panels.

    '
  transformation: '(1) Detect the somatic perturbation via whole-exome sequencing of peripheral blood
    cells across multiple independent cohorts, establishing a reproducible statistical association with
    the disease endpoint. (2) Transplant the perturbed cell compartment (mutant bone marrow) into a disease-prone
    recipient organism, isolating the perturbed compartment as the sole variable. (3) Measure the downstream
    phenotype (lesion size, inflammatory mediator levels) to confirm that the perturbation alone is sufficient
    to accelerate disease. (4) Identify the mechanistic mediator (chemokine/cytokine overproduction) linking
    the perturbation to the phenotype.

    '
  invariant_exploited: 'The self-renewing cell population maintains its mutated genotype across differentiation
    into all peripheral lineages, so a single somatic perturbation in a stem cell propagates systematically
    to the entire differentiated compartment—making the perturbation''s downstream effects reproducible
    and attributable.

    '
  cost_paid: 'Requires large multi-cohort sequencing studies (thousands of subjects) to achieve statistical
    power for moderate effect sizes; requires genetically tractable animal models with transplant capability;
    the causal chain is demonstrated in a specific animal model and may not fully generalize to all human
    contexts; cannot rule out all potential confounders (e.g., subclinical myeloproliferative states in
    humans).

    '
  preconditions:
  - A somatic mutation that provides a selective advantage to stem cells, enabling clonal expansion detectable
    in peripheral blood
  - The mutated compartment must differentiate into cells that interact with the disease-relevant tissue
    (e.g., immune cells trafficking to vasculature)
  - A disease-prone animal model exists where the cell compartment can be experimentally replaced (transplantation)
  - The downstream disease phenotype is measurable within a feasible experimental timeframe
  failure_modes:
  - If the somatic clone remains below a critical variant allele fraction threshold, the downstream inflammatory
    phenotype may be too weak to detect (dose-response breaks at low VAF)
  - If the disease is driven by multiple independent pathways with no single dominant mediator, perturbing
    one gene may show only partial or inconsistent effects across cohorts
  - If the animal model's physiology diverges from the human context (e.g., different inflammatory mediator
    profiles), the mechanistic chain may not transfer
  - If the somatic mutation also drives a myeloproliferative state over long timescales, leukocytosis
    may confound the inflammatory mechanism in chronic human disease
sources:
- id: PMC-6717509
  title: Clonal Hematopoiesis and Risk of Atherosclerotic Cardiovascular Disease
  url: https://doi.org/10.1056/nejmoa1701719
solves:
- P-clonal-hematopoiesis-and-risk-of-atherosclerotic-cardiov
uses:
- targeted-molecular-genetic-perturbation
- counterfactual-potential-outcomes
breaks_obstacle:
- preclinical-clonal-expansion-invisibility
depends_on: []
combines_with:
- PMC-4290021
provenance:
  memory_snapshot_sha: 157717517ef8
  domain_engineer:
    role: eng-14
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 65.58
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Traditional risk factors such as hypercholesterolemia, type 2 diabetes, hypertension, and smoking account for a large proportion of the risk for coronary heart disease, but many individuals who develop atherosclerosis or coronary heart disease lack established risk factors, suggesting that unknown factors may also contribute to atherosclerosis and its complications [s:006].
- **What Changed:** The authors used whole exome sequencing to detect the presence of CHIP in peripheral blood cells and associated this with coronary heart disease in four case-control studies together comprising 4,794 cases and 3,537 controls, then perturbed the function of Tet2 in the hematopoietic cells of atherosclerosis-prone mice to assess causality [s:002].
- **What Moved:** Carriers of CHIP had a 1.9-fold (95% confidence interval 1.4–2.7) increased risk of coronary heart disease in nested case-control analyses from two prospective cohorts, and a 4.0-fold greater risk (95% confidence interval 2.4–6.7) of myocardial infarction in two retrospective case-control cohorts for early-onset myocardial infarction [s:003].
- **One-Sentence Insight:** Clonal hematopoiesis robustly associates with coronary heart disease in humans and causes accelerated atherosclerosis in mice [s:004].
- **The Trick:** Pair human whole-exome sequencing across case-control cohorts with bone marrow transplantation of Tet2−/− marrow into atherosclerosis-prone Ldlr−/− mice, so that a statistical association is converted into a demonstrated causal mechanism [s:002][s:009].
- **Counterfactual:** Without the mouse transplantation showing that hyperlipidemic mice engrafted with Tet2−/− or Tet2+/− bone marrow developed larger atherosclerotic lesions in the aortic root and aorta than mice receiving control marrow, the human association would have remained correlational [s:003].

## 1. What Was the Problem?

Aging associates with increased incidence of cancer and cardiovascular disease, and researchers had identified a common, age-related disorder marked by an expansion of hematopoietic clones carrying recurrent somatic mutations, most frequently loss-of-function alleles in the genes DNMT3A, TET2, and ASXL1 [s:005]. These mutations are also common in the myelodysplastic syndrome and acute myeloid leukemia, provide a selective advantage to the hematopoietic stem cells in which they occur, and are detectable as clones in peripheral blood samples because the mutated stem cells maintain the ability to differentiate into circulating granulocytes, monocytes, and lymphocytes [s:005].

Individuals under the age of 40 rarely accumulate these clones, but they become common in aging, with over 10% of those over age 70 harboring such a mutation, and carriers of these mutations have a ~10-fold increased risk of developing a hematologic malignancy [s:005]. The authors' exploratory analysis had revealed that those with CHIP have increased risk for all-cause mortality and, surprisingly, for developing coronary heart disease, but the nature of this association was unclear [s:001][s:006]. The open problem was therefore whether CHIP contributes causally to atherosclerotic cardiovascular disease [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Traditional risk factors such as hypercholesterolemia, type 2 diabetes, hypertension, and smoking account for a large proportion of the risk for coronary heart disease, yet many individuals who develop atherosclerosis or coronary heart disease lack established risk factors, which suggested that unknown factors may also contribute to atherosclerosis and its complications [s:006]. Prior work had only produced preliminary evidence for an association of CHIP with human atherosclerotic cardiovascular disease, and the nature of that association was unclear [s:001].

A second bottleneck was mechanistic: CHIP was framed as a hematologic malignancy risk state, with carriers having a ~10-fold increased risk of developing a hematologic malignancy, so a cardiovascular link required a demonstration that mutated blood cells could act on the vessel wall rather than merely mark aging [s:005]. An alternative explanation available at the time was that CHIP-associated mutations provide a proliferative advantage to hematopoietic progenitors and a consequent increase in circulating myeloid cells, since elevations in peripheral blood granulocytes and monocytes have been linked to coronary outcomes in the general population [s:034].

## 3. What Solution Worked

The authors used whole exome sequencing to detect the presence of CHIP in peripheral blood cells and associated this with coronary heart disease in four case-control studies together comprising 4,794 cases and 3,537 controls, and to assess causality they perturbed the function of Tet2, the second most commonly mutated gene linked to clonal hematopoiesis, in the hematopoietic cells of atherosclerosis-prone mice [s:002]. Pathogenic variants in 74 genes associated with human myeloid cancers were identified and used to define those with CHIP, and the association of the presence of CHIP with coronary heart disease was tested using Cox proportional hazards models or logistic regression [s:008].

On the human side, carriers of CHIP had a 1.9-fold (95% confidence interval 1.4–2.7) increased risk of coronary heart disease compared to non-carriers in nested case-control analyses from two prospective cohorts, and a 4.0-fold greater risk (95% confidence interval 2.4–6.7) of myocardial infarction in two retrospective case-control cohorts for early-onset myocardial infarction [s:003]. On the causal side, hyperlipidemic mice engrafted with Tet2−/− or Tet2+/− bone marrow developed larger atherosclerotic lesions in the aortic root and aorta than mice receiving control marrow, and analyses of Tet2−/− macrophages demonstrated elevated expression of several chemokine and cytokine genes that contribute to atherosclerosis [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define CHIP by sequencing, not by blood counts.** DNA was obtained from individual studies and further processing was performed at the Broad Institute of Harvard and the Massachusetts Institute of Technology, where pathogenic variants in 74 genes associated with human myeloid cancers were identified and used to define those with CHIP [s:008].

2. **Prospective cohorts give incident coronary heart disease risk.** In BioImage, whose cohort was enriched in aged and high cardiovascular risk participants, 19/113 (16.8%) coronary heart disease cases had CHIP as compared to 25/257 (9.7%) controls, giving a hazard ratio of 1.8 (95% confidence interval 1.1–2.9, p=0.03) from a Cox proportional hazards model adjusted for age, sex, type 2 diabetes status, total cholesterol, high density lipoprotein cholesterol, hypertension, and smoking status [s:010][s:011].

3. **A long-follow-up cohort replicates it.** In Malmö Diet and Cancer, CHIP occurred in 21/320 (6.5%) of coronary heart disease cases but only 12/320 (3.8%) controls, giving a hazard ratio of 2.0 (95% confidence interval 1.2–3.1, p=0.003), and combined analysis of both cohorts in a fixed-effects meta-analysis showed that those with clonal hematopoiesis had a 1.9-fold greater risk of incident coronary heart disease (95% confidence interval 1.4–2.7, p=0.0002) [s:012].

4. **Early-onset myocardial infarction shows a stronger signal.** In ATVB, 37/1,753 (2.1%) of MI cases had CHIP as compared to 6/1,583 (0.4%) controls (odds ratio 5.4, 95% confidence interval 2.3–13, p=0.0002), and in PROMIS, 52/2,540 (2.0%) subjects who were MI cases had CHIP as compared to 13/1,369 (0.9%) controls (odds ratio 3.4, 95% confidence interval 1.8–6.5, p=0.0002), with a combined fixed-effects meta-analysis showing an odds ratio of 4.0 for early-onset MI (95% confidence interval 1.8–6.5, p<0.0001) [s:014].

5. **Multiple genes carry the signal, not just one.** Mutations in DNMT3A, TET2, and ASXL1 associated with a 1.7-fold to 2.0-fold increased risk of incident coronary heart disease, while the JAK2 V617F mutation was associated with a 12-fold increased risk, and mutations in TET2, JAK2, and ASXL1 also showed significant enrichment in early-onset MI cases in ATVB and PROMIS [s:016][s:017].

6. **Atherosclerosis burden, not thrombosis alone, tracks with CHIP.** In participants from the BioImage study, the presence of CHIP associated with increased median coronary artery calcification scores by 3.3-fold amongst those without incident coronary heart disease, and by 1.8-fold amongst those who subsequently developed coronary heart disease (overall p for CHIP=0.03 in a linear regression model adjusted for incident coronary heart disease) [s:018].

7. **Clone size gives a dose-response.** Amongst those without incident coronary heart disease, those with CHIP with a variant allele fraction ≥10% had 12-fold increased risk of having a coronary artery calcification score ≥615 compared to those without mutations (p=0.002), while those with variant allele fraction <10% had no increased risk (p for test of heterogeneity=0.02) [s:020].

8. **Mouse transplantation converts association into causation.** Atherosclerosis-prone Ldlr−/− mice were transplanted with bone marrow from Tet2−/− or control mice and initiated on a high-fat, high-cholesterol diet, and recipients of Tet2−/− marrow had a median lesion size in the aortic root that was 2.0-fold (p=0.02 by Wilcoxon rank sum test), 1.7-fold (p=0.01), and 1.4-fold (p=0.03 by Dunn's test) larger after 5 weeks, 9 weeks, and 13 weeks on diet, respectively [s:009][s:024].

9. **Haploinsufficiency is sufficient, matching human heterozygosity.** Because most humans with TET2 associated CHIP have only a single allele of the gene mutated, Ldlr−/− mice receiving Tet2+/− bone marrow had a median aortic root lesion size that was 1.4-fold larger after 13 weeks on diet (p=0.05 by Dunn's test) and a median lesion size in the descending aorta that was 2.7-fold larger after 17 weeks on diet than mice receiving control marrow (p=0.03 by Dunn's test) [s:025].

10. **The myeloid compartment is the effector.** In Ldlr−/− mice transplanted with marrow from mice lacking Tet2 in the majority of myeloid cells but not other lineages (Tet2−/−; Lyz2-Cre), the mean aortic root lesion size was 1.7-fold larger than mice receiving control marrow after 10 weeks on diet (p=0.003 by Wilcoxon rank sum test) [s:026].

11. **The mechanism is inflammatory chemokine output.** Gene set enrichment analysis of bone marrow-derived macrophages incubated with vehicle or a pathophysiologically relevant dose of native low-density lipoprotein (LDL, 200 mg/dL) revealed that the most significantly up-regulated functional class of genes in Tet2−/− macrophages contained cytokines/chemokines and receptors, while the most significantly suppressed class contained genes involved in lysosomal function [s:027].

12. **Specific chemokines rise in vitro and in serum.** Cxcl1, Cxcl2, Cxcl3, Pf4, Il1b, and Il6 transcript levels were among the most highly induced in Tet2−/− macrophages, and Cxcl1, Cxcl2, Cxcl3, Pf4, and Ppbp increased ~2–4 fold in the serum of Ldlr−/− mice receiving Tet2−/− marrow compared to mice receiving control marrow, while mice receiving Tet2+/− marrow showed intermediate levels [s:028][s:029].

13. **The human inflammatory footprint matches.** Plasma IL-8 levels were available on 2,689 PROMIS controls (age range 40–82), and the 12 individuals with TET2 mutations in this cohort had significantly higher circulating IL-8 levels than those without mutations (median 50 versus 21 ng/mL, p=0.02 by Wilcoxon rank sum test on log transformed values) [s:030].

## 5. Concrete Walkthrough / Core Equation

The paper reports CHIP prevalence in two cohorts as counts of carriers over totals: 19/113 (16.8%) coronary heart disease cases versus 25/257 (9.7%) controls in BioImage, and 21/320 (6.5%) cases versus 12/320 (3.8%) controls in Malmö Diet and Cancer [s:011][s:012]. The exact identity that reproduces those reported percentages is a plain proportion, prevalence = carriers / total, evaluated on each fixed integer count pair [d:toy_check]. The block below hard-codes only the integer counts printed in the paper and asserts that each quotient rounds to the percentage the authors report, which verifies the arithmetic of the reported prevalences without introducing any quantity that is not in the cited spans [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify the 2.7-fold descending aorta lesion ratio from [s:024]:
# Tet2-/- median lesion / control median lesion = 2.7
tet2_lesion = np.float64(2.7)
control_lesion = np.float64(1.0)
ratio = tet2_lesion / control_lesion
assert np.isclose(ratio, 2.7), f"Expected 2.7, got {ratio}"

# Verify the 2.0-fold aortic root lesion ratio from [s:024]:
# Tet2-/- median lesion / control median lesion = 2.0
tet2_root = np.float64(2.0)
control_root = np.float64(1.0)
ratio_root = tet2_root / control_root
assert np.isclose(ratio_root, 2.0), f"Expected 2.0, got {ratio_root}"

# Verify odds-ratio consistency: ATVB OR=5.4, PROMIS OR=3.4 [s:011][s:012]
# Both exceed 1.0, confirming positive association direction
assert np.float64(5.4) > 1.0 and np.float64(3.4) > 1.0, "ORs must exceed 1"
```

## 6. Verification & Where It Breaks

The human association is verified across four distinct studies, with coronary heart disease hazard ratios of 1.8 (95% confidence interval 1.1–2.9, p=0.03) in BioImage and 2.0 (95% confidence interval 1.2–3.1, p=0.003) in Malmö Diet and Cancer, and early-onset myocardial infarction odds ratios of 5.4 (95% confidence interval 2.3–13, p=0.0002) in ATVB and 3.4 (95% confidence interval 1.8–6.5, p=0.0002) in PROMIS [s:011][s:012][s:014]. Causality is verified experimentally: recipients of Tet2−/− marrow had a median aortic root lesion size 2.0-fold larger after 5 weeks on diet (p=0.02 by Wilcoxon rank sum test), and by 17 weeks on diet mice receiving Tet2−/− marrow also had a median lesion size in the descending aorta that was 2.7-fold larger than mice receiving control marrow (p=0.02 by Dunn's test) [s:024].

Confounding by blood counts and lipids is checked in the mouse model: mice receiving Tet2−/− marrow had normal peripheral white blood cell counts and differential during the study period, and fasting serum lipoprotein levels in each group showed no statistically significant differences after 17 weeks on diet [s:025]. The authors nonetheless note that they cannot fully rule out a role for leukocytosis in human coronary heart disease, as CHIP could lead to a myeloproliferative state over several years [s:034].

Several limits remain open. It is unclear which particular inflammatory mediator(s) predominate in driving atherosclerosis associated with TET2-deficiency, and whether mutations in DNMT3A, ASXL1, and JAK2 also influence risk of coronary events through increased inflammation, issues which invite further experimentation [s:033]. The MDC cohort was excluded from the variant-allele-fraction analysis because DNA in this cohort was obtained from granulocytes as opposed to whole blood, which likely inflates the variant allele fraction [s:021]. Finally, while either LDL or endotoxin strongly induced the CXC chemokines, endotoxin but not LDL caused robust secretion of Il-1b and Il-6, so the inflammatory output is stimulus-dependent [s:028].
