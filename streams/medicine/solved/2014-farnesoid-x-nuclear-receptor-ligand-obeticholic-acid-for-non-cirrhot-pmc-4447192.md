---
schema_version: '2.1'
id: PMC-4447192
kind: solved_problem
title: 'Farnesoid X nuclear receptor ligand obeticholic acid for non-cirrhotic, non-alcoholic
  steatohepatitis (FLINT): a multicentre, randomised, placebo-controlled trial'
year: 2014
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e01bb7ecdc254c89b21331955425b4d12a82349c9f1b0cada8a103ccb581ee1c
one_sentence_insight: Obeticholic acid, a synthetic farnesoid X receptor agonist,
  significantly improved steatohepatitis histology including fibrosis over placebo
  in a 72-week randomised trial.
the_trick: Obeticholic acid is a lipophilic bile acid derivative that potently activates
  the farnesoid X nuclear receptor, triggering a cascade that suppresses hepatic lipogenesis
  via SREBP1c downregulation, promotes insulin sensitivity, and accelerates reverse
  cholesterol transport through SR-B1 upregulation. This single receptor-targeted
  mechanism simultaneously addresses steatosis, ballooning degeneration, lobular inflammation,
  and fibrosis—the multiple pathogenic features of non-alcoholic steatohepatitis.
counterfactual: Without potent farnesoid X receptor activation, the histological improvement
  endpoint would not have been met; ursodeoxycholic acid, a less lipophilic bile acid
  that binds negligibly to the receptor, showed no efficacy in steatohepatitis, confirming
  that the receptor pathway—not bile acid chemistry per se—is the critical mechanism.
enabling_conditions:
- Biopsy-proven non-cirrhotic non-alcoholic steatohepatitis diagnosis at enrollment
- Central histological scoring by expert liver pathologists with blinded assessment
- 72-week treatment duration sufficient for fibrosis-level histological change
- Farnesoid X receptor expression in hepatocytes as a druggable metabolic target
- Double-blind placebo-controlled design with 1:1 randomisation stratified by centre
  and diabetes status
problem_structure:
  objects: 'Liver histology scores (NAFLD activity score components: steatosis grade,
    hepatocellular ballooning, lobular inflammation), fibrosis stage, serum aminotransferase
    levels (ALT, AST), serum lipid panel (total cholesterol, LDL, HDL), and hepatic
    insulin resistance index (HOMA).'
  unknown: Whether oral obeticholic acid at 25 mg daily produces a statistically significant
    improvement in the composite histological endpoint (≥2-point NAFLD activity score
    reduction without fibrosis worsening) compared to placebo over 72 weeks.
  constraints: Patients must have biopsy-proven non-cirrhotic non-alcoholic steatohepatitis;
    histological scoring is centralised and blinded; stratification by clinical centre
    and diabetes status; intention-to-treat analysis with multiple imputation for
    missing data; pre-specified interim analysis gate on ALT change at 24 weeks.
  objective: Maximise the proportion of patients achieving histological improvement
    (≥2-point NAFLD activity score decrease without fibrosis worsening) relative to
    placebo, with secondary objectives including fibrosis regression and resolution
    of steatohepatitis.
  regime: Moderate-to-large randomised controlled trial (N=283) in a chronic progressive
    disease over 72 weeks; histological endpoints require long observation windows
    for fibrosis-level change to manifest.
  invariants: Baseline histological severity (NAFLD activity score and fibrosis stage)
    is fixed at enrollment; central blinded scoring eliminates inter-reader variability;
    randomisation preserves exchangeability of prognostic factors between arms at
    baseline.
failed_attempts:
- approach: Lifestyle intervention (dietary changes and sustained weight reduction)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Dietary changes and lifestyle modifications have debatable long-term
    effectiveness because many patients are unable to initiate or maintain them, leaving
    a large residual population without effective pharmacological treatment.
  span: s:005
- approach: Vitamin E and thiazolidinediones (e.g., pioglitazone)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Vitamin E and thiazolidinediones improved liver histology in non-diabetic
    patients, but their effects in diabetic patients remained unknown, and thiazolidinediones
    carried risks of weight gain, fluid retention, increased fracture risk, and bladder
    cancer, making their long-term efficacy and safety profile uncertain.
  span: s:005
- approach: Ursodeoxycholic acid (less lipophilic bile acid)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Ursodeoxycholic acid binds negligibly to the farnesoid X nuclear
    receptor and in a randomised clinical trial did not show efficacy in non-alcoholic
    steatohepatitis, demonstrating that insufficient receptor activation cannot engage
    the metabolic pathway needed to alter disease histology.
  span: s:007
