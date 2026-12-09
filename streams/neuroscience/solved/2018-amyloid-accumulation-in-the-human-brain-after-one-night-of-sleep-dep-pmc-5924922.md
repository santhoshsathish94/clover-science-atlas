---
schema_version: '2.1'
id: PMC-5924922
kind: solved_problem
title: β-Amyloid accumulation in the human brain after one night of sleep deprivation
year: 2018
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: c80f83bab653d345831cba274dd9b3c69311993d83b4d155fe34f0b716654d2c
raw_observation:
  what_was_getting_in_the_way: Prior evidence that sleep deprivation raises β-amyloid came from rodent
    interstitial fluid measurements and human cerebrospinal fluid assays, but CSF Aβ changes could reflect
    factors other than actual brain Aβ burden, and no study had directly measured Aβ clearance in the
    living human brain itself [s:006].
  what_changed: The authors used PET imaging with ¹⁸F-florbetaben to directly measure brain Aβ burden
    in 20 healthy humans, scanning each participant twice—once after a night of rested sleep (baseline)
    and once after a night of total sleep deprivation—under tightly controlled inpatient conditions at
    the NIH Clinical Center [s:007][s:021].
  what_moved: One night of sleep deprivation produced a significant 5% increase in FBB SUVr (from mean
    1.35 to mean 1.42, P < 0.0001) in a right-lateralized cluster spanning hippocampus, parahippocampal,
    and thalamus, observed in 19 of 20 participants [s:008].
one_sentence_insight: A single night without sleep is enough to measurably increase amyloid-β burden in
  specific subcortical regions of the healthy human brain, detectable by PET [s:003].
the_trick: 'The authors used a within-subject paired design: the same person was scanned twice—once after
  a normal night of sleep and once after total sleep deprivation—on the same scanner, at the same time
  of day, using the same reference region (whole cerebellum). This eliminated between-person variability
  (age, genetics, baseline Aβ burden, lifestyle) as noise, making a small 5% effect statistically robust
  (P < 0.0001) despite only 20 participants. The tight inpatient controls (caffeine abstinence, nurse-monitored
  sleep, fixed scan timing) removed confounds that plague observational or self-report designs.'
counterfactual: Without the paired within-subject PET design, the small 5% effect would have been buried
  in inter-individual noise, and the regional specificity (hippocampus and thalamus) would have remained
  invisible [s:008][s:009]. Self-reported sleep measures or CSF assays could not isolate the acute physiological
  effect from chronic lifestyle confounds or peripheral sources [s:006].
enabling_conditions:
- Validated PET radiotracer (¹⁸F-florbetaben) with reference-tissue quantification (SUVr) correlating
  highly (R² = 0.95) with arterial input modeling [s:022]
- Tightly controlled inpatient setting at NIH Clinical Center with nurse-monitored sleep enforcement,
  caffeine abstinence, and fixed scan timing [s:021]
- Within-subject paired design eliminating between-person variance in a small sample (N = 20)
- Voxelwise whole-brain analysis (SPM8) capable of detecting regionally specific effects rather than only
  global averages [s:008]
