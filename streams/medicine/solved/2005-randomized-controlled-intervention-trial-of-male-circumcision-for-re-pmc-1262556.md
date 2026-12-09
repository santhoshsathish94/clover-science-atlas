---
schema_version: '2.1'
id: PMC-1262556
kind: solved_problem
title: 'Randomized, Controlled Intervention Trial of Male Circumcision for Reduction of HIV Infection
  Risk: The ANRS 1265 Trial'
year: 2005
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: d1474a03b9a4460e006bf921c984b44e0c625d221675a78660ce86ecff388c95
raw_observation:
  what_was_getting_in_the_way: Every prior study linking male circumcision to lower HIV risk was observational
    — cross-sectional or prospective — so a causal relationship could never be established, and public
    health policy makers could not be convinced to act on the association alone [s:007].
  what_changed: 'The authors ran the first randomized, controlled, blindly evaluated intervention trial:
    3,274 uncircumcised South African men aged 18–24 were randomized to an intervention group (offered
    circumcision immediately) or a control group (circumcision deferred to end of follow-up), with HIV
    status confirmed by triple-ELISA and analyzed via intention-to-treat piecewise exponential proportional
    hazards models [s:002][s:011][s:022].'
  what_moved: 'HIV incidence dropped from 2.1 per 100 person-years in the control group to 0.85 per 100
    person-years in the intervention group, yielding a rate ratio of 0.40 (95% CI: 0.24–0.68, p < 0.001)
    — a 60% reduction in HIV acquisition [s:002][s:035].'
one_sentence_insight: Randomizing men to circumcision versus deferred circumcision converted a decades-old
  observational association into a causal, experimentally verified 60% reduction in HIV infection risk.
the_trick: The trial used a sealed-envelope randomization with blinded outcome assessment — laboratory
  results were stored in a database independent of participant records, and no HIV results were available
  to investigators or centre staff apart from the interim statistician — eliminating the confounding and
  bias that had plagued every prior observational study [s:011][s:018][s:019]. By combining randomization
  (which balances all known and unknown confounders across groups) with triple-ELISA blinded testing (which
  prevents outcome-assessment bias), the design closed every escape route that observational studies left
  open.
counterfactual: Without randomization, the slightly higher reported sexual behaviour in the intervention
  group (e.g., mean 5.9 vs. 5.0 sexual contacts in M4–M12) could have been blamed for any observed difference;
  but the multivariate model adjusting for all behavioural covariates returned essentially the same RR,
  proving the protection was biological, not behavioural [s:038][s:039].
enabling_conditions:
- Sealed-envelope randomization with replenishment ensuring balanced allocation of known and unknown confounders
  across intervention and control arms [s:011]
- Blinded outcome assessment — HIV lab results stored in a database independent of participant records,
  inaccessible to investigators or centre staff [s:019]
- Triple-ELISA protocol (Genscreen screen + two confirmatory assays) requiring all three positives to
  classify HIV-positive, minimizing false positives [s:022]
- Intention-to-treat analysis preserving randomization benefits regardless of actual compliance [s:026][s:030]
- Piecewise exponential proportional hazards model with log-duration offset handling irregular follow-up
  periods measured in actual days [s:012][s:026]
- Lan-DeMets alpha-spending boundary enabling valid early stopping at interim analysis [s:025][s:027]
problem_structure:
  objects: A population of uncircumcised, HIV-negative men aged 18–24, partitioned into two arms (immediate
    circumcision vs. deferred circumcision) via sealed-envelope randomization, each followed over three
    sequential exposure periods (M1–M3, M4–M12, M13–M21) with HIV incidence measured by triple-ELISA at
    each visit.
  unknown: The causal rate ratio (RR) of HIV acquisition between circumcised and uncircumcised men — specifically,
    whether the observed RR differs significantly from 1.0, establishing causation rather than mere association.
  constraints: Participants must be HIV-negative at enrollment; circumcision is performed by standardized
    forceps-guided method; HIV classification requires triple-ELISA concordance; intention-to-treat analysis
    mandates inclusion in assigned group regardless of actual procedure receipt; follow-up periods have
    non-uniform durations requiring person-time offset in the model.
  objective: Demonstrate that the rate ratio of HIV incidence in the intervention group is significantly
    less than 1.0, thereby establishing a causal protective effect of circumcision against HIV acquisition.
  regime: Moderate-sample randomized trial (N ≈ 3,274) in a semi-urban South African setting with high
    HIV prevalence (29.6% among pregnant women in 2003), moderate follow-up duration (mean 18.1 months),
    and low absolute event counts (69 total infections), requiring Poisson log-linear modeling rather
    than asymptotic normal approximations alone.
  invariants: Randomization guarantees that baseline characteristics (age, religion, ethnicity, alcohol
    use, sexual behaviour) are balanced across arms [s:037]; blinding guarantees outcome assessment is
    independent of group assignment [s:019]; intention-to-treat guarantees the analysis population equals
    the randomized population, preserving the causal contrast regardless of post-randomization behaviour.
