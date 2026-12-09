---
schema_version: '2.1'
id: PMC-7539326
kind: solved_problem
title: 'Nivolumab in patients with advanced hepatocellular carcinoma (CheckMate 040): an open-label, non-comparative,
  phase 1/2 dose escalation and expansion trial'
year: 2017
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: be4418bf1d2e8d25bf0a012b22be0abebdeeaf4af83fbed6f36556d9c5b15b8d
one_sentence_insight: Nivolumab, a PD-1 checkpoint blocker, achieved a 20% objective response rate in
  heavily pretreated advanced liver cancer patients, far exceeding the 2–3% seen with prior drugs.
the_trick: Instead of excluding patients with chronic hepatitis B or C (as every prior PD-1 trial had
  done), the investigators stratified enrollment into separate aetiology cohorts — uninfected, HCV-infected,
  and HBV-infected — proving that checkpoint blockade works regardless of hepatitis status. This design
  filled a massive knowledge gap by generating both efficacy and safety data in the viral-hepatitis population
  that accounts for the real-world majority of hepatocellular carcinoma cases.
counterfactual: Without the aetiology-stratified cohort design, roughly 47% of the dose-expansion population
  (101 of 214 patients with HCV or HBV) would have been excluded, leaving clinicians with zero evidence
  for immunotherapy in the dominant cause of liver cancer. The compounding gap — no efficacy data and
  no safety reassurance in virally infected patients — would have persisted.
enabling_conditions:
- Presence of PD-1-expressing tumour-infiltrating lymphocytes in hepatocellular carcinoma lesions providing
  a biological rationale for checkpoint blockade
- Aetiology-stratified cohort design allowing simultaneous safety and efficacy assessment across uninfected,
  HCV-infected, and HBV-infected subgroups
- HBV patients required to have viral load below 100 IU/mL on antiviral therapy, enabling safe enrollment
  of virally infected individuals
- Dose escalation from 0.1 to 10 mg/kg with no maximum tolerated dose identified, permitting confident
  selection of 3 mg/kg for expansion
problem_structure:
  objects: Advanced hepatocellular carcinoma tumours in heavily pretreated patients, stratified by aetiology
    (uninfected, HCV, HBV) and prior sorafenib exposure status; nivolumab IgG4 monoclonal antibody dosed
    intravenously every 2 weeks.
  unknown: The true objective response rate and safety profile of PD-1 checkpoint blockade in advanced
    hepatocellular carcinoma, including whether efficacy and safety hold across hepatitis aetiology subgroups
    and regardless of prior sorafenib failure.
  constraints: All prior PD-1 inhibitor trials excluded chronic viral hepatitis patients due to hepatic
    safety concerns with CTLA-4 inhibitors; sorafenib and regorafenib (multikinase inhibitors) yielded
    only 2–3% and 7% response rates respectively; open-label non-comparative design precludes head-to-head
    randomised comparison; study not powered for subgroup statistical comparisons.
  objective: Establish a safe and efficacious dose of nivolumab for advanced hepatocellular carcinoma
    and demonstrate that checkpoint blockade efficacy is independent of hepatitis aetiology and prior
    sorafenib exposure.
  regime: Phase 1/2 dose escalation (3+3 design, 0.1–10 mg/kg) followed by phase 2 dose expansion (214
    patients at 3 mg/kg) in a heavily pretreated, late-stage solid tumour population with heterogeneous
    aetiology.
  invariants: Response rates remained stable across all aetiology subgroups (14–23%) and across PD-L1
    expression levels (19–26%); no treatment-related deaths; no HBV reactivation; no dose-associated increase
    in adverse events across the full escalation range.
failed_attempts:
- approach: Sorafenib multikinase inhibitor monotherapy as first-line systemic therapy
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Sorafenib produced an objective response rate of only 2–3% with median overall survival
    of 10.7 months versus 7.9 months for placebo, leaving a vast unmet therapeutic need in advanced hepatocellular
    carcinoma.
  span: s:005
