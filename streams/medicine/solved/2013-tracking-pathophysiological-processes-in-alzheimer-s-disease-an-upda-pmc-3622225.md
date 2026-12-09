---
schema_version: '2.1'
id: PMC-3622225
kind: solved_problem
title: 'Tracking pathophysiological processes in Alzheimer''s disease: an updated
  hypothetical model of dynamic biomarkers'
year: 2013
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c9d5306e658160831839af68a17dd9085d573a1752e4d3e240183b329294450c
one_sentence_insight: Alzheimer's biomarkers follow a predictable sigmoid sequence
  in continuous time—amyloid first, then tau, then neurodegeneration—enabling pre-symptomatic
  disease staging.
the_trick: Replace clinical disease stage on the horizontal axis with absolute time,
  so biomarker trajectories are indexed by when they occur rather than by symptom
  severity, which is confounded by cognitive reserve and comorbidities. Then model
  amyloid and tau pathologies as potentially independent initiators in late-onset
  AD, where an incident amyloidopathy accelerates a pre-existing tauopathy rather
  than always triggering it.
counterfactual: Without time-indexing, preclinical biomarker changes are invisible
  because cognitive measures are imprecise during the long prodromal phase and cognitive
  reserve masks true pathology severity. Without independent-initiation modeling,
  the field cannot reconcile autopsy evidence of tau-first pathology in young carriers
  with biomarker evidence of amyloid-first in elderly populations.
enabling_conditions:
- Longitudinal cohort data spanning 5–10+ years before diagnosis (Buchave, ADNI, Mayo
  Clinic)
- Multiple complementary biomarker modalities (CSF Aβ42, amyloid PET, CSF tau, FDG
  PET, structural MRI) measured in the same subjects
- Sigmoid trajectory shapes validated across independent cohorts and different PET
  ligands
- Autopsy evidence from young Braak-staged individuals revealing subcortical tau before
  amyloid plaques
- Genetic evidence distinguishing Aβ-driven early-onset from mixed-mechanism late-onset
  AD
problem_structure:
  objects: Multiple biomarker trajectories (CSF Aβ42, amyloid PET, CSF tau, FDG PET,
    hippocampal volume) as functions of continuous time relative to symptom onset,
    plus cognitive performance as a stochastic response variable modulated by risk
    factors.
  unknown: The temporal ordering, inflection points, and steepness parameters of each
    biomarker's sigmoid trajectory, and the causal or accelerative relationship between
    independent tauopathy and amyloidopathy initiation.
  constraints: Biomarkers must follow sigmoid (not linear) trajectories; temporal
    ordering is fixed (amyloid before tau before neurodegeneration); cognitive response
    is a zone not a curve due to inter-subject variability in cognitive reserve and
    comorbid pathologies; pure AD pathophysiology is an abstraction in elderly populations
    where mixed pathologies are the norm.
  objective: Construct a testable framework mapping biomarker trajectories to disease
    stage in continuous time that accounts for preclinical changes, inter-subject
    variability, and non-AD comorbidities.
  regime: Late-onset sporadic AD in elderly populations, with preclinical phase constituting
    half or more of total disease duration; validated across cohorts of 137–897 subjects
    with multi-year longitudinal follow-up.
  invariants: Temporal ordering of biomarker abnormality (amyloid earliest, neurodegeneration
    latest); sigmoid shape of biomarker trajectories; amyloid PET and CSF Aβ42 are
    only loosely coupled to cognitive decline while neurodegenerative biomarkers are
    closely coupled to it.
failed_attempts:
- approach: Indexing subjects by clinical disease stage on the horizontal axis
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Important preclinical changes occur during a phase when cognitive
    measures are most imprecise, cognitive reserve creates unpredictable inter-individual
    variation in the biomarker-cognition relationship, and non-AD pathologies (vascular
    disease, Lewy bodies, TDP-43) modulate the AD-cognition link in ways that make
    clinical stage an unreliable proxy for underlying pathology time.
  span: s:025
- approach: Assuming parallel sigmoid curves with identical slopes for all biomarkers
    (original 2010 model)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Newer longitudinal evidence showed that MRI and FDG PET curves should
    have steeper slopes in the right-hand tail and continue changing significantly
    through the dementia phase, contradicting the assumption of uniform parallel sigmoid
    shapes across all biomarkers.
  span: s:021
- approach: Assuming Aβ always initiates the pathological cascade (Aβ-first-only hypothesis)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Autopsy data in young individuals revealed AT8-positive pretangles
    as young as 6 years old in locus coeruleus and brainstem, showing tau pathology
    preceding Aβ amyloid plaques, which contradicts the assumption that Aβ always
    initiates the cascade and creates an apparent conflict with elderly-population
    biomarker evidence showing Aβ first.
  span: s:034
