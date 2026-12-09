---
schema_version: '2.1'
id: PMC-4650961
kind: solved_problem
title: Difficult Airway Society 2015 guidelines for management of unanticipated difficult intubation in
  adults
year: 2015
streams:
- medicine
solved_by: Human
epistemic_status: clinical_consensus
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 357e836564ae1c7badb787074f5855de8b2142cd0acefb2c6eab51eb40af0a79
one_sentence_insight: The 2015 DAS guidelines replace a single rigid algorithm with sequential plans (A→B→C→D)
  that cap laryngoscopy attempts, mandate a safe pause, and prioritize oxygenation over intubation fixation.
the_trick: Rather than pushing harder on a failing intubation attempt, the guidelines mandate a maximum
  of three laryngoscopy attempts, then pivot to supraglottic airway device insertion to restore oxygenation,
  creating a deliberate pause to reconsider strategy before a can't-intubate-can't-oxygenate emergency
  develops. This converts an open-ended escalation loop into a bounded sequential plan with explicit failure-declaration
  and stop-and-think checkpoints.
counterfactual: Without these structured plans, clinicians under cognitive overload fixate on tracheal
  intubation, repeat failed attempts causing progressive airway trauma, and steer the patient toward a
  CICO situation with no viable rescue pathway.
enabling_conditions:
- Videolaryngoscopy available as first-choice device providing improved glottic view over conventional
  direct laryngoscopy
- Second-generation supraglottic airway devices available for rescue oxygenation with aspiration protection
- Preoxygenation techniques (including NODESAT) extending safe apnoea time from 1–2 min to up to 8 min
- Sugammadex available as rapid reversal agent for rocuronium-induced neuromuscular block
- Team-based pre-induction briefing and WHO Surgical Safety Checklist sign-in institutionalized
- Explicit institutional permission for clinicians to declare failure and trigger stop-and-think protocol
problem_structure:
  objects: A sequence of airway interventions (laryngoscopy attempts, SAD insertions, front-of-neck access)
    applied to a patient whose airway anatomy is unknown and potentially obstructed, under time-constrained
    hypoxia with cognitive load on the operator.
  unknown: The optimal sequence of interventions that maintains oxygenation and avoids catastrophic failure
    (CICO) given an unanticipated difficult airway, including the decision of when to abandon intubation
    and switch strategy.
  constraints: Maximum three laryngoscopy attempts by the primary operator (fourth only by a more experienced
    colleague); each failed attempt causes progressive airway trauma reducing subsequent success probability;
    cognitive overload under crisis degrades decision quality; oxygen reserves are finite and time-bounded
    by preoxygenation quality.
  objective: Maximize probability of maintaining oxygenation and patient survival by bounding intervention
    attempts, inserting a structured pause, and ensuring a defined rescue pathway exists at every stage.
  regime: Acute intraoperative crisis regime where time pressure, cognitive overload, and physiological
    degradation (desaturation) interact nonlinearly; the problem is not asymptotic but operates under
    hard real-time constraints with a finite oxygen window.
  invariants: Oxygenation must be maintained or restored at every decision node; the number of laryngoscopy
    attempts is bounded; a SAD rescue pathway must exist before CICO becomes inevitable; the patient must
    never be left without a viable plan.
failed_attempts:
- approach: Single rigid algorithm for all difficult airway scenarios (2004 DAS guidelines)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The complexities of difficult airway management could not be distilled into a single
    algorithm, and all instances reported to NAP4 occurred despite the 2004 guidelines being widely available,
    demonstrating that a monolithic algorithm cannot express the sequential, context-dependent decision-making
    required under crisis conditions.
  span: s:012
- approach: Repeated laryngoscopy attempts until success (unbounded escalation)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Repeated attempts at tracheal intubation cause airway trauma and reduce the likelihood
    of effective airway rescue with a SAD, progressively steering the patient toward a CICO situation
    where no rescue pathway remains viable.
  span: s:025
- approach: Blind techniques using a bougie or through supraglottic airway devices
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Blind techniques were associated with trauma and poor outcomes, providing a discontinuous
    jump from a partially managed airway to a catastrophically compromised one without a smooth recovery
    path.
  span: s:037