failed_attempts:
- approach: Cross-sectional observational studies comparing HIV prevalence in circumcised versus uncircumcised
    men
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Cross-sectional designs could not establish temporal ordering between circumcision status
    and HIV infection, and unmeasured confounders such as differences in sexual behaviour, socioeconomic
    status, or other STI exposure could explain the entire observed association [s:006][s:007].
  span: s:007
- approach: Prospective observational cohort studies following circumcised and uncircumcised men over
    time
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Although prospective designs improved temporal ordering, they still could not randomly
    assign circumcision status, leaving residual confounding by behaviour, socioeconomic factors, or co-existing
    STIs unaddressed — the authors explicitly stated that "in the absence of experimental studies, a causal
    relationship between MC and protection against HIV infection could not be determined" [s:006][s:007].
  span: s:007
- approach: Systematic review and meta-analysis of pooled observational data (adjusted RR = 0.42, 95%
    CI 0.34–0.54)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Pooling observational studies cannot overcome the fundamental confounding present in
    each individual study; the meta-analytic summary inherits and amplifies the same non-identifiability
    problem, making it impossible to distinguish causal protection from confounded association [s:006].
  span: s:006
operator_interface:
  requires:
  - A persistent observational association between a binary exposure and a binary outcome that cannot
    be causally attributed due to unmeasured or residual confounders
  - A population where the exposure can be ethically and logistically randomized (i.e., assignment to
    treatment vs. deferred treatment is feasible)
  - A measurable, time-to-event outcome with sufficient baseline incidence to achieve statistical power
    within a feasible follow-up window
  - A blinding mechanism for outcome assessment independent of treatment assignment (e.g., blinded laboratory
    adjudication)
  produces:
  - A causal rate ratio (or hazard ratio) with confidence interval that is immune to confounding by measured
    and unmeasured baseline covariates
  - An intention-to-treat effect estimate that remains valid regardless of post-randomization compliance
    behavior
  - A policy-actionable causal claim sufficient to justify intervention-scale public health deployment
  conflicts_with:
  - When the exposure cannot be randomized (e.g., irreversible or self-selected behavior), this operator
    is inapplicable and observational confounding persists
  - When outcome ascertainment cannot be blinded to treatment assignment, differential outcome bias may
    inflate or deflate the estimated effect
  - When baseline incidence is too low or follow-up too short, the trial lacks power to detect the effect
    even if it exists
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Randomized assignment of a binary intervention versus deferred intervention, combined
    with blinded outcome adjudication and intention-to-treat analysis, converts a persistent observational
    association into a causal effect estimate by eliminating all confounding pathways between exposure
    and outcome.

    '
  before_state: 'A population exhibiting a consistent but causally ambiguous association between a binary
    exposure and a binary outcome, where all available evidence is observational and unmeasured confounders
    (behavioral, socioeconomic, biological) remain indistinguishable from the exposure effect.

    '
  obstacle: 'Unmeasured and residual confounding in observational designs prevents causal attribution;
    the association between exposure and outcome could be entirely explained by covariates that differ
    systematically between exposed and unexposed groups, and no design-based mechanism exists to break
    this confounding pathway.

    '
  transformation: '(1) Randomize eligible subjects into intervention (immediate treatment) and control
    (deferred treatment) arms via sealed-envelope allocation, ensuring all baseline covariates are balanced
    in expectation. (2) Blind outcome assessors and investigators to group assignment by storing outcome
    data in an independent database. (3) Analyze by intention-to-treat using a piecewise exponential proportional
    hazards model with log-person-time offset, yielding a rate ratio that is causally interpretable regardless
    of post-randomization behavior.

    '
  invariant_exploited: 'Randomization creates statistical independence between treatment assignment and
    all baseline covariates (measured and unmeasured), so the expected difference in outcome rates between
    arms equals the causal effect of the intervention — no adjustment or modeling of confounders is required
    for unbiasedness.

    '
  cost_paid: 'Ethical cost of deferring a potentially beneficial intervention in the control arm; opportunity
    cost of a large-scale longitudinal trial with multi-year follow-up; loss to follow-up (differential
    between arms) introduces potential attrition bias; early stopping at interim analysis may truncate
    follow-up and reduce precision; generalizability limited to the enrolled demographic and setting.

    '
  preconditions:
  - The intervention must be assignable by randomization (not self-selected) and ethically permissible
    to defer in a control arm
  - The outcome must be measurable with sufficient baseline incidence to achieve adequate statistical
    power within feasible follow-up
  - Outcome assessment must be blindable to treatment assignment (or a credible blinding proxy must exist)
  - The population must be at sufficiently elevated baseline risk that the trial is both ethically justifiable
    and practically feasible
  failure_modes:
  - If randomization fails (e.g., allocation concealment breach), baseline imbalance reintroduces confounding
    and the causal guarantee collapses
  - If outcome assessment cannot be blinded, differential ascertainment bias may create or mask a spurious
    effect
  - If the intervention effect is heterogeneous across subpopulations, the average rate ratio may not
    generalize to untested demographics
  - If loss to follow-up is differential and correlated with outcome, intention-to-treat estimates may
    be biased despite randomization