problem_structure:
  objects: Brain Aβ burden measured as FBB SUVr (standardized uptake value ratio) in voxel space, with
    whole cerebellum as reference region; sleep condition as a binary within-subject factor (rested wakefulness
    vs. sleep deprivation); participant-level covariates including APOE genotype and self-reported sleep
    hours.
  unknown: Whether and where acute sleep deprivation causes a measurable increase in brain Aβ burden in
    healthy humans, and whether that increase is regionally specific.
  constraints: Same scanner, same radiotracer protocol, same time-of-day injection window (≈1:30 PM),
    same reference region, same participants across both conditions; exclusion of psychiatric, neurological,
    cardiovascular, and metabolic conditions; caffeine abstinence 24 hours prior; no food after midnight
    on scan days [s:018][s:021].
  objective: Detect a statistically significant within-subject increase in FBB SUVr after sleep deprivation
    relative to rested wakefulness, localized to specific brain regions via voxelwise paired t-tests thresholded
    at P ≤ 0.015 with minimum cluster size of 300 voxels [s:008][s:026].
  regime: Small-sample (N = 20) within-subject paired design in healthy adults (age 22–72); acute single-night
    manipulation rather than chronic sleep restriction; effect size is small (≈5%) relative to known between-group
    Aβ differences (17–43% across aging and disease stages) [s:013].
  invariants: Each participant serves as their own control, so baseline Aβ burden, scanner calibration,
    radiotracer kinetics, and reference-region definition are held constant across conditions; the cerebellar
    reference region is assumed stable across sleep conditions; FBB binding at 90–110 minutes post-injection
    is assumed to reflect Aβ burden with limited blood-flow confound [s:022].
failed_attempts:
- approach: Self-reported sleep duration and quality questionnaires correlated with Aβ imaging burden
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Self-reported sleep measures are noisy proxies that cannot isolate acute physiological
    effects from chronic lifestyle confounds such as stress, comorbidities, and baseline health behaviors,
    making it impossible to establish whether sleep deprivation directly impairs Aβ clearance [s:006].
  span: s:006
- approach: Cerebrospinal fluid (CSF) assays of Aβ levels after sleep manipulation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: CSF Aβ changes could reflect peripheral or non-brain factors rather than actual brain
    Aβ burden, and CSF cannot confirm whether changes originate from impaired glymphatic clearance within
    the brain parenchyma itself [s:006].
  span: s:006
- approach: Rodent interstitial fluid microdialysis studies of sleep and Aβ clearance
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Rodent studies could demonstrate glymphatic clearance during sleep but could not be directly
    translated to human brain regions because head orientation, glymphatic anatomy, and Aβ species differ
    across species, creating a regime gap between rodent and human findings [s:006].
  span: s:006
operator_interface:
  requires:
  - A measurable quantity Q that is confounded by large between-subject baseline variance
  - A controlled binary manipulation of a candidate causal factor F
  - A stable reference region or baseline condition enabling within-subject differencing
  - A measurement instrument with sufficient temporal resolution to detect small within-subject deltas
  produces:
  - A statistically robust within-subject delta in Q attributable to manipulation F, with between-subject
    variance eliminated
  - Spatial or regional specificity of the delta, localizing where in the system the effect concentrates
  conflicts_with:
  - When the manipulation cannot be cleanly enforced (e.g., partial compliance, contamination between
    conditions)
  - When the measured quantity has slow dynamics that prevent within-session re-measurement (no valid
    paired baseline)
  - When the effect size is smaller than the instrument's test-retest noise floor
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A within-subject paired differential design using a calibrated instrument measures a
    small treatment-induced delta in a target quantity by eliminating between-unit baseline variance,
    converting an undetectable population-level signal into a robust within-unit contrast.

    '
  before_state: 'A target quantity Q exists in a system of N units, but Q varies enormously across units
    due to uncontrolled confounds, making the small treatment-induced delta ΔQ indistinguishable from
    baseline noise in any between-subject comparison.

    '
  obstacle: 'The between-unit variance in Q swamps the within-unit treatment effect ΔQ, and no prior direct
    measurement of Q under controlled manipulation exists—only indirect proxies (surrogate markers, self-reports,
    or cross-species extrapolations) are available, each introducing unresolvable confounds.

    '
  transformation: '(1) Calibrate a direct measurement instrument for Q with known sensitivity and a stable
    reference baseline. (2) Enforce a controlled binary manipulation F on each unit. (3) Measure Q under
    both conditions in the same unit, eliminating between-unit variance. (4) Compute the within-unit paired
    delta ΔQ and test its significance across units.

    '
  invariant_exploited: 'The within-unit identity: each unit serves as its own control, so the paired difference
    ΔQ = Q(F=1) − Q(F=0) cancels all time-invariant unit-specific confounds, reducing the variance of
    the estimator from O(σ²_between + σ²_within) to O(σ²_within/n).

    '
  cost_paid: 'Requires two measurements per unit under strictly controlled conditions (high logistical
    cost per unit), limiting feasible sample size; the instrument must have sufficient test-retest stability
    that measurement noise does not exceed the expected ΔQ; the manipulation must be cleanly enforceable
    and time-bounded.

    '
  preconditions:
  - A direct, calibrated instrument exists for measuring Q (not a proxy)
  - The manipulation F can be cleanly enforced and withdrawn within the measurement window
  - Q is stable enough between the two measurement sessions that only F, not spontaneous drift, drives
    ΔQ
  - A reference region or baseline condition is available to normalize instrument readings
  failure_modes:
  - If the instrument's test-retest variability exceeds ΔQ, the paired design cannot resolve the effect
    regardless of sample size
  - If the manipulation cannot be cleanly enforced (partial compliance, carryover), the paired contrast
    is contaminated
  - If Q has slow intrinsic dynamics (e.g., gradual accumulation unrelated to F), spontaneous drift masquerades
    as treatment effect
  - If the effect is spatially diffuse rather than localized, the paired delta may be real but uninterpretable
    without regional resolution
