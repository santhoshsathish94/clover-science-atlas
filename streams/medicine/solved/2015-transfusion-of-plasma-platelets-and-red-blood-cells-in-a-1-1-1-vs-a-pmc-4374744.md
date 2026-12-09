---
schema_version: '2.1'
id: PMC-4374744
kind: solved_problem
title: 'Transfusion of Plasma, Platelets, and Red Blood Cells in a 1:1:1 vs a 1:1:2
  Ratio and Mortality in Patients With Severe Trauma: The PROPPR Randomized Clinical
  Trial'
year: 2015
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e215a676e754b9df8b6f895d0a45b486cc2d26979f6f929edb3c308b4066ac81
one_sentence_insight: A 1:1:1 ratio of plasma, platelets, and red blood cells significantly
  reduced death from exsanguination within 24 hours compared to 1:1:2, though overall
  mortality was not significantly different.
the_trick: The trial blinded treating physicians to the transfusion ratio by sealing
  blood product containers prepared by each site's blood bank and delivering them
  to the bedside within 10 minutes, breaking the seal only at the moment of randomization.
  This eliminated selection bias and clinician-judgment confounding that plagued prior
  observational studies, allowing a clean causal comparison of fixed ratios.
counterfactual: Without blinding, clinician judgment about which patients needed more
  plasma versus RBCs would have introduced confounding by indication, making it impossible
  to attribute the observed 5.4% absolute reduction in exsanguination death to the
  ratio itself rather than to differential clinical decision-making.
enabling_conditions:
- Sealed opaque blood product containers enabling true blinding of transfusion ratio
  at bedside
- Rapid blood bank activation protocol delivering products within 10 minutes of enrollment
- Pragmatic enrollment under exception from informed consent for patients unable to
  consent due to injury severity
- Twelve level I trauma centers providing sufficient volume to randomize 680 patients
  with 95% power for a prespecified 10% mortality difference at 24 hours
- Use of Assessment of Blood Consumption score or physician judgment as objective
  enrollment criteria
problem_structure:
  objects: Severely injured trauma patients requiring massive transfusion; three blood
    product components (plasma, platelets, packed red blood cells) administered in
    fixed unit ratios per sealed container.
  unknown: The optimal fixed ratio of plasma:platelets:RBCs that minimizes mortality
    and maximizes hemostasis achievement in patients predicted to require massive
    transfusion.
  constraints: Patients are actively hemorrhaging and cannot consent; enrollment must
    occur within minutes of arrival; blood products must be prepared and delivered
    under 10 minutes; ratio assignment must be blinded to treating clinicians; post-randomization
    clinical care is unblinded and heterogeneous.
  objective: Minimize all-cause mortality at 24 hours and 30 days while maximizing
    rate of achieving anatomic hemostasis and minimizing death from exsanguination,
    without increasing transfusion-related complications.
  regime: Multicenter pragmatic randomized trial regime with 680 patients across 12
    level I trauma centers; powered for a prespecified 10% absolute mortality difference
    at 24 hours but underpowered for the observed 4.2% effect size.
  invariants: Total blood product volume is titrated to clinical need; both arms receive
    the same components (plasma, platelets, RBCs) but in different proportions; post-intervention
    resuscitation is unblinded and guided by laboratory values in both groups.
failed_attempts:
- approach: Retrospective and observational studies of damage control resuscitation
    ratios
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Observational studies could not establish causation because clinician
    judgment about which patients received higher plasma ratios was confounded by
    injury severity, survivorship bias, and inability to blind treatment assignment,
    making it impossible to separate the effect of the ratio from the effect of clinical
    decision-making.
  span: s:007
- approach: PROMMTT observational study of early plasma transfusion
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The PROMMTT study showed that early plasma transfusion was associated
    with improved 6-hour survival, but as an observational study it could not establish
    causation or compare fixed ratios, leaving the optimal transfusion strategy unresolved.
  span: s:008
- approach: Small randomized trials with unblinded assignment and delayed enrollment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Existing randomized trials were limited by small sample sizes, lack
    of blinded assignment, enrollment only after bleeding had already slowed, and
    absence of survival as a primary endpoint, preventing them from resolving the
    question of optimal ratio in actively hemorrhaging patients.
  span: s:039
- approach: Concerns about safety of large-volume plasma-containing products
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Concerns that large amounts of plasma-containing products would increase
    inflammatory-mediated complications such as ARDS, multiple organ failure, venous
    thromboembolism, and sepsis could not be resolved through retrospective studies
    alone, requiring a properly powered prospective trial with prespecified safety
    endpoints.
  span: s:007