- approach: Regorafenib multikinase inhibitor as second-line therapy after sorafenib progression
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Regorafenib offered only modest improvement over placebo (10.6 vs 7.8 months; HR 0.62)
    with a 7% response rate, failing to meaningfully extend survival in the sorafenib-refractory setting.
  span: s:005
- approach: Prior PD-1 inhibitor studies excluding chronic viral hepatitis patients
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Every previous PD-1 inhibitor trial excluded patients with chronic hepatitis B or C due
    to hepatic safety events reported with CTLA-4 checkpoint inhibitors, leaving the dominant aetiology
    subgroup of hepatocellular carcinoma entirely unrepresented in immunotherapy efficacy and safety data.
  span: s:032
operator_interface:
  requires:
  - Target system exhibits an endogenous negative-regulation pathway (receptor-ligand checkpoint) that
    suppresses effector activity below therapeutic threshold
  - Effector population capable of restored function exists in situ but is functionally silenced by the
    checkpoint
  - Prior first-line intervention failure does not abolish effector-cell competence (i.e., resistance
    to the prior modality is orthogonal to the checkpoint axis)
  - Patient subpopulations previously excluded for safety concerns can be stratified into aetiology-specific
    cohorts with controlled viral load thresholds
  produces:
  - Objective response rate substantially exceeding prior kinase-inhibitor benchmarks (20% vs 2-3%)
  - Durable responses (median duration >= 9.9 months) with 67% of responders ongoing at cutoff
  - Efficacy independent of prior treatment failure status and biomarker expression level
  - Manageable safety profile (grade 3/4 TRAEs <= 19%, no treatment-related deaths) across previously
    excluded subpopulations
  conflicts_with:
  - Effector-cell compartment is absent or irreparably exhausted (not merely checkpoint-suppressed)
  - Target system lacks endogenous expression of the checkpoint receptor on infiltrating effector cells
  - Prior therapy has induced broad immunosuppression that abolishes effector competence independent of
    the checkpoint axis
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A high-affinity blocking agent selectively interrupts a single endogenous negative-regulation
    receptor-ligand interaction, releasing suppressed effector activity without directly targeting the
    effector or the target tissue, while a stratified-enrollment design ensures safety validation across
    previously excluded subpopulations.

    '
  before_state: 'A target system in which effector agents are present at the site of pathology but functionally
    silenced by an endogenous checkpoint receptor-ligand interaction; prior first-line interventions targeting
    the pathology directly yield minimal objective response (2-3%) and marginal survival benefit; the
    dominant patient subpopulation (those with the leading underlying cause) is excluded from all prior
    trials of the checkpoint mechanism due to safety concerns.

    '
  obstacle: 'The checkpoint receptor-ligand interaction actively suppresses effector function at the site
    of pathology, and prior direct-targeting interventions cannot overcome this immune-evasive mechanism;
    simultaneously, safety concerns about the checkpoint mechanism in the dominant patient subpopulation
    (chronic viral infection of the affected organ) have led to their systematic exclusion from all prior
    trials, creating a compounding gap in both efficacy and safety knowledge.

    '
  transformation: 'Apply a fully human monoclonal antibody that selectively binds and blocks the checkpoint
    receptor, restoring suppressed effector activity at the site of pathology; enroll patients in aetiology-stratified
    cohorts (including previously excluded subpopulations with controlled viral load) to simultaneously
    validate efficacy and safety across the full real-world patient distribution; demonstrate that efficacy
    is independent of prior first-line treatment failure and biomarker expression level.

    '
  invariant_exploited: 'The checkpoint-mediated suppression of effector activity is reversible upon receptor
    blockade — effector cells retain functional competence and are merely held in a suppressed state by
    a single receptor-ligand interaction, not irreparably exhausted or absent; resistance to prior direct-targeting
    therapy is orthogonal to the checkpoint axis, so prior treatment failure does not diminish checkpoint-blockade
    efficacy.

    '
  cost_paid: 'Open-label non-comparative design precludes head-to-head causal claims against existing
    therapies; cross-trial comparisons to historical benchmarks are subject to confounding; the trial
    is not powered for subgroup comparisons across aetiology cohorts; biomarker (PD-L1) at the chosen
    cutoff does not predict response, leaving biomarker-guided patient selection unresolved; the mechanism
    does not address the underlying viral infection (no sustained antiviral response).

    '
  preconditions:
  - Effector cells expressing the target checkpoint receptor are present at the site of pathology (confirmed
    by histological detection of checkpoint-expressing infiltrating cells)
  - Effector-cell suppression is mediated primarily by the single checkpoint axis being targeted, not
    by redundant or parallel immunosuppressive pathways
  - Previously excluded subpopulations can be safely enrolled under controlled conditions (e.g., viral
    load below a defined threshold with concurrent antiviral therapy)
  - Prior first-line therapy failure does not deplete or irreversibly exhaust the effector-cell compartment
  failure_modes:
  - Effector-cell compartment is absent or terminally exhausted rather than checkpoint-suppressed, rendering
    receptor blockade ineffective
  - Redundant or parallel immunosuppressive pathways (beyond the targeted checkpoint axis) maintain effector
    suppression despite single-axis blockade
  - Checkpoint blockade triggers immune-mediated toxicity in the target organ that outweighs therapeutic
    benefit in patients with pre-existing organ compromise
  - The checkpoint receptor is not expressed on effector cells at the site of pathology in a given patient
    subset, predicting non-response
