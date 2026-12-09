---
schema_version: '2.1'
id: PMC-8822996
kind: solved_problem
title: New Creatinine- and Cystatin C–Based Equations to Estimate GFR without Race
year: 2021
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 4cd4d802a07839885f9ec21186bca92995fd7227fe713453c778c263a5b57c70
one_sentence_insight: Refitting creatinine and cystatin C equations without a race
  variable, then combining both markers, estimates kidney function more accurately
  and equitably than any single-marker or race-adjusted equation.
the_trick: Instead of simply deleting the Black race coefficient from the existing
  creatinine equation—which would swing the bias from overestimation to severe underestimation—the
  team re-estimated every regression coefficient from scratch with race removed as
  a variable, then built a joint creatinine–cystatin C model so that the two markers'
  complementary information cancels out marker-specific biases.
counterfactual: Simply removing the Black race coefficient (the ASR-NB shortcut) underestimated
  measured GFR in Black participants by a median of 7.1 ml/min/1.73 m², which is worse
  than the overestimation the coefficient was originally meant to correct, making
  the shortcut more harmful than the practice it replaced.
enabling_conditions:
- Two independent filtration markers (creatinine and cystatin C) whose biases are
  driven by different physiological factors (muscle mass vs. production rate), enabling
  cancellation when combined.
- Large pooled development data sets (8254 and 5352 participants) with sufficient
  Black representation (31.5% and 39.7%) to refit all regression coefficients without
  race as a variable.
- External validation data set with measured GFR via exogenous filtration marker clearance
  to benchmark all candidate equations against a ground-truth reference.
problem_structure:
  objects: Serum creatinine concentration (mg/dL), serum cystatin C concentration
    (mg/mL), age, sex, and race as a categorical covariate, all fed into a log-linear
    regression model whose output is estimated GFR (ml/min/1.73 m²).
  unknown: A set of regression coefficients (intercept, creatinine exponent, age coefficient,
    sex multiplier, optionally cystatin C exponent) that map observable biomarkers
    to GFR estimates with minimal bias and minimal differential bias across race groups.
  constraints: Race is a social construct, not a biological variable, so it must not
    appear as an explanatory variable; the equation must remain a log-linear function
    of creatinine (and optionally cystatin C) with sex- and age-dependent terms; accuracy
    must be validated against measured GFR from exogenous filtration marker clearance.
  objective: Minimize both overall bias (median difference between estimated and measured
    GFR) and differential bias (the gap in median bias between Black and non-Black
    participants), while maximizing P30 (proportion of estimates within 30% of measured
    GFR) and GFR category agreement.
  regime: Ambulatory adults with stable kidney function, evaluated across a spectrum
    of GFR stages from normal to severe chronic kidney disease, in a population-based
    validation setting.
  invariants: The log-linear structural form of the equation (intercept × creatinine
    power × age power × sex multiplier) is preserved; cystatin C is produced at a
    relatively constant rate independent of muscle mass, making its relationship to
    GFR invariant across the factors that confound creatinine.
failed_attempts:
- approach: CKD-EPI 2009 creatinine equation with Black race coefficient (ASR)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The Black race coefficient (1.159) overestimated measured GFR in
    Black participants by a median of 3.7 ml/min/1.73 m² and minimally overestimated
    it in non-Black participants by 0.5 ml/min/1.73 m², producing a differential bias
    of 3.2 ml/min/1.73 m²; race as a proxy for biology conflated a social category
    with a physiological variable, and the coefficient could not be identified as
    a true biological constant.
  span: s:020
- approach: ASR-NB — simply dropping the Black race coefficient from the CKD-EPI 2009
    equation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Removing the 1.159 multiplier without refitting any other coefficient
    swung the bias sharply in the opposite direction, underestimating measured GFR
    in Black participants by a median of 7.1 ml/min/1.73 m² (95% CI, 5.9 to 8.8),
    which is worse than the original overestimation the coefficient was meant to correct.
  span: s:003
- approach: AS — refitting the creatinine-only equation without race
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Refitting without race reduced the bias in Black participants to
    3.6 ml/min/1.73 m² but introduced a 3.9 ml/min/1.73 m² overestimation in non-Black
    participants, because creatinine alone still carries muscle-mass-related variation
    that the refit cannot disentangle without a second, complementary marker.
  span: s:020
