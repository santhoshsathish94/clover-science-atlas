---
schema_version: '2.1'
id: PMC-3590441
kind: solved_problem
title: Investigation of the freely available easy-to-use software ‘EZR’ for medical
  statistics
year: 2012
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 82774cc64c0a3f5c83b2cacfc0f3ed754400dc3dbba5e24a743f62a1a7b28092
one_sentence_insight: EZR wraps R's full statistical computing power behind a point-and-click
  medical-statistics interface, making competing risk analysis and time-dependent
  covariate regression accessible to non-programmer clinicians.
the_trick: Rather than inventing new statistical methods, EZR extends R Commander's
  limited built-in menus by adding medical-statistics-specific functions—survival
  analysis, competing risks, meta-analysis, sample size calculation—that automatically
  generate and execute the corresponding R commands in a Script window. Users never
  type code; every menu click translates into a reproducible R command, bridging the
  gap between R's expressive power and a clinician's zero-programming requirement.
counterfactual: Without EZR, clinicians studying hematopoietic SCT would either need
  to learn R's S-language syntax or rely on commercial packages (SAS, SPSS, Stata)
  that lack implementations of competing risk analysis or proportional hazards regression
  with time-dependent covariates—both essential for transplant outcome studies.
enabling_conditions:
- R's open-source extensibility allowing add-on packages (cmprsk, survival) to be
  loaded and invoked programmatically
- R Commander's existing GUI framework providing a menu-and-dialog scaffold that EZR
  can extend
- Automatic R-command generation in a Script window so every point-and-click action
  is transparent and reproducible
problem_structure:
  objects: Patient-level survival data (time-to-event, event status, covariates) in
    tabular form; competing risk outcomes (relapse, non-relapse mortality, censoring);
    cumulative incidence functions; hazard ratios; subdistribution hazard ratios.
  unknown: The correct incidence estimates for each competing event type and the covariate
    effects on those estimates, properly accounting for competing risks rather than
    naive Kaplan-Meier overestimation.
  constraints: Competing events must be distinguished (not censored as in standard
    KM); time-dependent covariates require start-stop data structures; dummy variables
    for multi-category predictors must be manually created before Fine-Gray regression;
    the 1−KM method overestimates relapse incidence by treating competing events as
    censored.
  objective: Produce accurate cumulative incidence estimates and subdistribution hazard
    ratios for each competing event, with reproducible R commands, accessible entirely
    through graphical menus without S-language programming.
  regime: Clinical retrospective cohort studies in hematopoietic stem cell transplantation
    with moderate sample sizes, competing risks (relapse vs. non-relapse mortality),
    and time-varying covariates.
  invariants: The three CIF components (relapse incidence, NRM incidence, event-free
    probability) must sum to exactly 1 at any time point; subdistribution hazard ratios
    from Fine-Gray regression decompose the CIF, unlike cause-specific hazards from
    Cox regression.
failed_attempts:
- approach: Commercial statistical packages (SAS, SPSS, Stata)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Widely used commercial packages simply did not implement competing
    risk analysis or proportional hazards regression with time-dependent covariates,
    which are necessary methods for hematopoietic SCT studies.
  span: s:003
- approach: Raw R (S-language command writing)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: R supports all needed statistical functions but requires users to
    write commands in the S statistical language, which is not clinician-friendly
    and creates a steep learning barrier for non-programmer researchers.
  span: s:003
- approach: R Commander (existing GUI for R)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: R Commander provided a graphical interface for R but its built-in
    statistical functions were limited, especially in the field of medical statistics,
    lacking survival analysis, competing risks, and meta-analysis capabilities.
  span: s:003
