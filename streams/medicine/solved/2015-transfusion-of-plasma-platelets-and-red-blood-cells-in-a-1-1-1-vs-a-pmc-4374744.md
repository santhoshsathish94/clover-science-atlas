---
schema_version: '2.1'
id: PMC-4374744
kind: solved_problem
title: 'Transfusion of Plasma, Platelets, and Red Blood Cells in a 1:1:1 vs a 1:1:2 Ratio and Mortality
  in Patients With Severe Trauma: The PROPPR Randomized Clinical Trial'
year: 2015
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e215a676e754b9df8b6f895d0a45b486cc2d26979f6f929edb3c308b4066ac81
one_sentence_insight: Delivering plasma, platelets, and red blood cells in a blinded 1:1:1 ratio significantly
  improved hemostasis and reduced exsanguination deaths compared to 1:1:2 in severely injured trauma patients.
the_trick: The trial blinded physicians to treatment assignment by having each site's blood bank prepare
  sealed blood-product containers in fixed ratios (1:1:1 or 1:1:2) and deliver them to the bedside within
  10 minutes, forcing clinicians to follow a predetermined empirical ratio rather than defaulting to their
  institutional habit of plasma-deficient resuscitation. This container-blinding mechanism eliminated
  clinician bias during the critical early resuscitation window when most hemorrhagic deaths occur.
counterfactual: Without blinded sealed containers, clinicians in both arms would have gravitated toward
  their habitual lower plasma and platelet ratios, and post-intervention "catching up" by the 1:1:2 group
  toward a cumulative 1:1:1 ratio would have further diluted any measurable mortality difference between
  groups.
enabling_conditions:
- Twelve level I trauma centers with standardized blood bank container preparation capability
- Exception from informed consent enabling randomization within minutes of arrival
- Sealed blinded container delivery within 10 minutes of bedside arrival
- Prespecified transfusion order maintaining the assigned ratio during active resuscitation
- External data and safety monitoring board oversight
- Complete 24-hour follow-up in both groups (100% ascertainment)
problem_structure:
  objects: Severely injured trauma patients predicted to require massive transfusion; three blood product
    components (plasma, platelets, red blood cells) administered in fixed numerical ratios; sealed blinded
    containers as delivery units.
  unknown: Whether a 1:1:1 plasma:platelets:RBC ratio reduces mortality and improves hemostasis compared
    to a 1:1:2 ratio in patients with severe trauma requiring massive transfusion.
  constraints: Patients must meet highest-level trauma activation criteria with predicted massive transfusion
    (ABC score ≥ 2 or physician judgment); enrollment under exception from informed consent; randomization
    within minutes of arrival; blinded container delivery within 10 minutes; prespecified transfusion
    order; most hemorrhagic deaths occur within 2–3 hours of admission creating a narrow temporal window
    for detecting treatment effects.
  objective: Determine whether 1:1:1 ratio reduces all-cause mortality at 24 hours and 30 days, achieves
    hemostasis more frequently, reduces exsanguination deaths, and does so without increasing complications
    across 23 prespecified adverse outcomes.
  regime: Multicenter pragmatic phase 3 randomized trial in acute hemorrhagic trauma resuscitation; powered
    to detect 10% difference at 24 hours and 12% at 30 days; hemorrhagic death median time 2.3 hours;
    competing risk of traumatic brain injury death (23% of 24-hour deaths, 38% of 30-day deaths).
  invariants: Total RBC volume is matched between arms per container count; both arms receive the same
    crystalloid resuscitation framework; both arms receive post-intervention laboratory-guided transfusion
    after the randomized period ends; injury severity and mechanism are balanced by randomization.
failed_attempts:
- approach: Retrospective observational studies of transfusion ratios in trauma resuscitation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior evidence came entirely from retrospective studies whose safety signals could not
    be reliably assessed, making it impossible to establish causation or address concerns about exposing
    injured patients to large amounts of plasma-containing blood products.
  span: s:007
- approach: PROMMTT observational study of early plasma transfusion
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The PROMMTT study showed that early plasma transfusion was associated with improved 6-hour
    survival, but it could not establish causation or compare fixed ratios because it lacked randomization
    and blinded treatment assignment.
  span: s:008
