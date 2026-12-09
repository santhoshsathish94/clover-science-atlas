---
schema_version: '2.1'
id: PMC-6590673
kind: solved_problem
title: Thrombectomy for Stroke at 6 to 16 Hours with Selection by Perfusion Imaging
year: 2018
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: faa6d1cb41772af0bbf631a5fb2d9d6b0ef427ecdf78959cb21cdbea20579687
one_sentence_insight: Late-presenting large-vessel occlusion stroke patients still benefit from thrombectomy
  when perfusion imaging confirms a large salvageable penumbra relative to a small ischemic core.
the_trick: RAPID software computes a mismatch ratio (hypoperfused volume divided by ischemic core volume)
  and enforces three quantitative gates—core under 70 ml, mismatch ratio at least 1.8, and penumbra at
  least 15 ml—so only patients whose brains retain substantial salvageable tissue are enrolled. This replaces
  the unreliable clock-time proxy with a direct, automated measurement of tissue viability, ensuring the
  treatment targets brains that can actually benefit.
counterfactual: Without perfusion-based selection, late-window thrombectomy would be applied indiscriminately
  to patients with large completed infarcts who cannot benefit and may be harmed, diluting or reversing
  the treatment effect. The earlier 6-hour trials without this imaging filter already showed only modest
  benefit because they enrolled patients regardless of tissue salvageability.
enabling_conditions:
- Automated perfusion imaging software (RAPID) available to quantify core and penumbra volumes from CT
  or MRI
- Proximal MCA or ICA occlusion as the target lesion (not distal or medium-vessel)
- Randomization with blinded outcome assessment to reduce bias in modified Rankin scoring
- Access to endovascular thrombectomy capability within 90 minutes of qualifying imaging
problem_structure:
  objects: 'Cerebral perfusion maps (CT or MRI) yielding two scalar volumes per patient: ischemic core
    (CBF < 30% of normal) and penumbra (Tmax > 6 s), plus their ratio.'
  unknown: Whether a given late-presenting patient's brain tissue profile (core-to-penumbra ratio) indicates
    enough salvageable tissue to justify mechanical reperfusion.
  constraints: Core volume must be under 70 ml; mismatch ratio (penumbra / core) must be at least 1.8;
    penumbra volume must be at least 15 ml; occlusion must be proximal MCA or ICA; presentation must be
    6–16 hours from last-known-well.
  objective: Maximize the proportion of patients achieving functional independence (modified Rankin scale
    0–2) at 90 days by selecting only those with favorable tissue profiles for thrombectomy.
  regime: Late-presentation window (6–16 hours post-onset) where collateral circulation varies widely,
    making clock time a poor proxy for tissue viability; sample regime is moderate (182 randomized) with
    early stopping for efficacy.
  invariants: The ischemic core is irreversible tissue loss; the penumbra is salvageable tissue at risk;
    the mismatch ratio is invariant to absolute time since onset and instead captures the biological rate
    of infarct progression relative to available tissue.
failed_attempts:
- approach: Time-window-only enrollment (thrombectomy within 6 hours without perfusion imaging)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Earlier trials enrolled patients based solely on elapsed time without checking whether
    ischemic tissue was still salvageable, yielding modest effect sizes because many enrolled patients
    had infarcts too large to benefit from reperfusion.
  span: s:026
- approach: Reliance on intravenous t-PA as the standard medical comparator in earlier trials
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: In earlier 6-hour trials, 87% of medical-therapy patients received t-PA, causing spontaneous
    reperfusion in roughly one-third of MCA occlusions and raising the control-group outcome bar, which
    shrank the apparent benefit of adding thrombectomy.
  span: s:028
- approach: Unselected late-window (6–16 hour) thrombectomy without imaging-based tissue selection
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without a validated automated imaging criterion to distinguish salvageable penumbra from
    completed infarct on a per-patient basis, late-window enrollment included patients whose tissue was
    already infarcted, making it impossible to identify which patients could benefit.
  span: s:009
