---
schema_version: '2.1'
id: PMC-3084507
kind: solved_problem
title: 'Diagnostic criteria for multiple sclerosis: 2010 Revisions to the McDonald
  criteria'
year: 2011
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: a9feb9fc3f91f5c02ad597cb41c5bc8dd08e690d7182334ccc848796f552cb27
one_sentence_insight: A single MRI showing both gadolinium-enhancing and non-enhancing
  lesions can simultaneously prove dissemination in space and time, eliminating follow-up
  scans for MS diagnosis.
the_trick: Replace the complex Barkhof/Tintoré lesion-counting DIS rule with a simpler
  MAGNIMS criterion requiring at least one T2 lesion in at least two of four characteristic
  CNS locations, and recognize that simultaneous enhancing and non-enhancing lesions
  on one baseline scan are highly specific for future clinical activity, thereby substituting
  for a temporally separated follow-up scan. This collapses two separate imaging requirements
  into a single examination.
counterfactual: Without the single-scan DIT substitution, clinicians must order a
  baseline MRI at least 30 days after onset and then a separate follow-up scan, adding
  cost, delay, and patient burden without improving diagnostic specificity. Without
  the simplified DIS rule, non-imaging specialists cannot reliably apply the Barkhof/Tintoré
  criteria, leading to inconsistent diagnoses across centers.
enabling_conditions:
- MAGNIMS multicenter data demonstrating simplified DIS criteria are slightly more
  sensitive than Barkhof/Tintoré without compromising specificity in 282 CIS patients
- Confirmation that simultaneous gadolinium-enhancing and non-enhancing lesions on
  a single MRI are highly specific for predicting clinically definite MS
- Validation that abandoning the 30-day baseline MRI timing requirement does not compromise
  specificity
- AQP4 autoantibody testing available to exclude neuromyelitis optica before applying
  MS criteria in at-risk populations
problem_structure:
  objects: CNS lesion locations (periventricular, juxtacortical, infratentorial, spinal
    cord), T2-weighted MRI signal, gadolinium-enhancement status, CSF oligoclonal
    bands, clinical attack history, and patient demographic/population context.
  unknown: Whether a patient with clinically isolated syndrome meets the combined
    threshold for dissemination in space AND dissemination in time, thereby confirming
    a diagnosis of multiple sclerosis.
  constraints: Lesions in the symptomatic region must be excluded for brainstem or
    spinal cord presentations. NMO must be excluded before applying MS criteria. ADEM-like
    pediatric presentations (under age 11) require special handling. CSF findings
    cannot further liberalize the simplified MRI requirements.
  objective: Maximize sensitivity and specificity of MS diagnosis while minimizing
    the number of required imaging examinations and improving applicability across
    diverse populations.
  regime: Adult Caucasian CIS populations at MS centers; extension to pediatric, Asian,
    and Latin American populations remains unvalidated prospectively.
  invariants: The core concepts of establishing diagnosis via clinical grounds alone
    or through integration of clinical and MRI findings remain valid. The four characteristic
    CNS locations for DIS are fixed. The requirement to exclude alternative diagnoses
    is unchanged.
failed_attempts:
- approach: Barkhof/Tintoré DIS criteria requiring complex lesion-counting rules across
    multiple MRI features
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Barkhof/Tintoré criteria demanded complex lesion-counting rules
    that non-imaging specialists could not reliably reproduce in routine clinical
    practice, limiting consistent application across centers.
  span: s:010
- approach: 2005 DIT requirement mandating a new T2 lesion on a scan compared to a
    baseline MRI performed at least 30 days after the initial clinical event
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The 30-day baseline MRI requirement forced clinicians to postpone
    the first MRI and then perform a second scan, adding cost and delay without improving
    specificity, making the criterion impractical in real clinical settings.
  span: s:012
- approach: Applying McDonald Criteria derived from adult Caucasian European and North
    American data to pediatric, Asian, and Latin American populations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The criteria were developed almost entirely from adult Caucasian
    data, leaving their validity in other populations untested; in Asia especially,
    high prevalence of NMO with AQP4 autoantibodies and longitudinally extensive spinal
    cord lesions created diagnostic confusion with MS.
  span: s:018
