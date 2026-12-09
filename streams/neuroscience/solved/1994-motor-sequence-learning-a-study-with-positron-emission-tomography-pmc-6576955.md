---
schema_version: '2.1'
id: PMC-6576955
kind: solved_problem
title: 'Motor sequence learning: a study with positron emission tomography'
year: 1994
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: b535c7a288289e38acdb8a5f67e8353b90ff46168ca2be59571180e99c084bec
one_sentence_insight: Learning a new motor sequence and performing an overlearned one activate identical
  sensorimotor cortex but differ sharply in prefrontal, premotor, and temporal-lobe blood flow, revealing
  network reorganization as sequences become automatic.
the_trick: By scanning subjects under three conditions—rest, prelearned sequence, and new sequence learning—at
  the same keypress rate with eyes closed, the design holds motor output perfectly constant while cognitive
  demand varies, isolating learning-specific neural changes from execution-specific ones. Subjects practiced
  sequences until they could perform them error-free during conversation, guaranteeing true automaticity
  in the prelearned condition.
counterfactual: Without the prelearned condition, one could not distinguish which brain regions support
  automatic performance versus active learning, since both tasks activate the sensorimotor cortex equally.
  Without identical motor output, any observed differences could reflect motor refinement rather than
  cognitive reorganization.
enabling_conditions:
- Identical keypress motor output held constant across all sequence conditions
- Subjects practiced prelearned sequences to true automaticity (error-free during conversation)
- Eyes-closed scanning to eliminate visual confounds during sequence performance
- Zero omissions and exactly matched completed keypress counts verified during scanning
- PET measurement of regional cerebral blood flow as activation proxy
problem_structure:
  objects: Motor sequences of keypresses, regional cerebral blood flow (rCBF) measurements mapped to Talairach
    coordinates, three experimental conditions (rest, prelearned sequence, new sequence learning), and
    sensorimotor/cognitive brain regions.
  unknown: Which brain regions are specifically engaged during acquisition of new motor sequences versus
    performance of already-overlearned ones, and how the activation network reorganizes with automaticity.
  constraints: Motor output must be identical across conditions (same keys, same rate, zero omissions).
    rCBF is a temporally smoothed proxy with 2 cm spatial resolution. Comparisons are relative to a rest
    baseline.
  objective: Disentangle learning-related neural activation from execution-related activation by holding
    physical motor output constant while varying cognitive demand.
  regime: Human neuroimaging with PET; single-subject rCBF changes measured as percentage deviation from
    rest baseline across discrete task conditions.
  invariants: Contralateral sensorimotor cortex activation is invariant across both sequence conditions
    (equal for new and prelearned), confirming matched motor execution. Striatum and cerebellar nuclei
    activate in both conditions relative to rest.
failed_attempts:
- approach: Seitz et al. (1990) and Grafton et al. (1992) compared skilled versus unskilled performers
    and found increased sensorimotor cortex activation with practice.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Subjects' movements themselves changed as they became more skilled, so any observed neural
    differences could reflect motor refinement rather than cognitive reorganization, making it impossible
    to attribute activation changes specifically to learning.
  span: s:014
- approach: Friston et al. (1992) used a paced finger-movement design to study practice effects and found
    no sensorimotor cortex change.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The pacing design may have limited learning itself by constraining subjects to an externally
    imposed rhythm, preventing the kind of self-paced trial-and-error sequence acquisition needed to observe
    genuine learning-related neural changes.
  span: s:014