operator_interface:
  requires:
  - A continuous scalar field over a spatial domain (e.g., tissue-level perfusion or signal intensity)
  - A validated automated segmentation algorithm producing two disjoint sub-volumes (core and penumbra)
    from that field
  - A quantitative threshold or ratio criterion that partitions the eligible population
  produces:
  - A binary eligibility decision (treat vs. withhold) derived from a geometric ratio of two sub-volumes
    rather than a single scalar threshold on elapsed time
  - A stratified enrollment population enriched for patients whose salvageable fraction exceeds a critical
    boundary
  conflicts_with:
  - When the underlying segmentation algorithm is unavailable, inaccurate, or inoperable on the input
    modality
  - When the ratio criterion is applied to a population whose underlying physiology violates the assumed
    monotonic relationship between mismatch ratio and treatment benefit
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a single-scalar eligibility criterion (elapsed time ≤ T) with a multi-parameter

    volumetric-ratio filter (salvageable-volume / irreversibly-lost-volume ≥ R, with

    irreversibly-lost-volume < C_max), thereby reducing a heterogeneous population into a

    homogeneous responder subpopulation for which a known-effective intervention yields

    a large treatment effect.

    '
  before_state: 'A heterogeneous population of eligible patients spans a continuum from fully salvageable

    to fully infarcted tissue. A single scalar gate (time since onset) cannot distinguish

    responders from non-responders, so any intervention applied to the full population

    yields a diluted average treatment effect and exposes non-responders to procedural risk.

    '
  obstacle: 'The scalar time gate is a noisy proxy for the true latent variable (fraction of tissue

    still salvageable). Biological variability in progression rate means the mapping from

    elapsed time to tissue viability is many-to-many, making time alone an insufficient

    discriminator. Enrolling on time alone admits a large fraction of patients whose tissue

    is already non-viable, diluting efficacy and adding harm.

    '
  transformation: 'Introduce two automated volumetric measurements from a continuous spatial field

    (irreversibly-lost volume V_core and total-at-risk volume V_total). Compute the

    mismatch ratio R = (V_total − V_core) / V_core and apply a conjunctive filter:

    V_core < C_max AND R ≥ R_min AND (V_total − V_core) ≥ V_min. Only patients passing

    all three gates are enrolled, reducing the heterogeneous population to a

    responder-enriched subpopulation.

    '
  invariant_exploited: 'The ratio of salvageable to irreversibly-lost tissue is a more stable predictor
    of

    intervention benefit than elapsed time alone, because it directly measures the

    latent variable (fraction of at-risk tissue still viable) rather than a noisy

    surrogate (clock time). The conjunctive threshold structure exploits the monotone

    dose-response relationship between mismatch ratio and treatment benefit.

    '
  cost_paid: 'Requires automated perfusion imaging software (RAPID or equivalent) to be available,

    validated, and accurate at the point of care. Adds imaging acquisition and processing

    time (typically 10–30 minutes). The conjunctive threshold (three simultaneous criteria)

    reduces the eligible population, potentially excluding some patients who could benefit

    but fall just below thresholds. The open-label design and low control-arm intervention

    rate (t-PA in only ~10%) may inflate the apparent effect size relative to a

    fully-optimized medical-therapy control.

    '
  preconditions:
  - A continuous spatial field (e.g., cerebral perfusion map) can be acquired and segmented into two disjoint
    sub-volumes (core and penumbra) by a validated automated algorithm
  - The ratio of salvageable to irreversibly-lost volume is monotonically related to intervention benefit
    (i.e., larger mismatch → larger treatment effect)
  - The intervention (thrombectomy) has already been shown effective in principle, so that the bottleneck
    is purely patient selection, not intervention efficacy
  - Automated segmentation software is available and calibrated at the treating site
  failure_modes:
  - If the underlying segmentation algorithm misclassifies core vs. penumbra boundaries (e.g., in poorly
    perfused but non-infarcted tissue), the mismatch ratio is corrupted and ineligible patients may be
    enrolled or eligible patients excluded
  - If the mismatch-ratio threshold is set too permissively, patients with large cores but high ratios
    (due to very large penumbra volumes) may be enrolled despite limited salvageable fraction, reintroducing
    the heterogeneity the filter was designed to remove
  - The approach does not generalize to anatomical sites or pathologies where the salvageable-to-lost
    ratio does not monotonically predict treatment benefit
  - When automated perfusion software is unavailable or the imaging modality cannot produce the required
    perfusion maps, the selection criterion cannot be applied and the operator is inoperable
sources:
- id: PMC-6590673
  title: Thrombectomy for Stroke at 6 to 16 Hours with Selection by Perfusion Imaging
  url: https://doi.org/10.1056/nejmoa1713973
