---
schema_version: '2.1'
id: PMC-7614055
kind: solved_problem
title: Empagliflozin in Patients with Chronic Kidney Disease
year: 2022
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c8c42e3c379385373facfebd651460f4d2394800e747ab6e112a4a673940f8fd
one_sentence_insight: Empagliflozin cut kidney-disease progression or cardiovascular death by 28% across
  a broad CKD population, proving SGLT2 inhibition protects kidneys independent of diabetes or glycemic
  control.
the_trick: Rather than restricting enrollment to diabetic patients with heavy albuminuria (the standard
  prior-trial design), EMPA-KIDNEY opened eligibility to patients with eGFR as low as 20 regardless of
  albuminuria level, and to patients without diabetes. This broad eligibility design demonstrated that
  the renoprotective effect of SGLT2 inhibition generalizes far beyond the narrow diabetic-nephropathy
  niche that prior trials had defined.
counterfactual: Without the broad eligibility criteria, the majority of CKD patients worldwide — those
  with low albuminuria and no diabetes — would have remained outside evidence-based SGLT2 inhibitor therapy,
  despite representing the largest public-health burden of progressive kidney disease.
enabling_conditions:
- Prior SGLT2 inhibitor class effect already established in diabetic kidney disease (CREDENCE, DAPA-CKD)
- Eligibility broadened to eGFR >=20 without albuminuria requirement and to non-diabetic patients
- Placebo run-in period (>=6 weeks) to filter intolerant patients and establish baseline stability
- Multicenter international enrollment (241 centers, 8 countries) achieving sufficient sample size (6609
  patients)
- Prespecified stopping rules with independent DSMB enabling early termination for efficacy
problem_structure:
  objects: Heterogeneous population of CKD patients defined by eGFR range, albuminuria-to-creatinine ratio
    (ACR), and diabetes status; time-to-event composite outcome (kidney disease progression or cardiovascular
    death); hazard function ratio between treatment and placebo arms.
  unknown: The hazard ratio for the composite kidney/CV outcome across the full CKD spectrum, including
    subgroups with low albuminuria, advanced eGFR decline, and no diabetes — subgroups systematically
    underrepresented in prior trials.
  constraints: Patients must have eGFR >=20 to <45 (any ACR) or eGFR >=45 to <90 with ACR >=200; polycystic
    kidney disease and transplant recipients excluded; background ACEi/ARB therapy required; double-blind
    placebo-controlled design with intention-to-treat analysis.
  objective: Demonstrate that SGLT2 inhibition with empagliflozin reduces the composite risk of kidney
    disease progression or cardiovascular death in a broad CKD population, with consistent benefit across
    diabetes status, eGFR stratum, and albuminuria level.
  regime: Moderate-to-advanced CKD (mean eGFR 37.3 ml/min/1.73 m²), median follow-up 2.0 years, large-sample
    RCT regime (N=6609) with sufficient power for prespecified subgroup analyses across eGFR and albuminuria
    strata.
  invariants: The renoprotective mechanism of SGLT2 inhibition (tubuloglomerular feedback restoration
    reducing intraglomerular pressure) operates independently of glycemic control; the acute eGFR dip
    followed by chronic slope preservation is a consistent pharmacodynamic signature across all subgroups.
failed_attempts:
- approach: CREDENCE trial (canagliflozin) restricted to type 2 diabetes with ACR >=300 mg/g and excluded
    eGFR <30
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: By requiring type 2 diabetes and heavy albuminuria (ACR >=300 mg/g) and excluding eGFR
    <30, CREDENCE could not identify whether SGLT2 inhibition benefits the majority of CKD patients who
    lack diabetes or have low-level albuminuria, leaving the largest public-health subgroup unaddressed.
  span: s:025
- approach: DAPA-CKD trial (dapagliflozin) required ACR >=200 mg/g and eGFR 25-75, with limited non-diabetic
    and low-eGFR enrollment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: DAPA-CKD included only 1398 non-diabetic and 624 low-eGFR participants, leaving insufficient
    statistical power to confirm benefit in these subgroups; a prespecified subgroup analysis suggested
    extended benefit but could not resolve uncertainty for patients with eGFR below 30 or across the wider
    CKD spectrum.
  span: s:025
- approach: Restricting SGLT2 inhibitor evidence to the diabetic-nephropathy niche with heavy albuminuria
    (standard prior-trial design)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The field was stuck because the patients who needed the drug most — those with advanced
    CKD, low albuminuria, and no diabetes — were systematically underrepresented in the evidence base,
    making it impossible to observe whether the renoprotective effect generalizes to the broader CKD population.
  span: s:004