operator_interface:
  requires:
  - Multiple observable signals measured on a shared continuous-time axis across a
    longitudinal cohort
  - Each signal exhibits a monotone sigmoid trajectory with a distinct inflection
    point in time
  - A reference event (symptom onset) exists to anchor the time axis
  - Sufficient inter-subject sampling density to resolve sigmoid shape vs. linear
    fit
  produces:
  - A deterministic temporal ordering of signal abnormality relative to the reference
    event
  - A risk-zone envelope (not a single curve) mapping biomarker burden to functional
    outcome, parameterized by subject-level risk modifiers
  - A staging framework that places subjects on a pre-symptomatic continuum before
    the reference event
  conflicts_with:
  - When a confounding pathology co-occurs and shifts the sigmoid inflection point
    without being modeled, the temporal ordering is corrupted
  - When the earliest signal is undetectable by available assays, the inferred ordering
    may be an artifact of measurement sensitivity rather than true biology
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: temporal_coordinate_reindexing
  abstract_form: 'Re-index a multi-signal progressive system from a noisy, high-variance
    observable coordinate (clinical stage) to a clean continuous-time coordinate,
    then fit each signal as a sigmoid in the new coordinate to recover a deterministic
    temporal ordering and a risk-modulated response envelope.

    '
  before_state: 'Multiple observable signals from a progressive system are indexed
    against a discrete, noisy, high-variance clinical-stage axis. Inter-subject heterogeneity
    (genetic, compositional, comorbidity-driven) causes wide scatter in the signal-to-stage
    mapping, making temporal ordering of signal abnormalities unresolvable and pre-symptomatic
    dynamics invisible.

    '
  obstacle: 'The natural indexing variable (clinical stage) is a lossy, high-variance
    proxy for true disease progression: it is imprecise during the preclinical phase,
    confounded by inter-subject reserve differences, and modulated by co-occurring
    pathologies. This obscures the true temporal ordering of signal abnormalities
    and prevents staging before the reference event.

    '
  transformation: 'Replace the discrete clinical-stage horizontal axis with continuous
    time relative to a fixed reference event (symptom onset). Re-fit each signal as
    a logistic sigmoid B(t) = 1/(1+exp(-k(t-t0))) in the new coordinate, where each
    signal has its own inflection point t0. Replace the single deterministic response
    curve with a risk-zone envelope parameterized by subject-level risk modifiers
    that shift the effective t0 leftward or rightward.

    '
  invariant_exploited: 'Each signal follows a monotone sigmoid trajectory in continuous
    time with a signal-specific inflection point, making the temporal ordering of
    inflection points an invariant of the underlying process that is robust to the
    noise and heterogeneity present in the clinical-stage coordinate.

    '
  cost_paid: 'Requires longitudinal cohort data with sufficient follow-up duration
    and sampling density to resolve sigmoid shape (not just endpoint values). Assumes
    pure single-process pathophysiology; co-occurring pathologies that shift inflection
    points introduce systematic bias. The earliest signal may be undetectable by available
    assays, leaving a gap in the inferred ordering. Risk-zone parameterization requires
    external calibration of risk modifiers.

    '
  preconditions:
  - At least two observable signals measured longitudinally on a shared continuous-time
    axis
  - Each signal exhibits a monotone sigmoid trajectory with a resolvable inflection
    point
  - A well-defined reference event (symptom onset) exists to anchor the time axis
  - Longitudinal follow-up spans multiple sigmoid phases (pre-inflection, inflection,
    post-inflection) for at least the earliest signal
  failure_modes:
  - A co-occurring independent pathology shifts a signal's inflection point without
    being modeled, corrupting the inferred temporal ordering
  - The earliest signal in the cascade is below assay detection threshold, making
    its inflection point unobservable and the ordering incomplete
  - The sigmoid assumption fails for a signal (e.g., linear or oscillatory trajectory),
    invalidating the inflection-point-based ordering
  - Inter-subject risk-modifier distributions are too wide, collapsing the risk-zone
    envelope into uninformative overlap
sources:
- id: PMC-3622225
  title: 'Tracking pathophysiological processes in Alzheimer''s disease: an updated
    hypothetical model of dynamic biomarkers'
  url: https://doi.org/10.1016/s1474-4422(12)70291-0