operator_interface:
  requires:
  - A multi-component composite score (≥3 sub-components) whose aggregate can be thresholded
    for a binary histological or functional endpoint
  - A single molecular target whose activation simultaneously modulates multiple independent
    pathogenic sub-pathways of a multifactorial disease
  - A placebo arm with blinded central scoring to calibrate the natural-history baseline
    of each sub-component
  - A pre-specified stratification scheme (e.g., site, key covariate) for Mantel-Haenszel
    or similar stratified inference
  produces:
  - Statistically significant improvement in composite histological score (RR ≈ 1.9,
    p = 0.0002) with simultaneous improvement in all sub-components
  - Dose- and time-dependent biomarker trajectory (aminotransferase decline over 36
    weeks, sustained through treatment)
  - Quantified adverse-effect profile (pruritus, lipid changes, insulin resistance)
    enabling risk-benefit calibration
  conflicts_with:
  - When the molecular target's activation produces off-target metabolic perturbations
    (e.g., worsening insulin resistance or adverse lipid shifts) that offset the primary
    therapeutic benefit at the clinical-outcome level
  - When the composite score's sub-components are not independently responsive to
    the targeted pathway, yielding a statistically significant aggregate change driven
    by a single sub-component without true multi-pathway efficacy
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A high-affinity exogenous ligand is introduced to selectively activate
    a single regulatory node that sits upstream of multiple independent pathogenic
    sub-pathways, simultaneously suppressing all of them and producing a measurable
    improvement in a composite multi-component disease score.

    '
  before_state: 'A multifactorial disease state in which several independent pathogenic
    sub-processes (metabolic, inflammatory, structural) are each driven by a shared
    upstream regulatory node, but no pharmacological agent exists that potently and
    specifically activates that node. Existing interventions either target only one
    sub-pathway or carry unacceptable off-target toxicity profiles.

    '
  obstacle: 'The disease''s multifactorial architecture creates a targeted-panel-blindness-to-novel-agent:
    each prior intervention addresses only a subset of the pathogenic sub-processes,
    and the upstream regulatory node that coordinates all sub-processes has not been
    pharmacologically accessible with sufficient potency and specificity.

    '
  transformation: 'A synthetic lipophilic ligand is designed to bind with high affinity
    to the upstream regulatory node, triggering a coordinated transcriptional program
    that simultaneously down-regulates multiple downstream pathogenic sub-pathways
    (lipid accumulation, inflammation, fibrogenic signaling) while up-regulating protective
    clearance mechanisms.

    '
  invariant_exploited: 'The upstream regulatory node acts as a shared control point
    whose activation propagates through multiple downstream effector pathways via
    a conserved transcriptional cascade; activating this single node therefore produces
    a multi-pathway therapeutic effect without requiring separate agents for each
    sub-pathway.

    '
  cost_paid: 'Off-target metabolic perturbations arise as a necessary consequence
    of the node''s broad regulatory reach: the same transcriptional program that suppresses
    pathogenic sub-processes also alters lipid metabolism and insulin signaling, producing
    adverse effects (pruritus in ~23%, unfavorable lipid shifts, increased insulin
    resistance) that require separate monitoring and management.

    '
  preconditions:
  - The upstream regulatory node must be pharmacologically druggable by a small-molecule
    ligand with sufficient affinity and selectivity
  - The disease must be driven by a shared regulatory node whose activation simultaneously
    modulates multiple independent pathogenic sub-processes
  - A validated composite scoring system with ≥3 independently scorable sub-components
    must exist to measure multi-pathway efficacy
  - A placebo-controlled, blinded, centrally scored trial design must be feasible
    to establish causal attribution of histological improvement
  failure_modes:
  - The regulatory node's broad transcriptional program produces off-target metabolic
    consequences (e.g., worsening insulin resistance, adverse lipid profile) that
    offset or negate the primary therapeutic benefit at the level of hard clinical
    endpoints (mortality, progression to cirrhosis)
  - The composite score improves statistically but insufficiently to cross the diagnostic
    threshold for disease resolution in a clinically meaningful proportion of patients
  - The ligand's adverse-effect burden (e.g., severe pruritus) leads to unacceptable
    discontinuation rates, eroding the intention-to-treat benefit
  - Long-term histological improvement does not translate into reduced rates of disease
    progression, liver-related mortality, or malignant transformation, leaving the
    surrogate endpoint unvalidated against hard outcomes
sources:
- id: PMC-4447192
  title: 'Farnesoid X nuclear receptor ligand obeticholic acid for non-cirrhotic,
    non-alcoholic steatohepatitis (FLINT): a multicentre, randomised, placebo-controlled
    trial'
  url: https://doi.org/10.1016/s0140-6736(14)61933-4