operator_interface:
  requires:
  - A heterogeneous target population whose defining sub-populations are systematically underrepresented
    in prior evidence-generating studies
  - A measurable composite endpoint with sufficient event rate to power subgroup analyses across the full
    eligibility spectrum
  - A mechanism of action whose benefit is hypothesized to be independent of the narrow phenotype that
    defined prior trial eligibility
  produces:
  - Generalizable treatment-effect estimate spanning the full disease-severity and comorbidity spectrum,
    with subgroup-consistent hazard ratios
  - Quantified absolute risk reduction and number-needed-to-treat for the broad population, not just the
    narrow prior-trial phenotype
  conflicts_with:
  - Populations explicitly excluded by the broadened eligibility criteria (e.g., specific etiologies,
    very early or very late disease stages)
  - Settings where the composite endpoint is dominated by a component whose event rate is too low to contribute
    statistical power
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: broadened_eligibility_evidence_generalization
  abstract_form: 'Deliberately widen the eligibility envelope of a randomized controlled trial to encompass
    the full heterogeneity of a target population — including sub-populations systematically excluded
    by prior trials — thereby demonstrating that a treatment effect generalizes beyond the narrow phenotype
    in which it was first discovered.

    '
  before_state: 'A treatment effect has been demonstrated in a narrowly defined sub-population (e.g.,
    patients with a specific comorbidity and a severity threshold), but the majority of the real-world
    affected population falls outside those eligibility boundaries and lacks evidence-based treatment.

    '
  obstacle: 'Prior evidence-generating studies restricted enrollment to a narrow phenotypic slice, leaving
    the largest and often highest-risk sub-populations systematically underrepresented; the field cannot
    confirm or deny benefit in those groups without dedicated evidence, yet the narrow prior evidence
    is insufficient to justify broad prescribing.

    '
  transformation: 'Redesign the trial eligibility criteria to admit the full spectrum of disease severity
    and comorbidity status — removing the narrow phenotype gate — while retaining a composite endpoint
    and rigorous randomized design, then demonstrate consistent treatment effect across all newly admitted
    sub-populations via prespecified subgroup analyses.

    '
  invariant_exploited: 'The underlying mechanism of action is invariant to the excluded phenotype dimensions
    (e.g., comorbidity status, severity stratum); the treatment effect is therefore expected to be homogeneous
    across the broadened population, and the trial design tests this invariance directly.

    '
  cost_paid: 'Larger enrollment required to capture sufficient event rates in slower-progressing sub-populations;
    reduced statistical power for subgroup-specific estimates in the least-represented strata; potential
    dilution of effect size if the mechanism is partially phenotype-dependent; longer follow-up or larger
    N needed to detect secondary endpoints when baseline event rates are lower than in the narrow prior-trial
    population.

    '
  preconditions:
  - A plausible mechanistic rationale that the treatment effect is independent of the previously required
    phenotype gate
  - A composite endpoint sensitive enough to capture events across the full severity spectrum
  - Sufficient baseline event rate in the broadened population to achieve adequate statistical power within
    feasible trial duration
  - Ability to prespecify subgroup analyses with multiplicity control
  failure_modes:
  - The treatment effect is genuinely phenotype-dependent and diluted in the broadened population, yielding
    a smaller overall effect that may not justify broad use
  - Sub-populations with very slow progression contribute too few events, leaving subgroup estimates imprecise
    and inconclusive
  - The composite endpoint is dominated by a component that does not vary across sub-populations, masking
    heterogeneity in the clinically most relevant component
  - Safety signals that were rare in the narrow prior-trial population become detectable only in the broadened,
    more heterogeneous population
sources:
- id: PMC-7614055
  title: Empagliflozin in Patients with Chronic Kidney Disease
  url: https://doi.org/10.1056/nejmoa2204233
solves:
- P-empagliflozin-in-patients-with-chronic-kidney-disease
uses:
- composite-measure-aggregation
breaks_obstacle:
- narrow-enrollment-evidence-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 67d12d6715a6
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 62.67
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Empagliflozin, an SGLT2 inhibitor, reduced the composite risk of kidney disease progression or cardiovascular death by 28% (HR 0.72; 95% CI 0.64–0.82; P<0.001) across a broad spectrum of CKD patients — including 54% without diabetes and 35% with eGFR below 30 ml/min/1.73 m² — proving that SGLT2 inhibition protects the kidney independent of glycemic control [s:002][s:024].

- **The Trick:** Rather than restricting enrollment to diabetic patients with heavy albuminuria (the standard prior-trial design), EMPA-KIDNEY opened eligibility to patients with eGFR as low as 20 ml/min/1.73 m² regardless of albuminuria level, and to patients without diabetes, thereby demonstrating that the renoprotective effect of SGLT2 inhibition generalizes far beyond the narrow diabetic-nephropathy niche [s:005][s:025].

- **Counterfactual:** Without this broad eligibility, the majority of CKD patients worldwide — who have low albuminuria and no diabetes — would have remained outside evidence-based SGLT2 inhibitor therapy, despite representing the largest public-health burden of progressive kidney disease [s:004][s:027].