operator_interface:
  requires:
  - A population identifiable by a rapid, pre-treatment eligibility criterion (e.g.,
    a screening score or clinician judgment threshold) enabling enrollment before
    outcome-determining confounders are fully manifest
  - A sealed, blinded delivery mechanism that prevents treating agents from inferring
    arm assignment before randomization is locked
  - A primary endpoint with sufficient event rate and follow-up completeness to power
    the comparison at the observed effect size
  produces:
  - A blinded, randomized comparison of two fixed-ratio multi-component interventions
    with causal attribution of differential outcomes to the ratio parameter
  - Quantified absolute risk reduction and NNT for the primary composite or component-specific
    endpoint
  conflicts_with:
  - When post-randomization rescue or catch-up protocols in the control arm converge
    toward the intervention arm, diluting the between-arm contrast below detectable
    thresholds
  - When competing causes of death or morbidity are highly prevalent and heterogeneous,
    masking the specific mechanism under test
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: blinded_ratio_randomization_with_sealed_delivery
  abstract_form: 'A randomized controlled comparison of two fixed multi-component
    intervention ratios, enforced by sealed delivery containers that prevent treatment-agent
    inference, isolating the causal effect of the ratio parameter on a primary outcome
    in a population identified by rapid pre-treatment eligibility screening.

    '
  before_state: 'A population of subjects meeting a rapid eligibility threshold, with
    a multi-component intervention whose optimal component ratio is unknown; prior
    evidence is limited to unblinded observational studies subject to selection and
    survivorship bias, and existing trials are underpowered or lack blinded assignment.

    '
  obstacle: 'The causal effect of the intervention ratio cannot be identified from
    observational data because treatment assignment is confounded by clinician judgment,
    timing bias, and survivorship; unblinded randomized designs remain vulnerable
    to differential co-intervention and post-assignment behavioral adjustment.

    '
  transformation: '(1) Define a rapid pre-treatment eligibility criterion to enroll
    subjects before outcome-determining confounders fully manifest. (2) Prepare sealed,
    opaque intervention containers encoding the assigned ratio, delivered within a
    fixed short time window. (3) Randomize subjects to one of two ratio arms; break
    the seal only at the moment of randomization, preventing treatment-agent inference.
    (4) Compare a prespecified primary outcome between arms with intention-to-treat
    analysis.

    '
  invariant_exploited: 'The sealed-container blinding invariant: the treatment ratio
    is physically encoded and opaque until randomization, ensuring that no post-assignment
    behavioral adjustment by treating agents can differentially contaminate the two
    arms before the intervention window closes.

    '
  cost_paid: '(1) The ratio components are co-administered and cannot be individually
    deconvolved (e.g., plasma vs. platelet contribution). (2) Post-intervention rescue
    protocols in the control arm may converge toward the intervention arm, diluting
    the detectable effect at later time points. (3) Rapid enrollment under exception
    from informed consent may include subjects with competing fatal comorbidities,
    adding noise to the primary endpoint.

    '
  preconditions:
  - A rapid, validated eligibility criterion exists that identifies the target population
    before the intervention window closes
  - The intervention components can be physically sealed in opaque containers with
    a standardized delivery protocol
  - The primary endpoint has sufficient event rate and follow-up completeness to power
    the comparison at the expected effect size
  - Post-intervention rescue or catch-up protocols do not fully converge the control
    arm toward the intervention arm within the observation window
  failure_modes:
  - Post-randomization rescue or catch-up in the control arm converges toward the
    intervention arm, attenuating the between-arm contrast below the detection threshold
    at later endpoints
  - Competing causes of death or morbidity are highly prevalent and heterogeneous,
    masking the specific mechanism under test and diluting the primary endpoint signal
  - The sealed delivery mechanism fails (e.g., containers are opened before randomization
    or delivery is delayed), breaking the blinding invariant and reintroducing selection
    bias
  - The intervention ratio components cannot be individually deconvolved, leaving
    component-specific effects unresolvable
sources:
- id: PMC-4374744
  title: 'Transfusion of Plasma, Platelets, and Red Blood Cells in a 1:1:1 vs a 1:1:2
    Ratio and Mortality in Patients With Severe Trauma: The PROPPR Randomized Clinical
    Trial'
  url: https://doi.org/10.1001/jama.2015.12
