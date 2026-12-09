---
schema_version: '2.1'
id: PMC-7065359
kind: solved_problem
title: 'T cells expressing CD19 chimeric antigen receptors for acute lymphoblastic
  leukaemia in children and young adults: a phase 1 dose-escalation trial'
year: 2014
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 38fc94b9befab55b706fadd808c43c700317df449e08369a3a6bc2c4311b7807
one_sentence_insight: Engineering patient T cells with a CD19-targeted receptor achieves
  70% remission in children with chemotherapy-resistant leukaemia, a population with
  under 10% historical survival.
the_trick: A patient's own T cells are harvested, retrovirally engineered in 11 days
  to express a synthetic receptor that fuses an anti-CD19 antibody fragment to intracellular
  TCRζ and CD28 signalling domains, then expanded and reinfused after a fixed fludarabine/cyclophosphamide
  lymphodepletion bridge. This gives the immune system a new, uniform way to recognise
  and kill CD19-expressing blasts, bypassing the chemotherapy resistance that had
  stalled progress for two decades.
counterfactual: Without the CAR engineering step, the patient's own T cells cannot
  recognise CD19 on leukaemic blasts, leaving refractory B-ALL patients with fewer
  than 10% survival and no new therapeutic options after two decades of stagnant outcomes.
enabling_conditions:
- Retroviral vector (MSGV-FMC6₃–₂₈Z) achieving ~66% CAR transduction efficiency in
  a rapid 11-day clinical-grade manufacturing protocol
- Fixed fludarabine/cyclophosphamide lymphodepletion conditioning creating immunological
  space for CAR T-cell engraftment
- 3+3 dose-escalation design establishing a tolerable maximum tolerated dose of 1×10⁶
  CAR⁺ T cells per kg
- Availability of tocilizumab and corticosteroids to manage grade 3–4 cytokine release
  syndrome reversibly
- Consecutive enrolment with intention-to-treat analysis enabling reproducible efficacy
  estimation
problem_structure:
  objects: Autologous T cells from heavily pretreated patients, a retroviral transfer
    vector encoding a chimeric antigen receptor (anti-CD19 scFv + TCRζ + CD28), lymphodepleting
    chemotherapy agents, and the patient's own circulating B-ALL blasts expressing
    CD19 surface antigen.
  unknown: The maximum tolerated dose, intention-to-treat complete response rate,
    toxicity profile, and in-vivo biological correlates (CAR T-cell expansion kinetics,
    CSF trafficking, cytokine biomarkers) of a standardised CAR T-cell infusion protocol.
  constraints: Patients are refractory or relapsed after all standard chemotherapy;
    T-cell quality is degraded by prior cytotoxic therapy; CAR transduction efficiency
    is variable (~66%); disease burden varies widely; CNS sanctuary sites require
    independent trafficking; CD19 antigen loss provides an escape route for blasts.
  objective: Establish a safe, feasible, and efficacious single-infusion CAR T-cell
    therapy protocol with a defined MTD, reproducible manufacturing pipeline, and
    intention-to-treat response rate sufficient to justify a phase 2 trial and bridge
    to HSCT.
  regime: Phase 1 dose-escalation in a small consecutive cohort (N=21) of children
    and young adults with heavily pretreated B-ALL; heavily immunosuppressed, chemotherapy-refractory
    population with limited T-cell reserve and high disease burden variability.
  invariants: CD19 surface expression on B-lineage blasts is the target antigen; CAR
    T-cell in-vivo expansion follows a 1–2.5 log trajectory peaking near day 14; CRS
    severity scales with expansion magnitude and correlates with plasma IL-6 and IFNγ;
    B-cell aplasia is transient with haematogone recovery by day 28 in most responders.
failed_attempts:
- approach: Standard cytotoxic chemotherapy including clofarabine (most recent FDA-approved
    ALL drug, 2004)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Clofarabine achieved complete response rates of only 8–20% in published
    series, and outcomes for refractory B-ALL had not improved substantially in two
    decades, indicating that the chemosensitivity ceiling had been reached for this
    heavily pretreated population.
  span: s:034
