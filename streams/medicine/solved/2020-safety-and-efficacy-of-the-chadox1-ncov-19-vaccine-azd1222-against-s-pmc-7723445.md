---
schema_version: '2.1'
id: PMC-7723445
kind: solved_problem
title: 'Safety and efficacy of the ChAdOx1 nCoV-19 vaccine (AZD1222) against SARS-CoV-2:
  an interim analysis of four randomised controlled trials in Brazil, South Africa,
  and the UK'
year: 2020
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e5333abc9ca7a1dced806dcd005e1cad3634a2678071da26e9b54930713ff87b
one_sentence_insight: A chimpanzee adenoviral vector vaccine delivering the SARS-CoV-2
  spike gene in two doses achieved 70.4% efficacy against symptomatic infection in
  a pooled interim analysis of 11,636 participants.
the_trick: The vaccine uses a replication-deficient chimpanzee adenoviral vector (ChAdOx1)
  to deliver the SARS-CoV-2 spike protein gene, triggering binding antibodies, neutralising
  antibodies, and interferon-γ ELISPOT responses. A two-dose prime-boost strategy—initially
  a single dose, later amended after immunogenicity data revealed robust booster responses—produced
  higher antibody titres and superior efficacy, with a low-dose prime followed by
  a standard-dose boost reaching 90% efficacy. Pooling data across four blinded randomised
  controlled trials in three countries provided the statistical precision that no
  individual trial could achieve alone.
counterfactual: Without the two-dose prime-boost strategy, the robust booster responses
  identified in early immunogenicity cohorts would not have been leveraged, and the
  protocol modifications to a two-dose regime in COV001 and COV002 were specifically
  triggered by those data. Without pooled analysis, individual trials like COV001
  and COV005 lacked sufficient cases to meet the prespecified minimum of five eligible
  cases, making any standalone efficacy estimate statistically meaningless.
enabling_conditions:
- Replication-deficient chimpanzee adenoviral vector (ChAdOx1) safely delivers spike
  protein gene without risk of replication
- Two-dose prime-boost immunisation schedule produces higher antibody titres than
  single dose
- Pooled prespecified analysis plan with regulatory sign-off (UK MHRA, EU EMA) before
  any data analysis
- Rigorous 1:1 block randomisation with opaque syringe covers maintaining blinding
  across diverse populations
- Vaccine storage at 2–8°C enabling global distribution without ultra-cold chain
- Robust Poisson regression model with age, study, and treatment group adjustment
  for efficacy estimation
problem_structure:
  objects: Randomised controlled trial participants assigned to vaccine (ChAdOx1 nCoV-19
    at standard or low dose) or control (MenACWY conjugate vaccine or saline); NAAT-confirmed
    symptomatic SARS-CoV-2 case counts; person-months of follow-up; viral particle
    dose quantities; antibody titres and ELISPOT responses.
  unknown: Vaccine efficacy (1 − relative risk) against virologically confirmed symptomatic
    SARS-CoV-2 infection occurring more than 14 days after the second dose, with confidence
    intervals and significance testing across dosing cohorts.
  constraints: Minimum five cases required per trial for eligibility; interim analysis
    triggered at 53 cases in SD/SD cohort; gamma α-spending function adjusts significance
    levels between interim and final analyses; blinding maintained via opaque syringe
    covers; prespecified analysis plan signed off before unblinding; manufacturing
    discrepancy between spectrophotometry and qPCR quantification introduces dose
    uncertainty in COV002.
  objective: Demonstrate that vaccine efficacy exceeds a prespecified 20% threshold
    with statistical significance at the interim α level (4.16%), while confirming
    an acceptable safety profile across 74,341 person-months of follow-up.
  regime: Interim analysis regime with 98 accrued cases (77% power for 20% efficacy
    threshold assuming true efficacy of 70%); median follow-up of 3.4 months; moderate
    sample sizes across four trials pooled to achieve precision unattainable by any
    single trial.
  invariants: Randomisation ratio fixed at 1:1; blinding maintained throughout; primary
    endpoint definition (NAAT-positive swab plus qualifying symptom after 14 days
    post-second dose) held constant across all trials; statistical model (robust Poisson
    regression with log period-at-risk offset) prespecified and unchanged.