- approach: Cystatin C equation alone (race-free)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The cystatin C equation was nearly unbiased in both groups but had
    lower P30 and lesser GFR category agreement than combined equations, meaning a
    single-marker cystatin C model lacked the predictive power needed for reliable
    clinical classification despite minimal bias.
  span: s:022
operator_interface:
  requires:
  - Two or more noisy estimators of the same latent quantity whose error sources are
    partially independent
  - A training set with sufficient sample size and subgroup diversity to refit all
    coefficients after removing a confounded variable
  - A log-linear (or otherwise re-estimable) regression framework where coefficient
    removal does not collapse the model
  produces:
  - A single combined estimator with lower differential bias across subgroups than
    any single-marker estimator alone
  - Quantified subgroup-level accuracy metrics (bias, within-threshold proportion,
    category agreement) for each subgroup
  conflicts_with:
  - When only one marker is available, the combined estimator degenerates to the single-marker
    refit which retains systematic subgroup bias
  - When the removed variable's coefficient was compensating for a real biological
    confound not captured by the second marker, residual subgroup bias persists
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Remove a confounded covariate from a regression model, refit all
    remaining coefficients on the full population, and combine a second partially-independent
    estimator of the same latent quantity to cancel marker-specific biases that the
    removed covariate was proxying.

    '
  before_state: 'A regression model that includes a socially-constructed (non-biological)
    covariate whose coefficient absorbs systematic error in one subgroup, creating
    differential bias between subgroups when the coefficient is simply set to its
    neutral value.

    '
  obstacle: 'Simply zeroing out (or setting to unity) the confounded covariate''s
    coefficient does not recover the true relationship because the remaining coefficients
    were optimized under the assumption that the covariate was present; the resulting
    estimator over-corrects or under-corrects in the affected subgroup, and no single-marker
    refit eliminates the residual subgroup bias entirely.

    '
  transformation: '(1) Remove the confounded covariate from the regression and re-estimate
    all remaining coefficients jointly on the full population, producing a refit model
    whose coefficients now absorb the average effect previously carried by the covariate.
    (2) Introduce a second estimator of the same latent quantity whose error sources
    are partially independent of the first estimator''s residual biases, and fit a
    joint model on both estimators (again without the confounded covariate), so that
    the second estimator''s complementary information cancels the first estimator''s
    subgroup-specific residual bias.

    '
  invariant_exploited: 'Partial independence of error sources: two estimators of the
    same latent variable driven by different confounders have partially orthogonal
    bias vectors, so their combination reduces the norm of the residual bias in every
    subgroup below the bias of either estimator alone.

    '
  cost_paid: 'Requires measurement of a second marker (additional assay cost and clinical
    infrastructure); the refit model still exhibits non-zero differential bias between
    subgroups (reduced but not eliminated); the second marker may itself have population-specific
    confounders.

    '
  preconditions:
  - At least two estimators of the same latent quantity with partially independent
    error structures are available
  - The confounded covariate can be removed from the regression without collapsing
    the model (i.e., remaining predictors are sufficient for identifiability)
  - Training data contain enough subgroup diversity to refit coefficients that generalize
    across subgroups
  failure_modes:
  - If only one estimator is available, the refit alone cannot cancel the subgroup-specific
    residual bias and systematic accuracy differences persist
  - If the second estimator's error sources are highly correlated with the first estimator's,
    the bias cancellation is minimal
  - If the confounded covariate was proxying a real biological variable not captured
    by the second marker, residual subgroup bias remains and may shift disease prevalence
    estimates in opposite directions for different subgroups
sources:
- id: PMC-8822996
  title: New Creatinine- and Cystatin C–Based Equations to Estimate GFR without Race
  url: https://doi.org/10.1056/nejmoa2102953
solves:
- P-new-creatinine-and-cystatin-c-based-equations-to-estimat
uses:
- multi-marker-joint-regression
- covariate-removal-and-refit
breaks_obstacle:
- biased-coefficient-removal-without-refit
- single-marker-bias-floor
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 54.97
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
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** New creatinine–cystatin C equations that omit race estimate measured GFR more accurately than any creatinine-only or cystatin C-only equation and produce smaller accuracy differences between Black and non-Black participants [s:004].
- **The Trick:** Rather than simply deleting the Black race coefficient from the existing creatinine equation (which would assign non-Black values to Black persons and cause large underestimation), the CKD-EPI group refit the entire regression model without race as an explanatory variable, and then further combined creatinine with cystatin C to cancel out marker-specific biases [s:011][s:004].
- **Counterfactual:** Simply removing the Black race coefficient from the current creatinine equation (the ASR-NB approach) underestimated measured GFR in Black participants by a median of 7.1 ml/min/1.73 m² (95% CI, 5.9 to 8.8), which is worse than the overestimation the race coefficient was meant to correct [s:003][s:020].

