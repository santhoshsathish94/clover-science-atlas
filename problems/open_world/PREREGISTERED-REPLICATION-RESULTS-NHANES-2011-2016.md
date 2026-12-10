# Pre-Registered Out-of-Sample Replication Results: CDC NHANES `2011–2016` (`Waves G, H, I`)

- **Pre-Registration Lock Commit (`main`):** `7b9a164b8884497820f4de75ab71eaa2fa78d2bb` (`2026-12-10T01:24:16+01:00`).
- **Post-Commit Download Verification:** All `12` CDC `.xpt` & NCHS `2019` `.dat` files were downloaded at `2026-12-10T00:24:53Z .. 00:25:01Z` (`37–45` seconds *after* `7b9a164b` landed on public GitHub), and evaluated by `/opt/clover-atlas/repo/tools/run_locked_preregistered_replication.py` with **zero code modifications**.
- **Disclaimer:** Strictly observational epidemiological methodology replication; **zero clinical or medical advice**.

---

## 1. Unmodified Out-of-Sample Estimates (`N = 8,100` Complete-Case Lifetime Never-Smokers, `179` Post-24m Deaths, `91` PSU Clusters)

1. **Primary Pre-Registered Joint Multi-Ruler Model (`BMI >= 30.0` + `WHtR >= 0.65` Together, `WTMEC2YR / 3` Survey-Weighted, Adjusted for `age, age², sex, wave`):**
   - `BMI >= 30.0` (holding `WHtR` constant): **`HR = 1.092` (`95% CI [0.613, 1.947]`, `CI ratio = 3.176`, `p = 0.76472`, Schoenfeld `p = 0.885`)**
   - `WHtR >= 0.65` (holding `BMI` constant): **`HR = 1.167` (`95% CI [0.623, 2.183]`, `CI ratio = 3.503`, `p = 0.63011`, Schoenfeld `p = 0.525`)**
2. **Secondary / Exploratory Single-Ruler Models (Logged by the Frozen Script; Not Used in the Primary Decision Rule):**
   - `BMI >= 30.0` alone: `HR = 1.208` (`95% CI [0.827, 1.765]`, `p = 0.32772`, Schoenfeld `p = 0.8927`)
   - `WHtR >= 0.65` alone: `HR = 1.248` (`95% CI [0.827, 1.884]`, `p = 0.29174`, Schoenfeld `p = 0.5253`)

---

## 2. Pre-Registered Verdict & Methodological Notes
- **Automated Pre-Registered Verdict:** **`INCONCLUSIVE_UNDERPOWERED`** (analytic post-24m deaths were `179 >= 150`, but the pre-specified precision guard tripped because collinear joint `CI_upper / CI_lower = 3.176 > 2.50` over `3–9` years of follow-up vs `500` deaths over `9–15` years in `2005–2010`).
- **Like-With-Like Effect Comparison & Disclosed Power Optimism:**
  1. Comparing the primary **joint-model** `WHtR >= 0.65` estimate directly against its `2005–2010` derivation counterpart, the point estimate was **`1.167 [0.623, 2.183]`** vs **`1.936 [1.370, 2.734]`** in `2005–2010` (while joint `BMI >= 30.0` was `1.092 [0.613, 1.947]` vs `0.881 [0.626, 1.240]`).
  2. Our `min_deaths = 150` threshold was powered at the `2005–2010` joint point estimate (`1.936`), which was optimistic; possible explanations for the smaller observed point estimate in `2011–2016` include regression to the mean ("winner's curse"), shorter `3–9` year follow-up horizon, sampling variability (`95% CI` spans `0.623` to `2.183`), and secular changes in cardiometabolic care.
  3. **Value of the Precision Guard:** Without the pre-registered `CI_ratio <= 2.50` guard, a wide `[0.613, 1.947]` interval containing `1.0` would have been a low-information pass on `P2`; pre-registration prevented both false confirmation and post-hoc adjustments.