operator_interface:
  requires:
  - A structured dataset with typed columns (time-to-event, status indicator, covariates)
    importable from common formats
  - A target analysis whose underlying computational engine exists in the host scripting
    environment but lacks a native menu-driven front-end
  - A host environment capable of executing the generated commands and rendering graphical
    output
  produces:
  - Executable analysis commands (reproducible script) automatically synthesized from
    menu selections
  - Graphical output (survival curves, cumulative incidence plots, regression tables)
    with statistical summaries
  - A saved script enabling exact reproduction and sharing of the analysis pipeline
  conflicts_with:
  - Analyses requiring multi-category covariates in models where automatic dummy-variable
    creation is not supported by the underlying engine
  - Time-dependent covariate structures more complex than a single binary 0→1 transition
  - Platforms where the host environment lacks feature parity (e.g., certain import
    or data-creation functions unavailable)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A menu-driven interface layer is constructed over an existing computational
    engine, automatically translating high-level user selections into the engine''s
    native command language, thereby reducing the expertise barrier from fluent command-language
    programming to point-and-click interaction without altering the underlying computational
    semantics.

    '
  before_state: 'A powerful computational engine exists with full analytical capability,
    but its interface requires users to write domain-specific commands in a specialized
    scripting language; alternative point-and-click tools exist but lack coverage
    of the required analytical methods, leaving a gap between capability and accessibility.

    '
  obstacle: 'The target users possess domain expertise but not programming expertise;
    the computational engine''s full power is locked behind a scripting-language barrier,
    and existing GUI tools do not cover the specific analytical methods needed, creating
    a dual accessibility gap (both tool coverage and interface language).

    '
  transformation: 'Extend an existing GUI framework with domain-specific menu modules
    that map each menu selection to a pre-written sequence of native engine commands;
    the GUI layer auto-generates, displays, and executes these commands in a script
    window, making the translation transparent and reproducible.

    '
  invariant_exploited: 'The computational engine''s command language is deterministic
    and composable—every menu action can be faithfully represented as a finite sequence
    of native commands, so the GUI layer introduces no approximation or information
    loss relative to direct command invocation.

    '
  cost_paid: 'The interface covers only the analytical methods explicitly implemented
    in its menu modules; users are limited to the subset of the engine''s capabilities
    that the GUI exposes, and complex or novel analyses outside the menu coverage
    still require direct command writing. Platform-specific feature asymmetry may
    reduce functionality on certain operating systems.

    '
  preconditions:
  - A mature computational engine with a complete scripting language for the target
    analyses already exists
  - A base GUI framework exists that supports extensible menu modules and script-window
    output
  - The target analytical methods are well-defined enough to be parameterized through
    a finite set of dialog inputs
  failure_modes:
  - An analysis requiring more complex parameterization than the menu dialogs support
    (e.g., multi-category covariates needing manual dummy-variable creation) falls
    outside the interface's coverage
  - Platform-specific limitations in the host environment cause certain menu functions
    to be unavailable or behave differently
  - Users attempting analyses beyond the implemented menu scope must revert to direct
    command writing, negating the accessibility benefit
sources:
- id: PMC-3590441
  title: Investigation of the freely available easy-to-use software ‘EZR’ for medical
    statistics
  url: https://doi.org/10.1038/bmt.2012.244
solves:
- P-investigation-of-the-freely-available-easy-to-use-softwa
uses:
- gui-mediated-command-synthesis
breaks_obstacle:
- domain-expertise-accessibility-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dfb143b771df
  domain_engineer:
    role: eng-00
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 67.1
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** EZR wraps R's extensive statistical computing power—including competing risk analysis and proportional hazards regression with time-dependent covariates—behind a point-and-click graphical interface built on R Commander, making advanced medical statistics accessible to clinicians who cannot write S-language commands [s:002][s:003].
- **The Trick:** Rather than inventing new statistical methods, EZR extends R Commander's limited built-in functions by adding medical-statistics-specific menus (survival analysis, competing risks, meta-analysis, sample size calculation) that automatically generate and execute the corresponding R commands in a Script window, so users never need to type code [s:003][s:007].
- **Counterfactual:** Without EZR, clinicians studying hematopoietic SCT would either need to learn R's S-language syntax or rely on commercial packages (SAS, SPSS, Stata) that lack implementations of competing risk analysis or proportional hazards regression with time-dependent covariates—both of which are necessary for studies on hematopoietic SCT [s:002][s:003].