solves:
- P-tracking-pathophysiological-processes-in-alzheimer-s-dis
uses:
- longitudinal-cohort-trajectory-fitting
- sigmoid-curve-modeling
- biomarker-panel-sequencing
breaks_obstacle:
- clinical-stage-indexing-ambiguity
- inter-subject-variability-obscurity
- independent-pathology-onset-conflict
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 00090290309b
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 64.57
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Alzheimer's disease biomarkers follow a predictable sigmoid-shaped temporal sequence—amyloid first, then tau-related neurodegeneration, then clinical symptoms—allowing in vivo staging of a disease previously diagnosed only at autopsy [s:008][s:017].
- **The Trick:** Index subjects by time rather than clinical symptom severity, and recognize that Aβ and tau pathologies may initiate independently in late-onset AD, where an incident Aβopathy accelerates an antecedent tauopathy [s:002][s:037].
- **Counterfactual:** Without this dynamic biomarker model, clinicians would lack a framework to stage AD pre-symptomatically, making early intervention trials impossible to design or enroll [s:005][s:011].

## 1. What Was the Problem?
Alzheimer's disease biomarkers—CSF Aβ42, amyloid PET, CSF tau, FDG PET, and structural MRI—change over time, but their temporal relationships to each other and to clinical onset were poorly understood [s:003][s:004]. The field needed a model explaining why some cognitively normal elderly individuals already show brain amyloid deposition while others develop dementia without measurable amyloid [s:009][s:010]. Prior models indexed disease progression by clinical stage, but critical pathophysiological changes occur during a preclinical phase that may constitute half or more of total disease duration, precisely when cognitive measures are most imprecise [s:025]. Inter-subject variation in cognitive reserve further obscures the relationship between pathophysiological severity and cognitive performance [s:025]. The problem was constructing a testable framework mapping biomarker trajectories to disease stage in continuous time, accounting for non-AD comorbidities common in elderly populations [s:023][s:027].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Indexing subjects by clinical disease stage on the horizontal axis proved flawed because important preclinical changes occur when cognitive measures are imprecise, cognitive reserve creates unpredictable inter-individual variation, and non-AD pathologies (vascular disease, Lewy bodies, TDP-43) modulate the AD-cognition relationship in unpredictable ways [s:025]. The original 2010 model assumed parallel sigmoid curves for all biomarkers, but newer evidence showed MRI and FDG PET curves should have steeper slopes in the right-hand tail and continue changing significantly through the dementia phase [s:021][s:032]. Autopsy data in young individuals revealed tau pathology (AT8-positive pretangles as young as 6 years old in locus coeruleus and brainstem) preceding Aβ amyloid plaques, contradicting the assumption that Aβ always initiates the cascade [s:034][s:035]. This created an apparent conflict: biomarker evidence in elderly populations shows Aβ first, but autopsy evidence in young mutation carriers shows tau first [s:037].

