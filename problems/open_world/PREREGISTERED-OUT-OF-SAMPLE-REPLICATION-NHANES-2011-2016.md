# Pre-Registered Out-of-Sample Replication Protocol: Multi-Ruler Triangulation (`BMI` vs. `Waist-to-Height`) in CDC NHANES `2011–2016`

- **Study Type:** **Pre-Registered Out-of-Sample Archival Replication** (not a prospective forecast; `NHANES 2011–2016` is public archival data in the broader literature, though `0` bytes of Waves `G, H, I` exist on `k3` prior to locking this commit on `main`).
- **Prior Literature Credited:** Ashwell, Gunn & Gibson (*Obes. Rev.* 2012) on Waist-to-Height Ratio outperforming BMI; Global BMI Mortality Collaboration (*Lancet* 2016) on lifetime never-smoker + early-death left-truncation; Binder (*Appl. Stat.* 1992) and Lin & Wei (*JASA* 1989) on complex-survey pseudo-likelihood cluster-robust Cox proportional hazards. **Strictly observational methodology; zero clinical or medical advice.**
- **Pinned Execution Environment (`k3` `/opt/clover-atlas/venv`):** Python `3.12.3`, NumPy `2.5.5`, Pandas `3.1.2`, SciPy `1.18.1`.

---

## 1. Derivation Result (`2005–2010` Waves `D, E, F` — Observed)
- Analytic cohort: `N = 7,571` complete-case lifetime never-smokers (`SMQ020 == 2`) aged `20–79` (`non-top-coded`) surviving `> 24` months (`500` deaths, `93` `SDMVSTRA × SDMVPSU` clusters, `WTMEC2YR / 3` survey weights).
- Joint survey-weighted Breslow Cox PH model:
  - `BMI >= 30.0 kg/m²` (ref: `18.5 <= BMI < 30.0`, holding `WHtR` constant): **`HR = 0.881 [0.626, 1.240], p = 0.468`** (Schoenfeld PH `p = 0.414`).
  - `WHtR >= 0.65` (ref: `WHtR < 0.65`, holding `BMI` constant): **`HR = 1.936 [1.370, 2.734], p = 0.00018`** (note: derivation Schoenfeld PH `p = 0.0546` is borderline and explicitly disclosed).

---

## 2. Exact Pre-Specified Analysis Rules (`tools/run_locked_preregistered_replication.py`)
1. **Data Sources & Post-Commit Audit Trail:** Official CDC NHANES `2011–2012 (G)`, `2013–2014 (H)`, and `2015–2016 (I)` (`DEMO`, `BMX`, `SMQ`) merged by `SEQN` with NCHS `2019` Public-Use Linked Mortality (`eligstat == 1`). The script logs `git rev-parse HEAD`, commit UTC timestamp, and every downloaded file's URL, UTC download timestamp (`strictly > commit timestamp`), byte size, and SHA-256.
2. **Missing Data & Inclusion Criteria:** Complete-case `dropna` on `RIDAGEYR, RIAGENDR, WTMEC2YR, SDMVPSU, SDMVSTRA, BMXBMI, BMXWAIST, BMXHT, SMQ020, mortstat, permth_int`; restricted to ages `20–79` (avoiding `80+` top-code), `18.5 <= BMXBMI <= 60.0`, `SMQ020 == 2` (lifetime never-smoker), `WTMEC2YR > 0`, and `permth_int > 24` (`24`-month landmark left-truncation; survival time `t = permth_int - 24`).
3. **Survey Weights & Variance:** Pooled 6-year MEC weight `wt6 = WTMEC2YR / 3.0` (mean-normalized in partial likelihood), with Binder (1992) Taylor-linearized sandwich covariance clustered on `SDMVSTRA × SDMVPSU`.
4. **Exact Covariates & Reference Categories:**
   - `I(BMXBMI >= 30.0)` (reference: `18.5 <= BMXBMI < 30.0`)
   - `I(WHtR >= 0.65)` where `WHtR = BMXWAIST / BMXHT` (reference: `WHtR < 0.65`)
   - `age_z = (RIDAGEYR - 50.0) / 10.0` and `age_z²`
   - `I(RIAGENDR == 2)` (female vs. male `1` reference)
   - Wave indicators `I(wave == '2013_2014')` and `I(wave == '2015_2016')` (reference: `'2011_2012'`).

---

## 3. Pre-Specified Decision Tree (Including Underpowered `INCONCLUSIVE` Guard)
1. **Non-Convergence Guard:** If `L-BFGS-B` (`ftol=1e-12, gtol=1e-9`) fails `res.success` -> `MODEL_NONCONVERGENCE`.
2. **Minimum Power & Precision Guard (`INCONCLUSIVE_UNDERPOWERED`):** At `HR = 1.936` (`log HR = 0.661`) and `~25%` exposure prevalence, `80%` two-sided $\alpha = 0.05$ power requires `~100` events (`~150` accounting for survey design effect & collinearity). If analytic post-24m deaths `< 150` **OR** `BMI >= 30`'s `95% CI` ratio `CI_upper / CI_lower > 2.50` (preventing a wide noisy CI from trivially "containing 1"), the verdict is **`INCONCLUSIVE_UNDERPOWERED`** (not `CONFIRMED`).
3. **Replication Criteria (Evaluated Only When Power Guard Passes):**
   - **`P1`:** `WHtR >= 0.65` (holding `BMI >= 30` constant) achieves **`HR > 1.25` AND two-sided `p < 0.05`**.
   - **`P2`:** `BMI >= 30.0` (holding `WHtR >= 0.65` constant) has **`95% CI` containing `1.00`**, **`CI95_upper < 1.50`** (bounded equivalence margin), AND **`HR(BMI >= 30) < HR(WHtR >= 0.65)`**.
   - Both `P1` and `P2` must hold for **`CONFIRMED`**; otherwise **`FALSIFIED`**. Any Schoenfeld residual correlation with `log(t)` at `p < 0.01` appends `_WITH_PH_VIOLATION_WARNING`.