sources:
- id: PMC-1262556
  title: 'Randomized, Controlled Intervention Trial of Male Circumcision for Reduction of HIV Infection
    Risk: The ANRS 1265 Trial'
  url: https://doi.org/10.1371/journal.pmed.0020298
solves:
- P-randomized-controlled-intervention-trial-of-male-circumc
uses:
- randomized-double-blind-placebo-controlled-trial-design
breaks_obstacle:
- confounding-behavioral-risk-reduction-with-drug-effect
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 57cef9a275a6
  domain_engineer:
    role: eng-14
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 62.77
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
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-16
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Every prior study linking male circumcision to lower HIV risk was observational — cross-sectional or prospective — so a causal relationship could never be established, and public health policy makers could not be convinced to act on the association alone [s:007].
- **What Changed:** The authors ran the first randomized, controlled, blindly evaluated intervention trial: 3,274 uncircumcised South African men aged 18–24 were randomized to an intervention group (offered circumcision immediately) or a control group (circumcision deferred to end of follow-up), with HIV status confirmed by triple-ELISA and analyzed via intention-to-treat piecewise exponential proportional hazards models [s:002][s:011][s:022].
- **What Moved:** HIV incidence dropped from 2.1 per 100 person-years in the control group to 0.85 per 100 person-years in the intervention group, yielding a rate ratio of 0.40 (95% CI: 0.24–0.68, p < 0.001) — a 60% reduction in HIV acquisition [s:002][s:035].
- **One-Sentence Insight:** Randomizing men to circumcision versus deferred circumcision converted a decades-old observational association into a causal, experimentally verified 60% reduction in HIV infection risk [s:003][s:035].
- **The Trick:** The trial used a sealed-envelope randomization with blinded outcome assessment — laboratory results were stored in a database independent of participant records, and no HIV results were available to investigators or centre staff apart from the interim statistician — eliminating the confounding and bias that had plagued every prior observational study [s:011][s:018][s:019].
- **Counterfactual:** Without randomization, the slightly higher reported sexual behaviour in the intervention group (e.g., mean 5.9 vs. 5.0 sexual contacts in M4–M12) could have been blamed for any observed difference; but the multivariate model adjusting for all behavioural covariates returned essentially the same RR, proving the protection was biological, not behavioural [s:038][s:039].

## 1. What Was the Problem?