solves:
- P-thrombectomy-for-stroke-at-6-to-16-hours-with-selection-
uses:
- automated-perfusion-quantification
- volumetric-mismatch-ratio-computation
- blinded-outcome-assessment
breaks_obstacle:
- time-window-exclusion-barrier
- heterogeneous-tissue-viability-blind-enrollment
depends_on: []
combines_with:
- PMC-4890616
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 54.39
  clarity_editor:
    role: eng-08
    exec_on: eng-17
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
- **One-Sentence Insight:** Patients with large-vessel occlusion stroke who present 6–16 hours after last-known-well can still benefit dramatically from thrombectomy if automated perfusion imaging identifies a large penumbra relative to a small ischemic core, proving that biological tissue age is less important than the ratio of salvageable to already-dead tissue. [s:002][s:031]
- **The Trick:** Use RAPID software to compute a mismatch ratio (volume of hypoperfused tissue ÷ volume of ischemic core ≥ 1.8) and require the core to be under 70 ml, thereby selecting patients whose brains still contain large regions of salvageable tissue even hours after occlusion. [s:009]
- **Counterfactual:** Without perfusion-based selection, late-window thrombectomy would have been applied to patients with large completed infarcts who cannot benefit and may be harmed, diluting or reversing the treatment effect seen in earlier 6-hour trials that did not use this imaging filter. [s:026][s:027]

## 1. What Was the Problem?
Endovascular thrombectomy was already proven effective within 6 hours of stroke onset for proximal middle-cerebral-artery or internal-carotid-artery occlusion, but many patients arrive at hospitals well beyond that window—often upon awakening from sleep or with unrecognized onset times. [s:001][s:005] The clinical bottleneck was that time alone is a poor proxy for tissue viability: some brains with large-vessel occlusions have slow-progressing infarcts due to favorable collateral circulation, leaving large penumbral regions salvageable even at 12 or 16 hours. [s:027] Prior trials that treated patients within 6 hours without perfusion imaging showed modest benefit because they included patients whose tissue was already infarcted. [s:026] The challenge was to identify, using objective imaging biomarkers, which late-presenting patients still had enough salvageable brain tissue to justify the procedural risk of thrombectomy. [s:006]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier thrombectomy trials limited to 6 hours showed benefit but enrolled patients regardless of whether their ischemic tissue was still salvageable, yielding modest effect sizes. [s:026] A meta-analysis indicated that in those earlier trials, intravenous t-PA was given to 87% of medical-therapy patients, leading to spontaneous reperfusion of roughly one-third of middle-cerebral-artery occlusions—raising the control-group outcome bar and shrinking the apparent benefit of adding thrombectomy. [s:028] In the late window (6–16 hours), far fewer patients received t-PA, so the medical-therapy control group performed poorly, but without imaging selection, many enrolled patients had infarcts too large to benefit from reperfusion. [s:028] The real bottleneck was the absence of a validated, automated imaging criterion that could reliably distinguish salvageable penumbra from completed infarct on a per-patient basis at the bedside, enabling enrollment only of those with a favorable tissue profile. [s:005][s:009]

## 3. What Solution Worked
The DEFUSE 3 trial used automated CT or MRI perfusion imaging (RAPID software) to enforce three quantitative inclusion criteria: ischemic core volume < 70 ml, mismatch ratio (hypoperfused volume ÷ core volume) ≥ 1.8, and absolute penumbra volume ≥ 15 ml. [s:009] Patients meeting these criteria with proximal MCA or ICA occlusion were randomized 6–16 hours from last-known-well to thrombectomy plus standard medical therapy or medical therapy alone. [s:002][s:010] The trial was stopped early for efficacy after 182 patients were randomized at 38 U.S. centers. [s:003] Endovascular therapy plus medical therapy produced a favorable shift in the modified Rankin scale distribution (odds ratio 2.77; P < 0.001) and a functional independence rate of 45% versus 17% (P < 0.001). [s:003][s:019] Ninety-day mortality was 14% in the thrombectomy group versus 26% in the medical group (P = 0.05), with no significant difference in symptomatic intracranial hemorrhage (7% vs. 4%; P = 0.75). [s:003][s:020]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Patient selection by tissue viability, not clock time alone.** RAPID software quantified the ischemic core (cerebral blood flow < 30% of normal) and the penumbra (Tmax > 6 seconds), then computed the mismatch ratio. Only patients with a small core (< 70 ml) and a large mismatch (≥ 1.8) were enrolled, ensuring that most participants still had salvageable brain tissue. [s:009]
2. **Randomization with blinded outcome assessment.** Patients were randomized 1:1 using a web-based system stratified by age, core volume, time from onset, NIHSS score, and site. Outcome assessors were certified raters unaware of group assignment, reducing bias in modified Rankin scoring. [s:010][s:013]
3. **Thrombectomy performed with any FDA-approved device.** The neurointerventionalist chose the device; femoral puncture was required within 90 minutes of qualifying imaging. Intraarterial t-PA was prohibited to isolate the effect of mechanical thrombectomy. [s:012]
4. **Reperfusion achieved in the majority.** In the endovascular-therapy group, 76% achieved TICI 2b or 3 (50–100% reperfusion), and 79% had > 90% reperfusion of the initial perfusion lesion at 24 hours, versus 18% in the medical group. [s:021][s:023]
5. **Salvaged penumbra translated to functional independence.** By restoring blood flow to the mismatch region before it completed infarction, thrombectomy preserved brain tissue, yielding a 28-percentage-point absolute increase in functional independence (mRS 0–2) at 90 days. [s:025][s:019]
6. **Benefit was consistent across subgroups.** The treatment effect held regardless of whether onset was witnessed or unknown, whether CT perfusion or MRI was used for selection, and whether or not patients met DAWN trial criteria, confirming robustness of the perfusion-mismatch paradigm. [s:024][s:029]

