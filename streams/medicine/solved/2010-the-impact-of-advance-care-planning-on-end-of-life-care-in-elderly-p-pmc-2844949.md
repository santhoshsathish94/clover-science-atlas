---
schema_version: '2.1'
id: PMC-2844949
kind: solved_problem
title: 'The impact of advance care planning on end of life care in elderly patients:
  randomised controlled trial'
year: 2010
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: e39ebdda47191f7cd3f11c1114d4302a6caaea940d185fffb9c4f340544f0e70
one_sentence_insight: Trained non-medical facilitators guiding elderly patients through
  structured advance care planning tripled the rate at which end-of-life wishes were
  known and respected (86% vs 30%) and significantly reduced bereaved family distress.
the_trick: Deploy trained non-medical staff (nurses, allied health workers) as dedicated
  facilitators who conduct patient-centred, values-based discussions over multiple
  sessions with family involvement, bypassing the bottleneck of limited physician
  time. Pair these facilitated conversations with systematic documentation, legal
  surrogate appointment, and concurrent doctor education so that wishes are both articulated
  and clinically actionable.
counterfactual: Without facilitated advance care planning, only 30% of deceased patients'
  end-of-life wishes were known and followed, and bereaved families suffered significantly
  higher rates of post-traumatic stress, depression, and anxiety. Simply completing
  advance directive forms without facilitated discussion failed to improve actual
  care quality or outcomes.
enabling_conditions:
- Availability of trained non-medical facilitators (nurses or allied health workers)
  with time, competence, and confidence to conduct advance care planning discussions
- Organisational commitment and policy support through a structured model (Respecting
  Patient Choices) with correct documentation pathways
- Treating physician collaboration to ensure patients understand their illness, prognosis,
  and realistic treatment options
- Family involvement, which strongly correlated with complete documentation (P<0.001)
  and reinforced surrogate appointment
- Relevant legislation enabling legal surrogate appointment to give documented wishes
  binding clinical authority
problem_structure:
  objects: Elderly inpatients (aged 80+) with limited hospital stay, their end-of-life
    treatment wishes, appointed surrogates, formal advance care documentation, and
    bereaved family members as outcome subjects.
  unknown: The causal effect of facilitated advance care planning on the proportion
    of deceased patients whose end-of-life wishes are known and respected, and on
    secondary outcomes of family stress, anxiety, and depression.
  constraints: Patients must be competent, English-speaking, aged 80+, and expected
    to remain in hospital long enough for multi-session planning; death must occur
    within six months for primary outcome assessment; single-centre setting limits
    generalisability.
  objective: Maximise the proportion of deceased patients whose end-of-life wishes
    are known and clinically followed, while minimising bereaved family psychological
    morbidity (stress, anxiety, depression).
  regime: 'Small-sample early-termination regime: trial stopped after seven months
    due to excess deaths, yielding only 56 deaths (29 intervention, 27 control) from
    309 enrolled patients, limiting statistical power for secondary outcomes.'
  invariants: The relationship between family involvement and documentation completeness;
    the structural requirement that patients lose decision-making capacity before
    death, making pre-emptive planning the only window for wish articulation.
failed_attempts:
- approach: Focus on improving completion rates of formal advance directive documents
    without facilitated discussion
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior focus had been on improving completion rates of formal advance
    directives, but this did not necessarily improve actual medical care or end-of-life
    outcomes because documentation alone did not ensure patients understood their
    situation or that clinicians acted on the recorded wishes.
  span: s:007
- approach: Relying solely on physicians to conduct advance care planning discussions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Relying solely on physicians was limited by doctor time constraints,
    lack of trained staff with competence and confidence to discuss advance care planning,
    and insufficient organisational commitment and policy support to make the process
    systematically available to patients.
  span: s:040
- approach: Simple documentation without facilitated discussion of goals, values,
    and realistic outcomes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Patients often poorly understood medical care including cardiopulmonary
    resuscitation and overestimated their probabilities of survival, making simple
    documentation insufficient without facilitated discussion to align patient expectations
    with clinical reality.
  span: s:041