sources:
- id: PMC-7539326
  title: 'Nivolumab in patients with advanced hepatocellular carcinoma (CheckMate 040): an open-label,
    non-comparative, phase 1/2 dose escalation and expansion trial'
  url: https://doi.org/10.1016/s0140-6736(17)31046-2
solves:
- P-nivolumab-in-patients-with-advanced-hepatocellular-carci
uses:
- pd1_checkpoint_blockade
- aetiology_stratified_cohort_enrollment
breaks_obstacle:
- pd1_inhibitor_exclusion_of_viral_hepatitis_patients
- multikinase_inhibitor_low_response_ceiling
depends_on: []
combines_with:
- PMC-5564292
- PMC-5719487
- PMC-5705936
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 52.22
  clarity_editor:
    role: eng-08
    exec_on: eng-13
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
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Nivolumab, a fully human IgG4 monoclonal antibody that blocks PD-1 checkpoint signalling and restores suppressed effector T-cell antitumour activity, achieved a 20% objective response rate (95% CI 15–26) in heavily pretreated advanced hepatocellular carcinoma patients — a rate far exceeding the 2–3% seen with sorafenib and 7% with regorafenib — with a manageable safety profile and durable responses up to 17 months [s:007] [s:031].
- **The Trick:** Rather than excluding patients with chronic viral hepatitis (as all prior PD-1 inhibitor studies had done), the investigators stratified into separate aetiology cohorts (uninfected, HCV-infected, HBV-infected) and demonstrated that nivolumab efficacy was independent of both hepatitis status and prior sorafenib exposure, while confirming no new hepatic safety signals emerged in virally infected patients [s:032] [s:033].
- **Counterfactual:** Without the aetiology-stratified cohort design, the trial would have excluded roughly 47% of the dose-expansion population (101 of 214 patients with HCV or HBV), potentially missing the real-world majority of hepatocellular carcinoma cases driven by chronic viral infection [s:005] [s:022].