## 5. Concrete Walkthrough / Core Equation
The key eligibility formula is the **mismatch ratio**: the volume of hypoperfused tissue (penumbra, defined as Tmax > 6 s) divided by the volume of the ischemic core (CBF < 30% of normal). A patient qualifies if core < 70 ml, mismatch ratio ≥ 1.8, and penumbra ≥ 15 ml. [s:009] Consider a toy patient with core = 20 ml, penumbra = 128 ml (as in the figure example). The mismatch ratio is 128 / 20 = 6.4, which far exceeds 1.8, and the core is well under 70 ml, so this patient qualifies. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def qualifies_for_defuse3(core_ml: float, penumbra_ml: float) -> bool:
    """Check DEFUSE 3 perfusion-mismatch eligibility."""
    mismatch_ratio = penumbra_ml / core_ml
    return (core_ml < 70.0) and (mismatch_ratio >= 1.8) and (penumbra_ml >= 15.0)

# Toy patient from the paper's figure example [s:032]
core = 23.0   # ml, ischemic core (CBF < 30%)
penumbra = 128.0  # ml, hypoperfused tissue (Tmax > 6 s)

ratio = penumbra / core
assert abs(ratio - 128.0 / 23.0) < 1e-9, "Mismatch ratio calculation"
assert ratio >= 1.8, "Mismatch ratio must be >= 1.8"
assert core < 70.0, "Core must be < 70 ml"
assert penumbra >= 15.0, "Penumbra must be >= 15 ml"
assert qualifies_for_defuse3(core, penumbra), "Patient should qualify"

# Counter-example: large core, small penumbra — should NOT qualify
assert not qualifies_for_defuse3(80.0, 100.0), "Core too large"
assert not qualifies_for_defuse3(20.0, 30.0), "Mismatch ratio too low (1.5)"
```

## 6. Verification & Where It Breaks
The trial was a multicenter, randomized, open-label study with blinded outcome assessment, funded by NINDS through the StrokeNet network, and monitored by an independent data and safety monitoring board. [s:007] It was halted early at a prespecified efficacy boundary (P < 0.0025) after 182 patients, well short of the planned maximum of 476, which limits statistical power for subgroup analyses. [s:016][s:017] The open-label design means performance bias cannot be fully excluded, though blinded outcome assessment mitigates this for the primary endpoint. [s:010][s:013] Symptomatic intracranial hemorrhage was numerically higher in the thrombectomy group (7% vs. 4%), and five patients with symptomatic hemorrhage died in the thrombectomy group versus two in the medical group, though the difference was not statistically significant (P = 0.75). [s:020][s:025] The approach depends critically on automated perfusion software (RAPID) being available and accurate; patients without access to CT or MRI perfusion imaging cannot be screened by this criterion. [s:009] The trial enrolled only patients with proximal MCA or ICA occlusion, so the results do not directly generalize to distal or medium-vessel occlusions. [s:002] Finally, the low rate of intravenous t-PA use in the medical-therapy group (11% and 9%) means the control arm performed worse than in earlier 6-hour trials, potentially inflating the apparent treatment effect relative to a t-PA-optimized control. [s:028]