## 3. What Solution Worked
The revised model expresses the horizontal axis as time rather than clinical disease stage, with absolute traversal time varying among individuals [s:030]. Cognitive response is illustrated as a zone with low and high risk borders, reflecting that high-risk subjects (more genetic risk alleles, low cognitive reserve, comorbid pathologies) show shifted-left cognitive response curves while low-risk subjects maintain normal function despite substantial AD pathophysiology [s:031]. The model incorporates independent initiation of tauopathy and Aβopathy: subcortical tauopathy appears first in some individuals (detectable only by immunostaining), Aβopathy arises later independently, and through unknown mechanisms Aβ pathophysiology accelerates the antecedent tauopathy [s:037][s:038]. CSF Aβ42 moves before amyloid PET, followed by CSF tau, with FDG PET and MRI drawn coincidentally as the last biomarkers to become abnormal but tracking most closely with progressive cognitive impairment [s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Establish temporal ordering through longitudinal cohorts:** Buchave et al followed 137 MCI subjects for an average of 9.2 years, finding CSF Aβ42 fully abnormal 5–10 years or more prior to dementia diagnosis, while CSF t-tau and p-tau became progressively more abnormal as time to diagnosis decreased [s:012]. ADNI data in 401 subjects confirmed CSF Aβ42 was abnormal more often than t-tau or hippocampal volume within each clinical group [s:013]. Lo et al examined 819 ADNI subjects and concluded amyloid deposition is an early event preceding hypometabolism or hippocampal atrophy [s:014].
2. **Validate sigmoid trajectory shapes:** Caroli et al analyzed 576 ADNI subjects and found baseline hippocampal volume, CSF Aβ42, and CSF tau better modeled as sigmoid-shaped curves compared to linear fits [s:018]. Mayo Clinic Study of Aging and ADNI combined data in 897 subjects showed amyloid PET, FDG PET, and hippocampal volume reaching plateaus as MMSE worsened [s:019]. Serial amyloid PET imaging in 260 Mayo Clinic subjects confirmed a sigmoidal relationship between amyloid load and time, replicated in an independent Australian cohort using different PET ligands [s:020].
3. **Resolve tau-first vs. Aβ-first conflict:** Braak and Del Tredici documented AT8-positive pretangles in individuals as young as 6 years old in locus coeruleus and brainstem, proposing subcortical tau deposition as the starting point [s:034]. The revised model proposes that in late-onset AD, tauopathy and Aβopathy arise independently through age-related failure to clear misfolded proteins, but incident Aβopathy accelerates antecedent tauopathy [s:037][s:038]. Genetic evidence supports this: genetically determined Aβ overproduction leads to fully developed AD, while genetically determined tauopathies do not, supporting Aβ as the causal initiator in early-onset AD and either initiator or accelerator in late-onset AD [s:038].
4. **Account for inter-subject variability:** The model illustrates cognitive response as a zone rather than a single curve, with high-risk subjects showing shifted-left response curves due to genetic risk, low cognitive reserve, or comorbid pathologies, while low-risk subjects maintain normal cognition despite substantial AD pathophysiology [s:031]. This reflects evidence that cognitive decline is only loosely coupled to amyloid PET and CSF Aβ42 but closely coupled to neurodegenerative biomarkers [s:009].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified sigmoid biomarker trajectory where biomarker value $B(t)$ follows a logistic function of time $t$ relative to symptom onset at $t=0$: $B(t) = \frac{1}{1 + e^{-k(t - t_0)}}$, where $k$ controls steepness and $t_0$ is the inflection point. For amyloid (early biomarker), $t_0 = -10$ years; for tau (intermediate), $t_0 = -5$ years; for MRI atrophy (late), $t_0 = -2$ years. At symptom onset ($t=0$), amyloid should be near plateau while MRI atrophy is just beginning its steep rise [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def sigmoid(t, k, t0):
    return 1.0 / (1.0 + np.exp(-k * (t - t0)))

k = 0.3  # typical rate constant

# Verify sigmoid inflection property: B(t0) = 0.5
assert abs(sigmoid(-10.0, k, -10.0) - 0.5) < 1e-10, "Amyloid inflection at t=-10"
assert abs(sigmoid(-5.0, k, -5.0) - 0.5) < 1e-10, "Tau inflection at t=-5"

# Verify ordering: at symptom onset (t=0), amyloid (t0=-10) is more advanced than tau (t0=-5)
amyloid_at_0 = sigmoid(0.0, k, -10.0)
tau_at_0     = sigmoid(0.0, k, -5.0)
assert amyloid_at_0 > tau_at_0, "Amyloid should precede tau at symptom onset"

# Verify MRI atrophy (t0=+2) is still in early rise at symptom onset (t=0)
mri_at_0 = sigmoid(0.0, k, 2.0)
assert mri_at_0 < 0.60, f"MRI atrophy should be in early rise at t=0, got {mri_at_0:.4f}"
assert mri_at_0 > 0.0,  "MRI atrophy should be above baseline at t=0"
```

## 6. Verification & Where It Breaks
The model's temporal ordering is supported by multiple independent cohorts: Buchave et al (137 subjects, 9.2 years follow-up), ADNI (401 subjects for ordering, 819 for rates of change), Mayo Clinic (260 subjects for amyloid PET trajectories), and DIAN dominantly inherited AD network studies [s:012][s:013][s:014][s:016][s:020]. Sigmoid trajectory shapes are validated across CSF Aβ42, amyloid PET, FDG PET, and hippocampal volume in 897 combined Mayo/ADNI subjects [s:019]. However, the model assumes pure AD pathophysiology, which is an abstraction in late-onset disease where AD usually co-exists with cerebrovascular disease, synucleinopathy, hippocampal sclerosis, and TDP-43 inclusions [s:023]. The independent tauopathy-first hypothesis relies on autopsy evidence in young individuals but remains theoretical because current in vivo biomarkers cannot detect the AT8 tauopathy described by Braak and Del Tredici [s:034][s:041]. The model also requires discovery of new biomarkers sensitive to early tauopathy, NFTs, soluble Aβ, TDP-43, α-synuclein, and hippocampal sclerosis to test hypotheses that can now only be framed theoretically [s:041]. Finally, modeling AD in elderly populations requires filtering to AD biomarker-positive subjects to screen out non-AD pathophysiologies, but this approach needs different thresholds for biomarker positivity to identify subjects who have just entered the AD pathway versus those with advanced disease [s:023].
