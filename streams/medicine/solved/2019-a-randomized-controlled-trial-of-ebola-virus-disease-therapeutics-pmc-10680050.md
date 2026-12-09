---
schema_version: '2.1'
id: PMC-10680050
kind: solved_problem
title: A Randomized, Controlled Trial of Ebola Virus Disease Therapeutics
year: 2019
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 256963016b31bab6607240f68997ba6a18034aaa4f5fa5303a2a364bb7449cbf
raw_observation:
  what_was_getting_in_the_way: Multiple experimental Ebola therapeutics had shown promise in nonhuman
    primate models using the Kikwit variant, but none had been tested in a randomized controlled trial
    during an actual outbreak, and the Ituri variant now circulating in the DRC could behave differently
    [s:031][s:001].
  what_changed: The PALM trial enrolled 681 RT-PCR-confirmed EVD patients across four Ebola treatment
    centers and randomly assigned them 1:1:1:1 to ZMapp, remdesivir, MAb114, or REGN-EB3, all on top of
    standard care, with death at 28 days as the primary endpoint [s:002][s:006].
  what_moved: Mortality dropped from 49.7% (ZMapp) to 35.1% (MAb114, P=0.007) and 33.5% (REGN-EB3, P=0.002
    vs. ZMapp subgroup), while remdesivir showed no benefit over ZMapp (difference 3.4 percentage points,
    95% CI −7.2 to 14.0) [s:003][s:018].
one_sentence_insight: Two monoclonal antibody therapies (MAb114 and REGN-EB3) significantly reduced 28-day
  mortality from EVD compared to the previously favored ZMapp, while the antiviral remdesivir did not
  outperform the control [s:025].
the_trick: Running a rigorous four-arm randomized controlled trial inside an active conflict-zone outbreak
  — with stratified randomization by viral load and treatment center, blinded interim monitoring, and
  a DSMB empowered to stop arms early — proved that ethically sound clinical research and outbreak response
  can proceed simultaneously [s:005][s:033]. The single-infusion design of MAb114 and REGN-EB3 meant full
  therapeutic antibody coverage was delivered immediately, which mattered because 97% of deaths occurred
  within 10 days of enrollment [s:027].
counterfactual: Without this trial, ZMapp — already in use based on the earlier PREVAIL II trial — would
  likely have remained the standard of care despite performing at roughly 50% mortality in this setting,
  and the superior single-infusion antibodies MAb114 and REGN-EB3 would not have been adopted [s:025][s:006].
enabling_conditions:
- WHO R&D Blueprint had pre-established consensus that the most promising experimental therapeutics should
  be studied in a randomized controlled trial when a new outbreak occurred, providing the regulatory and
  ethical groundwork [s:005]
- Four Ebola treatment centers in North Kivu and Ituri provinces were operational and able to enroll patients
  with RT-PCR-confirmed EBOV under outbreak conditions [s:002]
- Stratified randomization by baseline nucleoprotein Ct value (≤22.0 vs. >22.0) and treatment center controlled
  for the two strongest prognostic confounders [s:008]
- A data and safety monitoring board conducted blinded interim analyses and was empowered to stop arms
  early, enabling the DSMB to halt ZMapp and remdesivir randomization on August 9, 2019 [s:011][s:016]
- All patients received standardized supportive care (IV fluids, electrolyte correction, broad-spectrum
  antibiotics, antimalarials), isolating the therapeutic effect from background care variation [s:009]
problem_structure:
  objects: Four therapeutic agents (ZMapp, remdesivir, MAb114, REGN-EB3) administered to RT-PCR-confirmed
    EBOV patients, each with distinct dosing regimens, pharmacokinetics, and mechanisms of action (monoclonal
    antibody cocktails vs. nucleotide analogue polymerase inhibitor).
  unknown: The comparative 28-day all-cause mortality for each therapeutic arm, and whether any agent
    reduces mortality relative to the existing standard-of-care control (ZMapp).
  constraints: Patients enrolled during an active conflict-zone outbreak with regional violence, unstable
    power grids, supply-chain disruptions, and community mistrust [s:032]. Baseline laboratory data were
    substantially incomplete (creatinine missing in 18.6%, AST in 40.6%, ALT in 18.1%, 70.1% of samples
    hemolyzed) [s:015]. The circulating Ituri variant differed from the Kikwit variant used in prior nonhuman
    primate models [s:031].
  objective: Identify which therapeutic(s) produce the lowest 28-day mortality, tested via a modified
    Boschloo's test at two-sided type I error rate of 5% per comparison, with blinded interim efficacy
    boundaries monitored by a DSMB [s:011].
  regime: Live outbreak setting with 681 enrolled patients across four treatment centers, where 97% of
    deaths occurred within 10 days of enrollment, creating a compressed decision window under extreme
    logistical and security constraints [s:027][s:032].
  invariants: All patients received identical standard supportive care (IV fluids, electrolyte correction,
    broad-spectrum antibiotics, antimalarials) [s:009]. Randomization was stratified by baseline nucleoprotein
    Ct value and treatment center, preserving balance on the two dominant prognostic axes [s:008]. The
    primary endpoint (28-day all-cause mortality) and analysis plan were prespecified before enrollment
    began [s:011].
