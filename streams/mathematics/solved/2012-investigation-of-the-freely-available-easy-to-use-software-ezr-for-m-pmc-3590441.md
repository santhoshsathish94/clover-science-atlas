---
schema_version: '2.1'
id: PMC-3590441
kind: solved_problem
title: Investigation of the freely available easy-to-use software ‘EZR’ for medical statistics
year: 2012
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 82774cc64c0a3f5c83b2cacfc0f3ed754400dc3dbba5e24a743f62a1a7b28092
one_sentence_insight: EZR bridges the gap between R's full statistical computing power and clinician usability
  by wrapping advanced medical-statistics functions behind a point-and-click graphical interface.
the_trick: Rather than inventing new statistical methods, EZR extends R commander's limited basic-statistics
  GUI by adding a curated set of medical-statistics functions—survival analysis, competing risks, Fine-Gray
  regression, time-dependent covariates, ROC, meta-analysis—that are automatically translated into the
  correct R commands when the user clicks a menu item. The generated script is visible and editable in
  a Script window, preserving full reproducibility while eliminating the need to write any S-language
  code.
counterfactual: Without EZR, a clinician studying hematopoietic SCT would need to either master R's S-language
  programming to access competing risk and time-dependent covariate functions, or rely on commercial packages
  (SAS, SPSS, Stata) that do not implement these necessary analyses at all. The statistical methods exist
  in R but are locked behind a programming-language barrier that excludes the target user population.
enabling_conditions:
- R's open-source extensibility allows new GUI functions to be added without modifying the core statistical
  engine
- The cmprsk package provides the underlying competing-risk computation (cumulative incidence, Gray's
  test, Fine-Gray regression) that EZR exposes via menus
- R commander's architecture supports automatic generation of visible, editable R scripts from GUI actions,
  preserving reproducibility
- Cross-platform installers bundle R, R commander, and EZR together without interfering with existing
  installations
problem_structure:
  objects: Time-to-event data with competing risks (e.g., relapse vs. non-relapse mortality after stem
    cell transplantation), covariate vectors, cause-specific hazard functions, cumulative incidence functions,
    and subdistribution hazard ratios.
  unknown: The correct cumulative incidence for each competing event type, subdistribution hazard ratios
    from Fine-Gray regression, and the effect of time-dependent covariates on survival outcomes.
  constraints: The sum of all cumulative incidence functions plus the event-free survival probability
    must equal exactly 1 at every time point; treating competing events as censored (naive 1−Kaplan–Meier)
    violates this identity and overestimates event incidence.
  objective: Provide clinicians with correct, reproducible estimates of competing-risk cumulative incidence
    and covariate effects without requiring programming knowledge.
  regime: Clinical survival analysis with moderate sample sizes typical of single-center or registry-based
    hematopoietic SCT studies; no asymptotic regime assumptions beyond standard survival-analysis large-sample
    theory.
  invariants: The decomposition F₁(t) + F₂(t) + ... + S(t) = 1 holds exactly for correctly computed cumulative
    incidence functions; the naive 1−KM approach breaks this invariant by treating competing events as
    censoring.
failed_attempts:
- approach: Commercial statistical packages (SAS, SPSS, Stata) used for medical data analysis
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: SAS, SPSS, and Stata simply did not implement competing risk analysis or proportional
    hazards regression with time-dependent covariates, both of which are essential for hematopoietic SCT
    studies, leaving clinicians unable to perform necessary analyses regardless of their statistical training.
  span: s:003
- approach: Direct use of R's S-language programming for advanced statistical methods
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: R supports all the needed functions including competing risk and time-dependent covariate
    analysis, but requires users to write commands in the S statistical language, creating a steep learning
    curve that excludes non-programmer clinicians from accessing these methods.
  span: s:003
- approach: R commander's built-in graphical interface for basic statistics
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: R commander provided a graphical interface for R but its built-in statistical functions
    were limited, especially in the field of medical statistics such as survival analysis with competing
    risks, failing to cover the specialized analyses clinicians needed.
  span: s:003
- approach: Naive 1−Kaplan–Meier method applied to competing risks data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Treating deaths without relapse as censored observations in the 1−KM method overestimates
    the incidence of relapse because it attempts to predict relapse incidence for patients who actually
    died, causing the sum of relapse incidence, non-relapse mortality, and relapse-free survival to exceed
    100%.
  span: s:020