failed_attempts:
- approach: Individual trial efficacy assessment in COV001 and COV005
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Neither COV001 nor COV005 met the prespecified criterion of at least
    five cases eligible for the primary outcome, making them ineligible for individual
    efficacy assessment and requiring pooling with other trials to achieve statistical
    robustness.
  span: s:033
- approach: Single-dose vaccination protocol for younger cohorts
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The original single-dose protocol for younger cohorts had to be amended
    mid-trial after immunogenicity data revealed robust booster responses, indicating
    the single-dose regime was insufficient to achieve optimal immune response and
    complicating the analysis design.
  span: s:015
- approach: Standalone manufacturing dose quantification via spectrophotometry in
    COV002
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Differences were observed between spectrophotometry and qPCR quantification
    methods for a batch produced at a contract manufacturing organisation, creating
    uncertainty about the actual delivered viral particle dose and confounding dose-efficacy
    interpretation.
  span: s:017
- approach: Competing vaccine developers reporting efficacy via media releases
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Three competitors—Pfizer/BioNTech, Moderna, and the Gamaleya National
    Research Center—had reported initial efficacy results only in media releases,
    not through peer-reviewed publication, leaving no independently verifiable peer-reviewed
    efficacy data available at the time of the literature search.
  span: s:005
operator_interface:
  requires:
  - Multiple independent randomized controlled trials targeting the same intervention
    and endpoint definition across heterogeneous sites
  - A prespecified pooled analysis plan with regulatory sign-off before any data analysis
  - A minimum case-accrual threshold per cohort to ensure statistical power for the
    primary efficacy endpoint
  - A replication-incompetent delivery vector carrying a single well-characterized
    antigen gene
  produces:
  - A pooled efficacy estimate (1 − adjusted relative risk) with confidence intervals
    exceeding any individual trial's precision
  - A safety profile aggregated across diverse populations and geographies with person-month
    exposure accounting
  - A dose-regimen interaction signal (e.g., standard vs low-dose prime) detectable
    only through cross-cohort pooling
  conflicts_with:
  - When individual trial sites use incompatible endpoint definitions or case-ascertainment
    criteria, preventing valid pooling
  - When manufacturing discrepancies introduce unresolvable uncertainty about the
    actual delivered dose, confounding dose-response inference
  - When interim analysis is triggered before any single cohort meets the minimum
    case threshold, yielding no individually interpretable result
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Pool multiple independent randomized controlled trials sharing a
    common intervention and endpoint definition into a single prespecified analysis,
    computing a unified efficacy estimate via adjusted relative risk from a robust
    regression model stratified by site and covariates.

    '
  before_state: 'Multiple independent randomized controlled trials, each individually
    underpowered (insufficient case accrual for tight confidence intervals), targeting
    the same intervention against the same endpoint across heterogeneous sites and
    populations.

    '
  obstacle: 'Individual trial sizes are insufficient to generate statistically robust
    efficacy estimates; no single trial meets the minimum case threshold for primary
    endpoint evaluation, and site-level heterogeneity in population, protocol amendments,
    and manufacturing batches introduces confounding that prevents naive aggregation.

    '
  transformation: 'Prespecify a pooled analysis plan with regulatory oversight; define
    a uniform primary endpoint (NAAT-confirmed symptomatic disease >14 days post-second
    dose); apply a robust Poisson regression with terms for study, treatment group,
    and age group, using the log of the period at risk as an offset; compute efficacy
    as 1 − adjusted relative risk; apply a gamma α-spending function to adjust significance
    levels between interim and final analyses.

    '
  invariant_exploited: 'The multiplicative relative-risk model is invariant to site-specific
    baseline incidence rates when properly stratified; the robust Poisson regression
    with offset absorbs heterogeneous follow-up durations across sites, preserving
    the efficacy ratio as the sole estimand of interest.

    '
  cost_paid: 'Interim analysis requires α-spending adjustment (reducing the effective
    significance level from 5% to ~4.16%), reducing power at interim; pooling across
    sites assumes exchangeability of the treatment effect, which may be violated by
    dose-manufacturing discrepancies or protocol amendments; individual trial results
    are subsumed and cannot be independently reported until the pooled analysis is
    complete.

    '
  preconditions:
  - At least two independent randomized controlled trials with identical intervention,
    endpoint definition, and randomization scheme
  - A prespecified pooled analysis plan signed off by regulatory authorities before
    any data analysis
  - A minimum case-accrual threshold (e.g., ≥5 cases per cohort) to ensure the primary
    endpoint is evaluable
  - Uniform case-ascertainment criteria (NAAT positivity plus qualifying symptoms)
    applied across all sites
  - A replication-incompetent delivery vector with a well-characterized antigen gene
    insert
  failure_modes:
  - If individual cohorts fail to meet the minimum case threshold, they are excluded
    from the pooled analysis, reducing the effective sample size and generalizability
  - If manufacturing discrepancies (e.g., between spectrophotometry and qPCR quantification)
    introduce unresolvable dose uncertainty, the dose-response interaction becomes
    confounded
  - If protocol amendments (e.g., mid-trial switch from single-dose to two-dose) create
    non-exchangeable subpopulations, the pooled estimate may be biased by differential
    confounding (e.g., interval between doses)
  - If the α-spending function is mis-specified, the interim analysis may either inflate
    false-positive risk or lose power unnecessarily
