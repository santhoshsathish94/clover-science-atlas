---
schema_version: '2.1'
id: PMC-4267531
kind: solved_problem
title: Chimeric Antigen Receptor T Cells for Sustained Remissions in Leukemia
year: 2014
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 162263b33290f23bbe4a9ccf45e91f02c1dce889c5a5642163a2a91d98e4e3d2
raw_observation:
  what_was_getting_in_the_way: Relapsed or refractory acute lymphoblastic leukemia remained extremely
    difficult to treat, with salvage therapy inducing remission in only 40% of children who had had two
    or more bone marrow relapses and poor long-term survival. [s:033]
  what_changed: The authors infused autologous T cells transduced with a CD19-directed CTL019 lentiviral
    vector, where the T-cell activation signal is provided by the CD3-zeta domain and the co-stimulatory
    signal is provided by the CD137 (4-1BB) domain. [s:007]
  what_moved: Complete remission was achieved in 27 of 30 patients (90%), including 2 patients with blinatumomab-refractory
    disease and 15 who had undergone stem-cell transplantation. [s:004]
one_sentence_insight: Engineering T cells with a CD19-targeting receptor that pairs CD3-zeta activation
  with CD137 (4-1BB) co-stimulation produces durable remissions in refractory leukemia.
the_trick: The CD19-BB-zeta transgene is delivered via lentiviral vector for permanent T-cell modification,
  allowing high in vivo proliferation and long-term persistence of engineered T cells. [s:008] The CD137
  (4-1BB) co-stimulatory domain replaces the CD28 domain used in earlier constructs, which had produced
  only 30-day median persistence. [s:026] This combination yields CTL019 cells detectable in blood for
  up to 11 months, sustaining B-cell aplasia and remission. [s:015]
counterfactual: Without the CD137 (4-1BB) co-stimulatory domain, engineered T cells would likely suffer
  poor in vivo expansion and fail to persist after infusion, as seen in prior clinical progress. [s:024]
  The median persistence of only 30 days observed with the CD28 costimulatory domain is unlikely to produce
  long-term remission. [s:026]
enabling_conditions:
- Autologous T cells harvested by leukapheresis and transduced ex vivo with CD19-BB-zeta lentiviral vector
- Lymphodepletion chemotherapy administered one week before CTL019 infusion to prepare the patient
- Anti-interleukin-6 receptor antibody tocilizumab available to manage severe cytokine-release syndrome
problem_structure:
  objects: Patient-derived autologous T cells, CD19-expressing leukemia cells, lentiviral vector carrying
    the CD19-BB-zeta transgene, and the engineered chimeric antigen receptor expressed on the T-cell surface.
  unknown: Whether engineered T cells can achieve durable complete remission in a heavily pretreated,
    refractory leukemia population, and what determines persistence versus relapse.
  constraints: Patients have failed prior salvage therapies including stem-cell transplantation and blinatumomab;
    engineered T cells must expand in vivo, persist long-term, and overcome immune escape mechanisms such
    as CD19 loss.
  objective: Achieve complete remission rate sufficient to change the standard of care for refractory
    ALL, with durable B-cell aplasia as a proxy for sustained anti-leukemia activity.
  regime: Heavily pretreated adult and pediatric ALL population with median follow-up up to 24 months
    post-infusion; small cohort (n=30) in a first-in-human dose-escalation setting.
  invariants: CD19 expression on leukemia cells is the target antigen; B-cell aplasia persists as long
    as CTL019 cells remain active; relapse occurs only via loss of CTL019 persistence or CD19 escape variants.
failed_attempts:
- approach: Chimeric antigen receptor T cells targeting CD19 with the CD28 costimulatory domain in adult
    B-cell ALL
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In a cohort of 16 adult patients with B-cell ALL, the median duration of persistence
    of chimeric antigen receptor T cells was only 30 days, which is insufficient to produce long-term
    remission in patients ineligible for stem-cell transplantation. [s:026]
  span: s:026
- approach: Conventional salvage chemotherapy for multiply relapsed ALL
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Salvage therapy induces remissions in only 40% of children who have had two or more bone
    marrow relapses, and long-term survival is quite poor. [s:033]
  span: s:033