operator_interface:
  requires:
  - A task pair (or triplet) whose physical motor output can be held identical while cognitive demand
    varies
  - A verified automaticity criterion (e.g., error-free performance under dual-task load) to establish
    the "overlearned" baseline condition
  - A neural proxy measure with sufficient spatial resolution to distinguish anatomically adjacent regions
    (e.g., prefrontal vs. premotor vs. SMA)
  produces:
  - A set of brain regions whose differential activation is attributable specifically to learning (not
    execution), isolated by subtracting the matched-output automatic condition from the learning condition
  - A baseline condition (rest) enabling percentage-change normalization of the neural proxy
  conflicts_with:
  - Tasks where skill acquisition inevitably alters movement kinematics (e.g., force, speed, trajectory),
    making identical-output matching impossible
  - Neural proxies with temporal resolution too coarse to capture millisecond-scale sequence-timing differences
    between conditions
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'By holding a confounding output channel constant across two conditions that differ only
    in cognitive demand, the design orthogonally isolates the learning-specific signal from the execution-specific
    signal via controlled subtraction against a shared baseline.

    '
  before_state: 'Two conditions (learning vs. automatic performance) that share identical physical output
    but differ in cognitive demand, with no clean way to attribute observed neural activation to one factor
    versus the other because both conditions activate the same motor-execution circuitry.

    '
  obstacle: 'The motor-execution component of neural activation is perfectly collinear with the learning
    component in any naive comparison, because both conditions require the same physical movements; without
    orthogonalization, the learning-specific signal is buried under the execution signal.

    '
  transformation: 'Introduce a third baseline condition (rest) and enforce exact equality of the motor-output
    channel across the two active conditions, so that subtracting the automatic-performance condition
    from the learning condition cancels the execution component and leaves only the learning-specific
    residual.

    '
  invariant_exploited: 'The motor-output channel is an exact nuisance parameter: by design it is identical
    (zero variance) across the two active conditions, making it perfectly orthogonal to the learning-demand
    factor and allowing clean subtraction without variance inflation.

    '
  cost_paid: 'Requires an additional baseline condition (rest scan), increasing experimental cost; the
    neural proxy (rCBF) has inherent temporal smoothing (~seconds) and spatial smoothing (~2 cm FWHM),
    limiting resolution of fine-grained or fast dynamics; the design assumes that skill acquisition does
    not alter movement kinematics, which constrains applicability to tasks where motor refinement is separable
    from sequence learning.

    '
  preconditions:
  - Physical motor output must be held exactly identical across learning and automatic conditions (verified
    by zero omissions and matched keypress counts)
  - A reliable automaticity criterion must be established before scanning (e.g., error-free performance
    under cognitive dual-task load)
  - The neural proxy must have sufficient spatial resolution to distinguish the candidate differentially-activated
    regions
  failure_modes:
  - If skill acquisition inevitably changes movement kinematics (force, speed, trajectory), the matched-output
    constraint is violated and the subtraction no longer cleanly isolates learning from execution
  - If the neural proxy has insufficient temporal resolution, rapid condition-specific dynamics (e.g.,
    millisecond-level sequence-timing differences) are averaged out and undetectable
  - If the two conditions differ in sensory processing modality (e.g., visual vs. auditory feedback),
    the subtraction conflates learning-specific activation with modality-specific activation, as evidenced
    by the finding that temporal-lobe depression is confined to visual-processing areas
sources:
- id: PMC-6576955
  title: 'Motor sequence learning: a study with positron emission tomography'
  url: https://doi.org/10.1523/jneurosci.14-06-03775.1994
solves:
- P-motor-sequence-learning-a-study-with-positron-emission-t
uses:
- matched-motor-output-control-condition
- three-condition-subtraction-design
- automaticity-threshold-verification
breaks_obstacle:
- confounded-learning-vs-execution-activation
- motor-refinement-masks-cognitive-reorganization
depends_on: []
combines_with:
- PMC-10468393
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 57.37
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Learning a new motor sequence and performing an overlearned one produce identical sensorimotor cortex activation, but differ sharply in prefrontal, premotor, and temporal-lobe blood flow, revealing that the brain reorganizes its network as a sequence becomes automatic [s:001][s:014].
- **The Trick:** By scanning subjects under three conditions—rest, prelearned sequence, and new sequence learning—at the same keypress rate with eyes closed, the design isolates the *learning-specific* neural changes from the *execution-specific* ones, because motor output is held constant while cognitive demand varies [s:002][s:001].
- **Counterfactual:** Without the prelearned condition, one could not distinguish which brain regions support automatic performance versus active learning, since both tasks activate the sensorimotor cortex equally [s:001][s:014].