operator_interface:
  requires:
  - A structured dataset with at least one time-to-event variable and a categorical status variable encoding
    distinct event types
  - An existing statistical computing engine (e.g., R) with the necessary analysis packages installed
    or bundled
  - User intent to perform a specific class of statistical analysis (survival, competing risks, regression,
    meta-analysis)
  produces:
  - Executable analysis commands (in the underlying scripting language) automatically generated from menu
    selections, visible and editable for reproducibility
  - Cumulative incidence functions that satisfy the exact decomposition identity F1(t) + F2(t) + ... +
    S(t) = 1 at every time point
  - Subdistribution hazard ratios with confidence intervals from Fine-Gray regression, correctly accounting
    for competing events
  conflicts_with:
  - When more than one time-dependent covariate is needed simultaneously (only one TD covariate supported)
  - When categorical variables with >2 levels must be encoded for Fine-Gray regression (manual dummy-variable
    creation required, unlike other regression modes)
  - When the analysis target is the cumulative incidence function but the user applies cause-specific
    hazard methods (log-rank, Cox) without re-coding the status variable, yielding different estimands
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A point-and-click interface layer is constructed over an existing general-purpose computational
    engine, translating high-level menu selections into the engine''s native commands, thereby reducing
    the prerequisite skill set from programming fluency to menu navigation while preserving full access
    to the engine''s capabilities.

    '
  before_state: 'A general-purpose computational engine exists with the needed analytical functions, but
    accessing them requires writing native-language commands; a limited GUI layer exists but lacks coverage
    of the target analytical domain; commercial alternatives lack the domain-specific functions entirely.

    '
  obstacle: 'The target analytical methods (e.g., competing-risk decomposition, time-dependent covariate
    regression) are available in the computational engine but gated behind a programming-language barrier;
    the existing GUI covers only basic operations; commercial tools lack the methods altogether. The naive
    workaround (treating competing events as censoring) violates the probability decomposition identity,
    causing estimated incidences to sum above 1.

    '
  transformation: 'Extend the existing GUI framework by adding a curated set of domain-specific menu items,
    each bound to a pre-written sequence of native-language commands that invoke the correct engine functions.
    The generated command script is surfaced to the user for transparency and reproducibility.

    '
  invariant_exploited: 'The computational engine already implements the correct mathematical decompositions
    (e.g., cumulative incidence functions satisfying F1 + F2 + S = 1 exactly); the interface layer exploits
    this by routing user intent to the correct engine calls without reimplementing or approximating the
    mathematics.

    '
  cost_paid: 'The interface covers only the curated set of analyses added by the developer; users are
    limited to the menu options provided (e.g., only one time-dependent covariate at a time, manual dummy-variable
    creation for Fine-Gray regression). Platform-specific feature gaps may arise. The abstraction hides
    the underlying language, so users cannot extend beyond the provided menus without learning the native
    language.

    '
  preconditions:
  - A general-purpose computational engine with the target analytical functions already implemented as
    callable routines
  - A GUI framework extensible with custom menu items and command-generation logic
  - The target analytical domain has a finite, enumerable set of standard analyses that can be mapped
    to menu items
  failure_modes:
  - The curated menu set does not cover a needed analysis, forcing the user back to the native language
    (the original barrier)
  - The interface exposes only a subset of engine parameters, silently omitting options that would change
    the analysis outcome
  - Platform-specific implementation gaps cause features available on one OS to be missing on another
  - Users who do not inspect the generated command script may not realize the interface is applying defaults
    or simplifications (e.g., single TD covariate only)
sources:
- id: PMC-3590441
  title: Investigation of the freely available easy-to-use software ‘EZR’ for medical statistics
  url: https://doi.org/10.1038/bmt.2012.244
solves:
- P-investigation-of-the-freely-available-easy-to-use-softwa
uses:
- gui-to-command-translation
- cumulative-incidence-decomposition
- menu-driven-variable-construction
breaks_obstacle:
- advanced-statistical-methods-inaccessible-without-programming
- commercial-packages-lack-competing-risk-and-time-dependent-covariate-analysis
- naive-1-minus-KM-overestimates-competing-risk-incidence
depends_on: []
combines_with:
- PMC-7931819
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 63.25
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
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
- **One-Sentence Insight:** EZR wraps the full power of R's statistical computing environment—including competing risk analysis, proportional hazards regression with time-dependent covariates, meta-analysis, and sample size calculation—behind a point-and-click graphical interface, making advanced medical statistics accessible to clinicians who cannot write code in the S statistical language [s:002].
- **The Trick:** Rather than inventing new statistical methods, EZR extends R commander's limited basic-statistics GUI by adding a curated set of medical-statistics functions (survival analysis, competing risks, Fine-Gray regression, time-dependent covariates, ROC, meta-analysis) that are automatically translated into the correct R commands when the user clicks a menu item, with the generated script visible and editable in a Script window [s:003] [s:007].
- **Counterfactual:** Without EZR, a clinician studying hematopoietic SCT would need to either master R's S-language programming to access competing risk and time-dependent covariate functions, or rely on commercial packages (SAS, SPSS, Stata) that do not implement these necessary analyses at all [s:002] [s:003].