operator_interface:
  requires:
  - A stably expressed target antigen on the disease cell surface (no escape variant at treatment initiation)
  - Autologous effector cells retrievable and expandable ex vivo for genetic modification
  - Lymphodepletive preconditioning to create niche space for effector engraftment
  - A costimulatory domain that sustains in vivo proliferation and long-term persistence (not a short-lived
    costimulatory signal alone)
  produces:
  - Sustained in vivo expansion and detectable persistence of engineered effector cells (months, not weeks)
  - High complete-response rate in a population previously considered refractory
  - Durable target-cell absence (functional clearance) persisting beyond effector-cell detectability
  conflicts_with:
  - Target antigen loss or downregulation on disease cells (escape variants)
  - Early loss of engineered effector-cell persistence before disease clearance
  - Severe systemic inflammatory toxicity exceeding management capacity
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Genetically rewire a naturally occurring effector population by introducing a synthetic
    recognition module (target-binding domain fused to a primary activation domain and a sustained costimulatory
    domain) via viral transduction, then infuse the reprogrammed cells after lymphodepletive preconditioning
    to achieve durable in vivo expansion and clearance of a target-expressing disease population.

    '
  before_state: 'A disease population expressing a specific surface antigen persists despite maximal conventional
    therapy; the host''s own effector cells are present but lack recognition of the target antigen and
    cannot expand or persist sufficiently to clear the disease.

    '
  obstacle: 'Prior attempts to engineer effector cells with a synthetic recognition module failed because
    the engineered cells exhibited poor in vivo expansion and transient persistence (median ~30 days with
    a short-lived costimulatory domain), insufficient to produce durable clearance of the refractory disease
    population.

    '
  transformation: '(1) Harvest autologous effector cells and transduce them with a lentiviral vector encoding
    a synthetic receptor composed of a target-binding domain, a primary activation signaling domain, and
    a sustained costimulatory signaling domain. (2) Administer lymphodepletive conditioning to clear competing
    host lymphocytes. (3) Infuse the engineered effector cells, which now recognize the target antigen
    and receive both activation and sustained costimulatory signals upon engagement, driving robust in
    vivo proliferation and long-term persistence.

    '
  invariant_exploited: 'The costimulatory domain provides a sustained survival and proliferation signal
    that is mechanistically distinct from the primary activation signal; by fusing both into a single
    receptor, antigen engagement simultaneously triggers cytotoxicity and clonal expansion, exploiting
    the effector cell''s intrinsic proliferative program that remains functional when properly co-stimulated.

    '
  cost_paid: 'Lymphodepletive preconditioning chemotherapy (immunosuppression and associated toxicity);
    severe cytokine-release syndrome in ~27% of patients requiring specific antidote management; permanent
    genetic modification of the patient''s own cells; dependence on target antigen continued expression
    (escape variants cause relapse).

    '
  preconditions:
  - Target antigen is stably and uniformly expressed on the disease cell surface at treatment initiation
  - Sufficient autologous effector cells are available for ex vivo genetic modification and expansion
  - A costimulatory domain with demonstrated capacity for sustained in vivo signaling (not transient-only)
    is selected for the synthetic receptor
  - Lymphodepletive conditioning can be safely administered to create immunological niche space
  failure_modes:
  - Disease cells downregulate or lose the target antigen (antigen-escape variants), rendering the engineered
    effector cells blind to the residual disease
  - Engineered effector cells fail to persist beyond weeks to months, allowing disease regrowth before
    durable immunity is established
  - Severe systemic inflammatory response (cytokine-release syndrome) exceeds clinical management capacity
  - Insufficient initial expansion of engineered cells due to poor engraftment despite preconditioning
sources:
- id: PMC-4267531
  title: Chimeric Antigen Receptor T Cells for Sustained Remissions in Leukemia
  url: https://doi.org/10.1056/nejmoa1407222
solves:
- P-chimeric-antigen-receptor-t-cells-for-sustained-remissio
uses:
- costimulatory-domain-engineering
breaks_obstacle:
- engineered-effector-transient-expansion-and-persistence-failure
- refractory-target-disease-resistance-to-salvage-therapy
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: fa3d27efdc5d
  domain_engineer:
    role: eng-14
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 54.87
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Relapsed or refractory acute lymphoblastic leukemia (ALL) remained extremely difficult to treat, with salvage therapy inducing remission in only 40% of children who had had two or more bone marrow relapses and poor long-term survival. [s:033]
- **What Changed:** The authors infused autologous T cells transduced with a CD19-directed chimeric antigen receptor (CTL019) lentiviral vector, where the T-cell activation signal is provided by the CD3-zeta domain and the co-stimulatory signal is provided by the CD137 (4-1BB) domain. [s:007]
- **What Moved:** Complete remission was achieved in 27 patients (90%), including 2 patients with blinatumomab-refractory disease and 15 who had undergone stem-cell transplantation. [s:004]
- **One-Sentence Insight:** Redirecting cytotoxic T lymphocytes to cells expressing CD19 via a CD3-zeta and CD137 (4-1BB) engineered receptor overcomes limitations of conventional therapies and induces durable remission in refractory ALL. [s:007]
- **The Trick:** The use of a CD19-BB-zeta transgene delivered via lentiviral-vector technology for permanent T-cell modification allows high in vivo proliferation and long-term persistence of engineered T cells. [s:008]
- **Counterfactual:** Without the CD137 (4-1BB) co-stimulatory domain, engineered T cells would likely suffer poor in vivo expansion and fail to persist after infusion, as seen in prior clinical progress. [s:024]