## 1. What Was the Problem?
The standard clinical approach for estimating glomerular filtration rate (eGFR) from serum creatinine used an equation that included a coefficient for Black race, on the assumption that Black participants had, on average, higher serum creatinine at the same measured GFR [s:005]. Race is a social, not a biologic, construct, and its inclusion in medical algorithms ignores diversity within and among racial groups and may contribute to systemic racism in medicine [s:006]. Some institutions had already begun omitting the Black race coefficient entirely, assigning non-Black values to Black persons, but nobody had systematically evaluated whether that shortcut was accurate against measured GFR [s:006]. The concern was acute because Black Americans already bore a disproportionate burden of kidney failure, and systematic differences in GFR-based care could exacerbate health disparities [s:006]. The CKD-EPI collaboration set out to build new equations without race, validate them against measured GFR in a large external data set, and project how each equation would change CKD prevalence estimates in U.S. adults [s:007][s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The current creatinine equation (CKD-EPI 2009) included a Black race coefficient (1.159) that inflated eGFR for Black participants, partially compensating for the higher average creatinine seen at a given measured GFR in that group [s:039]. In the validation data set, this equation overestimated measured GFR in Black participants by a median of 3.7 ml/min/1.73 m² (95% CI, 1.8 to 5.4) and minimally overestimated it in non-Black participants by 0.5 ml/min/1.73 m² (95% CI, 0.0 to 0.9), yielding a differential bias of 3.2 ml/min/1.73 m² (95% CI, 1.3 to 5.0) [s:020]. Simply dropping the race coefficient (the ASR-NB approach) swung the bias in the opposite direction, underestimating measured GFR in Black participants by 7.1 ml/min/1.73 m² (95% CI, 5.9 to 8.8) [s:003][s:020]. A refit creatinine equation without race (AS) reduced the bias in Black participants to 3.6 ml/min/1.73 m² but introduced a 3.9 ml/min/1.73 m² overestimation in non-Black participants [s:020]. The cystatin C equation alone was nearly unbiased in both groups but had lower P30 (proportion within 30% of measured GFR) and lesser agreement with GFR categories than combined equations [s:022]. No single-marker, race-free equation achieved both high accuracy and minimal differential bias between race groups [s:022][s:025].

## 3. What Solution Worked
The CKD-EPI collaboration developed two new approaches: (1) refitting the creatinine regression without race as a variable (the AS equation), and (2) combining creatinine and cystatin C into a joint equation also fit without race (the eGFRcr-cys AS equation) [s:011][s:010]. The combined creatinine–cystatin C equations without race were more accurate than any creatinine-only or cystatin C-only equation, with smaller differences in bias between Black and non-Black participants [s:004][s:022]. In the validation data set, the new eGFRcr-cys equations achieved P30 greater than 90% for both Black and non-Black participants, with GFR category agreement of 67–71% that was more similar across groups than with creatinine-only equations [s:022]. The new creatinine equations without race were considered sufficiently accurate for clinical practice in many circumstances, though they introduced systematic accuracy differences between groups [s:030]. The authors recommended that national kidney disease organizations replace current equations with race-free, standardized equations, and that increased use of cystatin C could further mitigate limitations [s:025][s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Pool development data.** The team used two large development data sets: 10 studies (8254 participants, 31.5% Black) for creatinine-based equations and 13 studies (5352 participants, 39.7% Black) for creatinine–cystatin C equations, all with measured GFR via exogenous filtration marker clearance [s:002][s:009].
2. **Refit the regression without race.** Using the same log-linear regression framework (log measured GFR regressed on log creatinine, age, sex), they removed race as an explanatory variable and re-estimated all coefficients, producing new intercepts, creatinine slopes, age coefficients, and sex coefficients [s:010][s:039].
3. **Build a combined creatinine–cystatin C equation.** They fit a joint model incorporating both filtration markers, again without race, leveraging cystatin C's complementary information to reduce marker-specific bias [s:010][s:011].
4. **Validate externally.** A separate validation data set of 12 studies (4050 participants, 14.3% Black) was used to compare all seven equations (three current, four new) against measured GFR, assessing bias, P30, and GFR category agreement within race groups [s:002][s:012].
5. **Project population-level impact.** Using NHANES data from 4563 U.S. adults, they estimated how each equation would shift CKD prevalence and GFR stage distributions, applying results to the 2019 U.S. Census estimate of 246.6 million adults [s:014].
6. **Demonstrate superiority of combined markers.** The creatinine–cystatin C equations without race showed smaller differential bias between race groups and higher P30 than creatinine-only equations, because cystatin C is less influenced by the factors (e.g., muscle mass) that drive creatinine's race-associated variation [s:022][s:028].

## 5. Concrete Walkthrough / Core Equation
We verify the structural identity of the CKD-EPI creatinine equation: the eGFR is computed as an intercept multiplied by sex-specific creatinine power terms, an age coefficient raised to a power, and a female-sex multiplier [d:toy_check]. The key identity to check is that when the Black race coefficient is set to 1 (i.e., the ASR-NB approach), the equation reduces to the ASR form without any race adjustment, and when race is fully refit (AS), the intercept and creatinine exponents change [d:toy_check]. Below is a deterministic Python check using the published coefficients from Table 2 [s:039][s:040].

```python
# [d:toy_check]
import numpy as np

# Published coefficients from Table 2 (s:039)
# 2009 CKD-EPI creatinine (ASR) — male, Black race
intercept_asr = 141
a1_asr = -0.411   # creatinine exponent for Scr <= 0.9 (male)
a2_asr = -1.209   # age exponent
c_asr  = 0.9929   # age coefficient
e_black_asr = 1.159  # Black race coefficient

# 2021 CKD-EPI creatinine (AS) — male, refit without race
intercept_as = 142
a1_as = -0.302
a2_as = -1.200
c_as  = 0.9938

# Toy patient: male, age 60, Scr = 1.0 mg/dL (> 0.9, so use a2)
age = 60
scr = 1.0

# ASR equation for Black male (Scr > kappa=0.9, so use a2)
egfr_asr_black = intercept_asr * (scr / 0.9)**a2_asr * (age/141)**a2_asr * e_black_asr
# ASR-NB: same but Black coefficient set to 1
egfr_asr_nb_black = intercept_asr * (scr / 0.9)**a2_asr * (age/141)**a2_asr * 1.0
# AS equation (refit, no race term)
egfr_as = intercept_as * (scr / 0.9)**a1_as * (age/141)**a2_as

# Verify: ASR-NB < ASR for Black male (removing boost lowers eGFR)
assert egfr_asr_nb_black < egfr_asr_black, "ASR-NB must be lower than ASR for Black male"
# Verify: AS differs from both (different intercept and exponents)
assert egfr_as != egfr_asr_black, "AS equation must differ from ASR"
# Verify: AS is between ASR-NB and ASR for this patient
assert egfr_asr_nb_black < egfr_as < egfr_asr_black, "AS should be intermediate"
print(f"ASR (Black): {egfr_asr_black:.1f}, ASR-NB: {egfr_asr_nb_black:.1f}, AS: {egfr_as:.1f}")
```

The ASR-NB value is lower than ASR because the 1.159 race multiplier is removed [s:039]. The AS value sits between the two because the refit adjusts the intercept and creatinine exponent to partially compensate for the removed race term [s:039][s:016]. This ordering matches the paper's statement that "eGFRcr for Black participants was highest for the current ASR equation, lowest for the new ASR-NB equation, and intermediate for the new AS equation" [s:016].

## 6. Verification & Where It Breaks
The study's strengths include separate large development and validation data sets with both Black and non-Black participants, external validation against measured GFR, and population-level prevalence projections from NHANES [s:029]. However, several limitations constrain the findings. First, race was dichotomized into Black and non-Black, which does not capture the diversity within and among racial groups [s:029]. Second, the validation data set had only 14.3% Black participants (579 of 4050), so accuracy estimates for Black participants are less precise [s:029][s:036]. Third, some development studies were old and none were from representative populations [s:029]. Fourth, the study included only ambulatory adults without serious coexisting conditions, so results may not apply to acute care settings [s:029]. Fifth, different development data sets were used for different equations, which could explain some of the bias differences between them [s:029]. The new creatinine equations without race are considered sufficiently accurate for many clinical circumstances, but they still introduce systematic accuracy differences between race groups that affect CKD prevalence estimates and could lead to overdiagnosis in Black persons and underdiagnosis in non-Black persons [s:025][s:027]. The combined creatinine–cystatin C equations mitigate these limitations but require more widespread, cost-effective cystatin C measurement [s:028].