operator_interface:
  requires:
  - A multi-region binary observation vector indicating presence/absence of signal
    in each of at least 4 characteristic sub-regions
  - A simultaneous dual-state signal (e.g., two distinguishable lesion types observable
    in a single acquisition pass)
  - Exclusion of confounded sub-populations where the base-rate of the alternative
    diagnosis is high relative to the target
  produces:
  - A boolean conjunction of two independent dissemination tests (spatial and temporal)
    sufficient to confirm a definite diagnosis from a single observation session
  - A simplified decision rule replacing a complex multi-threshold counting procedure
    with a minimum-of-2-of-4 region rule
  conflicts_with:
  - Populations where the alternative diagnosis has high prevalence and imperfect
    exclusion assay sensitivity
  - Sub-populations with atypical presentation morphology (e.g., monophasic inflammatory
    events in young subjects) where distinguishing features are not absolutely discriminatory
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a complex multi-threshold diagnostic counting procedure
    with a simplified minimum-of-k-of-n region rule, and substitute a single-observation
    dual-state test for a multi-session temporal requirement, thereby reducing a two-axis
    confirmation problem to a single-session conjunction of two independent boolean
    predicates.

    '
  before_state: 'A diagnostic confirmation problem requiring (a) complex lesion-counting
    rules across multiple sub-regions that non-specialists cannot reliably reproduce,
    and (b) a mandatory second observation session separated by a fixed temporal delay
    from the first, creating a multi-step confirmation pipeline with high cost and
    delay.

    '
  obstacle: 'The original confirmation rules demanded complex multi-threshold counting
    that non-specialists could not reliably apply, and required a temporally separated
    second observation session whose added cost and delay did not improve specificity,
    while the rules were validated only on a narrow demographic subset leaving applicability
    to other populations untested.

    '
  transformation: '(1) Replace the complex multi-threshold spatial rule with a simplified
    minimum-of-2-of-4 characteristic-region rule (count distinct regions with at least
    one signal, require >= 2). (2) Replace the mandatory delayed second observation
    with a single-session dual-state test: if two distinguishable signal types (e.g.,
    active and inactive) are simultaneously present in one acquisition, temporal dissemination
    is inferred without a follow-up session. (3) Add a mandatory exclusion assay for
    the highest-prevalence confounded alternative diagnosis before applying the simplified
    rules.

    '
  invariant_exploited: 'The simultaneous presence of two distinguishable signal states
    (active vs. inactive) in a single observation is a sufficient proxy for temporal
    separation of events, exploiting the fact that the co-occurrence of both states
    implies at least two distinct time points of occurrence without requiring explicit
    temporal sampling.

    '
  cost_paid: 'The simplified 2-of-4 region rule trades a small amount of specificity
    for substantially improved sensitivity and usability; the single-scan DIT substitution
    has not been validated in all populations (pediatric, Asian, Latin American),
    so a residual risk of misclassification exists in untested sub-populations; the
    exclusion assay for the confounded alternative has imperfect sensitivity, leaving
    a gap.

    '
  preconditions:
  - The observation system must support detection of at least two distinguishable
    signal states in a single acquisition pass
  - The target sub-regions must be well-defined and independently scorable (at least
    4 distinct regions)
  - The confounded alternative diagnosis must be identifiable via a specific exclusion
    assay with acceptable sensitivity for the target population
  - The patient population must be typical of the validation cohort (adult, non-ADEM-like
    presentation)
  failure_modes:
  - In populations where the confounded alternative diagnosis has high prevalence
    and the exclusion assay has imperfect sensitivity, the simplified rules may produce
    false-positive diagnoses
  - In sub-populations with atypical presentation morphology (e.g., young subjects
    with monophasic inflammatory events), the distinguishing features between the
    target and alternative conditions are not absolutely discriminatory, invalidating
    the simplified rules
  - The simplified rules have not been prospectively validated in all target populations,
    so sensitivity and specificity in untested groups remain uncertain
sources:
- id: PMC-3084507
  title: 'Diagnostic criteria for multiple sclerosis: 2010 Revisions to the McDonald
    criteria'
  url: https://doi.org/10.1002/ana.22366