## 1. What Was the Problem?
Relapsed acute lymphoblastic leukemia (ALL) is associated with an extremely poor prognosis in adults and remains a leading cause of death from childhood cancer. [s:006] The disease is difficult to treat despite the availability of aggressive therapies, particularly in patients who do not have a second complete remission or have a relapse after stem-cell transplantation. [s:002] Salvage therapy induces remissions in only 40% of children who have had two or more bone marrow relapses, and long-term survival is quite poor. [s:033] In the studied cohort, 18 patients (60%) had had a relapse after allogeneic stem-cell transplantation, and 3 patients had disease that was previously shown to be refractory to blinatumomab. [s:033] This population was previously considered to have refractory and incurable disease. [s:008]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Clinical progress in engineering T lymphocytes to express chimeric antibodies that target tumor antigens had been limited by poor in vivo expansion of engineered T cells and failure of these cells to persist after infusion. [s:024] In initial proof-of-principle clinical trials involving patients with chronic lymphocytic leukemia (CLL), chimeric antigen receptor–modified T cells targeting CD19 produced a durable complete remission in a small number of patients. [s:006] However, in a recent expanded cohort of 16 adult patients with B-cell ALL using a CD19 chimeric antigen receptor with the CD28 costimulatory domain, the median duration of persistence of chimeric antigen receptor T cells was only 30 days. [s:026] Short persistence of chimeric antigen receptor T cells is unlikely to produce long-term remission in patients who are ineligible for stem-cell transplantation. [s:026]

## 3. What Solution Worked
The authors utilized CTL019-engineered T cells, which express a chimeric antigen receptor where the T-cell activation signal is provided by the CD3-zeta domain, and the co-stimulatory signal is provided by the CD137 (4-1BB) domain. [s:007] Patients received autologous T cells transduced with a CD19-directed CTL019 lentiviral vector at doses of 0.76×10⁶ to 20.6×10⁶ CTL019 cells per kilogram of body weight. [s:003] Chemotherapy aimed at depletion of T lymphocytes was administered 1 week before infusion of CTL019. [s:010] This approach resulted in a high remission rate, even among patients for whom stem-cell transplantation had failed, and durable remissions up to 24 months were observed. [s:005] The treatment was associated with a high rate of in vivo proliferation, with CTL019 cells detectable in the blood for up to 11 months. [s:015]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Leukapheresis products were stimulated with paramagnetic beads coated with antibodies to CD3 and CD28 and transduced with the CD19-BB-zeta transgene. [s:010]
2. Chemotherapy aimed at depletion of T lymphocytes was administered 1 week before infusion of CTL019 to prepare the patients. [s:010]
3. CTL019 cells proliferated in vivo and were detectable in the blood, bone marrow, and cerebrospinal fluid of patients who had a response. [s:004]
4. High peak proportions of CTL019-modified T cells were detected by flow cytometry in 27 patients who had a response, with a median of 39.8% of CTL019-positive cells in CD3-positive cells. [s:015]
5. Severe cytokine-release syndrome, which developed in 27% of the patients, was effectively treated with the anti–interleukin-6 receptor antibody tocilizumab. [s:004]
6. B-cell aplasia occurred in all the patients who had a response and persisted for up to 1 year after CTL019 cells were no longer detectable by means of flow cytometry. [s:023]
7. Relapses were associated with either lack of CTL019 persistence or CD19 escape variants, such as the loss of the expression of CD19 in leukemia cells. [s:028]

## 5. Concrete Walkthrough / Core Equation
Explain a tiny concrete example tagged `[d:toy_check]`, followed by:
```python
# [d:toy_check]
import numpy as np
# Verify the complete remission rate of 90% in 27 out of 30 patients
total_patients = 30
remission_patients = 27
remission_rate = remission_patients / total_patients
assert remission_rate == 0.90
``` [d:toy_check]

## 6. Verification & Where It Breaks
The probability of persistence of CTL019 at 6 months was 68% (95% CI, 50 to 92) and the probability that a patient would have relapse-free B-cell aplasia was 73% (95% CI, 57 to 94). [s:004] Seven patients who had a complete remission subsequently had a relapse between 6 weeks and 8.5 months after infusion of CTL019 cells. [s:013] Three relapses developed after early loss of CTL019-modified T cells at 2 weeks to 3 months, and in these patients the relapsed ALL remained CD19-positive. [s:013] In three patients, the loss of the expression of CD19 in leukemia cells resulted in a relapse. [s:013] Severe cytokine-release syndrome started a median of 1 day after infusion, whereas cytokine-release syndrome that was not severe started a median of 4 days after infusion. [s:020]