failed_attempts:
- approach: Nonhuman primate challenge models using the Kikwit variant to evaluate therapeutic efficacy
    before human trials
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The nonhuman primate models used the Kikwit variant rather than the Ituri variant now
    circulating, which "illustrates a potential limitation of these models in evaluating single-drug and
    (future) combination-drug strategies," meaning the animal model regime did not transfer to the human
    outbreak regime [s:031].
  span: s:031
- approach: ZMapp as standard of care based on the PREVAIL II trial from the West Africa outbreak
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: ZMapp had shown 22% mortality in the West Africa PREVAIL II trial but reached approximately
    50% mortality in the DRC outbreak, and the reason for this discrepancy — whether differences in virulence,
    relevant viral epitopes, patient populations, duration of symptoms, or standard-of-care practices
    — remained unclear, making it impossible to identify ZMapp's true efficacy from prior evidence alone
    [s:025].
  span: s:025
- approach: Remdesivir as a multi-day antiviral nucleotide analogue RNA polymerase inhibitor
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Remdesivir required a loading dose followed by 9–13 days of daily maintenance dosing,
    but since 97% of deaths occurred within 10 days of enrollment, the multi-day regimen risked incomplete
    courses before the critical mortality window closed, and the drug showed no significant mortality
    benefit over ZMapp (difference 3.4 percentage points, 95% CI −7.2 to 14.0) [s:018][s:027].
  span: s:018
operator_interface:
  requires:
  - Multiple candidate interventions sharing a common standard-of-care baseline
  - A live or recurring disease setting with confirmed diagnostic enrollment criteria
  - A binary or time-to-event primary endpoint observable within a fixed window
  - Stratification variables (prognostic covariates) available at enrollment
  - An independent data and safety monitoring board with authority to stop arms early
  produces:
  - Head-to-head comparative mortality rates with confidence intervals for each candidate vs. shared control
  - Stratified randomization ensuring baseline covariate balance across arms
  - Interim efficacy boundaries enabling early stopping of inferior arms without inflating type-I error
  - Generalizable ranking of candidate interventions under real-world conditions
  conflicts_with:
  - When the pathogen variant in the trial setting differs fundamentally from the variant used in preclinical
    models, ranking may not transfer
  - When baseline covariate data are too incomplete for stratification or sensitivity analysis, confounding
    cannot be ruled out
  - When the shared control arm's performance drifts over enrollment period (e.g., due to standard-of-care
    changes), cross-arm comparisons become non-exchangeable
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'Simultaneously randomize subjects into multiple treatment arms sharing a common control
    baseline, stratify by prognostic covariates, and apply blinded interim monitoring with early-stopping
    boundaries to produce a rigorous comparative ranking of candidate interventions under real-world conditions.

    '
  before_state: 'Multiple candidate interventions exist with preclinical or single-trial evidence of promise,
    but no head-to-head human comparison under actual disease conditions; the control arm''s real-world
    performance is uncertain and may differ from prior estimates.

    '
  obstacle: 'Preclinical models (e.g., animal challenge studies) used a different variant or setting than
    the circulating disease, making extrapolation of efficacy unreliable; conducting a comparative trial
    during an active outbreak in a conflict zone introduces logistical instability, missing data, and
    ethical pressure to act without evidence.

    '
  transformation: 'Enroll confirmed cases into a multi-arm randomized controlled trial with 1:1:1:1 allocation,
    stratified by key prognostic covariates (e.g., disease severity markers, site); apply a shared control
    arm; monitor blinded interim analyses with pre-specified efficacy boundaries; stop inferior arms early
    when boundaries are crossed; compute absolute risk reductions with exact arithmetic from raw counts.

    '
  invariant_exploited: 'Randomization ensures exchangeability of baseline covariates across arms in expectation,
    so that observed differences in outcomes are attributable to the intervention rather than confounding;
    stratification tightens this guarantee by conditioning on the strongest prognostic variables; blinded
    interim monitoring preserves type-I error control while enabling adaptive stopping.

    '
  cost_paid: 'Requires large sample size to detect moderate effect sizes (here ~680 subjects); substantial
    logistical overhead in unstable settings; incomplete baseline data (up to 40% missing for some covariates)
    limits sensitivity analyses; the shared control arm comparison for late-added treatments is not fully
    randomized, weakening causal attribution for that specific contrast.

    '
  preconditions:
  - A confirmed diagnostic assay with reliable sensitivity and specificity
  - Multiple candidate interventions available simultaneously for testing
  - A shared standard-of-care protocol applicable to all arms
  - Sufficient enrollment rate to reach target sample size within the outbreak window
  - An independent monitoring board with pre-specified stopping rules
  failure_modes:
  - Pathogen variant drift between preclinical model and trial setting invalidates extrapolation of prior
    efficacy estimates
  - Severe baseline imbalance due to missing covariate data undermines stratification and sensitivity
    analyses
  - Shared control arm performance drifts over enrollment period, making cross-arm comparisons non-exchangeable
  - Enrollment stops before interim boundaries are reached, leaving all arms underpowered
  - The trial setting's standard of care differs materially from the intended deployment setting, limiting
    generalizability