sources:
- id: PMC-7723445
  title: 'Safety and efficacy of the ChAdOx1 nCoV-19 vaccine (AZD1222) against SARS-CoV-2:
    an interim analysis of four randomised controlled trials in Brazil, South Africa,
    and the UK'
  url: https://doi.org/10.1016/s0140-6736(20)32661-1
solves:
- P-safety-and-efficacy-of-the-chadox1-ncov-19-vaccine-azd12
uses:
- randomized-controlled-parallel-arm-assignment
- randomized-double-blind-placebo-controlled-trial-design
breaks_obstacle:
- targeted-panel-blindness-to-novel-agent
- definitional-fragmentation-across-sites
depends_on: []
combines_with:
- PMC-7787219
- PMC-7745181
provenance:
  memory_snapshot_sha: f2cedf28fb4a
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 62.22
  clarity_editor:
    role: eng-08
    exec_on: eng-11
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A chimpanzee adenoviral vector vaccine carrying the SARS-CoV-2 spike protein gene, delivered as two doses, achieved 70·4% overall efficacy (95·8% CI 54·8–80·6) against symptomatic NAAT-confirmed SARS-CoV-2 in a pooled interim analysis of 11 636 participants across four randomised controlled trials in the UK, Brazil, and South Africa [s:003].
- **The Trick:** The vaccine exploits a replication-deficient chimpanzee adenoviral vector (ChAdOx1) to deliver the SARS-CoV-2 structural surface glycoprotein antigen (spike protein) gene, triggering both binding and neutralising antibodies plus interferon-γ ELISPOT responses, with a second dose producing higher antibody titres as a booster [s:009] [s:010].
- **Counterfactual:** Without the two-dose prime-boost strategy, the robust booster responses identified in early immunogenicity cohorts would not have been leveraged, and the protocol modifications to a two-dose regime in COV001 and COV002 were specifically triggered by those data [s:015] [s:019].

## 1. What Was the Problem?

