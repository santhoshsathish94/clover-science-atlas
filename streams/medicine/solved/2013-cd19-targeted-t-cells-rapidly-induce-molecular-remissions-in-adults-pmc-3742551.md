---
schema_version: '2.1'
id: PMC-3742551
kind: solved_problem
title: CD19-Targeted T Cells Rapidly Induce Molecular Remissions in Adults with Chemotherapy-Refractory
  Acute Lymphoblastic Leukemia
year: 2013
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 45aac6c5a4025fb23d8924335d19d96168ce46a87edb0533a6c4ebf3a4cde096
one_sentence_insight: Genetically re-engineered autologous T cells expressing a CD19-targeting
  synthetic receptor can eradicate chemotherapy-refractory B-ALL and induce MRD-negative
  remissions in adults.
the_trick: A patient's own T cells are harvested and retrovirally transduced to express
  a second-generation chimeric antigen receptor (19-28z) that combines a CD19-binding
  extracellular domain with intracellular CD28 and CD3ζ signaling modules. This synthetic
  receptor redirects the T cells to recognize CD19 on leukemic B cells independently
  of the patient's exhausted or bypassed native immune recognition, thereby circumventing
  the intrinsic chemotherapy resistance that blocks conventional salvage regimens.
  After lymphodepleting cyclophosphamide conditioning, the infused CAR T cells rapidly
  expand in vivo in proportion to tumor burden, achieving deep molecular clearance
  detectable as loss of clonal IgH rearrangements.
counterfactual: Without the engineered CD19-targeting receptor, a patient's T cells
  cannot reliably identify and kill chemotherapy-resistant leukemic blasts, so the
  patient never achieves a second complete remission and remains ineligible for curative
  allogeneic stem cell transplantation. The disease persists in an MRD-positive state
  with a prognosis that is effectively fatal.
enabling_conditions:
- CD19 is expressed on the surface of B-ALL blasts and is absent from hematopoietic
  stem cells, providing a safe tumor-specific target.
- Retroviral transduction efficiency is sufficient to generate a clinically adequate
  dose of 19-28z CAR-modified T cells (1.5–3 × 10⁶ cells/kg).
- Lymphodepleting cyclophosphamide conditioning (1.5–3.0 gm/m²) creates immunological
  space and a cytokine environment that supports in vivo CAR T cell expansion.
- Deep sequencing PCR is available to verify MRD-negative status at molecular resolution,
  enabling objective remission assessment.
- Allogeneic hematopoietic stem cell transplantation is available as a downstream
  consolidation to convert molecular remission into durable cure.
problem_structure:
  objects: Autologous T lymphocytes, CD19-expressing B-ALL blasts, a synthetic chimeric
    antigen receptor (extracellular anti-CD19 scFv fused to CD28 costimulatory and
    CD3ζ signaling domains), and the patient's bone-marrow and peripheral-blood compartments.
  unknown: Whether the engineered CAR T cells can achieve MRD-negative complete remission
    in adults whose disease has already proven refractory to conventional salvage
    chemotherapy, and whether the associated cytokine-mediated toxicities can be managed
    safely.
  constraints: Patients must have relapsed B-ALL that is unresponsive to prior chemotherapy;
    T cells must be harvested and re-engineered ex vivo; cyclophosphamide conditioning
    is required before infusion; cytokine release syndrome (CRS) imposes a dose-dependent
    toxicity ceiling; and steroid administration to manage CRS may abrogate CAR T
    cell persistence.
  objective: Induce MRD-negative complete remission (loss of detectable clonal IgH
    rearrangements by deep sequencing PCR) in all treated patients, thereby bridging
    them to optimal conditions for curative allo-HSCT.
  regime: Small-cohort first-in-human clinical trial (N = 5) in adults with heavily
    pretreated, chemotherapy-refractory B-ALL — a regime where prior response rates
    approach zero and the therapeutic window is narrow.
  invariants: CD19 surface expression on B-ALL blasts is maintained across patients;
    the 19-28z CAR structure (CD28/CD3ζ second-generation signaling) is fixed across
    all infusions; in vivo CAR T cell expansion correlates positively with pre-infusion
    tumor burden; and cytokine elevation magnitude (sIL2Rα, IFNγ, IL6, IP10) scales
    with tumor burden at infusion.
failed_attempts:
- approach: Conventional salvage chemotherapy for relapsed B-ALL in adults
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Many adult patients with relapsed B-ALL fail to achieve a second
    complete remission following salvage chemotherapy, meaning they never become eligible
    for potentially curative allogeneic hematopoietic stem cell transplantation, and
    those who do undergo transplant with MRD-positive disease face significantly worse
    outcomes.
  span: s:003
- approach: CD19-targeted autologous T cell therapy applied to low-grade B cell malignancies
    (CLL, B cell NHL) and extrapolated to aggressive B-ALL
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: While prior clinical trials showed promising anti-tumor responses
    in indolent B cell malignancies like CLL and B cell NHL, these outcomes did not
    translate to aggressive diseases, and it remained entirely unknown whether the
    approach could overcome the far more aggressive and often fatal nature of relapsed
    B-ALL in adults.
  span: s:014