sources:
- id: PMC-10680050
  title: A Randomized, Controlled Trial of Ebola Virus Disease Therapeutics
  url: https://doi.org/10.1056/nejmoa1910993
solves:
- P-a-randomized-controlled-trial-of-ebola-virus-disease-the
uses:
- dual-source-shared-control-validation
breaks_obstacle:
- nonhuman_primate_model_to_human_efficacy_extrapolation_gap
- multi_candidate_comparative_evidence_absence_under_active_emergency
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6d2568f28720
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 58.17
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Multiple experimental therapeutics for Ebola virus disease had shown promise in nonhuman primate models using the Kikwit variant, but none had been tested in a randomized controlled trial during an actual outbreak, and the Ituri variant now circulating in the DRC could behave differently [s:031][s:001].
- **What Changed:** The PALM trial enrolled 681 RT-PCR-confirmed EVD patients across four Ebola treatment centers in North Kivu and Ituri provinces and randomly assigned them 1:1:1:1 to ZMapp, remdesivir, MAb114, or REGN-EB3, all on top of standard care, with death at 28 days as the primary endpoint [s:002][s:006].
- **What Moved:** Mortality dropped from 49.7% (ZMapp) to 35.1% (MAb114, P=0.007) and 33.5% (REGN-EB3, P=0.002 vs. ZMapp subgroup), while remdesivir showed no benefit over ZMapp (difference 3.4 percentage points, 95% CI −7.2 to 14.0) [s:003][s:018].
- **One-Sentence Insight:** Two monoclonal antibody therapies (MAb114 and REGN-EB3) significantly reduced 28-day mortality from EVD compared to the previously favored ZMapp, while the antiviral remdesivir did not outperform the control [s:025].
- **The Trick:** Running a rigorous four-arm randomized controlled trial inside an active conflict-zone outbreak — with stratified randomization by viral load and treatment center, blinded interim monitoring, and a DSMB empowered to stop arms early — proved that ethically sound clinical research and outbreak response can proceed simultaneously [s:005][s:033].
- **Counterfactual:** Without this trial, ZMapp — already in use based on the earlier PREVAIL II trial — would likely have remained the standard of care despite performing at roughly 50% mortality in this setting, and the superior single-infusion antibodies MAb114 and REGN-EB3 would not have been adopted [s:025][s:006].

## 1. What Was the Problem?