operator_interface:
  requires:
  - A population with a high probability of losing decision-making capacity before
    the critical decision point
  - Availability of trained non-specialist facilitators with sufficient time to conduct
    structured multi-session dialogues
  - A legal or organisational framework enabling formal documentation and recognition
    of designated surrogates
  - Sufficient engagement window (minimum contact time) between facilitator and target
    population
  produces:
  - A verified, documented record of decision-maker preferences accessible to future
    decision-makers at the critical juncture
  - Measurable reduction in post-decision stress, anxiety, and depression among affected
    stakeholders
  - Quantified increase in concordance between expressed wishes and actual care delivered
  conflicts_with:
  - Populations lacking family or social support networks, where facilitation success
    rates drop significantly
  - Settings where trained facilitators are unavailable or where organisational policy
    does not support the intervention model
  - Populations with very short engagement windows that preclude multi-session structured
    dialogue
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Decompose a single high-stakes decision under uncertainty into a
    structured multi-session dialogue mediated by a dedicated non-specialist facilitator,
    producing a persistent, accessible preference record that decouples the timing
    of preference elicitation from the timing of decision execution.

    '
  before_state: 'A population faces a critical decision point at which a significant
    fraction of members have already lost decision-making capacity; their preferences
    are undocumented, inaccessible, and unknown to the agents who must act on their
    behalf, leading to high rates of discordant outcomes and downstream harm to stakeholders.

    '
  obstacle: 'The agents responsible for executing decisions (specialist practitioners)
    lack the time, training, and confidence to conduct the deep, values-based dialogues
    needed to elicit genuine preferences; meanwhile, the target population lacks the
    framework and support to articulate and formally record their own wishes, creating
    a persistent information gap between preference-holders and decision-executors.

    '
  transformation: 'Introduce a dedicated facilitation layer staffed by trained non-specialist
    agents who conduct structured, multi-session, patient-centred dialogues (covering
    goals, values, surrogate designation, and documentation) in collaboration with
    specialist practitioners; systematically file resulting preference records so
    they are retrievable at the critical decision point; and leverage legal frameworks
    to enable formal surrogate appointment.

    '
  invariant_exploited: 'Temporal decoupling of preference elicitation from decision
    execution: by moving the information-gathering step earlier in time and persisting
    it as an accessible record, the operator converts a problem of real-time communication
    under capacity loss into a problem of asynchronous information retrieval, which
    is structurally solvable.

    '
  cost_paid: 'Requires dedicated trained personnel (non-specialist facilitators) with
    sufficient time per engagement (median ~60 minutes over 1–3 sessions); requires
    organisational infrastructure for systematic documentation and retrieval; requires
    a legal or policy framework enabling surrogate recognition; excludes populations
    that cannot engage for the minimum required duration.

    '
  preconditions:
  - Target population must be reachable and competent to participate in structured
    dialogue before the critical decision point
  - Trained facilitators must be available with sufficient time allocation per patient
  - An organisational or legal mechanism must exist to formally record and recognise
    preference documentation and surrogate appointments
  - Engagement window must be long enough to accommodate at least one structured multi-session
    dialogue
  failure_modes:
  - Patients without family or social support networks show significantly lower documentation
    success, reducing downstream concordance
  - If facilitator availability or training quality is insufficient, the structured
    dialogue component degrades to ad-hoc conversation and loses its systematic advantage
  - The operator improves concordance between wishes and care but does not guarantee
    that expressed wishes are clinically appropriate or that outcomes improve in absolute
    terms
  - Single-site or homogeneous-population validation may not generalise to settings
    with different cultural, legal, or organisational contexts
sources:
- id: PMC-2844949
  title: 'The impact of advance care planning on end of life care in elderly patients:
    randomised controlled trial'
  url: https://doi.org/10.1136/bmj.c1345
solves:
- P-the-impact-of-advance-care-planning-on-end-of-life-care-
uses:
- facilitated-structured-dialogue
- surrogate-decision-delegation
breaks_obstacle:
- practitioner-time-scarcity
- undocumented-preference-information-loss
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6b03bf00a24a
  domain_engineer:
    role: eng-14
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 60.36
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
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
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Facilitated advance care planning by trained non-medical staff dramatically improves whether end-of-life wishes are known and respected (86% vs 30%, P<0.001) and reduces stress, anxiety, and depression in surviving relatives [s:003][s:004].
- **The Trick:** Deploy trained non-medical facilitators (nurses, allied health workers) using a coordinated, patient-centred model (Respecting Patient Choices) that systematically guides elderly inpatients through reflection on goals, values, surrogate appointment, and documentation—overcoming the barrier of limited doctor time [s:007][s:012][s:040].
- **Counterfactual:** Without facilitated advance care planning, only 30% of deceased patients' end-of-life wishes were known and followed, and bereaved families suffered significantly higher rates of post-traumatic stress, depression, and anxiety [s:003][s:027].