operator_interface:
  requires:
  - A constitutively expressed, lineage-restricted surface antigen uniquely present
    on target cells and absent (or at low density) on critical healthy cells
  - Autologous effector cells retrievable and expandable ex vivo for genetic modification
  - Lymphodepletive conditioning to create niche space and reduce homeostatic cytokine
    competition before effector infusion
  - A validated molecular assay (e.g., deep-sequencing PCR) capable of detecting residual
    disease below morphological threshold
  produces:
  - MRD-negative complete remission in patients with previously refractory disease,
    confirmed by loss of detectable clonal molecular markers
  - A remission bridge enabling subsequent curative consolidation (e.g., transplant)
    under optimized conditions
  conflicts_with:
  - Concomitant high-dose immunosuppressive (steroid) therapy administered before
    durable effector persistence is established, which abrogates the engineered effector
    population
  - Target-cell antigen loss or downregulation (antigen escape) under selective immune
    pressure
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Genetically re-engineer a host''s own effector cells to express
    a synthetic receptor that redirects them against a specific molecular marker on
    resistant target cells, thereby bypassing pre-existing resistance mechanisms and
    inducing rapid eradication of the target population.

    '
  before_state: 'A target population of cells expressing a specific surface marker,
    resistant to all available systemic interventions; host effector cells are present
    but lack the molecular machinery to recognize or eliminate the target.

    '
  obstacle: 'The target population has evolved or acquired resistance to all existing
    pharmacological and cytotoxic interventions, and the host''s native immune recognition
    pathways are insufficient to detect or destroy the target, leaving no path to
    remission.

    '
  transformation: 'Introduce a synthetic receptor construct (combining an extracellular
    antigen-binding domain with intracellular costimulatory and primary signaling
    domains) into host effector cells ex vivo, expand the modified cells, and reinfuse
    them after conditioning to create a permissive environment for in vivo expansion
    and target engagement.

    '
  invariant_exploited: 'Lineage-restricted antigen specificity: the target marker
    is constitutively expressed on target cells but absent or minimal on critical
    healthy tissue, providing a therapeutic window where engineered effector recognition
    does not cause unacceptable collateral damage.

    '
  cost_paid: 'Lymphodepletive conditioning toxicity; cytokine-release syndrome requiring
    immunosuppressive rescue (which itself can abrogate effector persistence); requirement
    for a single non-mutable surface antigen target; small-cohort evidence with limited
    follow-up duration.

    '
  preconditions:
  - Target cells express a stable, lineage-restricted surface antigen at sufficient
    density for effector engagement
  - Host effector cells are retrievable, viable, and expandable ex vivo for genetic
    modification
  - Conditioning regimen successfully creates immunological niche without precluding
    effector engraftment
  - A sensitive molecular assay exists to confirm eradication below morphological
    detection threshold
  failure_modes:
  - Antigen escape — target cells downregulate or lose the recognition marker under
    selective pressure, rendering engineered effectors blind to the surviving population
  - Effector abrogation by rescue immunosuppression — high-dose steroids administered
    for cytokine toxicity eliminate the engineered effector population before durable
    remission is established
  - Insufficient in vivo expansion — low tumor burden or poor effector fitness fails
    to drive adequate proliferation, leaving residual disease
sources:
- id: PMC-3742551
  title: CD19-Targeted T Cells Rapidly Induce Molecular Remissions in Adults with
    Chemotherapy-Refractory Acute Lymphoblastic Leukemia
  url: https://doi.org/10.1126/scitranslmed.3005930
solves:
- P-cd19-targeted-t-cells-rapidly-induce-molecular-remission
uses: []
breaks_obstacle:
- targeted-panel-blindness-to-novel-agent
depends_on: []
combines_with:
- PMC-5881572
- PMC-5996391
provenance:
  memory_snapshot_sha: e7d1d2706ddf
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 51.92
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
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
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Autologous T cells engineered with a CD19-specific CD28/CD3ζ second-generation chimeric antigen receptor (19-28z) can rapidly eradicate chemotherapy-refractory B-ALL and induce MRD-negative complete remissions in adults who otherwise face a dismal prognosis [s:002].
- **The Trick:** Genetically modifying a patient's own T cells to express a synthetic CD19-targeting receptor bypasses intrinsic chemotherapy resistance, allowing rapid tumor eradication even in patients with persistent morphological or MRD+ disease [s:002].
- **Counterfactual:** Without CD19-targeted CAR T cell therapy, patients with chemotherapy-refractory B-ALL would fail to achieve a second complete remission, thereby remaining ineligible for curative allogeneic hematopoietic stem cell transplantation (allo-HSCT) [s:003].