solves:
- P-diagnostic-criteria-for-multiple-sclerosis-2010-revision
uses:
- magnims-simplified-dis-criteria
- single-scan-dit-substitution
- aqp4-antibody-exclusion
breaks_obstacle:
- barkhof-tintore-dis-complexity
- delayed-baseline-mri-dit-requirement
- population-specific-diagnostic-validity-gap
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 62.9
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The 2010 McDonald Criteria revisions simplify the diagnosis of multiple sclerosis by allowing dissemination in space (DIS) and time (DIT) to be established with a single MRI scan when both gadolinium-enhancing and non-enhancing lesions are present simultaneously, thereby enabling earlier diagnosis with fewer required imaging examinations. [s:001] [s:014]
- **The Trick:** Replace the Barkhof/Tintoré DIS criteria with a simpler MAGNIMS-based rule requiring at least 1 T2 lesion in at least 2 of 4 characteristic CNS locations, and allow simultaneous enhancing plus non-enhancing lesions on a single baseline MRI to substitute for a follow-up scan to confirm DIT. [s:010] [s:013]
- **Counterfactual:** Without these revisions, clinicians would continue requiring a separate baseline MRI at least 30 days after symptom onset plus a follow-up scan, adding extra imaging visits and delaying diagnosis without improving specificity. [s:012]

## 1. What Was the Problem?
The McDonald Criteria for diagnosing multiple sclerosis required demonstrating dissemination of CNS lesions in both space and time while excluding alternative diagnoses. [s:002] Since the 2005 revision, new evidence indicated the criteria needed simplification to improve comprehension and utility, particularly for populations beyond the largely Western Caucasian adult groups from which they were originally derived. [s:003] The Barkhof/Tintoré MRI criteria for DIS, though possessing good sensitivity and specificity, were difficult to apply consistently by non-imaging specialists. [s:010] Additionally, the requirement for a reference MRI at least 30 days after clinical onset meant an extra scan was needed to confirm diagnosis, which was impractical in real clinical settings. [s:012] The Panel also needed to address applicability in pediatric, Asian, and Latin American populations where MS presentation and comorbidities such as neuromyelitis optica (NMO) differ substantially. [s:003] [s:023]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Barkhof/Tintoré criteria for DIS, while validated, demanded complex lesion-counting rules that non-imaging specialists could not reliably reproduce in routine practice. [s:010] The 2005 DIT requirement mandated a new T2 lesion on a scan compared to a baseline MRI performed at least 30 days after the initial clinical event, forcing clinicians to postpone the first MRI and then perform a second scan, adding cost and delay without improving specificity. [s:012] The criteria were developed almost entirely from adult Caucasian European and North American data, leaving their validity in pediatric patients, Asian populations, and Latin American populations untested. [s:018] [s:003] In Asia especially, a high prevalence of NMO with AQP4 autoantibodies and longitudinally extensive spinal cord lesions created diagnostic confusion, as the term "opticospinal MS" conflated two distinct diseases with different prognoses and treatments. [s:023] [s:006]

## 3. What Solution Worked
The International Panel on Diagnosis of MS proposed three key changes in 2010. [s:008] First, DIS was redefined using simplified MAGNIMS criteria: at least 1 T2 lesion in at least 2 of 4 characteristic locations (periventricular, juxtacortical, infratentorial, and spinal cord), with lesions in the symptomatic region excluded for brainstem or spinal cord syndromes. [s:010] Second, DIT could be established by the simultaneous presence of gadolinium-enhancing and non-enhancing lesions on a single baseline MRI, eliminating the need for a separate follow-up scan. [s:013] Third, for primary progressive MS, the brain imaging criterion was updated to use the new MAGNIMS DIS criterion while maintaining the requirement of 2 of 3 MRI or CSF findings. [s:017] The Panel also recommended AQP4 autoantibody testing to exclude NMO, particularly in Asian and Latin American patients, and confirmed that the MAGNIMS-based MRI revisions would serve well for most pediatric MS patients presenting with CIS. [s:024] [s:020]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The Panel reviewed published research on MS diagnosis and confirmed that the underlying concepts of the 2001 and 2005 McDonald Criteria remained valid, including establishing diagnosis via clinical grounds alone or through integration of clinical and MRI findings. [s:008]
2. The MAGNIMS network compared Barkhof/Tintoré DIS criteria with simplified Swanton-based criteria in 282 CIS patients, finding the simplified version was simpler and slightly more sensitive without compromising specificity or accuracy. [s:010]
3. The Panel recognized that abandoning the 30-day baseline MRI requirement for DIT did not compromise specificity, allowing a new T2 lesion to establish DIT irrespective of baseline MRI timing. [s:012]
4. MAGNIMS data confirmed that in typical CIS patients, a single MRI showing both asymptomatic gadolinium-enhancing and non-enhancing lesions was highly specific for predicting clinically definite MS, reliably substituting for prior imaging criteria for DIT. [s:013]
5. Combining simplified DIS and DIT criteria meant that in some CIS patients, a diagnosis of MS could be made based on a single MRI scan alone. [s:014]
6. CSF oligoclonal bands or elevated IgG index were reaffirmed as supportive but were not allowed to further liberalize MRI requirements under the new simplified imaging criteria, since CSF status had not been evaluated for its contribution to the MAGNIMS criteria. [s:015]
7. For PPMS, the brain imaging criterion was harmonized with the new MAGNIMS DIS criterion while retaining the 2-of-3 requirement combining MRI and CSF findings. [s:017]
8. For pediatric patients, the Panel confirmed that most children with MS have more than 2 lesions and are very likely to have lesions in at least 2 of the 4 specified CNS locations, making the MAGNIMS criteria applicable, though children under 11 with ADEM-like presentations require special handling. [s:020] [s:021]
9. For Asian and Latin American populations, the Panel recommended AQP4 autoantibody testing to exclude NMO before applying MS criteria, noting that once NMO is excluded, Western-type MS in these populations is not fundamentally different from Caucasian MS. [s:024]