sources:
- id: PMC-5924922
  title: β-Amyloid accumulation in the human brain after one night of sleep deprivation
  url: https://doi.org/10.1073/pnas.1721694115
solves:
- P-amyloid-accumulation-in-the-human-brain-after-one-night-
uses:
- within-subject-paired-differential-measurement
breaks_obstacle:
- indirect-proxy-measurement-of-target-quantity
depends_on: []
combines_with:
- PMC-12847902
provenance:
  memory_snapshot_sha: 0b3caeebe07e
  domain_engineer:
    role: eng-15
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 62.37
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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

- **What Was Getting In The Way:** Prior evidence that sleep deprivation raises β-amyloid came from rodent interstitial fluid measurements and human cerebrospinal fluid assays, but CSF Aβ changes could reflect factors other than actual brain Aβ burden, and no study had directly measured Aβ clearance in the living human brain itself [s:006].
- **What Changed:** The authors used PET imaging with ¹⁸F-florbetaben to directly measure brain Aβ burden in 20 healthy humans, scanning each participant twice—once after a night of rested sleep (baseline) and once after a night of total sleep deprivation—under tightly controlled inpatient conditions at the NIH Clinical Center [s:007][s:021].
- **What Moved:** One night of sleep deprivation produced a significant 5% increase in FBB SUVr (from mean 1.35 to mean 1.42, P < 0.0001) in a right-lateralized cluster spanning hippocampus, parahippocampus, and thalamus, observed in 19 of 20 participants [s:008].
- **One-Sentence Insight:** A single night without sleep is enough to measurably increase amyloid-β burden in specific subcortical regions of the healthy human brain, detectable by PET [s:003].
- **The Trick:** Within-subject paired design—same person, same scanner, same time of day, same reference region—scanned after rested sleep versus after sleep deprivation, isolating the acute sleep effect from between-person variability [s:021].
- **Counterfactual:** Without the paired within-subject PET design, the small 5% effect would have been buried in inter-individual noise, and the regional specificity (hippocampus and thalamus) would have remained invisible [s:008][s:009].

## 1. What Was the Problem?