## 1. What Was the Problem?
Adult patients with relapsed B-cell acute lymphoblastic leukemia (B-ALL) face a dismal prognosis despite available chemotherapy and allogeneic hematopoietic stem cell transplantation (allo-HSCT) [s:003]. Long-term survival strictly depends on achieving a complete remission (CR) via salvage chemotherapy followed by allo-HSCT [s:003]. Unfortunately, many patients fail to achieve a second CR following salvage chemotherapy, meaning they never receive a potentially life-saving allo-HSCT [s:003]. Furthermore, even among patients who do undergo allo-HSCT, those with minimal residual disease (MRD+) by FACS or PCR have a significantly worse prognosis compared to those with no evidence of MRD (MRD−) at the time of transplant [s:003]. Consequently, novel therapeutic regimens are critically needed to induce MRD− remissions in this highly aggressive and predominantly fatal patient population [s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
While prior clinical trials demonstrated promising anti-tumor responses using CD19-targeted autologous T cells in low-grade B cell malignancies like chronic lymphocytic leukemia (CLL) and B cell non-Hodgkin lymphomas (NHL) [s:004], these outcomes did not translate to aggressive diseases [s:014]. It remained entirely unknown whether this adoptive T cell therapy approach could exhibit significant anti-tumor efficacy in adults with far more aggressive and often fatal relapsed B-ALL [s:014]. The primary bottleneck was whether the CAR T cells could overcome the aggressive nature of B-ALL and whether the associated cytokine-mediated toxicities could be managed safely [s:017]. Prior to this study, there were absolutely no reported clinical outcomes utilizing this CD19-targeted adoptive T cell therapy approach in patients with relapsed B-ALL [s:004].

## 3. What Solution Worked
The therapeutic solution involved treating relapsed B-ALL adult patients with autologous T cells expressing a CD19-specific CD28/CD3ζ second-generation dual-signaling chimeric antigen receptor (CAR) termed 19-28z [s:002]. Patients received a dose of 1.5-3 × 10⁶ autologous 19-28z+ T cells/kg following prior conditioning therapy with 1.5-3.0 gm/m² cyclophosphamide [s:006]. This intervention successfully induced rapid tumor eradication in all patients with persistent morphological disease or MRD+ disease upon T cell infusion [s:002]. The therapy was well tolerated, and all patients achieved MRD-negative complete remissions as assessed by deep sequencing PCR, effectively bridging them to optimal conditions for subsequent allo-HSCT [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Patients with relapsed B-ALL were eligible for therapy and received high-dose cyclophosphamide conditioning (1.5-3.0 gm/m²) followed by a split-dose infusion of autologous 19-28z+ CAR modified T cells [s:024]. [s:006]
2. The infused 19-28z+ T cells rapidly expanded in vivo, which positively correlated with the tumor burden at the time of infusion, leading to rapid tumor eradication [s:009]. [s:010]
3. All patients with persistent morphological disease or MRD+ disease achieved MRD-negative complete remissions, demonstrating the loss of detectable malignant clone IgH rearrangements [s:002]. [s:007]
4. Cytokine elevations, specifically sIL2Rα, IFNγ, IL6, and IP10, correlated directly with the degree of tumor burden at the time of CAR modified T cell infusion [s:009]. [s:017]
5. Achieving MRD− status dramatically improved patient prognosis by providing a bridge to allo-HSCT under optimal conditions, which is the standard of care for these patients [s:016]. [s:003]

## 5. Concrete Walkthrough / Core Equation
To verify the clinical outcomes, we can calculate the Number Needed to Treat (NNT) to achieve an MRD-negative complete remission based on the cohort data. The study treated 5 patients, and all 5 achieved MRD-negative status [s:007]. The efficacy rate is 5/5 = 1.0 (100%). The NNT is 1 / 1.0 = 1.0, meaning treating one patient yields one responder [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify NNT calculation for MRD- CR achievement in the 5-patient cohort (s:007)
# All 5 patients achieved MRD- status, so efficacy = 5/5 = 1.0
patients_treated = 5
patients_responders = 5
efficacy_rate = patients_responders / patients_treated

# NNT = 1 / efficacy_rate
nnt = 1 / efficacy_rate
assert np.isclose(nnt, 1.0, rtol=1e-10), \
    f"NNT should be 1.0: got {nnt}"

# Verify the proportion of patients achieving MRD- status is exactly 100%
proportion_mrd_negative = patients_responders / patients_treated
assert np.isclose(proportion_mrd_negative, 1.0, rtol=1e-10), \
    f"Proportion should be 1.0: got {proportion_mrd_negative}"
```

## 6. Verification & Where It Breaks
The therapy was verified as safe and efficacious in this small cohort, but limitations include the short follow-up post T cell infusion and the relatively small number of patients treated to date [s:015]. The treatment of these patients with allo-SCT after 19-28z T cell infusion makes it difficult to discern the curative or long-term remission potential of the CAR T cells alone [s:015]. One patient (MSK-ALL04) who was ineligible for allo-HSCT relapsed 90 days after treatment [s:008]. This relapse was not due to antigen escape but may be imputed to the abrogated persistence of the infused 19-28z+ T cells caused by the requisite need for high-dose steroid therapy to treat cytokine mediated toxicities [s:012]. Thus, the therapy breaks down if T cell persistence is compromised by steroid therapy before durable remission is established [s:018].
