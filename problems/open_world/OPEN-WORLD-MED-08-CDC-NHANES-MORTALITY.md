# OPEN-WORLD-MED-08: Testing the Apparent 'Obesity Paradox' in 3-Wave General-Population CDC NHANES (`2005–2010`) + NCHS 2019 Mortality Survival

- **Disputed Scientific Question:** Does Grade I obesity (`BMI 30.0–34.9 kg/m²`, relative to normal-weight reference **`BMI 18.5–24.99 kg/m²`**) confer lower all-cause mortality hazard in the general adult population (*Flegal et al., JAMA 2013*), or does that apparent survival advantage attenuate when accounting for differential follow-up time, lifetime smoking (`SMQ020`), and early-mortality reverse causation (*Global BMI Mortality Collaboration, Lancet 2016*)?
- **Official Public Data (`N = 14,897` non-top-coded US adults aged `20–79`, `1,767` deaths, `167,574.8` person-years):**
  - 3 CDC NHANES waves (`2005–2006 D`, `2007–2008 E`, `2009–2010 F`: `DEMO`, `BMX`, `SMQ`) merged by `SEQN` with Official NCHS `2019` Public-Use Linked Mortality (`permth_int` person-months from interview to death or Dec 31, 2019 censoring).
  - Restricted strictly to **ages `20–79`** because CDC NHANES top-codes age at `80` in `2007–2010` (`85` in `2005–2006`), preventing exact single-year quadratic age adjustment in top-coded `80+` cells.
- **Survival Model:** Exact Breslow-tied **Cox Proportional Hazards** on `permth_int` person-months (accounting directly for differing `~10–15 yr` follow-up across waves, plus wave indicators `2007–2008` and `2009–2010`), using **`BMI 18.5–24.99 kg/m²` as the reference category (`HR = 1.000`)**.

## 1. Deconfounding Cascade (`Reference: Normal Weight BMI 18.5–24.99 kg/m²`)
1. **Crude Cox PH All Adults (`N = 14,897`, `1,767` deaths, `167,574.8` py):**
   - Overweight (`25.0–29.9`): `HR = 1.101` (`95% CI [0.973, 1.245]`)
   - Grade I Obesity (`30.0–34.9`): `HR = 1.125` (`95% CI [0.981, 1.29]`)
   - Grade II/III Obesity (`>=35.0`): `HR = 1.334` (`95% CI [1.159, 1.536]`)
2. **Age (`age, age²`) + Sex + Wave + Ever-Smoked Adjusted All Adults (`N = 14,897`):**
   - Reproduces the apparent 'Obesity Paradox':
   - Overweight (`25.0–29.9`): **`HR = 0.86` (`95% CI [0.76, 0.973]`)**
   - Grade I Obesity (`30.0–34.9`): **`HR = 0.857` (`95% CI [0.747, 0.983]`)**
   - Grade II/III Obesity (`>=35.0`): **`HR = 1.277` (`95% CI [1.108, 1.473]`)**
3. **Restricted to Lifetime Never-Smokers (`SMQ020 == 2`) with 24-Month Landmark Left-Truncation (`permth_int > 24`, `N = 7,868`, `538` deaths, `75,122.8` post-landmark py):**
   - Overweight (`25.0–29.9`): **`HR = 0.939` (`95% CI [0.74, 1.193]`)** — attenuates to null (`95% CI` includes `1.0`).
   - Grade I Obesity (`30.0–34.9`): **`HR = 1.156` (`95% CI [0.899, 1.486]`)** — apparent protective association attenuates to null (`95% CI` includes `1.0`, point estimate `> 1.0`).
   - Grade II/III Obesity (`>=35.0`): **`HR = 1.554` (`95% CI [1.196, 2.02]`)** — elevated mortality hazard, consistent with Global BMI Mortality Collaboration (*Lancet* 2016).

## 2. Age-Scale Stratification in 24m-Landmark Lifetime Never-Smokers (`Reference: BMI 18.5–24.99`)
- **Ages `20–59` (`N = 5,965`, `124` deaths):** Overweight `HR = 1.156`, Grade I `HR = 1.234`, Grade II/III `HR = 1.427`.
- **Ages `60–69` (`N = 1,132`, `156` deaths):** Overweight `HR = 0.96`, Grade I `HR = 1.489`, Grade II/III **`HR = 2.436` (`95% CI [1.482, 4.003]`)**.
- **Ages `70–79` (`N = 771`, `258` deaths):** Overweight `HR = 0.886`, Grade I `HR = 0.999`, Grade II/III `HR = 1.306` (attenuation at older ages consistent with survivor selection and progressive age-related lean-mass loss).

## Explicitly Disclosed Limitations & Non-Clinical Scope
- Unweighted Breslow Cox proportional-hazards regression without CDC NHANES complex multistage survey weights (`WTMEC2YR`, `SDMVPSU`, `SDMVSTRA`), socioeconomic/diet/activity covariates, or baseline clinical disease exclusions beyond the 24-month landmark window; ages `>=80` excluded due to NHANES age top-coding.
- **Strictly observational epidemiological methodology study; ZERO clinical or medical advice.**