solves:
- P-farnesoid-x-nuclear-receptor-ligand-obeticholic-acid-for
uses:
- randomized-double-blind-placebo-controlled-trial-design
breaks_obstacle:
- targeted-panel-blindness-to-novel-agent
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6c11f98eda6e
  domain_engineer:
    role: eng-14
    exec_on: eng-18
    box: BoxE
    port: '19018'
    tok_s: 60.06
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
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
    exec_on: eng-19
    box: BoxE
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Obeticholic acid, a potent synthetic activator of the farnesoid X nuclear receptor, significantly improved the histological features of non-alcoholic steatohepatitis—including steatosis, ballooning, lobular inflammation, and fibrosis—compared to placebo in a 72-week randomised controlled trial. [s:001][s:026]
- **The Trick:** The therapeutic strategy leverages the metabolic regulatory role of the farnesoid X nuclear receptor, which, when activated by lipophilic bile acid derivatives, decreases hepatic lipogenesis, promotes insulin sensitivity, and accelerates reverse cholesterol transport, thereby addressing multiple pathogenic features of non-alcoholic steatohepatitis simultaneously. [s:006][s:034]
- **Counterfactual:** Without farnesoid X nuclear receptor activation, the trial's primary histological endpoint would not have been met; ursodeoxycholic acid, a less lipophilic bile acid that binds negligibly to the receptor, showed no efficacy in non-alcoholic steatohepatitis, underscoring the specificity of the farnesoid X nuclear receptor pathway. [s:007]

## 1. What Was the Problem?

Non-alcoholic steatohepatitis is an increasingly common cause of chronic liver disease worldwide, associated with increased liver-related mortality and hepatocellular carcinoma even in the absence of cirrhosis. [s:004] The disease progresses to cirrhosis in 15–20% of affected individuals and represents a rising indication for liver transplantation. [s:004] At the time of the trial, there were no approved pharmacological therapies for non-alcoholic steatohepatitis. [s:004][s:033] Obesity, diabetes, and insulin resistance are all associated with the disease and probably contribute to its pathogenesis, but dietary changes and lifestyle modifications have debatable long-term effectiveness because many patients are unable to initiate or maintain them. [s:005] The existing pharmacological options—vitamin E and thiazolidinediones—have uncertain long-term efficacy and safety profiles, and their effects in patients with diabetes remain unknown. [s:005] This unmet clinical need demanded a novel therapeutic target with a sound mechanistic rationale. [s:008]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was threefold. First, lifestyle interventions—dietary changes and weight reduction—suffered from poor long-term adherence, leaving a large residual patient population without effective treatment. [s:005] Second, vitamin E and thiazolidinediones (such as pioglitazone) improved liver histology in patients without diabetes, but their effects in diabetic patients were unknown, and thiazolidinediones were associated with weight gain, fluid retention, increased fracture risk, and bladder cancer. [s:005][s:033] Third, ursodeoxycholic acid, a less lipophilic bile acid, binds negligibly to the farnesoid X nuclear receptor and in a randomised clinical trial did not show efficacy in non-alcoholic steatohepatitis, demonstrating that not all bile acid derivatives could activate the relevant metabolic pathway. [s:007] The critical gap was a pharmacological agent that could potently and specifically activate the farnesoid X nuclear receptor to modulate hepatic lipid metabolism and inflammation. [s:006][s:007]

## 3. What Solution Worked

Obeticholic acid (6-ethylchenodeoxycholic acid), a synthetic variant of the natural bile acid chenodeoxycholic acid, was tested as a potent farnesoid X nuclear receptor activator in the FLINT trial. [s:007] The trial was a multicentre, double-blind, placebo-controlled, parallel group, randomised clinical trial conducted at eight medical centres in the USA between March 16, 2011, and December 3, 2012. [s:002][s:009] A total of 283 patients with biopsy-proven non-cirrhotic non-alcoholic steatohepatitis were randomly assigned 1:1 to receive oral obeticholic acid (25 mg once daily) or placebo for 72 weeks. [s:002][s:011][s:017] The primary outcome was improvement in centrally scored liver histology, defined as a decrease in NAFLD activity score by at least 2 points without worsening of fibrosis. [s:002][s:013] In the primary intention-to-treat analysis, 50 (45%) of 110 patients in the obeticholic acid group had improved liver histology compared with 23 (21%) of 109 patients in the placebo group (relative risk 1·9, 95% CI 1·3–2·8; p=0·0002). [s:003][s:019] Obeticholic acid improved all components of the NAFLD activity score and fibrosis, though the proportion achieving full resolution of non-alcoholic steatohepatitis did not differ significantly between groups (22% vs 13%; p=0·08). [s:020][s:026]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Farnesoid X nuclear receptor activation initiates metabolic reprogramming.** When obeticholic acid binds to the farnesoid X nuclear receptor, it promotes insulin sensitivity, decreases hepatic gluconeogenesis and circulating triglycerides, and increases expression of hepatic scavenger receptors (SRB1) that accelerate reverse cholesterol transport. [s:006]
2. **Hepatic lipogenesis is suppressed.** Farnesoid X receptor activation decreases hepatic lipogenesis by down-regulating the transcription factor SREBP1c and increasing SIRT1, reducing fat accumulation in hepatocytes. [s:031]
3. **Bile acid synthesis is modulated.** A major function of farnesoid X receptor activation is to reduce bile acid synthesis by inhibiting the conversion of cholesterol to bile acids, which accounts for the observed changes in serum cholesterol concentrations during treatment. [s:031]
4. **Histological improvement follows.** The mean change in NAFLD activity score was −1·7 in the obeticholic acid group versus −0·7 in the placebo group (p<0·0001), with improvements in steatosis, hepatocellular ballooning, lobular inflammation, and fibrosis. [s:020]
5. **Serum aminotransferase levels decline.** Significant reductions in serum alanine aminotransferase and aspartate aminotransferase concentrations developed over the first 36 weeks and were sustained for the duration of treatment, reversing after discontinuation. [s:021]
6. **A key adverse effect emerges.** Pruritus was reported in 33 (23%) of 141 obeticholic acid-treated patients versus nine (6%) of 142 placebo-treated patients (p<0·0001), and treatment was associated with higher total serum cholesterol, higher LDL cholesterol, and lower HDL cholesterol. [s:024][s:023]