- approach: Prior CAR T-cell case series in B-cell lymphoma, CLL, and B-ALL (e.g.,
    Davila et al. in adult ALL)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Existing case reports used heterogeneous chemotherapy regimens, small
    uncontrolled numbers, and lacked intention-to-treat analysis; for example, two
    Davila patients were already MRD-negative from chemotherapy, confounding the true
    contribution of CAR therapy to observed responses.
  span: s:006
- approach: Prophylactic intrathecal chemotherapy for CNS relapse prevention
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: CNS relapse remained a persistent problem despite prophylactic intrathecal
    chemotherapy, with no new therapies developed in decades and substantial short-term
    and long-term CNS toxicity from existing approaches, leaving the CNS sanctuary
    effectively untreated.
  span: s:035
operator_interface:
  requires:
  - Target antigen must be constitutively and homogeneously expressed on all cells
    of the target population
  - Patient effector cells must retain sufficient proliferative capacity after prior
    cytotoxic therapy to permit ex vivo expansion
  - A lymphodepletive conditioning regimen must be deliverable to create immunological
    space for expanded population
  - A dose-limiting toxicity threshold must be definable via a sequential escalation
    rule (e.g., 3+3)
  produces:
  - A self-amplifying effector population that expands in vivo upon antigen encounter
    and clears antigen-positive targets
  - A dose-dependent, reversible cytokine release syndrome with a predictable biomarker
    trajectory (CRP tracking IL-6)
  - On-target off-tissue depletion of all antigen-expressing normal cells (reversible
    B-cell aplasia)
  conflicts_with:
  - Antigen-negative escape variants under selective pressure from the engineered
    effector population
  - Prior chemotherapy that irreversibly impairs effector cell proliferative capacity
    below manufacturing threshold
  - Overwhelming disease burden that saturates effector expansion and drives severe
    irreversible toxicity
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Genetically re-engineer a self-replicating effector population to
    express a synthetic recognition module targeting a specific surface antigen, deplete
    the existing effector niche to permit engraftment, and infuse the expanded population
    to achieve in vivo amplification and selective clearance of antigen-bearing targets.

    '
  before_state: 'A population of target-bearing cells that is invisible to the host''s
    existing effector cells due to immune evasion or tolerance, with no remaining
    therapeutic modality capable of selective elimination.

    '
  obstacle: 'The host effector compartment cannot recognise or respond to the target
    population, and prior cytotoxic therapies have exhausted non-specific killing
    options, leaving a therapeutic window with no selective mechanism of action.

    '
  transformation: '(1) Harvest effector cells and transduce them with a vector encoding
    a synthetic receptor (extracellular recognition domain fused to intracellular
    activation and costimulatory signalling domains). (2) Administer a lymphodepletive
    conditioning regimen to eliminate competing host effector cells and create niche
    space. (3) Infuse the engineered effector population, which undergoes in vivo
    antigen-driven clonal expansion and selectively eliminates antigen-bearing targets.

    '
  invariant_exploited: 'The target antigen is constitutively and uniformly expressed
    on all cells of the target population, providing a stable recognition signature
    that cannot be downregulated without conferring a selective escape advantage —
    yet remains exploitable as a binary recognition criterion for the synthetic receptor.

    '
  cost_paid: 'Complete depletion of the normal counterpart expressing the target antigen
    (on-target off-tissue effect); dose-dependent systemic inflammatory toxicity requiring
    biomarker-guided intervention; dependence on residual effector cell fitness after
    prior therapy; loss of specificity at the population level (all antigen-positive
    cells, regardless of pathological status, are eliminated).

    '
  preconditions:
  - Target antigen is constitutively expressed on all cells of the target population
    and on a known set of normal cells
  - Patient effector cells retain sufficient proliferative capacity to permit ex vivo
    manufacturing above a minimum viable dose
  - A lymphodepletive conditioning regimen can be safely administered to create immunological
    niche space
  - A sequential dose-escalation framework with a definable dose-limiting toxicity
    threshold is available to establish maximum tolerated dose
  failure_modes:
  - Antigen-negative escape via loss-of-function mutation or lineage switching in
    the target population under selective pressure
  - Insufficient effector cell fitness from prior cytotoxic therapy preventing manufacturing
    above minimum viable dose
  - Overwhelming disease burden saturating in vivo expansion and driving dose-limiting
    or lethal systemic inflammation
  - Target antigen expression on critical normal tissue rendering the on-target off-tissue
    toxicity unacceptable