## 1. What Was the Problem?
Hepatocellular carcinoma accounts for approximately 90% of over 850,000 annual liver cancer cases worldwide, and is frequently diagnosed at advanced stages where treatment options are critically limited [s:005]. Sorafenib, a multikinase inhibitor, was the only approved systemic therapy, yielding a median overall survival of just 10·7 months versus 7·9 months for placebo (hazard ratio [HR] 0·69, 95% CI 0·55–0·87; p<0·001) [s:005]. For patients who progressed on sorafenib, regorafenib offered only modest improvement (10·6 months vs 7·8 months; HR 0·62, 95% CI 0·50–0·78; p<0·001) [s:005]. Chronic hepatitis C or B infection is the leading cause of hepatocellular carcinoma, yet all previous PD-1 inhibitor studies had excluded patients with chronic viral hepatitis, leaving a massive therapeutic and knowledge gap [s:032] [s:005]. The presence of tumour-infiltrating lymphocytes expressing PD-1 in hepatocellular carcinoma lesions suggested that checkpoint blockade might work, but no clinical proof existed [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was twofold. First, sorafenib and regorafenib — both multikinase inhibitors — produced objective response rates of only 2–3% and 7% respectively, with median survival barely exceeding 10 months, leaving a vast unmet need [s:031] [s:005]. Second, and critically, every prior study of PD-1 inhibitors had excluded patients with chronic viral hepatitis because hepatic safety events with CTLA-4 checkpoint inhibitors had been reported in virally infected patients with hepatocellular carcinoma [s:032]. This exclusion meant that the real-world hepatocellular carcinoma population — where chronic HCV or HBV infection is the leading cause — was entirely unrepresented in immunotherapy trials [s:005] [s:032]. The result was a compounding problem: no efficacy data in the dominant aetiology subgroup, and no safety data to reassure clinicians about using checkpoint inhibitors in patients with compromised livers.

## 3. What Solution Worked
CheckMate 040 administered nivolumab as intravenous monotherapy every 2 weeks in a phase 1/2 open-label design with dose escalation (0.1–10 mg/kg, 3+3 design) and dose expansion at 3 mg/kg [s:010] [s:022]. The trial enrolled 262 patients across four aetiology cohorts — uninfected, HCV-infected, and HBV-infected — including both sorafenib-naive and sorafenib-progressor subgroups [s:017] [s:022]. In the dose-expansion phase (214 patients), nivolumab 3 mg/kg achieved an objective response rate of 20% (95% CI 15–26), with three complete responses and 39 partial responses, and a disease control rate of 64% [s:024]. Responses were observed regardless of hepatitis aetiology (23% in uninfected untreated/intolerant, 21% in uninfected sorafenib progressors, 20% in HCV-infected, 14% in HBV-infected) and regardless of PD-L1 expression level [s:025] [s:026] [s:029]. The safety profile was manageable with grade 3/4 treatment-related adverse events in 19% of expansion patients and no treatment-related deaths [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Mechanism:** Nivolumab is a fully human IgG4 monoclonal antibody that disrupts PD-1 immune checkpoint signalling, thereby restoring antitumour activity of otherwise suppressed effector T cells — exploiting the presence of PD-1-expressing tumour-infiltrating lymphocytes found in hepatocellular carcinoma lesions [s:007] [s:006].
2. **Aetiology-stratified enrollment:** Patients were divided into uninfected, HCV-infected, and HBV-infected cohorts, with HBV patients required to have viral load <100 IU/mL on antiviral therapy, directly addressing the safety gap left by all prior PD-1 trials [s:009] [s:032].
3. **Dose selection:** Dose escalation across 0.1–10 mg/kg showed no maximum tolerated dose and no dose-associated increase in treatment-related adverse events; 3 mg/kg was selected for expansion based on these results and data from other tumour types [s:020] [s:022].
4. **Efficacy independent of sorafenib status:** Objective response rates were comparable between sorafenib-naive/intolerant (23%) and sorafenib-progressor (21%) uninfected cohorts, demonstrating that prior multikinase inhibitor failure did not diminish checkpoint blockade efficacy [s:025] [s:033].
5. **Durable responses:** Median duration of response reached 17 months in the dose-escalation phase and 9·9 months (95% CI 8·3 to not estimable) in the dose-expansion phase, with 67% of responders still ongoing at data cutoff — far exceeding the transient responses of kinase inhibitors [s:021] [s:024].
6. **PD-L1 independence:** Responses occurred regardless of baseline PD-L1 expression (26% in PD-L1 ≥1% vs 19% in PD-L1 <1%), suggesting that PD-L1 signalling by non-tumour cells may also contribute to efficacy [s:029] [s:034].

## 5. Concrete Walkthrough / Core Equation
We verify the Clopper-Pearson exact confidence interval for a binomial proportion, which the trial used to compute the 95% CI for the objective response rate of 20% (95% CI 15–26) in 214 dose-expansion patients [s:015] [s:024]. The Clopper-Pearson lower bound for k successes in n trials at confidence level α is the Beta quantile B(α/2; k, n−k+1), and the upper bound is B(1−α/2; k+1, n−k) [d:toy_check]. We implement a pure-Python regularised incomplete beta function via a continued-fraction expansion (Lentz's method) to compute these quantiles without external dependencies [d:toy_check].

```python
# [d:toy_check]
import math

def _betacf(a, b, x):
    """Continued fraction for the incomplete beta function (Lentz's method)."""
    TINY, EPS = 1e-30, 3e-7
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    if abs(d) < TINY: d = TINY
    d = 1.0 / d; h = d
    for m in range(1, 200):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d; c = 1.0 + aa / c
        if abs(d) < TINY: d = TINY
        if abs(c) < TINY: c = TINY
        d = 1.0 / d; h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d; c = 1.0 + aa / c
        if abs(d) < TINY: d = TINY
        if abs(c) < TINY: c = TINY
        d = 1.0 / d; de = d * c; h *= de
        if abs(de - 1.0) < EPS: break
    return h

def _betai(a, b, x):
    """Regularised incomplete beta function I_x(a,b)."""
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    lbeta = (math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
             + a * math.log(x) + b * math.log(1.0 - x))
    front = math.exp(lbeta)
    if x < (a + 1.0) / (a + b + 2.0):
        return front * _betacf(a, b, x) / a
    return 1.0 - front * _betacf(b, a, 1.0 - x) / b

def _beta_ppf(p, a, b):
    """Inverse of regularised incomplete beta via bisection."""
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if _betai(a, b, mid) < p: lo = mid
        else: hi = mid
    return (lo + hi) / 2.0

def clopper_pearson_ci(k, n, alpha=0.05):
    """Clopper-Pearson exact 95% CI for binomial proportion k/n."""
    lower = _beta_ppf(alpha / 2, k, n - k + 1)
    upper = _beta_ppf(1 - alpha / 2, k + 1, n - k)
    return lower, upper

# Dose-expansion: 42 responders out of 214 patients (paper: 20%, 95% CI 15–26)
k, n = 42, 214
lo, hi = clopper_pearson_ci(k, n)
p_hat = k / n
assert round(p_hat * 100) == 20, f"Point estimate {p_hat*100:.1f}% should round to 20%"
assert abs(lo * 100 - 15) < 1.5, f"Lower bound {lo*100:.1f}% should be ~15%"
assert abs(hi * 100 - 26) < 1.5, f"Upper bound {hi*100:.1f}% should be ~26%"
print(f"p_hat={p_hat*100:.1f}%, CI=[{lo*100:.1f}%, {hi*100:.1f}%]")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The trial's primary limitation is the lack of randomised control arms — all comparisons to sorafenib benchmarks (10·7 months median OS, 2–3% response rate) are cross-trial, not head-to-head [s:034] [s:005]. A subsequent randomised phase 3 was ongoing at publication to address this [s:035]. PD-L1 expression at the 1% tumour-cell cutoff did not predict response, but the authors note that PD-L1 on tumour-infiltrating lymphocytes (not yet evaluated) might be a more informative biomarker, and that inhibition of PD-L1 signalling by non-tumour cells could explain efficacy in PD-L1-low patients [s:034]. The study was not powered for statistical comparisons between aetiology subgroups (HCV vs HBV vs uninfected), so apparent differences in response rates (14–23%) cannot be taken as definitive [s:033]. Nivolumab exhibited limited antiviral activity — no sustained HCV virological response beyond 24 weeks was achieved, and no HBV reactivation occurred but also no anti-HBs seroconversion [s:026]. The open-label, non-comparative design means response assessment by investigator (RECIST 1.1) could be subject to bias, though blinded independent central review by mRECIST yielded a comparable 19% response rate in the sorafenib-pretreated subgroup [s:027].