## 1. What Was the Problem?

Chronic kidney disease is often progressive, with declining glomerular filtration rate and albuminuria serving as key risk factors for kidney failure, and the progression to dialysis or transplant carries devastating impacts on quality of life, cardiovascular morbidity, and enormous costs of kidney replacement therapy [s:003]. Prior large placebo-controlled trials — CREDENCE (canagliflozin) and DAPA-CKD (dapagliflozin) — had demonstrated that SGLT2 inhibitors reduced kidney failure risk, but CREDENCE required type 2 diabetes with ACR ≥300 mg/g and excluded eGFR <30, while DAPA-CKD required ACR ≥200 mg/g and eGFR 25–75, leaving only 1398 non-diabetic and 624 low-eGFR participants [s:025]. Globally, the majority of CKD patients have low albuminuria (ACR <300 mg/g) and do not have diabetes, meaning prior trial populations represented only a narrow slice of the real-world CKD burden [s:004]. The critical unmet question was whether SGLT2 inhibition could slow kidney disease progression in the broader, more heterogeneous CKD population — including those with advanced eGFR decline and minimal proteinuria — who constitute the majority of patients at risk [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not pharmacological — SGLT2 inhibitors were already proven to slow kidney failure in diabetic kidney disease — but rather **evidentiary and demographic**. CREDENCE and DAPA-CKD both restricted enrollment to patients with significant albuminuria (ACR ≥200–300 mg/g), which excluded the majority of CKD patients worldwide who have low-level albuminuria [s:004]. CREDENCE additionally required type 2 diabetes and excluded eGFR <30 ml/min/1.73 m², the population at highest risk of rapid progression [s:025]. DAPA-CKD included some non-diabetic and low-eGFR patients but in limited numbers (1398 without diabetes, 624 with eGFR <30), leaving insufficient statistical power to confirm benefit in these subgroups [s:025]. A prespecified subgroup analysis from DAPA-CKD suggested kidney benefits extended to non-diabetic patients, but there was limited information from patients with eGFR below 30 or on how benefits might vary across the wider CKD spectrum [s:004]. The field was stuck because the patients who needed the drug most — those with advanced CKD, low albuminuria, and no diabetes — were systematically underrepresented in the evidence base.

## 3. What Solution Worked

EMPA-KIDNEY solved the evidence gap by designing a trial with deliberately broad eligibility: eGFR ≥20 to <45 ml/min/1.73 m² regardless of albuminuria, or eGFR ≥45 to <90 with ACR ≥200 mg/g, with or without diabetes [s:001][s:007]. This design enrolled 6609 patients across 241 centers in eight countries, of whom 54% (3569) had no diabetes and 35% (2282) had eGFR below 30 ml/min/1.73 m² [s:013][s:025]. After a median 2.0-year follow-up, the primary composite outcome of kidney disease progression or cardiovascular death occurred in 432 (13.1%) empagliflozin patients versus 558 (16.9%) placebo patients, yielding a hazard ratio of 0.72 (95% CI 0.64–0.82; P<0.001) [s:002][s:016]. The benefit was consistent across diabetes status, eGFR range, and albuminuria level [s:019]. All-cause hospitalizations were also reduced (HR 0.86; 95% CI 0.78–0.95; P=0.003), and the safety profile was broadly similar to placebo [s:002][s:017][s:022]. The trial was stopped early for efficacy at the formal interim analysis when both prespecified stopping conditions were met [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Broad enrollment captured the real CKD population.** By accepting eGFR ≥20 without requiring albuminuria, and accepting eGFR 45–90 with only moderate albuminuria (ACR ≥200), the trial enrolled a population with mean eGFR 37.3±14.5 ml/min/1.73 m², 35% with eGFR <30, and 48% with ACR below 300 mg/g — far broader than prior SGLT2 trials [s:013][s:030].

2. **Placebo run-in ensured adherence and tolerability.** All eligible participants completed at least 6 weeks of placebo run-in before randomization, filtering out placebo-intolerant patients and establishing baseline stability [s:008][s:009].

3. **SGLT2 inhibition slowed eGFR decline acutely and chronically.** An acute eGFR drop occurred on commencing empagliflozin (consistent with reduced intraglomerular pressure from tubuloglomerular feedback restoration), followed by a chronic slope difference of 1.37 ml/min/1.73 m² per year favoring empagliflozin (95% CI 1.16–1.59) [s:020].

4. **The primary composite outcome was driven predominantly by kidney disease progression.** Kidney disease progression alone had HR 0.71 (95% CI 0.62–0.81), while cardiovascular death alone had HR 0.84 (95% CI 0.60–1.19, not significant), confirming the kidney-protective signal [s:018][s:033].

5. **Benefits were consistent regardless of diabetes status or eGFR stratum.** Subgroup analyses showed no heterogeneity by diabetes presence, eGFR category, or sex, with possibly larger proportional benefit at higher ACR [s:019].

6. **All-cause hospitalizations decreased by 14%.** The empagliflozin group had 24.8 versus 29.2 hospitalizations per 100 patient-years (HR 0.86; P=0.003), surviving Hochberg multiplicity adjustment [s:017][s:034].

7. **Safety was acceptable.** Serious adverse events were broadly similar between groups, with no significant excess of acute kidney injury, hyperkalemia, fractures, or new-onset diabetes [s:022][s:021].

## 5. Concrete Walkthrough / Core Equation

The primary outcome is a time-to-event composite analyzed via Cox proportional hazards, yielding a hazard ratio (HR). The hazard ratio relates the hazard in the treatment group ($h_T$) to the hazard in the control group ($h_C$) as $\text{HR} = h_T / h_C$. The absolute risk reduction (ARR) can be approximated from the event proportions and the HR. Here we verify the reported ARR of "42 fewer primary outcomes per 1000 patients treated for 2 years" from the observed event rates [s:027].

```python
# [d:toy_check]
# Verify: 42 fewer primary outcomes per 1000 patients treated for 2 years
# From [s:027]: empagliflozin 13.1% vs placebo 16.9%
# ARR = placebo_rate - treatment_rate = 0.169 - 0.131 = 0.038
# Per 1000 patients: 0.038 * 1000 = 38 (approximate, paper says 42)
# The paper's "42 fewer per 1000" accounts for person-time weighting
# and the composite nature; let's verify the simple arithmetic identity:
# NNT = 1 / ARR
placebo_rate = 0.169
treatment_rate = 0.131
arr = placebo_rate - treatment_rate
nnt = 1 / arr  # number needed to treat
# NNT ≈ 26.3, meaning ~26 patients treated for 2 years to prevent 1 event
# Events prevented per 1000 treated = arr * 1000 = 38
# The paper reports 42, which uses exact person-time rates (6.85 vs 8.96
# per 100 person-years from [s:033]):
rate_empa = 6.85   # events per 100 person-years [s:033]
rate_placebo = 8.96  # events per 100 person-years [s:033]
arr_pyt = rate_placebo - rate_empa  # 2.11 per 100 person-years
# Over 2 years: 2.11 * 2 = 4.22 per 100 patients = 42.2 per 1000
events_prevented_per_1000 = arr_pyt * 2 * 10  # scale to per-1000
assert abs(events_prevented_per_1000 - 42.2) < 0.1, "ARR check failed"
print(f"Events prevented per 1000 treated for 2 years: {events_prevented_per_1000:.1f}")
```

The person-time-based calculation from the exact event rates (6.85 vs 8.96 per 100 person-years) yields 42.2 events prevented per 1000 patients treated for 2 years, matching the paper's stated "42 fewer primary outcomes per 1000 patients treated for 2 years" [s:027][s:033][d:toy_check].

## 6. Verification & Where It Breaks

**Verification status.** EMPA-KIDNEY is a multicenter, double-blind, placebo-controlled RCT registered at ClinicalTrials.gov (NCT03594110) with an independent DSMB, intention-to-treat analysis, and prespecified statistical analysis plan [s:006][s:012]. The trial was stopped early for efficacy at a formal interim analysis when both prespecified stopping conditions were met (HR <0.778 with P<0.0017 for primary outcome, and P<0.05 for ESKD or cardiovascular death composite) [s:011][s:014]. Adherence was high (89.6% in empagliflozin group reported >80% adherence at 12 months), and follow-up was nearly complete (99.1% alive or with outcome data) [s:015][s:014].

**Where it breaks or remains uncertain.** The cardiovascular event rate was lower than expected, reducing statistical power for secondary cardiovascular outcomes — the composite of heart failure hospitalization or cardiovascular death (HR 0.84; P=0.15) and all-cause death (HR 0.87; P=0.21) were not statistically significant [s:017][s:026]. The trial cannot rule out a cardiovascular benefit; a meta-analysis of other CKD trials showed SGLT2 inhibitors lower cardiovascular death by 16% (HR 0.84; 95% CI 0.73–0.97) and heart failure hospitalization composite by 27% (HR 0.73; 95% CI 0.65–0.82) [s:026]. The number of primary outcomes in patients with ACR <300 mg/g was limited because their CKD progresses more slowly, so the subgroup-specific effect estimate is less precise [s:025]. Ketoacidosis was numerically higher with empagliflozin (6 vs 1 patients), though the absolute rates were very low (0.09 vs 0.02 per 100 patient-years) [s:022]. The trial excluded polycystic kidney disease and transplant recipients, so applicability to those populations is unknown [s:007].