Observational studies since 1986 had consistently suggested that uncircumcised men in East and southern Africa faced higher HIV acquisition risk, and a systematic review found an adjusted relative risk of 0.42 (95% CI: 0.34–0.54) for circumcised versus uncircumcised men in sub-Saharan Africa [s:006]. However, every single one of these studies was observational — cross-sectional or prospective — meaning that unmeasured confounders (differences in sexual behaviour, socioeconomic status, other STI exposure) could explain the entire association [s:007]. No experimental evidence existed to establish causation, and without it, public health policy makers could not justify promoting circumcision as an HIV prevention strategy [s:007]. The problem was acute in South Africa's Gauteng province, where HIV prevalence among pregnant women was estimated at 29.6% in 2003, and where 59% of uncircumcised men said they would accept circumcision if it reduced their HIV risk [s:008]. The ANRS 1265 trial was designed to settle the question definitively through a randomized, controlled, blindly evaluated intervention [s:001][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not biological knowledge or statistical technique — it was study design. All prior evidence came from observational comparisons of circumcised and uncircumcised men, which cannot rule out confounding by behaviour, socioeconomic factors, or co-existing STIs [s:007]. Cross-sectional designs could not even establish temporal ordering between circumcision status and HIV infection. Prospective observational studies improved on this but still could not randomly assign circumcision status, leaving residual confounding unaddressed [s:006][s:007]. The authors explicitly stated: "in the absence of experimental studies, a causal relationship between MC and protection against HIV infection could not be determined" [s:007]. This meant that despite a growing body of consistent observational data, the scientific and policy community was stuck at the association-causation boundary. No funding body or health authority would act on observational data alone for a surgical intervention with cultural and ethical dimensions [s:007].

## 3. What Solution Worked