The SARS-CoV-2 pandemic caused substantial mortality among older adults and those with pre-existing health conditions, alongside severe global economic repercussions from physical distancing measures [s:007]. A large proportion of the population in many countries had escaped infection and remained non-immune, meaning vaccines were needed to increase population immunity and prevent severe disease [s:008]. At the time of the literature search (Nov 23, 2020), there were no licensed vaccines against SARS-CoV-2, and no peer-reviewed publications on the efficacy of any SARS-CoV-2 vaccines in development were available [s:005]. Forty-eight vaccine candidates were under clinical evaluation, with 11 in phase 3 efficacy studies [s:008]. The development of safe, effective, affordable, and deployable vaccines was paramount to solving the pandemic crisis [s:007]. The specific challenge was to generate rigorous phase 3 efficacy data from randomised controlled trials while maintaining safety monitoring across diverse populations and geographies [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

No licensed SARS-CoV-2 vaccine existed at the time, and no peer-reviewed efficacy publications were available from any developer [s:005]. Three competitors—Pfizer/BioNTech, Moderna, and the Gamaleya National Research Center—had reported initial efficacy results only in media releases, not through peer-reviewed publication [s:005]. The critical bottleneck was that individual trial sizes were insufficient to generate statistically robust efficacy estimates with tight confidence intervals [s:013]. Neither COV001 nor COV005 met the prespecified criterion of at least five cases eligible for the primary outcome, making them ineligible for individual efficacy assessment [s:033]. Additionally, a manufacturing discrepancy arose in COV002: differences were observed between spectrophotometry and qPCR quantification methods for a batch produced at a contract manufacturing organisation, creating uncertainty about the actual delivered dose [s:017]. The original single-dose protocol for younger cohorts had to be amended mid-trial after immunogenicity data revealed robust booster responses, complicating the analysis design [s:015] [s:019].

## 3. What Solution Worked

The solution was a pooled interim analysis combining data from four ongoing blinded, randomised, controlled trials (COV001, COV002, COV003, COV005) across three countries, yielding 11 636 participants in the primary efficacy analysis [s:002] [s:012]. The ChAdOx1 nCoV-19 vaccine uses a replication-deficient chimpanzee adenoviral vector containing the SARS-CoV-2 spike protein gene, administered as two doses of 5 × 10¹⁰ viral particles (standard dose), with a subset in the UK receiving a low dose (2·2 × 10¹⁰ viral particles) as the first dose followed by a standard dose [s:009] [s:002] [s:017]. Vaccine efficacy was calculated as 1 minus relative risk from a robust Poisson regression model adjusted for age, study, and treatment group, with the logarithm of the period at risk as an offset variable [s:034]. The pooled analysis plan was prespecified, developed with extensive regulatory feedback from the UK MHRA and EU EMA, and signed off before any data analysis was conducted [s:013] [s:032]. The vaccine can be stored and distributed at 2–8°C, making it particularly suitable for global distribution [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Vector design:** The ChAdOx1 nCoV-19 vaccine consists of a replication-deficient chimpanzee adenoviral vector carrying the SARS-CoV-2 structural surface glycoprotein (spike protein) gene, enabling the host immune system to recognise and mount responses against the viral antigen without risk of replication [s:009].

2. **Two-dose prime-boost immunisation:** Participants received two doses 5 × 10¹⁰ viral particles apart (standard dose), with a subset receiving a low first dose (2·2 × 10¹⁰ viral particles) followed by a standard dose; the second dose produced higher antibody titres, confirming the booster strategy [s:002] [s:010] [s:017].

3. **Rigorous randomisation and blinding:** Participants were randomised 1:1 to vaccine or control (MenACWY conjugate vaccine or saline) using block randomisation stratified by study site and group, with syringes covered with opaque material to maintain blinding [s:024].

4. **Pooled analysis across four trials:** Data from COV002 (UK) and COV003 (Brazil) were pooled for the primary efficacy analysis, with COV001 and COV005 excluded for insufficient case accrual; this pooling provided greater precision than any individual study could achieve [s:013] [s:033].

5. **Endpoint definition and case ascertainment:** The primary outcome was virologically confirmed symptomatic SARS-CoV-2, defined as a NAAT-positive swab combined with at least one qualifying symptom (fever ≥37·8°C, cough, shortness of breath, or anosmia or ageusia), occurring more than 14 days after the second dose [s:031] [s:002].

6. **Statistical model:** Efficacy was computed as 1 minus adjusted relative risk using a robust Poisson regression model with terms for study, treatment group, and age group, with the log of the period at risk as an offset; a gamma α-spending function adjusted significance levels between interim and final analyses [s:034] [s:035].

7. **Results achieved:** In the SD/SD cohort, efficacy was 62·1% (95% CI 41·0–75·7; 27 of 4440 vaccinated vs 71 of 4455 control); in the LD/SD cohort, efficacy was 90·0% (67·4–97·0; three of 1367 vs 30 of 1374; p_interaction = 0·010); overall efficacy was 70·4% (95·8% CI 54·8–80·6; 30 of 5807 vs 101 of 5829) [s:003].

8. **Safety confirmed:** Across 74 341 person-months of follow-up, 175 severe adverse events occurred in 168 participants (84 in the vaccine group, 91 in the control group), with only three events classified as possibly vaccine-related; ten hospitalisations for severe SARS-CoV-2 occurred, all in the control arm, including one death [s:003].

## 5. Concrete Walkthrough / Core Equation

The core efficacy formula from the paper is: Vaccine Efficacy = 1 − Relative Risk, where Relative Risk = (incidence in vaccinated) / (incidence in control) [s:034]. We can verify this with the exact numbers reported for the SD/SD cohort: 27 cases out of 4440 vaccinated, and 71 cases out of 4455 in the control group [s:003]. The relative risk is (27/4440) / (71/4455), and efficacy = 1 − RR. We verify that this yields approximately 62·1% as reported. We also verify the overall pooled figure: 30/5807 vs 101/5829 should yield approximately 70·4% [s:003].

```python
# [d:toy_check]
import numpy as np

# SD/SD cohort data from [s:003]
cases_vax_sd = 27
n_vax_sd = 4440
cases_ctrl_sd = 71
n_ctrl_sd = 4455

# Compute relative risk and efficacy for SD/SD
incidence_vax_sd = cases_vax_sd / n_vax_sd
incidence_ctrl_sd = cases_ctrl_sd / n_ctrl_sd
rr_sd = incidence_vax_sd / incidence_ctrl_sd
efficacy_sd = 1 - rr_sd

# Verify SD/SD efficacy ≈ 62.1%
assert abs(efficacy_sd - 0.621) < 0.005, f"SD/SD efficacy mismatch: {efficacy_sd}"

# Overall pooled data from [s:003]
cases_vax_all = 30
n_vax_all = 5807
cases_ctrl_all = 101
n_ctrl_all = 5829

incidence_vax_all = cases_vax_all / n_vax_all
incidence_ctrl_all = cases_ctrl_all / n_ctrl_all
rr_all = incidence_vax_all / incidence_ctrl_all
efficacy_all = 1 - rr_all

# Verify overall efficacy ≈ 70.4%
assert abs(efficacy_all - 0.704) < 0.005, f"Overall efficacy mismatch: {efficacy_all}"

# LD/SD cohort data from [s:003]
cases_vax_ld = 3
n_vax_ld = 1367
cases_ctrl_ld = 30
n_ctrl_ld = 1374

incidence_vax_ld = cases_vax_ld / n_vax_ld
incidence_ctrl_ld = cases_ctrl_ld / n_ctrl_ld
rr_ld = incidence_vax_ld / incidence_ctrl_ld
efficacy_ld = 1 - rr_ld

# Verify LD/SD efficacy ≈ 90.0%
assert abs(efficacy_ld - 0.900) < 0.005, f"LD/SD efficacy mismatch: {efficacy_ld}"

print(f"SD/SD efficacy: {efficacy_sd:.4f}")
print(f"LD/SD efficacy: {efficacy_ld:.4f}")
print(f"Overall efficacy: {efficacy_all:.4f}")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The interim analysis was triggered when at least 53 cases had accrued in the SD/SD cohort; 98 cases were available at data lock, providing 77% power for the 20% efficacy threshold assuming a true vaccine efficacy of 70% [s:036]. The α level for this interim analysis was calculated at 4·16% using a gamma α-spending function, with significance declared if the lower bound of the (1 − α)% CI exceeded 20% [s:035] [s:036]. The interaction between the SD/SD and LD/SD cohorts was statistically significant (p_interaction = 0·010), indicating a genuine difference in efficacy between the two dosing regimens [s:003]. Exploratory subgroup analyses suggested that age and the interval between vaccine doses were potential confounders, as the LD/SD cohort in the UK received their second dose after a substantial gap due to protocol amendment timing [s:039] [s:019]. The analysis is explicitly interim: all trials were continuing to accrue data for future analyses, and neither COV001 nor COV005 had yet met the minimum case threshold for inclusion [s:033] [s:035]. The safety dataset of 74 341 person-months (median 3·4 months) provides moderate follow-up, and longer-term safety and efficacy data were deferred to future analyses [s:042]. The vaccine's storage at 2–8°C is a practical advantage for global distribution, but the dose-manufacturing discrepancy between spectrophotometry and qPCR quantification in COV002 introduced uncertainty about the actual delivered viral particle count in the LD/SD cohort [s:006] [s:017].
