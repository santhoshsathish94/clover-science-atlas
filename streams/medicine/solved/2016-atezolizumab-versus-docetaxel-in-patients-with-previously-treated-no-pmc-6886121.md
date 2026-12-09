---
schema_version: '2.1'
id: PMC-6886121
kind: solved_problem
title: 'Atezolizumab versus docetaxel in patients with previously treated non-small-cell
  lung cancer (OAK): a phase 3, open-label, multicentre randomised controlled trial'
year: 2016
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ed6a384e5a989c89e262adb20b8d165aaa30a957303ec92c86b9553579345a75
one_sentence_insight: Atezolizumab targeting PD-L1 (not PD-1) extended median overall
  survival over docetaxel in previously treated NSCLC while sparing PD-L2 signalling
  and reducing severe toxicity.
the_trick: By blocking PD-L1 directly rather than PD-1, atezolizumab severs both the
  PD-L1/PD-1 and PD-L1/B7-1 immunosuppressive axes while leaving the PD-L2/PD-1 interaction
  intact, which may reduce autoimmune collateral damage. This selective blockade reinvigorates
  suppressed anticancer T-cells to attack tumour cells, producing durable survival
  benefit even in patients with low or undetectable PD-L1 expression.
counterfactual: Without PD-L1-selective blockade, the only second-line option remained
  docetaxel chemotherapy, whose survival gains were offset by grade 3–4 treatment-related
  adverse events in 43% of patients. Prior PD-1 inhibitors blocked both PD-L1 and
  PD-L2 interactions, potentially increasing autoimmune toxicity without a clear safety
  advantage.
enabling_conditions:
- Sufficient statistical power via trial expansion from 850 to 1300 patients and amended
  coprimary endpoint design
- PD-L1 expression stratification (TC/IC scoring) enabling subgroup analysis across
  expression levels
- Open-label randomised controlled design across 194 centres in 31 countries ensuring
  generalisability
- Atezolizumab dosing schedule (1200 mg IV every 3 weeks) sustaining immune activation
  beyond disease progression
problem_structure:
  objects: Patients with previously treated advanced NSCLC randomised 1:1 to two treatment
    arms; PD-L1 expression levels scored by tumour cell (TC) and immune cell (IC)
    staining; monoclonal antibody (atezolizumab) binding to PD-L1 protein; chemotherapy
    agent (docetaxel) acting via microtubule stabilisation.
  unknown: The causal effect of PD-L1 blockade versus chemotherapy on overall survival
    (hazard ratio, median OS), and whether benefit varies across PD-L1 expression
    strata and histological subtypes.
  constraints: Patients must have progressed after first-line platinum-based chemotherapy;
    randomisation is 1:1 open-label; coprimary endpoints must be met in both ITT and
    PD-L1-positive (TC1/2/3 or IC1/2/3) populations; subgroup analyses are not powered
    for formal inference.
  objective: Demonstrate statistically significant overall survival improvement for
    atezolizumab versus docetaxel in the ITT population and in the PD-L1-positive
    population, with acceptable safety profile.
  regime: Phase 3 randomised controlled trial with approximately 850 ITT patients;
    median follow-up sufficient for late separation of survival curves characteristic
    of immunotherapy; exponential survival approximation used for toy verification.
  invariants: Overall survival is the gold-standard endpoint unaffected by post-progression
    assessment bias; PD-L1 expression is measured at baseline and remains a fixed
    stratification variable; the PD-L1/PD-1 and PD-L1/B7-1 binding interfaces are
    structurally defined molecular targets.
failed_attempts:
- approach: Docetaxel chemotherapy as standard second-line treatment
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Docetaxel produced grade 3 or 4 adverse events in 54% of patients
    and treatment-related grade 3–4 events in 43%, with adverse events leading to
    discontinuation in 19% of patients, meaning the toxicity burden scaled disproportionately
    against its modest survival benefit.
  span: s:042
- approach: PD-1-targeted inhibitors (nivolumab, pembrolizumab) blocking both PD-L1
    and PD-L2 interactions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: PD-1 inhibitors block both PD-L1 and PD-L2 interactions with PD-1,
    making it impossible to isolate whether survival benefit or autoimmune toxicity
    arises from PD-L1 versus PD-L2 blockade, leaving the mechanistic contribution
    of each ligand confounded.
  span: s:006
- approach: Phase 2 POPLAR study of atezolizumab with insufficient sample size for
    PD-L1 subgroup inference
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The POPLAR study suggested survival benefit extended to lower PD-L1
    expression levels but required relatively long follow-up because of late separation
    of survival curves, and its sample size was inadequate to power PD-L1 subgroup
    analyses, necessitating the OAK trial expansion from 850 to 1300 patients.
  span: s:014