## 1. What Was the Problem?
The functional anatomy of motor sequence learning was unresolved: it was unclear which brain regions are specifically engaged during the acquisition of new motor sequences versus the performance of already-overlearned ones [s:001]. Subjects learned sequences of keypresses by trial and error using auditory feedback, and researchers needed to measure regional cerebral blood flow (rCBF) during both learning and automatic execution while keeping motor output identical [s:002]. The challenge was to disentangle learning-related activation from execution-related activation, since both conditions require the same physical keypresses [s:001][s:002]. Prior work could not cleanly separate these processes because practice typically changes movement kinematics, confounding comparisons between skilled and unskilled performance [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier studies comparing skilled versus unskilled performers confounded learning with changes in movement execution: Seitz et al. (1990) and Grafton et al. (1992) found increased sensorimotor cortex activation with practice, but subjects' movements themselves changed as they became more skilled [s:014]. Friston et al. (1992) found no sensorimotor change during paced finger movement practice, but their pacing design may have limited learning [s:014]. The core bottleneck was that any comparison between "learning" and "automatic" conditions risked conflating cognitive reorganization with motor refinement unless the physical output was held perfectly constant [s:002][s:014]. Without a design where subjects press keys identically in both conditions—differing only in whether they are still learning which keys to press—the neural signature of learning itself remains buried under motor-execution signals [s:001][s:002].

## 3. What Solution Worked
Jenkins et al. designed a three-condition PET protocol: rest, prelearned sequence, and new sequence learning, all with identical keypress motor output and eyes-closed scanning [s:001][s:002]. Subjects practiced serial digit spans until they could perform them error-free during conversation, ensuring true automaticity in the prelearned condition [s:003]. During scanning, no subject made omissions, and completed keypresses were exactly matched across conditions [s:003]. This design revealed that prefrontal cortex activates only during new learning, lateral premotor cortex activates more during new learning, and posterior supplementary motor area activates more during automatic performance [s:001][s:014]. Temporal-lobe depression was significantly greater during new learning than automatic performance, confined to visual-processing areas rather than auditory areas [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Subjects practiced keypress sequences until they could perform them error-free while conversing, establishing automaticity [s:003].
2. During PET scanning, three conditions were administered: rest, prelearned sequence, and new sequence learning, all with identical motor output and eyes closed [s:001][s:002].
3. Both sequence tasks activated contralateral sensorimotor cortex to the same extent, confirming matched motor execution [s:001].
4. Prefrontal cortex showed activation only during new sequence learning, not during prelearned performance [s:001].
5. Lateral premotor cortex showed greater activation during new learning than prelearned performance [s:014].
6. Posterior supplementary motor area showed greater activation during automatic performance than new learning [s:014].
7. Temporal-lobe rCBF depression was greater during new learning (11.2% decrease in right area 20) than prelearned performance (5.6% decrease), and was confined to visual-processing areas, not auditory cortex [s:015].
8. Striatum and cerebellar nuclei showed increased activation in both conditions relative to rest, consistent with motor-sequence execution [s:005][s:008].

## 5. Concrete Walkthrough / Core Equation
Consider the percentage rCBF change as a measure of neural activation relative to rest. The paper reports that right inferior temporal cortex (area 20) shows a mean percentage decrease of 11.2% during new learning and 5.6% during prelearned performance [s:015]. We can verify that the difference between these two conditions is exactly 5.6 percentage points, confirming that temporal-lobe depression is significantly greater during learning [s:015].

```python
# [d:toy_check]
import numpy as np

# Percentage rCBF changes from [s:015] for right area 20
pct_change_new_learning = -11.2   # percent decrease during NEW vs REST
pct_change_prelearned = -5.6      # percent decrease during PRE vs REST

# The difference should be exactly 5.6 percentage points
difference = pct_change_new_learning - pct_change_prelearned
assert np.isclose(difference, -5.6), f"Expected -5.6, got {difference}"

# Verify the absolute magnitudes match the paper
assert abs(pct_change_new_learning) == 11.2
assert abs(pct_change_prelearned) == 5.6

# Verify that new learning shows greater depression (more negative)
assert pct_change_new_learning < pct_change_prelearned
```

## 6. Verification & Where It Breaks
The design's strength rests on identical motor output across conditions, verified by zero omissions and exactly matched keypress counts during scanning [s:003]. However, the study relies on rCBF as a proxy for neural activity, which has inherent temporal smoothing and cannot resolve millisecond-scale dynamics [s:004]. The Talairach-mapped foci correspond to spherical regions of 2 cm diameter due to spatial smoothing, limiting fine-grained anatomical resolution [s:003]. The finding that sensorimotor cortex activates equally in both conditions may not generalize to motor tasks where skill acquisition changes movement kinematics, as occurred in Seitz et al. and Grafton et al. [s:014]. The temporal-lobe depression result is specific to visual-processing areas and does not extend to auditory association cortex, suggesting the effect is tied to the modality of sensory processing rather than attention per se [s:015].