sources:
- id: PMC-7065359
  title: 'T cells expressing CD19 chimeric antigen receptors for acute lymphoblastic
    leukaemia in children and young adults: a phase 1 dose-escalation trial'
  url: https://doi.org/10.1016/s0140-6736(14)61403-3
solves:
- P-t-cells-expressing-cd19-chimeric-antigen-receptors-for-a
uses:
- ordinal-severity-staging
breaks_obstacle:
- targeted-panel-blindness-to-novel-agent
depends_on: []
combines_with:
- PMC-4684949
provenance:
  memory_snapshot_sha: fb957e4d49a5
  domain_engineer:
    role: eng-14
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.75
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Autologous T cells engineered with a CD19-CAR (anti-CD19 scFv + TCRζ + CD28 signalling domains) achieve a 70% complete response rate in heavily pretreated children and young adults with refractory B-ALL, a population with historical survival below 10%, proving that engineered cellular immunotherapy can serve as an effective bridge to haematopoietic stem-cell transplantation. [s:005] [s:002] [s:031]
- **The Trick:** A rapid 11-day manufacturing process produces clinical-grade CAR T cells from a single leukapheresis, preceded by a fixed fludarabine/cyclophosphamide lymphodepletion bridge, enabling a single infusion at a defined maximum tolerated dose of 1 × 10⁶ CAR⁺ T cells per kg — making the therapy feasible for 90% of enrolled patients. [s:002] [s:010] [s:009] [s:019]
- **Counterfactual:** Without the CAR engineering step — fusing an anti-CD19 scFv to intracellular TCRζ and CD28 signalling domains — the patient's own T cells would lack the ability to recognise CD19 on leukaemic blasts, leaving refractory B-ALL patients with dismal survival rates of less than 10% and no new therapeutic options after two decades of stagnant outcomes. [s:006] [s:005]

## 1. What Was the Problem?

B-precursor acute lymphoblastic leukaemia (B-ALL) is the most common childhood malignancy, with about 90% survival for newly diagnosed patients, but those who relapse or are refractory to standard chemotherapy face dismal survival rates of less than 10%, and outcomes for these patients have not improved substantially in the last two decades [s:005]. Adults with B-ALL fare even worse due to subtypes with less chemosensitivity [s:005]. Prior to this trial, case series had reported antitumour effects of CD19-directed CAR T cells in B-cell lymphoma, chronic lymphocytic leukaemia, and B-ALL, but no intention-to-treat analysis of consecutively enrolled patients treated with a consistent regimen existed [s:006]. The critical unknowns were feasibility of manufacturing, toxicity profile, maximum tolerated dose, response rate, and biological correlates of response — all essential for translating anecdotal case reports into a reproducible clinical therapy [s:001]. Without these data, the field could not determine whether CAR T-cell therapy was safe enough or effective enough to pursue as a standard therapeutic strategy.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Patients with primary or recurrent refractory B-ALL who fail to achieve MRD-negative remission with cytotoxic chemotherapy have dismal survival rates of less than 10%, and outcomes had not improved substantially in the last two decades [s:005]. The most recent FDA-approved drug for ALL before this work, clofarabine (approved 2004), showed complete response ranging from 8% to 20% in published series [s:034]. Existing CAR T-cell case series, while promising, suffered from heterogeneous chemotherapy regimens, small numbers, and lack of intention-to-treat analysis — for example, the Davila et al. report in adult ALL did not provide an intention-to-treat analysis, used varying chemotherapy regimens, and included two patients already rendered MRD-negative by chemotherapy, potentially confounding the role of CAR therapy [s:034]. CNS relapse remained a persistent problem even with prophylactic intrathecal chemotherapy, with no new therapies developed in decades and substantial short-term and long-term CNS toxicity from existing approaches [s:035]. The bottleneck was not merely efficacy but the absence of a standardised, feasible, and tolerable manufacturing-and-dosing protocol that could be applied uniformly across a consecutively enrolled patient population.