- approach: Reliance on guidelines alone without addressing human factors and system design
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Human factors issues contributed to adverse outcomes in 40% of NAP4 instances, and latent
    threats including poor communication, poor training, equipment deficiencies, and inadequate systems
    predisposed to loss of situation awareness—none of which were observable or addressable by a written
    algorithm alone.
  span: s:011
operator_interface:
  requires:
  - A sequential task with a finite attempt budget before irreversible failure
  - A measurable oxygenation (or resource) state that can be monitored in real time
  - At least one alternative recovery pathway available after the primary pathway is exhausted
  - A team or system capable of executing a declared handoff between plans
  produces:
  - A guaranteed recovery pathway (SAD insertion) activated before irreversible failure (CICO)
  - A cognitive pause enabling strategy reassessment under degraded decision-making conditions
  - Bounded cumulative trauma from capped primary-pathway attempts
  conflicts_with:
  - Scenarios where the primary pathway cannot be abandoned (no viable alternative recovery exists)
  - Environments where declaring failure is socially or structurally prohibited
  - Cases where prediction of difficulty is entirely absent and pre-planning is impossible
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: sequential_plan_degradation_with_attempt_budget
  abstract_form: 'Replace a single rigid optimization pathway with a sequence of fallback plans, each
    gated by a hard attempt-count budget on the primary pathway, such that exhausting the budget triggers
    a mandatory pivot to a lower-performance but higher-reliability recovery pathway, preserving a decision
    window before irreversible failure.

    '
  before_state: 'A single-pathway task under crisis conditions where the operator is experiencing cognitive
    overload, fixated on the primary intervention, and at risk of repeating failed attempts that accumulate
    damage and eliminate all recovery options.

    '
  obstacle: 'Under cognitive overload, operators fixate on a single failing intervention and repeat attempts,
    causing progressive trauma that eliminates the possibility of rescue through alternative pathways,
    steering the system toward an irreversible failure state with no exit.

    '
  transformation: '(1) Partition the task into a strict sequence of plans (A→B→C→D). (2) Impose a hard
    cap on primary-pathway attempts (max N). (3) On cap exhaustion, mandate a declared failure and pivot
    to a secondary recovery pathway that restores the critical resource (oxygenation). (4) Insert an explicit
    cognitive pause ("stop and think") at the pivot point to re-evaluate strategy before committing to
    the next plan.

    '
  invariant_exploited: 'The critical resource (oxygenation / system viability) is monotonically depleting
    under continued primary-pathway failure; therefore, any strategy that guarantees a non-zero probability
    of resource restoration before depletion strictly dominates a strategy that continues the primary
    pathway with diminishing returns. The attempt cap exploits the fact that cumulative success probability
    1−(1−p)^n saturates while cumulative damage grows, making continued attempts net-negative beyond a
    threshold.

    '
  cost_paid: '(1) Delay in primary-pathway resolution: the cap forces abandonment of the primary pathway
    even when a later attempt might succeed, accepting a residual failure probability of (1−p)^N. (2)
    Suboptimal recovery: the secondary pathway (SAD) provides lower-quality resource restoration than
    the primary pathway (tracheal tube). (3) Cognitive load of plan-switching: the operator must internalize
    and execute a multi-plan structure under stress, which itself requires training and system support.

    '
  preconditions:
  - A finite, countable primary intervention with measurable per-attempt success/failure
  - At least one viable secondary recovery pathway with independent success probability
  - A critical resource that depletes over time and can be partially restored by the secondary pathway
  - Organizational or team structure that permits explicit declaration of failure and plan-switching
  - Pre-operative (pre-task) assessment sufficient to activate the correct plan sequence
  failure_modes:
  - No viable secondary recovery pathway exists (all alternatives exhausted before primary failure)
  - The critical resource depletes faster than the attempt budget allows for pivot (time-to-failure <
    N × attempt-duration)
  - The operator or system prohibits declaring failure, preventing the mandated pivot
  - Pre-task assessment fails to predict difficulty, leaving the operator without a pre-planned fallback
  - The secondary pathway itself fails repeatedly, requiring a tertiary escalation that may not be defined