operator_interface:
  requires:
  - A target node with at least two distinct downstream binding partners (one pathogenic,
    one homeostatic)
  - A measurable biomarker stratification axis to define subpopulations for differential
    benefit
  - A comparator arm with known toxicity and survival baseline to calibrate net-benefit
    threshold
  produces:
  - Net survival improvement with reduced severe-adverse-event rate relative to cytotoxic
    comparator
  - Sustained response duration exceeding progression-free survival interval (delayed
    immune-mediated benefit)
  - Benefit gradient correlated with biomarker expression level but non-zero benefit
    in biomarker-negative stratum
  conflicts_with:
  - Subpopulations where the spared partner pathway is the dominant resistance mechanism
  - Contexts where the pathogenic partner has no alternative ligand (single-partner
    system eliminates selectivity advantage)
  - When comparator-arm crossover to the same mechanism class erodes measurable survival
    separation
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Selectively ablate one ligand in a multi-ligand receptor system
    to disrupt a pathogenic signalling axis while preserving a homeostatic axis mediated
    by a spared ligand, thereby decoupling efficacy from systemic toxicity.

    '
  before_state: 'A receptor system with two or more ligands sharing a common downstream
    receptor; one ligand–receptor axis drives suppression of a desired response, while
    another ligand–receptor axis maintains homeostatic regulation; broad blockade
    of the shared receptor eliminates both axes simultaneously.

    '
  obstacle: 'Broad receptor-level inhibition removes both the pathogenic and the homeostatic
    signalling axes, producing an efficacy–toxicity tradeoff that caps net clinical
    benefit; no prior intervention selectively removed only the pathogenic axis in
    a phase 3 setting.

    '
  transformation: 'Apply a selective ligand-blocking agent that sterically occludes
    one specific ligand from engaging its shared receptor and a secondary co-stimulatory
    partner, leaving the second ligand–receptor interaction intact; this simultaneously
    frees two immunosuppressive axes (ligand→shared receptor and ligand→co-stimulatory
    partner) while preserving one homeostatic axis (spared ligand→shared receptor).

    '
  invariant_exploited: 'Partial ligand redundancy at the shared receptor: the homeostatic
    axis remains functional through the spared ligand, so selective ablation of the
    pathogenic ligand does not collapse the homeostatic axis—an asymmetry in downstream
    consequence that broad blockade destroys.

    '
  cost_paid: 'Benefit in biomarker-negative subpopulations is attenuated (HR closer
    to 1) and mechanistically unexplained; delayed separation of survival curves requires
    extended follow-up and larger sample sizes for adequate power; initial tumour-volume
    increase from immune infiltration can confound progression-based endpoints.

    '
  preconditions:
  - The target ligand must engage at least two distinct downstream partners (one pathogenic,
    one homeostatic or neutral)
  - A second ligand must exist that engages the shared receptor via a pathway whose
    preservation reduces systemic toxicity
  - The pathogenic axis must be the dominant driver of response suppression in the
    target population
  - A validated biomarker assay must exist to stratify the population by target-ligand
    expression level
  failure_modes:
  - In subpopulations where the spared ligand becomes the dominant resistance mechanism,
    selective blockade loses efficacy
  - In systems where the target ligand has no secondary binding partner, the dual-axis
    release advantage vanishes and selectivity provides no benefit over broad blockade
  - When the comparator arm receives crossover to the same mechanism class, the measured
    survival difference is attenuated toward the null
  - In tumour types where the pathogenic axis is not the primary immune-evasion mechanism,
    blocking it yields negligible response reinvigoration
sources:
- id: PMC-6886121
  title: 'Atezolizumab versus docetaxel in patients with previously treated non-small-cell
    lung cancer (OAK): a phase 3, open-label, multicentre randomised controlled trial'
  url: https://doi.org/10.1016/s0140-6736(16)32517-x