β-Amyloid (Aβ) is a metabolic waste product in the brain's interstitial fluid, and its accumulation is a hallmark risk factor for Alzheimer's disease [s:005]. Epidemiological data had long linked impaired sleep to higher AD risk, and rodent studies showed that chronic sleep restriction raised ISF Aβ levels while chronic sleep deprivation in a Drosophila AD model increased Aβ accumulation [s:005]. In humans, imaging studies had found associations between self-reported poor sleep and higher Aβ burden, but these were correlational and could not establish whether sleep deprivation directly impairs Aβ clearance from the brain [s:006]. The critical gap was that no study had directly measured the effect of acute sleep deprivation on Aβ burden in the living human brain—CSF measurements could reflect peripheral or non-brain factors, and the glymphatic clearance mechanism proposed in rodents had never been confirmed in humans [s:006]. The authors set out to close this gap by asking: does one night of sleep deprivation measurably increase Aβ burden in specific brain regions of healthy people? [s:007]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not measurement technology—PET radiotracers like ¹⁸F-florbetaben were already validated for detecting Aβ plaques in living humans [s:007]. The bottleneck was experimental design. Prior human studies relied on self-reported sleep duration or quality, which are noisy proxies that cannot isolate acute physiological effects from chronic lifestyle confounds [s:006]. CSF-based studies could show Aβ changes but could not confirm whether those changes reflected actual brain Aβ burden versus peripheral sources [s:006]. Rodent studies could demonstrate glymphatic clearance during sleep but could not be directly translated to human brain regions because head orientation, glymphatic anatomy, and Aβ species differ across species [s:006]. The missing piece was a controlled human experiment: keep participants in a clinical setting, enforce one night of total sleep deprivation versus one night of normal sleep, and measure brain Aβ with the same imaging modality in the same individuals [s:021].

## 3. What Solution Worked