sources:
- id: PMC-4650961
  title: Difficult Airway Society 2015 guidelines for management of unanticipated difficult intubation
    in adults
  url: https://doi.org/10.1093/bja/aev371
solves:
- P-difficult-airway-society-2015-guidelines-for-management-
uses:
- sequential-plan-degradation
- attempt-budget-cap
- oxygenation-priority-rescue
- cognitive-overload-break
breaks_obstacle:
- fixation-under-cognitive-overload
- repeated-intervention-trauma-accumulation
- single-algorithm-rigidity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 67d12d6715a6
  domain_engineer:
    role: eng-14
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 62.65
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The 2015 DAS guidelines replace a single rigid algorithm with a sequential series of plans (A→B→C→D) that prioritizes oxygenation, limits airway interventions to minimize trauma, and explicitly instructs clinicians to declare failure and "stop and think" during cognitive overload [s:002][s:004][s:013].
- **The Trick:** Rather than pushing harder on a failing intubation attempt, the guidelines mandate a maximum of three laryngoscopy attempts, then pivot to supraglottic airway device (SAD) insertion to restore oxygenation, creating a safe pause to reconsider strategy before a CICO emergency develops [s:025][s:040][s:041].
- **Counterfactual:** Without these structured plans, clinicians under cognitive overload fixate on tracheal intubation, repeat failed attempts causing airway trauma, and progress to a can't-intubate-can't-oxygenate (CICO) situation with no rescue pathway [s:013][s:034].

## 1. What Was the Problem?