## 1. What Was the Problem?
Clinicians conducting studies on hematopoietic stem cell transplantation (SCT) needed to perform specialized statistical analyses—competing risk analysis, proportional hazards regression with time-dependent covariates, receiver operating characteristics analyses, meta-analyses, and sample size calculations—that were either unavailable or inaccessible through existing software [s:002]. Commercial packages like SAS, SPSS, and Stata, while widely used, did not implement competing risk analysis or proportional hazards regression with time-dependent covariates, which are necessary for SCT studies [s:003]. R, the open-source statistical environment, supports these functions but requires users to write commands in the S statistical language, which is not clinician-friendly [s:003]. R commander provided a graphical interface for R but its built-in statistical functions were limited, especially in the field of medical statistics [s:003]. The problem was therefore a gap between the availability of advanced statistical methods in R and the inability of non-programmer clinicians to use them without learning a programming language.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was twofold. First, commercially available packages (SAS, SPSS, Stata) simply did not implement competing risk analysis or proportional hazards regression with time-dependent covariates—both essential for hematopoietic SCT studies [s:002] [s:003]. Second, while R did support these functions, it required users to write commands in the S statistical language, creating a steep learning curve for clinicians [s:003]. R commander offered a graphical user interface for R, but its built-in statistical functions were limited, especially for medical statistics such as survival analysis with competing risks [s:003]. The naive approach of using the 1−Kaplan–Meier method for competing risks data (treating deaths without relapse as censored observations) overestimates the incidence of relapse, because it attempts to predict the incidence of relapse when patients who actually died would have relapsed, causing the sum of incidence of relapse, non-relapse mortality, and relapse-free survival to exceed 100% [s:020]. No existing tool bridged the gap between R's statistical power and clinician usability for these specialized analyses.