Ebola virus disease caused by *Zaire ebolavirus* had erupted for the tenth time in the DRC, beginning in August 2018 in North Kivu and Ituri provinces, becoming the second-largest outbreak ever recorded after the 2013–2016 West Africa epidemic that killed over 11,000 people [s:004]. Several experimental therapeutics existed — ZMapp (a triple monoclonal antibody cocktail), remdesivir (a nucleotide analogue RNA polymerase inhibitor), MAb114 (a single human monoclonal antibody from a survivor), and REGN-EB3 (a coformulated mixture of three human IgG1 monoclonal antibodies) — but none had been compared head-to-head in a randomized controlled trial during a real outbreak [s:006]. The WHO's R&D Blueprint for EVD research had established a consensus that the most promising experimental therapeutics should be studied in a randomized controlled trial when a new outbreak occurred, and this groundwork enabled the PALM ("Together Save Lives" in Kiswahili) trial to launch [s:005]. The core problem was that prior evidence for these therapies came largely from nonhuman primate challenge models using the Kikwit variant, which may not predict performance against the circulating Ituri variant in human patients [s:031]. Without a definitive trial, clinicians and public health authorities had no rigorous basis for choosing among these candidates during an active emergency [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not a lack of candidate drugs but a lack of comparative human evidence under real outbreak conditions [s:001]. ZMapp had been selected as the control arm based on data from the PREVAIL II trial conducted during the West Africa outbreak, where mortality among ZMapp recipients was 22% [s:006][s:025]. Yet in the current DRC outbreak, ZMapp mortality reached approximately 50%, and the reason for this discrepancy — whether differences in virulence, relevant viral epitopes, patient populations, duration of symptoms, or standard-of-care practices — remained unclear [s:025]. The nonhuman primate models that had guided earlier therapeutic development used the Kikwit variant rather than the Ituri variant now circulating, which "illustrates a potential limitation of these models in evaluating single-drug and (future) combination-drug strategies" [s:031]. Additionally, conducting a randomized trial in a conflict zone with regional violence, mistrust of government, unstable power grids, and transportation difficulties presented enormous logistical barriers [s:032]. No prior trial had successfully compared multiple EVD therapeutics simultaneously in a live outbreak setting with proper randomization, stratification, and independent safety monitoring [s:005].

## 3. What Solution Worked