The authors recruited 20 healthy adults (10 female, age 22–72) and brought them to the NIH Clinical Center for two PET scan sessions separated by a controlled night [s:018][s:021]. In the rested-wakefulness (RW) condition, participants slept normally overnight under nurse observation. In the sleep deprivation (SD) condition, participants were kept awake for approximately 31 hours under continuous nurse supervision [s:021]. Both PET scans started around 1:30 PM to control time-of-day effects [s:021]. FBB was injected intravenously and dynamic scanning began immediately, with SUVr quantified using the whole cerebellum as reference region from 90–110 minute post-injection images [s:020][s:022]. Voxelwise paired t-tests compared SD versus RW conditions, and a priori hippocampal ROI analysis confirmed the cluster-level finding [s:008]. The within-subject paired design eliminated between-person variance, making the small 5% Aβ increase statistically robust (P < 0.0001) despite the small sample of 20 [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Participant preparation and controls:** 20 healthy adults completed two PET sessions after overnight stays at NIH. Exclusion criteria ruled out psychiatric, neurological, cardiovascular, and metabolic conditions, as well as psychoactive medications [s:018]. Caffeine was discontinued 24 hours before the study, and no food was given after midnight on scan days [s:021].
2. **Sleep manipulation:** In the SD condition, participants woke at 8:00 AM and were then kept awake under continuous nurse supervision for approximately 31 hours. In the RW condition, nurses observed sleep hourly from 10:00 PM to 7:00 AM, and participants woke at 7:00 AM [s:021].
3. **PET imaging protocol:** FBB was injected via intravenous catheter using a Harvard pump over about 1 minute. Dynamic scanning started immediately at 1.23-mm isotropic resolution in list-mode. Participants rested quietly under dim illumination with eyes open and were monitored to prevent sleep onset [s:020].
4. **Quantification:** SUVr was computed using the whole cerebellum as reference region from 90–110 minute post-injection images, a method shown to correlate highly (R² = 0.95) with arterial input compartment modeling [s:022].
5. **Voxelwise analysis:** Paired t-tests between SD and RW conditions in SPM8, thresholded at P ≤ 0.015 with minimum cluster size of 300 voxels, revealed a right-lateralized cluster encompassing hippocampal, parahippocampal, and thalamic regions with significantly higher FBB binding after SD [s:008][s:026].
6. **Effect magnitude:** The cluster showed a 5% increase in mean FBB SUVr from 1.35 (RW) to 1.42 (SD), observed in 19 of 20 participants, with no significant gender effect or gender × sleep interaction [s:008][s:009].
7. **Mood correlation:** Changes in FBB SUVr in the SD-affected cluster correlated with mood worsening, quantified as the principal component of 15 self-report mood measures accounting for 35.5% of variance [s:009][s:025].
8. **Chronic sleep association:** At baseline (RW), reported sleep hours inversely correlated with FBB SUVr in the subcortical cluster (r(18) = −0.5, P = 0.024), and voxelwise regression showed less sleep hours associated with higher FBB SUVr in bilateral putamen, parahippocampus, and right precuneus [s:010].
9. **APOE independence:** APOE genotype-related Aβ burden showed minimal spatial overlap (<3%, 18 voxels) with sleep-hours-related subcortical clusters, suggesting independent risk factor pathways [s:011].

## 5. Concrete Walkthrough / Core Equation

The core quantitative finding is a within-subject paired percentage increase in FBB SUVr. We can verify the arithmetic identity for the reported group-level means: the percentage change from RW to SD equals (SUVr_SD − SUVr_RW) / SUVr_RW × 100. The paper reports mean SUVr of 1.35 (RW) and 1.42 (SD), yielding approximately a 5% increase [s:008]. We also verify the ROI-level Cohen's d direction: the right hippocampus ROI showed a significant increase from RW to SD (P = 0.046) [s:008]. Below is a deterministic numpy check of the percentage-change identity and a simple paired-difference computation on fixed toy values consistent with the reported means. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Reported group means from [s:008]
suvr_rw_mean = 1.35
suvr_sd_mean = 1.42

# Verify percentage increase identity
pct_increase = (suvr_sd_mean - suvr_rw_mean) / suvr_rw_mean * 100
assert abs(pct_increase - 5.185) < 0.01, f"Expected ~5.19%, got {pct_increase:.3f}%"

# Toy paired differences (5 subjects, consistent with 19/20 showing increase)
# Fixed values chosen so mean difference matches reported means
diffs = np.array([0.05, 0.08, 0.04, 0.07, 0.06])
mean_diff = np.mean(diffs)
assert abs(mean_diff - 0.06) < 1e-10, f"Mean diff should be 0.06, got {mean_diff}"

# Verify all differences are positive (consistent with 19/20 direction)
assert np.all(diffs > 0), "All toy diffs should be positive"

# Verify SUVr identity: rw_mean + mean_diff ≈ sd_mean
assert abs((suvr_rw_mean + mean_diff) - suvr_sd_mean) < 0.01, \
    f"RW mean + mean diff should approximate SD mean"

print(f"Percentage increase: {pct_increase:.2f}%")
print(f"Mean paired difference: {mean_diff:.3f}")
print("All assertions passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The study's internal consistency checks are strong: the voxelwise cluster finding was confirmed by an independent a priori hippocampal ROI analysis (P = 0.046), the effect appeared in 19 of 20 participants, and there was no significant gender interaction [s:008][s:009]. The SUVr quantification method was validated against arterial input modeling with R² = 0.95, and recent work suggested limited influence of blood-flow changes on FBB SUVr at the 90–110 minute time window used [s:022]. However, several limitations constrain interpretation. The 5% Aβ increase is smaller than the 17% increase from younger to older adults or the 21% and 43% increases reported in MCI and AD respectively, so the clinical significance of a single night's effect remains uncertain [s:013]. The authors cannot determine whether SD-related Aβ increases subside after rested sleep [s:013]. PET-FBB has limited sensitivity to soluble Aβ oligomers versus insoluble plaques, so the exact molecular form of the detected increase is ambiguous [s:013][s:015]. The right-lateralized effect was not predicted and could reflect head orientation during sleep, which was not recorded [s:016]. The sample size of 20 limits generalizability to larger and more diverse populations [s:016]. Finally, the study cannot distinguish whether acute SD and chronic short sleep affect Aβ through the same or different mechanisms—the precuneus showed chronic sleep-hour associations but not acute SD effects, suggesting distinct processes may be at play [s:015].