## 5. Concrete Walkthrough / Core Equation
Consider a toy instantiation of the MAGNIMS DIS criterion: a patient presents with CIS, and a brain MRI reveals T2 lesions. We check whether at least 1 T2 lesion exists in at least 2 of 4 characteristic locations. [d:toy_check] The four locations are: periventricular (index 0), juxtacortical (index 1), infratentorial (index 2), and spinal cord (index 3). For DIT via single scan, we check whether both gadolinium-enhancing and non-enhancing lesions are simultaneously present. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# MAGNIMS DIS: at least 1 T2 lesion in >=2 of 4 locations
# Locations: 0=periventricular, 1=juxtacortical, 2=infratentorial, 3=spinal cord
# Example patient: lesions in periventricular and juxtacortical only
t2_lesion_locations = np.array([1, 1, 0, 0])  # binary: present/absent per region

# Count distinct locations with at least 1 T2 lesion
num_locations_involved = np.sum(t2_lesion_locations >= 1)

# DIS is satisfied if >= 2 locations are involved
dis_met = num_locations_involved >= 2

# DIT via single scan: both enhancing and non-enhancing lesions present
gad_enhancing_lesions = np.array([1, 0, 0, 0])  # enhancing lesion in periventricular
non_enhancing_lesions = np.array([0, 1, 1, 0])   # non-enhancing in juxtacortical + infratentorial

dit_via_single_scan = (np.any(gad_enhancing_lesions) and np.any(non_enhancing_lesions))

# Verify: DIS met (2 locations), DIT met (both lesion types present)
assert dis_met == True, "DIS should be met with 2 locations"
assert dit_via_single_scan == True, "DIT should be met with both lesion types"
assert num_locations_involved == 2, "Exactly 2 locations involved"

# Counterexample: only 1 location involved -> DIS not met
t2_single_location = np.array([1, 0, 0, 0])
assert np.sum(t2_single_location >= 1) < 2, "DIS not met with single location"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The 2010 revisions were validated primarily through MAGNIMS multicenter data in CIS patients typical of adult Caucasian populations seen in MS centers. [s:004] [s:010] The simplified DIS criteria were shown to be slightly more sensitive than the original criteria in 282 CIS patients without compromising specificity. [s:010] However, the criteria have not yet been validated in Asian and Latin American populations, and prospective studies are needed to confirm their sensitivity and specificity in those groups. [s:026] [s:031] For pediatric patients presenting with ADEM-like first attacks (approximately 15–20% of pediatric MS patients, most aged under 11 years), applying the revised MAGNIMS criteria on initial MRI would be inappropriate because the features distinguishing MS from monophasic ADEM are not absolutely discriminatory. [s:021] [s:026] The Panel also cautioned that a firm diagnosis of MS based on incidental MRI findings alone (radiologically isolated syndrome) remains problematic, even with supportive CSF or evoked potential findings, in the absence of MS-relevant clinical symptoms. [s:029] Finally, care must be taken to exclude NMO, which can be confounded by imperfect sensitivity of AQP4 autoantibody assays, the presence of brain lesions in NMO, and difficulty detecting long spinal cord lesions in immunosuppressed patients. [s:026]