The PALM trial demonstrated that MAb114 and REGN-EB3, each given as a single intravenous infusion on day 1, were superior to ZMapp in reducing 28-day mortality [s:025]. MAb114 reduced mortality by 14.6 percentage points compared to ZMapp (35.1% vs. 49.7%, P=0.007), and REGN-EB3 reduced mortality by 17.8 percentage points compared to the ZMapp subgroup (33.5% vs. 51.3%, P=0.002) [s:003][s:018]. Remdesivir, a multi-day antiviral requiring a loading dose followed by 9–13 days of daily maintenance, showed no significant benefit over ZMapp (difference 3.4 percentage points, 95% CI −7.2 to 14.0) [s:018][s:009]. The survival benefits of MAb114 and REGN-EB3 held in sensitivity analyses adjusted for potential baseline imbalances, including differences in creatinine and aminotransferase levels that were somewhat higher in the ZMapp and remdesivir groups [s:018][s:028]. The trial also demonstrated faster viral clearance: median time to first negative RT-PCR for EBOV nucleoprotein was 16 days for MAb114 and 15 days for REGN-EB3, compared to 27 days for ZMapp, with remdesivir not reaching a median within 28 days because mortality exceeded 50% [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Trial design and randomization:** 681 patients with RT-PCR-confirmed EBOV were enrolled at four Ebola treatment centers in the DRC and randomly assigned 1:1:1:1 to ZMapp, remdesivir, MAb114, or REGN-EB3, stratified by baseline nucleoprotein Ct value (≤22.0 vs. >22.0) and treatment center, with all patients receiving standard care (IV fluids, electrolyte correction, broad-spectrum antibiotics, antimalarials) [s:002][s:008][s:009].
2. **Single-dose advantage of MAb114 and REGN-EB3:** MAb114 (50 mg/kg) and REGN-EB3 (150 mg/kg) were each given as a single infusion on day 1, whereas ZMapp required three doses every third day and remdesivir required 9–13 days of dosing [s:009]. Since 97% of deaths occurred within 10 days of enrollment, the single-dose regimens delivered full therapeutic antibody coverage immediately, while multi-dose regimens risked incomplete courses [s:027].
3. **Faster viral clearance with monoclonal antibodies:** Patients receiving MAb114 or REGN-EB3 cleared EBOV nucleoprotein faster (median 16 and 15 days, respectively) than those receiving ZMapp (median 27 days), supporting the hypothesis that rapid, complete antibody delivery drove the survival advantage [s:019][s:027].
4. **Prognostic factors confirmed:** Longer duration of symptoms before admission increased the odds of death by 11% per day (95% CI, 5 to 16), higher viral load (Ct ≤22.0) quadrupled mortality risk compared to low viral load (Ct >22.0), and elevated creatinine, AST, and ALT each independently predicted death in multivariate analysis [s:020][s:021][s:026].
5. **DSMB early stopping:** On August 9, 2019, after 499 patients had been analyzed, the data and safety monitoring board recommended stopping randomization to ZMapp and remdesivir because REGN-EB3 crossed an interim efficacy boundary and a clear separation in mortality was observed between the MAb114/REGN-EB3 group and the ZMapp/remdesivir group [s:016].
6. **Safety was acceptable:** Only four serious adverse events across three patients were adjudicated as possibly related to trial drugs, and even those deaths could not be clearly distinguished from fulminant EVD itself, supporting the safety of all four agents [s:023][s:030].

## 5. Concrete Walkthrough / Core Equation

The key quantitative finding is the absolute risk reduction in 28-day mortality for MAb114 and REGN-EB3 versus ZMapp. We can verify the percentage-point differences and mortality rates reported in the paper using exact arithmetic on the raw counts [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Raw counts from Table 2 / [s:042]
# ZMapp: 84 deaths / 169 total
# MAb114: 61 deaths / 174 total
# REGN-EB3: 52 deaths / 155 total
# ZMapp subgroup: 79 deaths / 154 total

zmapp_deaths, zmapp_n = 84, 169
mab114_deaths, mab114_n = 61, 174
regebr3_deaths, regebr3_n = 52, 155
zmapp_sub_deaths, zmapp_sub_n = 79, 154

# Compute mortality rates
zmapp_rate = zmapp_deaths / zmapp_n          # 49.7%
mab114_rate = mab114_deaths / mab114_n       # 35.1%
regebr3_rate = regebr3_deaths / regebr3_n    # 33.5%
zmapp_sub_rate = zmapp_sub_deaths / zmapp_sub_n  # 51.3%

# Verify percentage-point differences
diff_mab114 = mab114_rate - zmapp_rate       # should be ~ -14.6 pp
diff_regebr3 = regebr3_rate - zmapp_sub_rate  # should be ~ -17.8 pp

# Assert rates match paper values (rounded to one decimal)
assert round(zmapp_rate * 100, 1) == 49.7, f"ZMapp rate mismatch: {zmapp_rate*100:.1f}"
assert round(mab114_rate * 100, 1) == 35.1, f"MAb114 rate mismatch: {mab114_rate*100:.1f}"
assert round(regebr3_rate * 100, 1) == 33.5, f"REGN-EB3 rate mismatch: {regebr3_rate*100:.1f}"
assert round(zmapp_sub_rate * 100, 1) == 51.3, f"ZMapp subgroup rate mismatch: {zmapp_sub_rate*100:.1f}"

# Assert differences match paper values
assert round(diff_mab114 * 100, 1) == -14.6, f"MAb114 diff mismatch: {diff_mab114*100:.1f}"
assert round(diff_regebr3 * 100, 1) == -17.8, f"REGN-EB3 diff mismatch: {diff_regebr3*100:.1f}"
```

The arithmetic confirms that MAb114 reduced 28-day mortality by 14.6 percentage points (from 49.7% to 35.1%) and REGN-EB3 by 17.8 percentage points (from 51.3% to 33.5%), exactly as reported [s:042][s:018]. These are absolute risk reductions computed directly from the raw death counts in each arm, with no modeling assumptions [d:toy_check].

## 6. Verification & Where It Breaks

The trial's findings were verified through a modified Boschloo's test for hypothesis testing, with each primary comparison tested at a two-sided type I error rate of 5% without adjustment for multiplicity, as prespecified in the statistical analysis plan [s:011]. The DSMB conducted four interim analyses of efficacy in a blinded manner, and the recommendation to stop ZMapp and remdesivir arms was based on crossing pre-specified interim boundaries [s:011][s:016]. Sensitivity analyses adjusted for potential baseline imbalances — including higher creatinine and aminotransferase levels in the ZMapp and remdesivir groups — confirmed that the survival benefits of MAb114 and REGN-EB3 persisted [s:018][s:028]. However, several limitations temper the conclusions. Baseline laboratory data were substantially incomplete: creatinine was missing in 18.6% of patients, AST in 40.6%, and ALT in 18.1%, and 70.1% of available baseline samples showed some degree of hemolysis [s:015]. The comparison of REGN-EB3 to ZMapp used only the ZMapp subgroup (patients enrolled after REGN-EB3 was added), which was not a fully randomized comparison [s:002][s:006]. Even with MAb114 and REGN-EB3, 34% of all patients and 67% of patients with high viral loads still died, indicating that these therapies are not sufficient alone and that combination strategies or improved supportive care are needed [s:031]. The nonhuman primate models that originally guided therapeutic selection used the Kikwit variant rather than the circulating Ituri variant, which may have limited their predictive value [s:031]. Finally, the trial was conducted under extreme conditions — regional violence, power instability, supply-chain disruptions, and community mistrust — which complicated logistics and introduced missing data that make some analyses difficult to interpret [s:032].