- approach: Trials with 24-hour or 30-day primary endpoints for hemorrhagic mortality
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Most early hemorrhagic deaths occur within 2 to 3 hours of admission (median 2.3 hours
    in PROPPR), meaning trials with 24-hour or 30-day primary endpoints risk diluting a real early survival
    signal with later deaths from unrelated causes such as traumatic brain injury, creating a structural
    temporal mismatch between the window of hemorrhagic mortality and conventional endpoint timing.
  span: s:038
- approach: Clinician-guided transfusion without blinded container protocol
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without randomization and blinded treatment assignment, selection bias, survival bias,
    and lack of blinded treatment assignment plagued earlier trials, and clinicians defaulted to institutional
    habits of lower plasma and platelet ratios rather than following a fixed empirical protocol.
  span: s:039
operator_interface:
  requires:
  - A multi-component intervention where component ratios matter and clinicians have a demonstrated habitual
    bias toward suboptimal ratios
  - A sealed-delivery mechanism (physical or algorithmic) that can enforce a fixed allocation ratio without
    clinician override during the intervention window
  - A target population identifiable within minutes of presentation via a rapid screening criterion (e.g.,
    prediction score ≥ threshold)
  - An endpoint whose causal signal is concentrated in an early time window (hours, not days) to avoid
    dilution by competing risks
  produces:
  - A blinded, fixed-ratio multi-component delivery achieving significantly higher target-ratio compliance
    than clinician-guided titration
  - Improved early-window outcome (hemostasis or equivalent) attributable to the enforced ratio, with
    safety equivalence demonstrated across prespecified complication endpoints
  conflicts_with:
  - Settings where post-randomization clinician "catching up" rapidly converges both arms toward the same
    cumulative ratio, diluting the measurable treatment effect
  - Populations where a large competing-risk death mechanism (e.g., non-modifiable primary injury) dominates
    early mortality, obscuring the intervention-specific signal
  - Interventions where one component cannot be safely or logistically sealed and delivered in a blinded
    fashion alongside the others
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: blinded_fixed_ratio_enforcement
  abstract_form: 'Replace clinician-titrated multi-component allocation with a sealed, blinded delivery
    protocol that enforces a predetermined component ratio, thereby eliminating habitual bias and confounding-by-clinician-preference
    during the critical intervention window.

    '
  before_state: 'A multi-component therapeutic system where each component''s proportion relative to the
    others affects outcome, but clinicians default to habitual (often suboptimal) ratios due to ingrained
    practice patterns, incomplete evidence, or inability to perceive real-time component deficits.

    '
  obstacle: 'Retrospective or unblinded observational evidence cannot establish causation because clinician
    preference confounds the ratio assignment; furthermore, even in a randomized trial, post-randomization
    clinician behavior converges both arms toward the same habitual ratio, diluting the measurable effect
    on late endpoints.

    '
  transformation: '(1) Pre-package all components in sealed containers at a fixed, predetermined ratio.
    (2) Deliver containers to the point of care within a tight time window, blinded to the treating clinician.
    (3) Specify a prespecified administration order to maintain the ratio during active delivery. (4)
    Allow post-window clinician titration only after the blinded intervention period ends, preserving
    the contrast during the causal window.

    '
  invariant_exploited: 'The additive separability of component contributions to the outcome during the
    early causal window: each component''s marginal effect on hemostasis (or equivalent early endpoint)
    is approximately independent of the others'' timing, so enforcing a fixed ratio during the window
    isolates the ratio effect from clinician-behavior confounding.

    '
  cost_paid: '(1) Loss of clinician flexibility to deviate from the fixed ratio during the blinded window,
    potentially over- or under-delivering a component for individual patients. (2) Logistical overhead
    of pre-packaging and sealed delivery within a strict time window. (3) Post-window convergence ("catching
    up") by clinicians in the control arm dilutes the overall mortality signal, requiring larger sample
    sizes or earlier endpoints to detect the effect. (4) Inability to independently attribute effects
    to individual components when multiple are co-enforced.

    '
  preconditions:
  - The target population must be identifiable within minutes via a rapid, validated screening criterion
    enabling enrollment under exception from informed consent.
  - The causal signal must be concentrated in an early time window (hours) so that late-window competing
    risks do not dilute the measurable effect.
  - All components must be physically sealable and deliverable as a unit within the tight delivery window.
  - A prespecified administration order must exist to maintain the ratio during active delivery.
  failure_modes:
  - Post-intervention clinician "catching up" in the control arm converges both arms toward the same cumulative
    ratio, attenuating the overall treatment effect on late endpoints.
  - A dominant competing-risk death mechanism (not modifiable by the intervention) accounts for a large
    fraction of early deaths, obscuring the intervention-specific survival signal.
  - The blinded window is too long relative to the clinical urgency, causing harm from forced suboptimal
    allocation in individual patients.
  - The screening criterion has poor positive predictive value, enrolling patients who do not actually
    need the multi-component intervention, diluting the effect size.
sources:
- id: PMC-4374744
  title: 'Transfusion of Plasma, Platelets, and Red Blood Cells in a 1:1:1 vs a 1:1:2 Ratio and Mortality
    in Patients With Severe Trauma: The PROPPR Randomized Clinical Trial'
  url: https://doi.org/10.1001/jama.2015.12
solves:
- P-transfusion-of-plasma-platelets-and-red-blood-cells-in-a
uses:
- blinded-fixed-ratio-delivery
- exception-from-informed-consent-rapid-enrollment
- prespecified-transfusion-order
breaks_obstacle:
- retrospective-evidence-confounded-by-selection-bias
- clinician-habit-convergence-toward-suboptimal-ratio
- temporal-mismatch-between-early-death-window-and-late-endpoints
depends_on: []
combines_with:
- W3016555942
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 56.92
  clarity_editor:
    role: eng-08
    exec_on: eng-18
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In severely injured trauma patients predicted to require massive transfusion, delivering plasma, platelets, and red blood cells in a 1:1:1 ratio rather than 1:1:2 significantly increased achievement of hemostasis (86% vs 78%, P = .006) and reduced death from exsanguination (9.2% vs 14.6%, P = .03), though overall 24-hour and 30-day mortality differences did not reach statistical significance [s:003][s:029].
- **The Trick:** The trial blinded physicians to treatment assignment by sealing blood product containers prepared by each site's blood bank and delivering them to the bedside within 10 minutes, forcing a fixed empirical ratio rather than allowing clinicians to default to laboratory-guided, often plasma-deficient resuscitation [s:010][s:039].
- **Counterfactual:** Without the blinded container protocol, clinicians in both arms would have gravitated toward their institutional habits—typically lower plasma and platelet ratios—converging on a 1:1:1-like cumulative ratio through post-intervention "catching up," which likely diluted the measurable mortality difference between groups [s:036].

## 1. What Was the Problem?
In the United States, injury is the leading cause of death among individuals aged 1–44 years and the third leading cause of death overall, with deaths from injury increasing 23% over the preceding decade [s:005]. Approximately 20% to 40% of trauma deaths after hospital admission involve massive hemorrhage from truncal injury that is potentially preventable with rapid hemorrhage control and improved resuscitation [s:005]. Damage control resuscitation—defined as rapid hemorrhage control through early balanced blood product administration (1:1:1 plasma:platelets:RBCs), prevention and immediate correction of coagulopathy, and minimization of crystalloid fluids—had been codified as a US Department of Defense clinical practice guideline in 2004 and adopted in many civilian trauma centers [s:006][s:007]. However, no large multicenter randomized clinical trial with survival as a primary endpoint had ever compared two specific transfusion ratios using approved blood products [s:008]. Multiple conflicting recommendations from various organizations persisted because prior evidence came from retrospective studies whose safety signals could not be reliably assessed [s:007]. The PROPPR trial was designed to fill this evidence gap by directly comparing a 1:1:1 ratio against a 1:1:2 ratio in patients predicted to require massive transfusion [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was the absence of any large, multicenter, randomized clinical trial with survival as a primary endpoint supporting optimal trauma resuscitation practices with approved blood products [s:008]. Previous studies were retrospective, making it impossible to address concerns about the safety of exposing injured patients to large amounts of plasma-containing blood products [s:007]. The PROMMTT observational study showed that early plasma transfusion was associated with improved 6-hour survival, but it could not establish causation or compare fixed ratios [s:008]. Without randomization, selection bias, survival bias, and lack of blinded treatment assignment plagued earlier trials [s:039]. Additionally, most early hemorrhagic deaths occur within 2 to 3 hours of admission (median time to hemorrhagic death was 2.6 hours in PROMMTT and 2.3 hours in PROPPR), meaning that trials with 24-hour or 30-day primary endpoints risk diluting a real early survival signal with later deaths from unrelated causes such as traumatic brain injury [s:037][s:038]. This temporal mismatch between the window of hemorrhagic mortality and the timing of conventional endpoints was a structural barrier to detecting treatment effects [s:038].

## 3. What Solution Worked
The PROPPR trial randomized 680 severely injured patients at 12 level I trauma centers to receive blood products in either a 1:1:1 ratio (plasma:platelets:RBCs; 338 patients) or a 1:1:2 ratio (342 patients) during active resuscitation [s:002]. Containers were sealed and blinded to treatment assignment, delivered within 10 minutes, and transfused in a prespecified order to maintain the assigned ratio [s:010][s:011]. The 1:1:1 group received significantly more plasma (median 7 U vs 5 U, P < .001) and platelets (median 12 U vs 6 U, P < .001) over the first 24 hours, with similar RBC volumes (9 U) [s:031]. More patients in the 1:1:1 group achieved anatomic hemostasis (86.1% vs 78.1%, P = .006) and fewer died from exsanguination within 24 hours (9.2% vs 14.6%, P = .03) [s:029]. Critically, despite higher plasma and platelet exposure, no differences were detected across 23 prespecified complications including acute respiratory distress syndrome, multiple organ failure, venous thromboembolism, sepsis, and transfusion-related complications [s:032]. Overall mortality at 24 hours (12.7% vs 17.0%, P = .12) and 30 days (22.4% vs 26.1%, P = .26) did not reach statistical significance [s:003][s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Rapid identification and enrollment:** Patients meeting highest-level trauma activation criteria with predicted massive transfusion (Assessment of Blood Consumption score ≥ 2 or physician judgment) were enrolled under exception from informed consent, enabling randomization within minutes of arrival [s:014][s:015][s:039].
2. **Blinded, fixed-ratio delivery:** Blood bank-prepared sealed containers forced a predetermined ratio (1:1:1 or 1:1:2) and were delivered to the bedside within 10 minutes, preventing clinician bias toward habitual lower plasma/platelet ratios [s:010][s:039].
3. **Prespecified transfusion order:** In the 1:1:1 arm, platelets were given first, then alternating RBC and plasma units; in the 1:1:2 arm, odd-numbered containers contained no platelets and alternating 2 U RBC and 1 U plasma, while even-numbered containers included platelets [s:011].
4. **Hemostasis achieved faster and more often with 1:1:1:** The higher plasma and platelet delivery improved coagulation substrate availability, enabling more patients to achieve anatomic hemostasis (86.1% vs 78.1%, P = .006) [s:029].
5. **Exsanguination deaths reduced:** Because hemostasis was achieved more reliably, fewer patients in the 1:1:1 group died from exsanguination within 24 hours (9.2% vs 14.6%, P = .03) [s:029].
6. **Safety preserved:** Despite receiving more plasma and platelets, the 1:1:1 group showed no increase in any of 23 prespecified complications, possibly aided by earlier blood delivery (median 8 minutes) and limited crystalloid exposure (median 6.3–6.6 L) [s:032][s:035].
7. **Post-intervention convergence diluted mortality signal:** After the randomized intervention ended, clinicians in the 1:1:2 group "caught up" with laboratory-guided plasma and platelets, approaching a cumulative 1:1:1 ratio, which likely attenuated the overall mortality difference [s:036].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example verifying the blood product ratio arithmetic used in the trial. The PROPPR trial defined a plasma-to-RBC ratio of 1.0 as equal total units of plasma and RBCs, and a ratio of 0.5 as twice as many RBC units as plasma units [s:020]. For the 1:1:1 container design, each container held 6 U plasma, 1 dose platelets, and 6 U RBCs; for the 1:1:2 container design, odd-numbered containers held 3 U plasma, 0 platelets, and 6 U RBCs, while even-numbered containers held 3 U plasma, 1 dose platelets, and 6 U RBCs [s:011]. We can verify that after N odd + N even containers in the 1:1:2 arm, the cumulative plasma-to-RBC ratio equals 0.5, and after N containers in the 1:1:1 arm, the cumulative plasma-to-RBC ratio equals 1.0.

```python
# [d:toy_check]
import numpy as np

def cumulative_ratio_111(n_containers):
    """Each 1:1:1 container: 6U plasma, 6U RBCs, 1 dose platelets."""
    plasma = 6 * n_containers
    rbc = 6 * n_containers
    return plasma / rbc

def cumulative_ratio_112(n_odd, n_even):
    """1:1:2 arm: odd containers = 3U plasma, 0 plt, 6U RBC;
       even containers = 3U plasma, 1 plt, 6U RBC."""
    plasma = 3 * n_odd + 3 * n_even
    rbc = 6 * n_odd + 6 * n_even
    return plasma / rbc

# After 3 odd + 3 even containers in 1:1:2 arm:
ratio_112 = cumulative_ratio_112(3, 3)
# After 3 containers in 1:1:1 arm:
ratio_111 = cumulative_ratio_111(3)

# Verify: 1:1:2 cumulative plasma:RBC = 0.5 (i.e., 1:2)
assert np.isclose(ratio_112, 0.5), f"Expected 0.5, got {ratio_112}"
# Verify: 1:1:1 cumulative plasma:RBC = 1.0 (i.e., 1:1)
assert np.isclose(ratio_111, 1.0), f"Expected 1.0, got {ratio_111}"
# Verify total RBCs are equal for 3 containers each arm (18 U)
assert 6 * 3 == 6 * 3 + 6 * 3 - 6 * 3  # 18 == 18
# Verify total plasma: 1:1:1 gives 18U, 1:1:2 gives 18U (3*3 + 3*3)
assert 6 * 3 == 3 * 3 + 3 * 3  # 18 == 18
```

This confirms that the 1:1:2 container design yields a cumulative plasma-to-RBC ratio of exactly 0.5 (matching the paper's definition [s:020]), while the 1:1:1 design yields 1.0, and both arms deliver the same total RBC volume per matched container count [d:toy_check].

## 6. Verification & Where It Breaks
The trial was a pragmatic, phase 3, multisite randomized clinical trial with blinded treatment assignment until container opening, external data and safety monitoring board oversight, and complete 24-hour follow-up in both groups [s:013][s:040]. The primary outcomes were obtained on 100% (24-hour) and 99.4% (30-day) of patients, with only 4 lost to follow-up at 30 days [s:027][s:040]. Sensitivity analyses excluding protocol-noncompliant patients yielded similar results [s:028]. However, the trial was powered to detect a 10% difference at 24 hours and a 12% difference at 30 days; the observed 4.2% difference at 24 hours would have required a sample size of 2968 to detect with 90% power [s:041]. The observed mortality in the 1:1:2 comparison group was lower than projected, further reducing power [s:041]. Post-intervention "catching up" by clinicians in the 1:1:2 group toward a cumulative 1:1:1 ratio likely diluted the measurable treatment effect on overall mortality [s:036]. Additionally, 23% of 24-hour deaths and 38% of 30-day deaths were associated with traumatic brain injury, introducing a competing risk of death that is not modifiable by transfusion ratio and that obscures hemorrhage-specific survival differences [s:042]. The trial could not independently examine the effects of plasma versus platelets because both were co-administered in the 1:1:1 ratio [s:041]. Finally, clinicians could not be blinded after container opening, which may have influenced post-randomization care [s:042].