solves:
- P-transfusion-of-plasma-platelets-and-red-blood-cells-in-a
uses:
- randomized-controlled-parallel-arm-assignment
breaks_obstacle:
- observational-confounding-of-treatment-ratio
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3bdf69e34c4b
  domain_engineer:
    role: eng-14
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 60.28
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In severely injured patients predicted to require massive transfusion, early administration of plasma, platelets, and red blood cells in a 1:1:1 ratio compared with a 1:1:2 ratio did not significantly reduce overall mortality at 24 hours or 30 days, but it did significantly increase the rate of achieving hemostasis and decreased death from exsanguination within the first 24 hours [s:003][s:004].
- **The Trick:** The trial blinded treating physicians to the transfusion ratio by sealing blood product containers prepared by each site's blood bank, delivering them to the bedside within 10 minutes, and breaking the seal only at the moment of randomization, thereby eliminating selection bias that plagued prior observational studies [s:010][s:039].
- **Counterfactual:** Had the trial not blinded assignment or had it enrolled patients only after bleeding slowed, the observed 5.4% absolute reduction in exsanguination death (9.2% vs 14.6%, P = .03) would likely have been confounded by clinician judgment and timing bias, obscuring the true hemostatic benefit of the higher plasma-to-platelet ratio [s:010][s:029][s:039].