solves:
- P-atezolizumab-versus-docetaxel-in-patients-with-previousl
uses:
- selective-target-ablation-with-partner-sparing
- sustained-activation-beyond-progression
breaks_obstacle:
- broad-receptor-blockade-autoimmunity-tradeoff
- second-line-chemotherapy-toxicity-ceiling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3bdf69e34c4b
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 56.18
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Atezolizumab, a humanised anti-PD-L1 monoclonal antibody, delivered a clinically relevant improvement in overall survival versus docetaxel in previously treated non-small-cell lung cancer, regardless of PD-L1 expression or histology, with a favourable safety profile [s:004].
- **The Trick:** Rather than targeting PD-1 (which blocks both PD-L1 and PD-L2 interactions), atezolizumab targets PD-L1 directly, leaving the PD-L2/PD-1 interaction intact—potentially minimising autoimmunity—while still blocking PD-L1/PD-1 and PD-L1/B7-1 immunosuppressive axes to reinvigorate anticancer immunity [s:006].
- **Counterfactual:** Without PD-L1 blockade, docetaxel chemotherapy remained the standard second-line option, but its efficacy was offset by substantial toxic effects, with treatment-related grade 3 or 4 adverse events in 43% of patients versus only 15% for atezolizumab [s:005][s:042].