## 5. Concrete Walkthrough / Core Equation

Consider a simplified model of the primary outcome: the relative risk (RR) of histological improvement with obeticholic acid versus placebo. [d:toy_check] The FLINT trial reported that 50 of 110 patients in the obeticholic acid group improved, compared with 23 of 109 in the placebo group, yielding a relative risk of approximately 1·9. [s:019] We can verify this calculation deterministically using fixed arrays. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fixed trial data from FLINT primary histological outcome [s:019]
# Obeticholic acid group: 50 improved out of 110
# Placebo group: 23 improved out of 109
n_treated = 110
improved_treated = 50
n_placebo = 109
improved_placebo = 23

# Compute risk in each group
risk_treated = improved_treated / n_treated       # 50/110 ≈ 0.4545
risk_placebo = improved_placebo / n_placebo       # 23/109 ≈ 0.2110

# Compute relative risk
relative_risk = risk_treated / risk_placebo       # ≈ 2.154...

# The paper reports RR = 1.9 (95% CI 1.3–2.8) using Mantel-Haenszel
# stratified by clinical centre and diabetes status [s:015], which
# adjusts for stratification. The crude RR differs from the stratified
# estimate. We verify the crude computation is internally consistent.
assert abs(risk_treated - 50/110) < 1e-10, "Treated risk mismatch"
assert abs(risk_placebo - 23/109) < 1e-10, "Placebo risk mismatch"
assert relative_risk > 1.0, "RR should exceed 1 (treatment benefit)"
assert abs(relative_risk - (50*109)/(110*23)) < 1e-10, "RR formula check"
```

The Mantel-Haenszel stratified analysis [s:015] accounts for centre and diabetes status, producing the reported RR of 1·9, while the crude unstratified calculation yields a slightly different point estimate. [d:toy_check]

## 6. Verification & Where It Breaks

The FLINT trial was a multicentre, double-blind, placebo-controlled, randomised clinical trial with central histological scoring by expert liver pathologists, providing strong internal validity. [s:002][s:027] A planned interim analysis of alanine aminotransferase change at 24 weeks (relative change −24%, 95% CI −45 to −3) met the pre-specified criterion and supported trial continuation before end-of-treatment biopsies were performed. [s:002][s:014] The primary histological outcome showed a statistically significant improvement (p=0·0002) that was robust to prespecified sensitivity analyses adjusting for confounders including weight loss and multiple imputation for missing data. [s:019] However, several limitations temper the findings. [s:028] The trial did not track dose information for hyperlipidaemia interventions, and smoking history was not captured until midway through the trial. [s:028] Obeticholic acid treatment was associated with pruritus in 23% of patients, increases in total and LDL cholesterol, a modest decrease in HDL cholesterol, and increased hepatic insulin resistance as measured by HOMA at week 72. [s:024][s:023][s:022][s:037] The improvements in histological features, while significant, were not sufficient to move a significant proportion of patients from a diagnosis of definite or borderline non-alcoholic steatohepatitis to a diagnosis of not non-alcoholic steatohepatitis. [s:029][s:035] Long-term outcome studies are needed to determine whether the histological improvements translate into reduced progression to cirrhosis, liver-related mortality, or hepatocellular carcinoma, and to clarify the cardiovascular risk implications of the observed lipid changes. [s:035][s:037]