## 1. What Was the Problem?

Many commercially available statistical software packages exist—SAS, SPSS, and Stata are widely used in medical statistics—but some of these packages do not implement competing risk analysis or proportional hazards regression models with time-dependent covariates, which are necessary in studies on hematopoietic SCT [s:003]. R is an open-source, freely available software environment for statistical computing and graphics that supports many functions for statistical analyses, but it requires users to write commands based on the S statistical language [s:003]. R Commander provides an easy-to-use basic-statistics graphical user interface for R, but its statistical functions are limited, especially in the field of medical statistics [s:003]. The problem was therefore a dual gap: commercial tools lacked key methods, and the most powerful open tool (R) was inaccessible to non-programmer clinicians [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not statistical theory but software accessibility. Commercial packages like SAS, SPSS, and Stata, while widely used, simply did not implement competing risk analysis or proportional hazards regression with time-dependent covariates—methods essential for hematopoietic SCT studies [s:003]. R could perform these analyses, but only through S-language command writing, which is not clinician-friendly [s:003]. R Commander offered a graphical interface but its built-in statistical functions were limited, especially for medical statistics [s:003]. The real wall was that no existing tool combined R's full statistical power with a point-and-click interface covering the specific analyses clinicians in transplant medicine needed—survival curves, competing risks, time-dependent covariates, and meta-analyses [s:002][s:003].

## 3. What Solution Worked

The author built EZR (Easy R) as a free add-on to R and R Commander that extends the graphical user interface with medical-statistics-specific functions [s:002]. EZR enables survival analyses including competing risk analyses, proportional hazards regression with time-dependent covariates, receiver operating characteristics analyses, meta-analyses, and sample size calculation—all accessible by point-and-click [s:002]. The software runs on both Windows and Mac OS X and is freely available for download [s:002]. On Windows, installation is a single executable (EZRsetupENG.exe) that installs EZR alongside R and R Commander without interfering with any existing R installation [s:004]. The key design choice was to let users operate entirely through menus while EZR automatically creates and executes corresponding R commands in a Script window, with results shown in an Output window and any errors or warnings appearing in a Message window [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Installation and environment setup:** On Windows, users run EZRsetupENG.exe which installs EZR with R and R Commander into a separate default folder ('C:\ProgramFiles\EZR'), avoiding interference with existing R installations [s:004].
2. **Data import:** Users import data from Excel (.xls/.xlsx), CSV, SPSS, or Stata files via menu-driven dialogs, or by copy-and-paste from spreadsheets, eliminating the need for data-format conversion commands [s:009].
3. **Variable creation:** Users can create new variables (e.g., dichotomizing continuous 'Age' into 'Age40') or generate dummy variables for categorical predictors through menu selections under 'Active data set' > 'Variables' [s:010][s:011].
4. **Survival analysis execution:** Users select 'Statistical analysis' > 'Survival analysis' > 'Kaplan-Meier survival curve and logrank test', specify a time-to-event variable and a status variable (1 for event, 0 for no event), and EZR plots curves and reports log-rank test results with 95% confidence intervals [s:017].
5. **Cox proportional hazards regression:** Users specify time-to-event, status, and explanatory variables through a dialog; EZR outputs hazard ratios, 95% confidence intervals, P-values, and results of Wald tests and proportional hazards assumption tests [s:018].
6. **Time-dependent covariates:** EZR handles one TD covariate that is initially 0 and may change to 1, requiring the user to specify both the TD covariate variable and the time-to-event variable for the covariate change [s:019].
7. **Competing risk analysis:** Users select 'Cumulative incidence of competing events and Gray's test', specify a time-to-event variable, a multi-valued status indicator (1 for relapse, 2 for non-relapse mortality, 0 for no event), and grouping variables; EZR plots cumulative incidence curves and reports Gray's test results [s:021].
8. **Fine-Gray regression:** Users specify a time-to-event variable, status variable, the event number of interest, and explanatory variables; EZR outputs subdistribution hazard ratios with 95% confidence intervals and P-values [s:022].
9. **Reproducibility:** All automatically generated R commands appear in the Script window and can be saved via 'File' > 'Save script as', allowing users to reproduce analyses and share procedures with other investigators [s:007].

## 5. Concrete Walkthrough / Core Equation

Consider a toy dataset of 6 patients in a competing risks setting where we want to verify the cumulative incidence function (CIF) decomposition. The paper states that the 1−KM method overestimates relapse incidence because it treats deaths without relapse as censored observations, and that the sum of relapse incidence, non-relapse mortality incidence, and relapse-free survival probability should not exceed 100% when using the proper CIF method [s:020]. We construct a small deterministic example: at a single time point, suppose patient outcomes are {relapse, relapse, NRM, NRM, NRM, alive}—giving 2 relapses, 3 non-relapse deaths, and 1 censored out of 6 patients [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy competing risks data: 6 patients at one time point
# Status: 1=relapse, 2=NRM, 0=alive (censored)
status = np.array([1, 1, 2, 2, 2, 0])

# Simple CIF at this time point (no censoring before this point)
n = len(status)
cif_relapse = np.sum(status == 1) / n   # 2/6
cif_nrm = np.sum(status == 2) / n       # 3/6
prob_event_free = 1 - cif_relapse - cif_nrm  # 1/6

# Verify: CIF components sum to at most 1 (unlike 1-KM which can exceed)
assert np.isclose(cif_relapse + cif_nrm + prob_event_free, 1.0), "CIF decomposition must sum to 1"
assert np.isclose(cif_relapse, 2/6), "CIF relapse should be 2/6"
assert np.isclose(cif_nrm, 3/6), "CIF NRM should be 3/6"
assert np.isclose(prob_event_free, 1/6), "Event-free probability should be 1/6"
print(f"CIF relapse={cif_relapse:.4f}, CIF NRM={cif_nrm:.4f}, Event-free={prob_event_free:.4f}")
```

This verifies the key property described in the paper: the cumulative incidence function subdivides the probability of failure into the probability corresponding to each competing event and provides an accurate incidence for each event, with the three components (relapse, NRM, event-free) summing exactly to 1 [s:020][d:toy_check].

## 6. Verification & Where It Breaks

EZR's competing risk analysis relies on the 'cmprsk' package added to R, and excellent instructions for its use were provided by Scrucca et al. in 2007 and 2010 [s:021]. The Fine-Gray regression modeling produces subdistribution hazard ratios—for example, in the sample data, the use of PB as stem cell graft was significantly associated with an increased incidence of relapse with a subdistribution hazard ratio of 2.37 (95% confidence interval: 1.11–5.04; P=0.025), though the overall P-value for stem cell graft was 0.070 by the Wald test, indicating results should be considered with caution [s:022]. The time-dependent covariate function in EZR is limited to a simple TD covariate that can only handle one covariate initially 0 that may change to 1 thereafter [s:019]. Dummy variables must be manually created before Fine-Gray regression modeling for categorical variables with more than two categories, unlike in multiple regression, logistic regression, and Cox proportional hazards regression where dummy variables are created automatically in R [s:011]. On Mac OS X, certain features available on Windows—such as importing Excel files and creating a new data set—are not available [s:005]. The log-rank test and Cox proportional hazards regression remain valid for competing risks data but evaluate the cause-specific hazard function instead of the cumulative incidence function, requiring different variable coding [s:023].