## 1. What Was the Problem?
Injury is the leading cause of death among individuals between ages 1 and 44 in the United States, and approximately 20% to 40% of trauma deaths after hospital admission involve massive hemorrhage from truncal injury that is potentially preventable with rapid hemorrhage control and improved resuscitation [s:005]. Damage control resuscitation — rapid hemorrhage control via balanced blood product ratios, immediate correction of coagulopathy, and minimization of crystalloid fluids — had been codified as a US Department of Defense guideline since 2004 and was widely adopted in civilian trauma centers [s:006][s:007]. However, no large multicenter randomized clinical trial with survival as a primary endpoint had ever compared specific blood product ratios to determine the optimal transfusion strategy for severely injured patients [s:008]. Multiple conflicting recommendations existed across organizations, and concerns about safety of large-volume plasma-containing products could not be resolved through retrospective studies alone [s:007][s:008]. The PROPPR trial was designed to fill this evidence gap by directly comparing a 1:1:1 ratio (plasma:platelets:RBCs) against a 1:1:2 ratio in patients predicted to require massive transfusion [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to PROPPR, evidence for damage control resuscitation ratios came almost entirely from retrospective or observational studies, which suffer from selection bias, survivorship bias, and inability to blind treatment assignment [s:007][s:039]. The PROMMTT observational study showed that early plasma transfusion was associated with improved 6-hour survival, but it could not establish causation or compare fixed ratios [s:008]. Existing randomized trials were limited by small sample sizes, lack of blinded assignment, enrollment only after bleeding had already slowed, and absence of survival as a primary endpoint [s:039]. Additionally, concerns about whether exposing patients to large amounts of plasma-containing products would increase inflammatory-mediated complications such as acute respiratory distress syndrome, multiple organ failure, venous thromboembolism, sepsis, and transfusion-related reactions could not be addressed without a properly powered prospective trial [s:007][s:035]. The fundamental bottleneck was the absence of a pragmatic, blinded, adequately powered randomized comparison of transfusion ratios with mortality as the primary outcome in a population of severely bleeding trauma patients [s:008][s:009].

## 3. What Solution Worked
The PROPPR trial randomized 680 severely injured patients across 12 level I trauma centers to receive either a 1:1:1 or 1:1:2 ratio of plasma:platelets:RBCs during active resuscitation [s:002][s:025]. Patients in the 1:1:1 group received containers with 6 U plasma, 1 dose of platelets, and 6 U RBCs, while the 1:1:2 group received alternating containers of 3 U plasma with 6 U RBCs (no platelets) and 3 U plasma with 1 dose of platelets and 6 U RBCs [s:011]. The intervention was blinded by sealed containers delivered within 10 minutes of blood bank activation [s:010]. The 1:1:1 group showed a statistically significant increase in achieving anatomic hemostasis (86.1% vs 78.1%, P = .006) and a significant reduction in death from exsanguination within 24 hours (9.2% vs 14.6%, difference −5.4%, 95% CI −10.4% to −0.5%, P = .03) [s:029]. Although overall mortality differences at 24 hours (12.7% vs 17.0%, P = .12) and 30 days (22.4% vs 26.1%, P = .26) did not reach statistical significance, the safety profile was equivalent: no differences were detected across 23 prespecified complications including acute respiratory distress syndrome, multiple organ failure, venous thromboembolism, sepsis, and transfusion-related complications [s:003][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Rapid blinded enrollment:** Patients meeting severe injury criteria (Assessment of Blood Consumption score ≥2 or physician judgment) were enrolled under exception from informed consent, with blood products prepared and delivered to bedside within 10 minutes of blood bank activation, eliminating delay bias [s:010][s:014][s:015].
2. **Ratio-controlled intervention:** The 1:1:1 group received plasma, platelets, and RBCs in equal unit proportions per container, while the 1:1:2 group received half the plasma-to-RBC ratio with platelets only in alternating containers, maintaining a controlled difference in coagulopathy correction intensity [s:011].
3. **Hemostasis achieved faster and more frequently with 1:1:1:** More patients in the 1:1:1 group achieved anatomic hemostasis (86.1% vs 78.1%, P = .006), with median time to hemostasis of 105 minutes vs 100 minutes (P = .44), indicating that the higher plasma and platelet exposure improved clotting adequacy without substantially delaying mechanical hemostasis [s:029].
4. **Exsanguination death reduced:** Because hemostasis was achieved more reliably, death from exsanguination — the predominant cause of early death — decreased by 5.4 percentage points in the 1:1:1 group (9.2% vs 14.6%, P = .03), with median time to exsanguination death of 106 minutes vs 96 minutes [s:029].
5. **Safety preserved despite higher plasma/platelet volume:** Despite the 1:1:1 group receiving significantly more plasma (median 7 U vs 5 U, P < .001) and platelets (12 U vs 6 U, P < .001) over 24 hours, no increase in ARDS, multiple organ failure, venous thromboembolism, sepsis, or transfusion complications was observed, with overall complication rates of 89% in both groups [s:031][s:032].
6. **Post-intervention catch-up diluted mortality signal:** After the randomized intervention period ended, clinicians in the 1:1:2 group used laboratory-guided resuscitation to "catch up" plasma and platelet ratios toward 1:1:1, which likely attenuated the mortality difference detectable at 24 hours and 30 days [s:036].

## 5. Concrete Walkthrough / Core Equation
Consider the absolute risk reduction in exsanguination death between the two groups as a concrete arithmetic verification [d:toy_check]. The 1:1:1 group had an exsanguination mortality of 9.2% and the 1:1:2 group had 14.6%, yielding an absolute difference of −5.4 percentage points [s:029]. We can verify this subtraction and compute the number needed to treat (NNT) to prevent one exsanguination death [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Exsanguination mortality rates from PROPPR trial (s:029)
exsanguination_1to1 = 9.2   # percent
exsanguination_1to2 = 14.6  # percent

# Verify absolute risk difference
arr = exsanguination_1to2 - exsanguination_1to1
assert np.isclose(arr, 5.4, rtol=1e-10), f"ARR should be 5.4%: got {arr}"

# Verify NNT = 1 / (ARR as proportion)
nnt = 1 / (arr / 100)
assert np.isclose(nnt, 18.518, rtol=1e-3), f"NNT should be ~18.5: got {nnt}"

# Verify 24-hour mortality difference
mortality_24h_1to1 = 12.7
mortality_24h_1to2 = 17.0
diff_24h = mortality_24h_1to2 - mortality_24h_1to1
assert np.isclose(diff_24h, 4.3, rtol=1e-10), f"24h diff should be 4.3%: got {diff_24h}"
```

The NNT of approximately 18.5 means that for every 18 to 19 patients transfused with a 1:1:1 ratio rather than 1:1:2, one additional patient would be saved from exsanguination within the first 24 hours [d:toy_check]. The 24-hour all-cause mortality difference of 4.3 percentage points (17.0% − 12.7%) did not reach statistical significance (P = .12), consistent with the trial's reported difference of −4.2% [s:027].

## 6. Verification & Where It Breaks
The PROPPR trial was verified as a pragmatic, phase 3, multisite randomized clinical trial with 100% follow-up at 24 hours and 99.4% at 30 days, with only 4 patients lost to follow-up at 30 days [s:027][s:040]. Treatment assignment was blinded until container opening, and direct observation was used for blood product delivery data collection [s:040]. The trial had 95% power to detect a prespecified 10% difference at 24 hours and 92% power for a 12% difference at 30 days [s:023][s:041]. However, the observed 24-hour mortality difference of 4.2% would have required a sample size of 2968 to detect with 90% power, meaning the trial was underpowered for the actual observed effect size [s:041]. Key limitations include: (1) the inability to independently examine effects of plasma versus platelets since they were always co-administered in the 1:1:1 ratio; (2) post-intervention "catch-up" in the 1:1:2 group diluting the mortality signal; (3) inability to fully exclude patients with unsurvivable brain injury, with 23% of 24-hour deaths and 38% of 30-day deaths associated with traumatic brain injury; and (4) the competing risks of hemorrhage and TBI death in rapid-enrollment trauma studies [s:036][s:041][s:042]. The trial's conclusion that 1:1:1 is safe and improves hemostasis rests on the significant reduction in exsanguination death and hemostasis achievement, not on overall mortality, which remained underpowered for the observed effect magnitude [s:004][s:034][s:041].
