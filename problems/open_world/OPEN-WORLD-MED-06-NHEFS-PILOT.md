---
id: OPEN-WORLD-MED-06
kind: whole_world_open_inquiry
stream: medicine
title: "Pilot Illustration of Age, Lag & Smoking Adjustment on BMI-Mortality Odds in the NHEFS Smoker Teaching Cohort (Zero Clinical Advice)"
epistemic_status: tested_on_public_observational_data
updated_utc: "2026-12-09T18:31:16Z"
---

# Pilot Illustration of Age, Lag & Smoking Adjustment on BMI-Mortality Odds in the NHEFS Smoker Teaching Cohort (Zero Clinical Advice)

> **Epistemic Status:** `tested_on_public_observational_data` *(Reproducible empirical test on SHA-256-pinned public data under pre-registered 3-scale & confounder controls. Never claimed as 'solved'; contains zero clinical advice.)*

- **Pinned Public Data:** Public CDC NHEFS Smoker Cohort (`causaldata.nhefs`, `N=1,629` baseline adult smokers, ~10-yr follow-up, `sha256:f5ee798020dd0ec9`)

## Competing Hypotheses, Controls & Measured Findings
- **Scope Limitation & Non-Clinical Disclaimer:** Because `causaldata.nhefs` includes **only baseline smokers** over ~10 years (`N=1,629`), it **cannot resolve the general-population obesity paradox** (which requires multi-wave CDC NHANES linked to NCHS mortality files with large never-smoker strata). This dossier is a **pilot methodological illustration on a public teaching cohort — ZERO clinical or medical advice**.
- **Measured Crude vs. Adjusted Estimates:**
  1. **Crude Unadjusted (`n=1,552`, `302` deaths):** Overweight OR = `1.327` (`[1.005, 1.751]`), Obese OR = `1.601` (`[1.107, 2.316]`).
  2. **Adjusted (`<=3 yr` early deaths & baseline tumor/HF/bronchitis excluded + adjusted for age & smoking-years; `n=1,313`, `189` deaths; residual confounding remains possible):** Overweight OR = `1.135` (`[0.774, 1.666]`), Obese OR = `1.724` (`[1.029, 2.890]`).
  3. **Age Strata:** Under 50 (`n=914`, `46` deaths): adjusted Obese OR = `2.608` (`[1.205, 5.641]`); Age 50–64 (`n=345`, `106` deaths): Obese OR = `1.252` (`[0.612, 2.560]`); Age 65+ (`n=54`, `37` deaths): wide CI `[0.213, 3.176]` — **statistically uninformative due to small sample size**.