## 3. What Solution Worked
The author built EZR (Easy R) by extending R commander with additional statistical functions specifically targeting medical statistics [s:003]. EZR is freely available and runs on both Windows and Mac OS X [s:002]. It provides point-and-click access to survival analyses (Kaplan–Meier curves, log-rank tests, Cox proportional hazards regression), competing risk analyses (cumulative incidence functions, Gray's test, Fine-Gray proportional hazard regression), time-dependent covariate analysis, receiver operating characteristics analyses, meta-analyses, sample size calculations, diagnostic test accuracy, matched-pair analysis, and a wide array of standard statistical tests and graphs [s:002] [s:016] [s:017] [s:018] [s:019] [s:020] [s:021] [s:022] [s:024]. When a user clicks a menu item, EZR automatically creates and executes the corresponding R commands, which appear in a Script window and can be saved for reproducibility and sharing [s:007]. The competing risk analyses are powered by adding the `cmprsk` package to R [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Install and launch:** The user downloads and runs an installer (Windows) or follows installation instructions (Mac OS X), which sets up R, R commander, and EZR together without interfering with any existing R installation [s:004] [s:005].
2. **Import data:** Data from Excel, CSV, SPSS, Stata, or clipboard can be imported through the menu system, eliminating the need for data-format conversion commands [s:009].
3. **Create and modify variables:** Users can create new variables (e.g., dichotomizing a continuous variable like Age into Age40) or generate dummy variables for categorical predictors needed in Fine-Gray regression, all through menu clicks [s:010] [s:011].
4. **Run descriptive statistics:** Frequency distributions, numerical summaries, histograms, and two-way tables with statistical tests are accessible from menus [s:013] [s:014].
5. **Perform survival analysis:** Users select Kaplan–Meier survival curve and log-rank test, specifying a time-to-event variable and a status variable (1 for event, 0 for no event), and receive survival curves, point estimates with 95% confidence intervals, and log-rank test results [s:017].
6. **Run Cox proportional hazards regression:** Users specify time-to-event, status, and explanatory variables, with options for Wald test, proportional hazards assumption testing, baseline survival curve, and stepwise selection [s:018].
7. **Handle time-dependent covariates:** For variables that change status after transplantation (e.g., acute GVHD), users select the TD covariate function, specifying the covariate variable and the time at which it changes, avoiding immortal-time bias [s:019].
8. **Perform competing risk analysis:** Users select cumulative incidence of competing events and Gray's test, specifying a status variable with distinct codes for each event type (e.g., 1 for relapse, 2 for non-relapse mortality, 0 for no event), obtaining cumulative incidence curves and Gray's test results [s:021].
9. **Run Fine-Gray regression:** Users specify the event of interest and explanatory variables to obtain subdistribution hazard ratios with 95% confidence intervals and P-values [s:022].
10. **Save and reproduce:** All generated R commands are visible in the Script window and can be saved, enabling reproducibility and sharing with other investigators [s:007].

## 5. Concrete Walkthrough / Core Equation
Consider a toy dataset of 6 patients in a competing risks setting where we want to verify the key identity that the cumulative incidence functions for all competing events plus the event-free probability sum to 1 at any time point [d:toy_check]. The paper explains that the naive 1−KM method overestimates relapse incidence because it treats competing events as censored, causing the sum of relapse incidence, non-relapse mortality, and relapse-free survival to exceed 100% [s:020]. The cumulative incidence function (CIF) correctly subdivides the probability of failure into the probability corresponding to each competing event [s:020]. We construct a small deterministic example: at time t=3, suppose the cause-specific hazards are λ₁=0.1 (relapse), λ₂=0.2 (non-relapse mortality), and the overall survival function S(t)=exp(−(λ₁+λ₂)·t). The CIF for event 1 is F₁(t) = (λ₁/(λ₁+λ₂))·(1−S(t)), and similarly for event 2. The identity F₁(t) + F₂(t) + S(t) = 1 must hold exactly.

```python
# [d:toy_check]
import numpy as np

# Deterministic competing risks toy: exponential cause-specific hazards
lam1 = 0.1  # relapse hazard
lam2 = 0.2  # non-relapse mortality hazard
t = 3.0     # time point

lam_total = lam1 + lam2
S_t = np.exp(-lam_total * t)  # overall event-free survival

# Cumulative incidence functions (subdistribution functions)
F1_t = (lam1 / lam_total) * (1 - S_t)  # CIF for relapse
F2_t = (lam2 / lam_total) * (1 - S_t)  # CIF for non-relapse mortality

# Core identity: F1 + F2 + S = 1
assert np.isclose(F1_t + F2_t + S_t, 1.0), "CIF identity violated"

# Verify the naive 1-KM overestimation: treating event 2 as censoring
# gives F1_naive = 1 - exp(-lam1*t), which overestimates F1_t
F1_naive = 1 - np.exp(-lam1 * t)
assert F1_naive > F1_t, "Naive 1-KM should overestimate CIF"

# Verify sum exceeds 1 under naive approach
sum_naive = F1_naive + F2_t + S_t
assert sum_naive > 1.0, "Naive sum should exceed 100%"

print(f"S(t)={S_t:.4f}, F1(t)={F1_t:.4f}, F2(t)={F2_t:.4f}")
print(f"Sum (correct)={F1_t+F2_t+S_t:.4f}, Sum (naive)={sum_naive:.4f}")
```

The assertion `F1_t + F2_t + S_t = 1` confirms the cumulative incidence decomposition is exact, while `F1_naive > F1_t` and `sum_naive > 1.0` confirm the overestimation problem described in the paper [s:020] [d:toy_check].

## 6. Verification & Where It Breaks
EZR's competing risk analysis relies on the `cmprsk` package added to R, which implements the cumulative incidence function and Gray's test [s:021]. The Fine-Gray proportional hazard regression produces subdistribution hazard ratios, but the paper cautions that results should be interpreted carefully—for example, in the sample analysis, the use of PB as stem cell graft showed a subdistribution hazard ratio of 2.37 (95% CI: 1.11–5.04; P=0.025), yet the overall P-value for stem cell graft by the Wald test was 0.070, indicating the result should be considered with caution [s:022]. The time-dependent covariate function in EZR is limited to a simple TD covariate: it can handle only one TD covariate that is initially 0 and may change to a value of 1 thereafter [s:019]. Dummy variables must be manually created before Fine-Gray regression modeling for categorical variables with more than two categories, unlike multiple regression, logistic regression, and Cox regression where R creates them automatically [s:011]. On Mac OS X, importing Excel files and creating new data sets directly in EZR are not available, unlike on Windows [s:005]. The log-rank test and Cox proportional hazards regression remain valid for competing risks data but evaluate the cause-specific hazard function instead of the cumulative incidence function, requiring different variable coding [s:023].