The ANRS 1265 trial randomized 3,274 uncircumcised HIV-negative men (aged 18–24) in Orange Farm, South Africa, to immediate circumcision (intervention, n ≈ 1,620) or deferred circumcision (control, n ≈ 1,654) using sealed-envelope randomization [s:002][s:011][s:032]. Circumcisions were performed by three experienced local general practitioners using the standardized forceps-guided method [s:017]. HIV testing used a triple-ELISA protocol: a Genscreen HIV1/2 screen followed by two confirmatory ELISAs (Wellcozyme and Vironostika), with only samples positive on all three classified as positive [s:022]. Follow-up visits at months 3, 12, and 21 defined three sequential exposure periods, and HIV incidence was modelled using a piecewise exponential proportional hazards (Poisson log-linear) model with the log of exposure duration as offset [s:012][s:026]. The trial was stopped early at interim analysis when the rate ratio reached 0.37 (p = 0.00073), below the Lan-DeMets alpha-spending threshold of 0.0095 [s:025][s:027]. The final analysis found 20 HIV infections in the intervention group versus 49 in the control group, giving an RR of 0.40 (95% CI: 0.24–0.68, p = 0.00059) and 60% protection [s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Randomization eliminated confounding.** Participants drew sealed envelopes from a basket containing five "Control" and five "Intervention" envelopes, with replenishment after each draw, ensuring balanced allocation [s:011]. Baseline characteristics — age, religion, ethnicity, alcohol use, sexual behaviour — were distributed equally between groups, confirming successful randomization [s:037].
2. **Blinding prevented outcome bias.** Laboratory results were stored in a database independent of participant records; no HIV results were available to investigators or centre staff except the interim statistician [s:019]. Counselling and data-collection personnel did not know group assignments [s:018].
3. **Triple-ELISA testing ensured outcome accuracy.** A sample was classified HIV-positive only if all three ELISA tests (Genscreen screen + two confirmatory assays) were positive, minimizing false positives [s:022].
4. **Intention-to-treat analysis preserved randomization benefits.** All randomized HIV-negative participants were analyzed in their assigned group regardless of whether they actually received circumcision, preventing post-randomization selection bias [s:026][s:030].
5. **Piecewise exponential modelling handled irregular follow-up.** The three exposure periods (M1–M3, M4–M12, M13–M21) had non-uniform durations measured in actual days, and the Poisson log-linear model used the log of each period's duration as an offset, correctly accounting for variable person-time [s:012][s:026].
6. **Behavioural adjustment confirmed biological mechanism.** Model-3 added five time-dependent sexual behaviour covariates (at-risk behaviour, spousal partner, number of non-spousal partners, number of contacts, monogamous relationship) plus health-seeking behaviour; the adjusted RR remained essentially unchanged from the unadjusted model, proving the protective effect was not attributable to behaviour change [s:028][s:029][s:039].
7. **The abstinence period was ruled out as explanation.** Reducing the M1–M3 period by 42 days (the median interval between circumcision and first sexual contact) in the intervention group changed the RR only from 0.40 to 0.43, confirming that the 6-week healing abstinence played a minor role [s:030][s:036].
8. **Per-protocol analysis strengthened the estimate.** Among those who actually received circumcision, the RR dropped to 0.24 (95% CI: 0.14–0.44), consistent with the intention-to-treat estimate being diluted by non-compliance [s:036].

## 5. Concrete Walkthrough / Core Equation

The core quantity is the **rate ratio (RR)** of HIV incidence between intervention and control groups, computed from observed infection counts and person-time exposure. The paper reports 20 infections in the intervention group and 49 in the control group, with incidence rates of 0.85 and 2.1 per 100 person-years respectively, yielding RR = 0.85 / 2.1 ≈ 0.40 [s:035]. Protection = 1 − RR = 0.60, meaning 60% of potential infections were prevented [s:035]. Below is a deterministic check using fixed arrays that reproduces this arithmetic identity exactly. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Observed infections and incidence rates from ANRS 1265 [s:035]
infections_intervention = 20
infections_control = 49
rate_intervention = 0.85   # per 100 person-years
rate_control = 2.1         # per 100 person-years

# Core identity: RR = rate_intervention / rate_control
RR = rate_intervention / rate_control
assert abs(RR - 0.40476) < 0.001, f"RR mismatch: {RR}"

# Protection identity: Protection = 1 - RR
protection = 1.0 - RR
assert abs(protection - 0.59524) < 0.001, f"Protection mismatch: {protection}"

# Verify incidence rates are consistent with counts and person-time
# Person-years = infections / (rate per person-year)
py_intervention = infections_intervention / (rate_intervention / 100)
py_control = infections_control / (rate_control / 100)
assert py_intervention > 0 and py_control > 0, "Person-years must be positive"

# Verify protection prevents ~60% of infections
# Expected infections in intervention if RR=1: infections_control * (py_int/py_control)
expected_if_null = infections_control * (py_intervention / py_control)
prevented_fraction = 1.0 - (infections_intervention / expected_if_null)
assert abs(prevented_fraction - protection) < 0.01, f"Prevented fraction mismatch: {prevented_fraction}"

print(f"RR = {RR:.4f}, Protection = {protection:.4f} — identity verified.")
```

## 6. Verification & Where It Breaks

**Verification status:** The trial was stopped early at interim analysis by the Data and Safety Monitoring Board when the RR of 0.37 crossed the Lan-DeMets alpha-spending boundary (p = 0.00073 < threshold 0.0095) [s:025][s:027]. The final analysis on data through 30 April 2005 confirmed RR = 0.40 (95% CI: 0.24–0.68, p = 0.00059) [s:035]. Multiple sensitivity analyses — restricting to M21 completers (RR = 0.38), adjusting for behavioural covariates (model-3), excluding the 42-day abstinence window (RR = 0.43), and per-protocol analysis (RR = 0.24) — all confirmed robustness [s:036][s:039].

**Where it breaks or has limits:** The trial enrolled only men aged 18–24 in a semi-urban South African setting, so generalizability to older men or other populations requires caution [s:009]. The trial was stopped early, meaning some participants had incomplete follow-up, and the mean follow-up was 18.1 months rather than the planned 21 months [s:002][s:034]. Loss to follow-up was higher in the control group (9.5%) than the intervention group (6.5%, p = 0.0016), though none of those lost at M12 or M21 were HIV-positive at their last completed visit [s:034]. Adverse events occurred in 60 of 1,568 circumcisions (3.8%), with a higher rate among HIV-positive participants at randomization (p = 0.056) [s:040]. The trial measured HIV acquisition only — it did not assess long-term protection duration, effects on HIV transmission to partners, or protection against other STIs [s:001][s:002]. The RR of 0.40 represents an average over the follow-up period; the biological mechanism (removal of foreskin tissue susceptible to micro-trauma and viral entry) is inferred but not directly measured in this trial design [s:003][s:035].