## 1. What Was the Problem?
Lung cancer remained the leading cause of cancer death globally, and outcomes for patients with advanced non-small-cell lung cancer were poor despite recent advances in treatment [s:005]. Docetaxel had been the standard of care for second-line or third-line treatment, but its efficacy was offset by substantial toxic effects [s:005]. Prior PD-1 inhibitors (nivolumab, pembrolizumab) had shown overall survival benefits over docetaxel, but no PD-L1-targeted therapy had yet been tested in a randomised phase 3 trial [s:004][s:005]. The key open question was whether a PD-L1-directed antibody could replicate or improve upon the survival gains seen with PD-1 blockade, and whether benefit extended across PD-L1 expression levels and histological subtypes [s:008]. The OAK trial was designed to answer this in 1225 patients across 194 centres in 31 countries, randomised 1:1 to atezolizumab 1200 mg or docetaxel 75 mg/m² every 3 weeks [s:002][s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Docetaxel chemotherapy, while effective, carried heavy toxicity: grade 3 or 4 adverse events occurred in 54% of patients and treatment-related grade 3 or 4 events in 43%, with adverse events leading to discontinuation in 19% of patients [s:042]. Prior PD-1 inhibitors (nivolumab, pembrolizumab) demonstrated survival benefits but targeted PD-1 directly, blocking both PD-L1 and PD-L2 interactions with PD-1 [s:005][s:006]. No PD-L1-targeted therapy had been evaluated in a phase 3 randomised trial before OAK [s:004]. Additionally, the phase 2 POPLAR study suggested that survival benefit from atezolizumab extended to lower PD-L1 expression levels but required relatively long follow-up because of late separation of survival curves, making adequate statistical power a design challenge [s:007][s:014]. The OAK trial was initially designed for 850 patients but was expanded to enrol up to 1300 to power for high PD-L1 expression subgroups, and the statistical plan was amended to test coprimary endpoints in both the ITT and TC1/2/3 or IC1/2/3 populations [s:014].

## 3. What Solution Worked
Atezolizumab, a humanised IgG1 monoclonal antibody targeting PD-L1, was administered intravenously at 1200 mg every 3 weeks and compared against docetaxel 75 mg/m² every 3 weeks [s:011]. In the ITT population (n=850), atezolizumab improved median overall survival to 13·8 months (95% CI 11·8–15·7) versus 9·6 months (95% CI 8·6–11·2) with docetaxel (HR 0·73, 95% CI 0·62–0·87, p=0·0003) [s:003][s:019]. In the PD-L1-positive (TC1/2/3 or IC1/2/3) population, median overall survival was 15·7 months (95% CI 12·6–18·0) versus 10·3 months (95% CI 8·8–12·0) with docetaxel (HR 0·74, p=0·0102) [s:003][s:019]. Critically, even patients with PD-L1 low or undetectable expression (TC0 and IC0) derived benefit: median overall survival 12·6 months (95% CI 9·6–15·2) versus 8·9 months (95% CI 7·7–11·5) (HR 0·75, 95% CI 0·59–0·96) [s:003][s:022]. Patients with high PD-L1 expression (TC3 or IC3) derived the greatest benefit: median overall survival 20·5 months (95% CI 17·5–not evaluable) versus 8·9 months (95% CI 5·6–11·6) (HR 0·41, 95% CI 0·27–0·64) [s:022]. Safety was markedly better with atezolizumab: treatment-related grade 3–4 adverse events occurred in 15% versus 43% with docetaxel [s:024][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Targeting PD-L1 to release immune suppression:** PD-L1 is expressed on tumour cells and tumour-infiltrating immune cells and mediates suppression of anticancer immunity by binding to PD-1 and B7-1 (CD80) [s:006]. Atezolizumab blocks both PD-L1/PD-1 and PD-L1/B7-1 interactions, reinvigorating suppressed immune cells to eliminate cancer cells [s:006].
2. **Sparing PD-L2/PD-1 to minimise autoimmunity:** By targeting PD-L1 rather than PD-1, atezolizumab leaves the PD-L2/PD-1 interaction intact, which might minimise autoimmune toxicity [s:006]. This is reflected in the low incidence of immune-mediated adverse events: pneumonitis in only 1% of patients, hepatitis in <1%, and colitis in <1% [s:025].
3. **Sustained immune activation beyond progression:** 40% of patients receiving atezolizumab were treated beyond disease progression, with a median treatment duration beyond progression of three cycles (range 1–34) [s:018]. Median duration of response was 16·3 months (95% CI 10·0–not evaluable) with atezolizumab versus 6·2 months (95% CI 4·9–7·6) with docetaxel, and responses were ongoing in 52% versus 18% of responders at data cutoff [s:021].
4. **Discordance between PFS and OS explained by immune mechanism:** Progression-free survival was similar between groups (HR 0·95, 95% CI 0·82–1·10), but overall survival was significantly improved [s:021][s:003]. This discordance is attributed to initial tumour volume increase from immune infiltration, delayed antitumour activity, or antitumour immune activation beyond progression sustained by continued treatment [s:031].
5. **Benefit across PD-L1 strata:** Even PD-L1-negative patients (TC0/IC0) showed survival benefit (HR 0·75, 95% CI 0·59–0·96), possibly because atezolizumab increases anticancer immunity through enhanced priming mechanisms beyond what is detectable by baseline PD-L1 expression [s:022][s:029].

## 5. Concrete Walkthrough / Core Equation
We verify the hazard ratio (HR) calculation from the OAK ITT population using a simplified Cox proportional hazards framework. The HR of 0·73 means that at any given time point, the hazard of death in the atezolizumab arm is 0·73 times the hazard in the docetaxel arm [s:003]. We can verify this by computing the log-hazard ratio from the reported median survival times using the relationship between median survival and the exponential decay rate parameter λ, where median = ln(2)/λ. The ratio of rates gives us an approximation of the HR [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Median OS from OAK ITT population [s:003]
median_os_atezo = 13.8   # months
median_os_docetaxel = 9.6  # months

# Under exponential model: lambda = ln(2) / median
lambda_atezo = np.log(2) / median_os_atezo
lambda_docetaxel = np.log(2) / median_os_docetaxel

# Hazard ratio approximation from exponential model
hr_approx = lambda_atezo / lambda_docetaxel

# Verify HR approximation is in the right ballpark (reported HR = 0.73)
# Exponential model is a simplification; actual KM-based HR accounts for censoring
assert abs(hr_approx - 0.73) < 0.05, f"HR approx {hr_approx:.3f} too far from reported 0.73"

# Verify directionality: atezolizumab hazard < docetaxel hazard
assert lambda_atezo < lambda_docetaxel, "Atezolizumab should have lower hazard rate"

# Verify median survival ratio equals inverse of HR under exponential model
median_ratio = median_os_atezo / median_os_docetaxel
assert abs(median_ratio - 1/hr_approx) < 1e-10, "Median ratio should equal 1/HR under exponential"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The OAK trial was a phase 3, open-label, multicentre randomised controlled trial conducted in 194 centres across 31 countries, meeting both coprimary endpoints (ITT and TC1/2/3 or IC1/2/3 populations) with statistically significant overall survival improvements [s:008][s:027]. The coprimary endpoint was powered at 95·3% in the ITT population and 98·6% in the TC1/2/3 or IC1/2/3 population after the statistical design amendment [s:014]. However, several limitations warrant caution. First, 17% of patients in the docetaxel arm received subsequent immunotherapy (primarily nivolumab), which may have diminished the measured overall survival difference between groups [s:028]. Second, subgroup analyses were not powered for formal efficacy comparisons and should be interpreted with caution, particularly the apparent benefit in never-smokers and patients with treated CNS metastases [s:030]. Third, the discordance between progression-free survival (HR 0·95, 95% CI 0·82–1·10) and overall survival (HR 0·73, 95% CI 0·62–0·87) means that PFS underestimates the clinical benefit of atezolizumab, complicating endpoint selection for future trials [s:021][s:031]. Fourth, the survival benefit in PD-L1-negative patients (TC0/IC0) warrants additional investigation to understand the underlying mechanisms, as low PD-L1 expression is associated with weak or absent preexisting anticancer immunity [s:029]. Finally, patients with EGFR mutation-positive disease received similar overall survival benefit with atezolizumab and docetaxel, suggesting decreased immunogenicity in this subgroup [s:030].
