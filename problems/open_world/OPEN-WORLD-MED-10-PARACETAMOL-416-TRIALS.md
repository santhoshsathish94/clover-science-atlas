# OPEN-WORLD-MED-10: Reproducible Full-Registry Audit of All 416 Completed Paracetamol (Acetaminophen) Clinical Trials on ClinicalTrials.gov

> **Important Notice:** Not medical advice. Do not change any medication without talking to a doctor or pharmacist.

## 1. Full-Registry Partition (`N = 416` Completed Trials With Posted Results) & Pre-Set Selection Rule
Querying `ClinicalTrials.gov` API v2 (`query.intr=acetaminophen`, `filter.overallStatus=COMPLETED`, `aggFilters=results:with`) via `tools/audit_paracetamol_416_trials.py` partitions all `416` studies deterministically:
- **Fixed or multimodal drug combinations** (with ibuprofen, opioids, naproxen, caffeine, decongestants, etc.): `108` studies
- **Monotherapy vs. placebo-controlled trials**: `39` studies
- **Head-to-head IV vs. oral route trials**: `15` studies
- **PK/bioequivalence, pediatric, or active-comparator regimens**: `254` studies

**Selection Rule (Eliminating Anecdotal Cherry-Picking):** Within each monotherapy clinical question, we report the **largest-enrollment trial with posted tabular results**, alongside systematic-review synthesis (`Leopoldino et al., Cochrane Database Syst Rev 2019, PMID 30801133`, 10 RCTs, `N = 3,541`).

## 2. Verified Findings & Clinical Context
1. **Short-Window Acute Pain (`NCT01075243`, `N = 401`, Post-Extraction Dental Pain, 0–6h):**
   - Oral paracetamol `1,000 mg` clearly outperformed placebo (`SPRID 0–6h = 16.08` vs. `4.63`, `p < 0.0001`; median time to meaningful relief **`70.5 min`** vs. **`247.1 min`**).
2. **Perioperative Swallowed Tablet vs. IV Drip (`NCT02244619`, `N = 515` enrolled / `486` analyzed; Double-Dummy `NCT03365622`, `N = 214`):**
   - *Clinical indication note:* Intravenous paracetamol is genuinely indicated when a patient is nil-by-mouth (`NPO`), actively vomiting, or has impaired gastrointestinal absorption.
   - In patients able to swallow perioperatively, `NCT02244619` recorded **`21.7 MME` (oral) vs. `21.7 MME` (IV)** 24-hour opioid rescue; double-dummy `NCT03365622` (saline IV + oral pill vs. active IV + placebo pill) recorded surgical pain `5.00` vs. `4.87` (`p = 0.7051`) and opioid `109.2` vs. `103.6 MME` (`p = 0.3938`).
3. **12-Week Chronic Knee Osteoarthritis at `4 g/day` (`NCT02311881`, `N = 960` enrolled / `707` safety-analyzed) & Cochrane Review (`PMID 30801133`):**
   - Primary 12-week WOMAC pain change (`0–100 mm`): `-28.25 mm` (`2,000 mg BID`) and `-25.89 mm` (`1,330 mg TID`) vs. **`-25.74 mm` on placebo (`ANCOVA p = 0.1626`)** — consistent with the 2019 Cochrane Review finding minimal (`~3/100`) clinically unimportant average benefit in hip/knee OA alongside a `~3.8x` increase in abnormal liver function tests.
   - Laboratory hepatic enzyme MedDRA terms (`ALANINE AMINOTRANSFERASE INCREASED`, `HEPATIC ENZYME INCREASED`, `LIVER FUNCTION TEST INCREASED`) at `4 g/day`: **`15 / 470` (`3.2%`) vs. `0 / 237` (`0.0%`) on placebo**, with **`0` cases of acute liver failure** (and unrelated trauma events in overall SAEs excluded from drug attribution).
4. **Healthy-Volunteer `4 g/day` Biomarker Kinetics (`NCT00743093`, `N = 398` enrolled):**
   - `204 / 205` (`99.5%`) of healthy subjects had **no persistent ALT elevation** (`1 / 205` persistent ALT vs. `0 / 47` placebo).
   - Detectable low-level serum `APAP-cys` protein adducts rose from `7 / 64` (`10.9%`, Day 1) to `57 / 64` (`89.1%`, Day 2) and **`59 / 64` (`92.2%`, Day 3)** — demonstrating that trace `APAP-cys` adducts at `4 g/day` reflect expected CYP2E1 metabolism rather than clinical liver injury.

## 3. Automated Verification
Running `python3 tools/audit_paracetamol_416_trials.py` re-fetches all `416` studies from `ClinicalTrials.gov` API v2, asserts exact equality on every quoted statistic, and verifies `HTTP 200` across all external and repository proof URLs in `docs/index.html`.

## 6. Fever Suppression in Suspected Infection (`NEJM` HEAT Trial, `PMID 26436473`) & `4 g/24h` Label Ceiling

- **HEAT Randomized Trial (`Young et al., N Engl J Med 2015;373:2215-2224`, `PMID 26436473`, `N = 700`):** Among 700 ICU patients with fever (`>= 38 °C`) and known or suspected infection randomized to 1 g acetaminophen vs. placebo every 6 hours (`4 g/24h`), ICU-free days to day 28 were **`23` vs. `22` days** (`Hodges-Lehmann difference 0 days; 96.2% CI 0 to 1; p = 0.07`), and 90-day mortality was **`55/345 (15.9%)` vs. `57/344 (16.6%)`** (`p = 0.84`).
- **Adult Maximum Daily Ceiling & Combination-Product Risk (`FDA 21 CFR 201.326` / `NHS` Guidance):** Labeled adult maximum is **`4,000 mg (4 g)` in 24 hours** across *all* products containing acetaminophen/paracetamol (including multi-symptom cold/flu remedies); exceeding recommended doses can cause severe, potentially fatal acute liver failure, and lower limits apply in liver disease or heavy alcohol use.