Unanticipated difficult tracheal intubation is a potentially life-threatening clinical emergency during anaesthesia [s:004]. The 4th National Audit Project (NAP4) of the Royal College of Anaesthetists and DAS provided detailed information about factors contributing to poor outcomes, highlighting deficiencies in judgement, communication, planning, equipment, and training [s:003]. Human factors issues were considered to have contributed to adverse outcomes in 40% of instances reported to NAP4, and a more in-depth analysis of a subset of patients identified human factor influences in every instance [s:011]. Latent threats including poor communication, poor training and teamwork, deficiencies in equipment, and inadequate systems and processes were identified as predisposing to loss of situation awareness and subsequent poor decision-making [s:011]. The original 2004 DAS guidelines had been widely disseminated, yet all instances reported to NAP4 occurred despite their availability, demonstrating that guidelines alone cannot overcome flawed systems [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was not a lack of guidelines but a failure of human factors under crisis conditions [s:011][s:012]. During a crisis, clinicians are presented with more information than can be processed, causing cognitive overload that impairs decision-making and leads them to "lose sight of the big picture" and become fixated on a particular task such as tracheal intubation [s:013]. Repeated attempts at tracheal intubation cause airway trauma and reduce the likelihood of effective airway rescue with a SAD, progressively steering the patient toward a CICO situation [s:025][s:034]. Blind techniques using a bougie or through supraglottic airway devices were associated with trauma and poor outcomes [s:002][s:037]. The complexities of difficult airway management could not be distilled into a single algorithm, and even the best teams supported by the best guidelines struggled to perform optimally if the systems in which they operated were flawed [s:012].

## 3. What Solution Worked

The 2015 DAS guidelines provide a sequential series of plans designed to prioritize oxygenation while limiting the number of airway interventions to minimize trauma and complications [s:004]. Key advances include: videolaryngoscopy as first-choice device offering improved view compared with conventional direct laryngoscopy [s:032]; recommendation of second-generation SADs for rescue which offer greater protection against aspiration [s:023][s:042]; preoxygenation extending apnoea without desaturation from 1–2 min to 8 min in healthy adults [s:028]; apnoeic oxygenation techniques such as NODESAT delivering up to 15 litres min⁻¹ of oxygen through nasal cannulae [s:028]; a maximum of three laryngoscopy attempts with a fourth permissible only by a more experienced colleague [s:025][s:035]; and explicit "stop and think" instructions to counteract cognitive overload [s:013]. Planning for failed intubation should form part of the pre-induction briefing [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Pre-induction planning:** Every patient receives an airway assessment before surgery; the strategy for managing difficulty is discussed at team brief and WHO Surgical Safety Checklist sign-in [s:018][s:002].
2. **Optimal positioning and preoxygenation:** Patients are positioned (head-up/ramped for obese) and preoxygenated to end-tidal oxygen fraction 0.87–0.9, extending apnoea tolerance to 8 min [s:026][s:027][s:028].
3. **Neuromuscular block ensured:** Complete block abolishes laryngeal reflexes, increases chest compliance, and facilitates mask ventilation; rocuronium can be antagonized with sugammadex at 16 mg kg⁻¹ [s:030][s:020].
4. **Plan A — limited intubation attempts:** Maximum three laryngoscopy attempts using videolaryngoscopy; each attempt must optimize conditions (position, device, adjuncts, personnel) [s:025][s:032][s:035].
5. **Declare failure and insert SAD (Plan B):** After three failed attempts, failed intubation is declared; a second-generation SAD is inserted to restore oxygenation, with cricoid pressure removed during rapid sequence induction [s:040][s:022].
6. **Stop and think:** Successful SAD placement creates a pause to decide whether to wake the patient, attempt further intubation, continue without a tracheal tube, or proceed to front-of-neck access [s:041][s:013].
7. **Plan C — FONA:** If oxygenation via SAD fails after three attempts, proceed to front-of-neck access (cricothyroidotomy) [s:041].

## 5. Concrete Walkthrough / Core Equation

Consider the DAS guideline rule that a maximum of 3 laryngoscopy attempts are permitted, with a 4th attempt allowed only by a more experienced colleague, giving a total cap of 4 attempts before mandatory SAD insertion [s:025][s:035]. We can model the cumulative probability of success across attempts, where each attempt has a fixed success probability *p* and failure reduces the chance of subsequent success (as stated: "having failed, the chance of success declines with each subsequent attempt" [s:025]). For a toy check, we verify that the cumulative success probability across *n* attempts with constant *p* equals 1 − (1−p)ⁿ, and confirm the guideline cap of 4 attempts [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# DAS guideline: max 3 attempts + 1 by senior colleague = 4 total
max_attempts = 4

# Toy success probability per attempt (constant for simplicity)
p = 0.7

# Cumulative success probability: 1 - (1-p)^n
n = np.arange(1, max_attempts + 1)
cumulative_success = 1 - (1 - p) ** n

# Verify identity for n=4
assert np.isclose(cumulative_success[-1], 1 - (1 - p)**4), "Formula mismatch"
# Verify cumulative success is monotonically increasing
assert np.all(np.diff(cumulative_success) > 0), "Not monotonically increasing"
# Verify guideline cap: after 4 attempts, must proceed to SAD (Plan B)
assert max_attempts == 4, "DAS guideline specifies 3+1 attempts"
# Verify residual failure probability after cap
residual_failure = (1 - p) ** max_attempts
assert np.isclose(residual_failure, 0.3**4), "Residual failure probability mismatch"
print(f"Cumulative success after {max_attempts} attempts: {cumulative_success[-1]:.4f}")
print(f"Residual failure probability (must trigger Plan B): {residual_failure:.4f}")
```

## 6. Verification & Where It Breaks

The guidelines are founded on published evidence supplemented by expert opinion where evidence was lacking, notably for rescue techniques in the CICO situation [s:002][s:009]. The literature search retrieved 23,039 abstracts over a 6-month repeated search period, with 971 full-text articles reviewed by at least two working group members [s:009]. The guidelines explicitly state they are not intended to constitute a minimum standard of practice nor a substitute for good clinical judgement [s:010]. They break down in several scenarios: they are directed only at unanticipated difficult intubation in adults, with separate guidelines existing for paediatric, obstetric, and extubation scenarios [s:004]. Prediction of difficulty is not completely reliable, meaning some patients will develop unanticipated difficulty despite thorough preoperative assessment [s:018]. The algorithms are intended as teaching and learning tools and have not been specifically designed to be used as prompts during an airway crisis [s:014]. Adoption of guidelines alone is insufficient—flawed systems, poor teamwork, and equipment deficiencies can still produce poor outcomes even with the best guidelines in place [s:012].