## 3. What Solution Worked

The solution combined four elements into a single protocol: (1) autologous T-cell collection via leukapheresis, (2) retroviral transduction with an MSGV-FMC6₃–₂₈Z vector encoding a CD19-CAR incorporating an anti-CD19 single-chain variable fragment plus TCRζ and CD28 signalling domains, completed in 11 days [s:002] [s:010], (3) lymphodepletion with fludarabine 25 mg/m²/day on days −4 to −2 and cyclophosphamide 900 mg/m²/day on day −2 [s:011], and (4) a single infusion of CD19-CAR T cells at the maximum tolerated dose of 1 × 10⁶ CAR⁺ T cells per kg, established via a 3 + 3 dose-escalation design [s:009] [s:011]. The therapy achieved a 66·7% (14/21) intention-to-treat complete response rate, rising to 70% (95% CI 45·7–88·1) in B-ALL patients, with 60% achieving MRD-negative complete response [s:025]. All toxicities were fully reversible, with grade 4 cytokine release syndrome occurring in only 14% of patients and managed with supportive care, tocilizumab, or corticosteroids [s:003] [s:021]. Ten of twelve MRD-negative responders proceeded to HSCT and all remained disease-free at a median follow-up of 10 months [s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Leukapheresis and rapid manufacturing.** Peripheral blood mononuclear cells are collected by leukapheresis, and CAR T-cell manufacturing begins the same day, completing in 11 days using a clinical-grade retroviral vector (MSGV-FMC6₃–₂₈Z). Cells are released only if they meet FDA-directed criteria for viability, sterility, percent CAR transduction, and absence of replication-competent retrovirus by PCR [s:010]. Mean CAR transduction efficiency was 66·0% (95% CI 55·1–76·8) [s:019].

2. **Lymphodepletion conditioning.** Patients receive fludarabine and cyclophosphamide before infusion, creating immunological space for the expanded CAR T-cell population. Cells are infused over 30 minutes on day 0, with a 7-day delay permitted for resolution of intercurrent conditions [s:011].

3. **In vivo expansion and blast clearance.** After infusion, CAR T cells undergo 1–2·5 log expansion during the first 1–2 weeks, peaking around day 14, which coincides with disappearance of circulating blasts in responding patients [s:027] [s:033]. This expansion correlates significantly with both anti-leukaemic efficacy (p=0·0042) and cytokine release syndrome severity (p=0·00011) [s:028].

4. **Cytokine release syndrome as a dose-dependent, reversible toxicity.** CRS begins a median of 4 days after infusion (range 1–7 days) and lasts a mean of 4·8 days (range 1–9 days) [s:021]. Severe CRS (grade 3–4) is associated with significantly higher plasma IL-6 (Hodges-Lehmann difference 434·2, p=0·0002) and IFNγ (1367·8, p=0·0002) concentrations [s:029]. Peak IL-6 correlates strongly with peak C-reactive protein (Spearman r=0·81), suggesting CRP as a predictive biomarker [s:030]. All toxicities were fully reversible and managed with supportive care, tocilizumab, or tocilizumab plus corticosteroids [s:021].

5. **CNS trafficking and clearance.** CD19-CAR T cells trafficked to the CSF, with 11 of 17 patients with adequate CSF specimens showing detectable CAR T cells (median 2790 absolute CAR T cells). Patients who developed neurotoxicity had significantly higher CSF CAR T-cell concentrations (p=0·0039). Two patients with CNS leukaemia at infusion had their CNS disease disappear coincident with a rise in CSF CAR T cells [s:026] [s:022].

6. **B-cell aplasia and recovery.** 12 of 14 responding patients had undetectable circulating B cells nadiring between days 14 and 28, but B-cell recovery (haematogones) was recorded in 13 patients at day 28 or shortly thereafter, and prolonged B-cell aplasia did not occur [s:024] [s:004].

## 5. Concrete Walkthrough / Core Equation

The dose-escalation used a 3 + 3 design where the maximum tolerated dose (MTD) is the highest dose at which fewer than 2 of 3 patients experience a dose-limiting toxicity (DLT). At dose 1 (1 × 10⁶ cells/kg), no DLTs occurred in the first three assessable patients, so escalation to dose 2 (3 × 10⁶ cells/kg) was warranted. At dose 2, two of four patients experienced DLT (one grade 4 CRS, one grade 3 CRS), which exceeded the threshold and defined 1 × 10⁶ cells/kg as the MTD [s:009] [s:020]. We verify the 3 + 3 decision rule algebraically: escalation proceeds if DLTs ≤ 1 (dose of 3), and stops if DLTs ≥ 2. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def three_plus_three_dlt(dlt_count, cohort_size=3):
    """Return 'escalate' or 'stop' per standard 3+3 rule."""
    if dlt_count == 0:
        return "escalate"
    elif dlt_count == 1:
        return "escalate"
    else:  # dlt_count >= 2
        return "stop"

# Dose 1 cohort: 0 DLTs out of 3 → escalate
assert three_plus_three_dlt(0) == "escalate"

# Dose 2 cohort: 2 DLTs out of 4 (expanded cohort) → stop, MTD = dose 1
assert three_plus_three_dlt(2) == "stop"

# Verify: MTD is the dose below the first stop
doses = [1e6, 3e6]  # cells per kg
dlt_results = [0, 2]  # DLTs at each dose level
mtd = max(d for d, dlt in zip(doses, dlt_results) if dlt < 2)
assert mtd == 1e6, f"MTD should be 1e6, got {mtd}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

**Verification.** This is a phase 1 dose-escalation trial with 21 consecutively enrolled patients assessed on an intention-to-treat basis, registered with ClinicalTrials.gov, and conducted under FDA-mandated 15-year follow-up [s:002] [s:007]. The 70% complete response rate in B-ALL patients (95% CI 45·7–88·1) is superior to the 8% to 20% reported for clofarabine and compares favourably with the 88% rate reported by Davila et al. in adults, though that study lacked intention-to-treat analysis and used heterogeneous chemotherapy [s:034]. Leukaemia-free survival of MRD-negative responders was 78·8% beginning at 4·8 months, and all ten patients who underwent HSCT remain disease-free [s:025] [s:031].

**Where it breaks.** CD19 antigen loss is a critical failure mode: two patients (patients 7 and 14) relapsed with CD19-negative leukaemia at 3 and 5 months after achieving MRD-negative complete response, and both were ineligible for HSCT [s:025] [s:037]. The authors note that CD19 loss is a "potential Achilles heel of CD19-directed therapies" and propose bivalent CARs targeting both CD19 and CD22 as a future strategy [s:037]. Overwhelming disease burden (high marrow blast content, circulating blasts, hepatosplenomegaly) contributed to treatment failure in two patients [s:037]. Inadequate T-cell function from prior clofarabine-based chemotherapy prevented sufficient CAR T-cell manufacturing in one patient who received only 3% of the prescribed dose [s:019]. Because most responders proceeded to HSCT, the durability of response to CD19-CAR T cells alone cannot be assessed from this study [s:031]. Finally, the maximum tolerated dose may vary depending on leukaemic burden and T-cell functionality, and establishing a single MTD for a therapy with variable in vivo expansion is acknowledged as potentially prone to error [s:038].