## 1. What Was the Problem?
Elderly patients frequently lose decision-making capacity before death, and their treatment wishes remain unknown, resulting in care that patients would not have chosen [s:005]. Patients aged 80+ account for 51% of hospital deaths at the study site, yet baseline data showed only 15% of such patients had their end-of-life wishes known and respected [s:009][s:017]. Advance care planning—helping patients reflect on goals, values, treatment preferences, and appoint surrogates—had been promoted since the 1990s, but no randomised controlled trial had demonstrated whether it actually improves end-of-life care outcomes [s:005][s:008]. The challenge was especially acute for elderly patients who were acutely unwell with short hospital stays [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior focus had been on improving completion rates of formal advance directives, but this did not necessarily improve actual medical care or end-of-life outcomes [s:007]. Key barriers included the availability of trained staff with time, competence, and confidence to discuss advance care planning; organisational commitment and policy support; and ensuring doctors understood and supported the process [s:006]. Relying solely on physicians to conduct these discussions was limited by doctor time constraints [s:040]. Additionally, patients often poorly understood medical care including cardiopulmonary resuscitation and overestimated their probabilities of survival, making simple documentation insufficient without facilitated discussion [s:041].

## 3. What Solution Worked
The Respecting Patient Choices model used trained non-medical facilitators (nurses or allied health workers) in collaboration with treating doctors to assist patients and families through structured advance care planning discussions [s:012]. The intervention had five key elements: trained facilitators, patient-centred discussions, family involvement, correctly filed documentation, and systematic education of doctors [s:039]. Discussions lasted a median of 60 minutes over one to three meetings, with families present in 72% of discussions [s:026]. Of 125 intervention patients who received advance care planning, 108 (86%) expressed wishes or appointed a surrogate [s:003][s:022]. The programme utilised relevant legislation to enable legal surrogate appointment and ensured systematic documentation [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Trained non-medical facilitators** conducted advance care planning, overcoming the barrier of limited doctor time and making the process more available to patients [s:040].
2. **Patient-centred discussions** focused on goals of care, values, and beliefs rather than specific treatments, helping patients understand their medical situation and realistic outcomes [s:040][s:041].
3. **Family involvement** in 72% of discussions strongly correlated with complete documentation (P<0.001), as families reinforced understanding and supported surrogate appointment [s:026][s:042].
4. **Systematic documentation** ensured wishes were correctly filed in medical records, making them accessible to treating physicians at end of life [s:012][s:039].
5. **Doctor collaboration** ensured patients understood their illness, treatment options, and prognosis, bridging the gap between patient wishes and clinical reality [s:012].
6. **Surrogate appointment** tripled (18→56 of 154 patients, P<0.001), increasing concordance between patient wishes and surrogate knowledge [s:026][s:042].
7. **Result:** End-of-life wishes known and respected in 86% of intervention deaths vs 30% of control deaths (P<0.001), with families showing significantly less stress (5 vs 15, P<0.001), anxiety (0 vs 3, P=0.02), and depression (0 vs 5, P=0.002) [s:003][s:027].

## 5. Concrete Walkthrough / Core Equation
Consider a toy cohort of 56 deceased patients (29 intervention, 27 control) matching the trial's actual death cohort [d:toy_check]. The primary outcome is the proportion of patients whose end-of-life wishes were known and respected. In the intervention group, 25/29 (86.2%) had wishes known and followed; in the control group, 8/27 (29.6%) had wishes known and followed [s:027]. The absolute risk reduction is 86.2% − 29.6% = 56.6 percentage points. The number needed to treat (NNT) is 1 / 0.566 ≈ 1.77, meaning approximately 2 patients need facilitated advance care planning for one additional patient to have their wishes respected at end of life [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Actual trial data: 29 intervention deaths, 27 control deaths
intervention_deaths = 29
control_deaths = 27

# Wishes known and respected
intervention_respected = 25
control_respected = 8

# Proportions
p_intervention = intervention_respected / intervention_deaths
p_control = control_respected / control_deaths

# Absolute risk reduction
arr = p_intervention - p_control

# Number needed to treat
nnt = 1 / arr

# Verify exact proportions match paper
assert abs(p_intervention - 25/29) < 1e-10, "Intervention proportion mismatch"
assert abs(p_control - 8/27) < 1e-10, "Control proportion mismatch"
assert abs(arr - (25/29 - 8/27)) < 1e-10, "ARR calculation mismatch"
assert nnt > 1.7 and nnt < 1.8, f"NNT should be ~1.77, got {nnt}"
```

## 6. Verification & Where It Breaks
The trial was a single-centre study at a university hospital in Melbourne, Australia, limiting generalisability [s:001]. Only patients aged 80+, competent, English-speaking, and expected to be in hospital long enough for advance care planning were enrolled, with 309 of 871 screened patients enrolled [s:009][s:010][s:018]. The study was stopped early after seven months due to higher-than-expected death rates, though no data were analysed before the study ended [s:017]. The primary outcome required death within six months, so results apply only to deceased patients (56 of 309) [s:003][s:027]. The intervention was delivered by trained facilitators using a specific model (Respecting Patient Choices); replication depends on having similar trained staff availability [s:012][s:039]. Family presence strongly predicted documentation success, so patients without family may benefit less [s:026][s:042]. The study measured wishes known and respected, not whether wishes were clinically appropriate or whether patients survived with better outcomes [s:015].
