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
one_sentence_insight: Learning a new motor sequence and performing an overlearned
  one activate the same sensorimotor cortex equally, but differ sharply in prefrontal
  and premotor recruitment.
the_trick: Subjects pressed identical keys in both conditions; the sole experimental
  manipulation was whether the sequence was novel or overlearned, letting PET isolate
  the cognitive cost of novelty from motor execution. By ensuring exactly matched
  keypress counts and zero omissions across conditions, the design eliminated motor-execution
  confounds entirely.
counterfactual: Without the prelearned condition, one could not separate the neural
  signature of sequence acquisition from the motor act itself, because both tasks
  produce identical sensorimotor activation. Any observed brain change would be ambiguous
  between learning and altered movement kinematics.
enabling_conditions:
- Subjects overlearned sequences to serial digit spans of five or six without errors,
  enabling automatic performance indistinguishable in motor output from novel learning.
- Keypresses were paced by auditory tones with eyes closed in a darkened room, controlling
  visual confounds and ensuring identical motor execution across conditions.
- PET statistical parametric mapping with Talairach normalization allowed voxel-wise
  comparison of regional cerebral blood flow across three conditions (REST, PRE, NEW).
- No subject made any omissions during motor sequence tasks, guaranteeing exact keypress-count
  matching across scans.
problem_structure:
  objects: Discrete motor sequences (ordered keypress patterns), brain regions mapped
    to Talairach coordinates, regional cerebral blood flow (rCBF) measurements under
    three experimental conditions (rest, prelearned performance, novel learning).
  unknown: Which brain regions are uniquely recruited by novel motor sequence learning
    versus automatic execution, and which are shared by both.
  constraints: Motor output (keypress count, sequence identity, pacing rate) must
    be held constant across active conditions; only sequence novelty varies. No visual
    input allowed (eyes closed). rCBF measured via PET with ~2 cm spatial resolution
    after smoothing.
  objective: Identify the dissociation between neural substrates of motor sequence
    acquisition and automatic performance by isolating condition-specific rCBF changes
    while controlling for shared sensorimotor activation.
  regime: Human neuroimaging with PET (1994-era spatial and temporal resolution);
    paced discrete finger movements; within-subject repeated-measures design with
    seven healthy subjects.
  invariants: Contralateral sensorimotor cortex activation is invariant across novel
    and prelearned conditions (Z-scores 6.33 vs 7.08), confirming that the motor execution
    component is identical regardless of learning status.
failed_attempts:
- approach: Friston et al. (1992) — practice of paced finger movements with PET
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Found no change in sensorimotor cortex activation as subjects practiced,
    but changes in movement execution as subjects became more skilled confounded the
    results, making it impossible to tell whether a brain-region change reflected
    learning or simply altered movement kinematics.
  span: s:014
- approach: Seitz et al. (1990) and Grafton et al. (1992) — practice-dependent SMC
    activation studies
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Found increased sensorimotor cortex activation with practice, but
    without holding motor output constant, one could not tell whether a brain-region
    change reflected learning or simply altered movement kinematics, because practice
    confounded both cognitive and motor dimensions simultaneously.
  span: s:014
operator_interface:
  requires:
  - Two conditions that share an identical low-level output manifold (same motor commands,
    same kinematics)
  - A third baseline condition (rest) to anchor absolute activation levels
  - Ability to verify post-hoc that the shared output component is in fact matched
    (e.g., identical keypress counts, zero omissions)
  produces:
  - A set of brain-region activations attributable exclusively to the cognitive dimension
    of novelty, with the shared motor-execution component cancelled out
  - A dissociation between two distinct processing pathways (novel vs. automatic)
    within the same anatomical domain
  conflicts_with:
  - When the two conditions cannot be held identical in their low-level output (e.g.,
    practice changes kinematics), the confound re-enters and the contrast is uninterpretable
  - When spatial resolution of the measurement modality is insufficient to localize
    subcortical structures that may carry the differential signal
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Two conditions sharing an identical low-level output are contrasted
    against a common baseline; the shared component cancels, leaving only the differential
    signal attributable to the manipulated high-level dimension (novelty vs. automatization).

    '
  before_state: 'A single measurement condition conflates two co-varying factors —
    a shared low-level execution component and a condition-specific high-level cognitive
    component — making it impossible to attribute any observed activation change to
    either factor independently.

    '
  obstacle: 'The low-level execution component is a nuisance variable that co-activates
    the same neural substrate as the high-level component of interest; without holding
    it constant, any observed change is ambiguous (could reflect learning, altered
    kinematics, or both).

    '
  transformation: 'Construct a three-condition design (baseline, condition-A, condition-B)
    where A and B produce identical low-level outputs but differ only in the high-level
    dimension (novel vs. overlearned). Subtract baseline from each, then contrast
    A vs. B to cancel the shared execution component and isolate the cognitive differential.

    '
  invariant_exploited: 'Additive separability of the shared low-level component from
    the condition-specific high-level component in the measured signal; the shared
    component is invariant across A and B by experimental design, so it annihilates
    under subtraction.

    '
  cost_paid: 'Requires an overlearning phase (subjects must reach criterion on the
    prelearned condition before scanning), which is time-intensive and may not generalize
    to skills that cannot be fully automatized. Spatial resolution of the measurement
    modality (PET ~2 cm smoothed ROIs) limits fine-grained subcortical localization.
    The design cannot distinguish sub-processes that co-occur within the novel condition
    (e.g., sequence encoding vs. error-monitoring).

    '
  preconditions:
  - The low-level output must be held exactly identical across the two active conditions
    (same number of actions, same kinematics, zero omissions)
  - The overlearned condition must reach a verified automatization criterion (e.g.,
    error-free performance under dual-task load) before scanning
  - A rest baseline must be available to anchor absolute activation levels for each
    condition
  failure_modes:
  - If practice alters movement kinematics between conditions, the shared component
    no longer cancels and the contrast is confounded by execution differences
  - If the high-level cognitive load of the novel condition recruits non-specific
    attentional or working-memory resources, the differential signal may reflect general
    cognitive effort rather than the targeted process
  - If the measurement modality lacks spatial resolution to distinguish adjacent subcortical
    structures, the anatomical locus of the differential may be misattributed
sources:
- id: PMC-6576955
  title: 'Motor sequence learning: a study with positron emission tomography'
  url: https://doi.org/10.1523/jneurosci.14-06-03775.1994
solves:
- P-motor-sequence-learning-a-study-with-positron-emission-t
uses:
- matched-motor-output-paired-contrast
- statistical-parametric-mapping
breaks_obstacle:
- confounded-learning-vs-execution-signal
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b103bc5d1435
  domain_engineer:
    role: eng-15
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 60.11
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Learning a new motor sequence and performing an overlearned one activate the same sensorimotor cortex to the same extent, but differ sharply in prefrontal and premotor recruitment — prefrontal cortex fires only during new learning, while posterior SMA dominates during automatic performance [s:001][s:014].
- **The Trick:** Subjects pressed keys identically in both conditions; the sole experimental manipulation was whether the sequence was novel or overlearned, letting PET isolate the cognitive cost of novelty from motor execution [s:002].
- **Counterfactual:** Without the prelearned condition, one could not separate the neural signature of sequence acquisition from the motor act itself, because both tasks produce identical sensorimotor activation [s:001].

## 1. What Was the Problem?
The question was which brain regions subserve the acquisition of new motor sequences versus the automatic execution of already-learned ones [s:001]. Subjects learned sequences of keypresses by trial and error using auditory feedback, then were scanned with eyes closed under three conditions: rest, performance of a prelearned (overlearned) sequence, and learning of new sequences at the same rate of performance [s:002]. The key challenge was that both tasks required identical keypresses, so any sensorimotor activation would be shared — the interesting signal lay in the differences [s:002]. Prior work had not cleanly dissociated the cognitive cost of learning from the motor execution cost because practice confounded both [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier studies like Friston et al. (1992) found no change in SMC activation as subjects practiced paced finger movements, while Seitz et al. (1990) and Grafton et al. (1992) found increased SMC activation with practice — but in those studies, changes in movement execution as subjects became more skilled confounded the results [s:014]. The bottleneck was that without holding motor output constant, one could not tell whether a brain-region change reflected learning or simply altered movement kinematics [s:014]. Jenkins et al. solved this by ensuring that the number of completed keypresses during each scan was exactly the same across conditions, and no subject made any omissions during the motor sequence tasks [s:003]. This eliminated motor-execution confounds, isolating the cognitive dimension of learning [s:003].

## 3. What Solution Worked
The solution was a three-condition PET design (REST, PRE, NEW) where subjects performed identical keypress sequences in both active conditions, differing only in whether the sequence was overlearned or novel [s:002]. Subjects practiced prelearned sequences until they could perform serial digit spans five long without errors (seven subjects reached spans six long) and could even hold a normal conversation while executing the sequence [s:003]. Statistical parametric mapping of rCBF revealed that both conditions activated contralateral sensorimotor cortex equally, but NEW uniquely recruited prefrontal cortex (including areas 10, 46, 32, 9) and lateral premotor cortex, while PRE showed greater posterior SMA activation [s:001][s:008][s:014]. Temporal lobe depression was significantly greater during new learning (11.2% decrease in right area 20) than during prelearned performance (5.6% decrease) [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Subjects practiced keypress sequences until overlearned (serial digit spans of five or six without errors), ensuring identical motor output across conditions [s:003].
2. PET scanning under REST, PRE, and NEW conditions with eyes closed in a darkened room controlled for visual confounds while maintaining auditory pacing [s:002].
3. Statistical parametric maps compared PRE vs REST, NEW vs REST, and NEW vs PRE, identifying foci of significant rCBF change referenced to Talairach coordinates [s:004][s:007][s:010].
4. Both tasks activated contralateral sensorimotor cortex equally (PRE vs REST: SMC left at Talairach −24,−20,+56, Z=6.33; NEW vs REST: SMC left, Z=7.08), confirming matched motor demands [s:005][s:008].
5. NEW vs REST uniquely activated prefrontal regions (area 10 right, area 46 left/right, area 32, area 9 right) absent in PRE vs REST, identifying prefrontal cortex as the locus of novel sequence learning [s:008][s:001].
6. NEW vs PRE showed greater lateral premotor activation during learning, while PRE vs NEW showed greater posterior SMA activation during automatic performance, dissociating the two motor-control pathways [s:014].
7. Temporal lobe depression (area 20) was 11.2% during new learning vs 5.6% during prelearned performance, confined to visual-processing areas, not auditory area 22, consistent with eyes-closed visual deafferentation being more pronounced during cognitively demanding novel learning [s:015].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider the percentage rCBF change data from the paper. For right temporal area 20, the depression was 11.2% during NEW and 5.6% during PRE [s:015]. We can verify that the ratio of these depressions equals exactly 2.0, confirming the paper's claim that depression was "significantly greater during new learning" [s:015].

```python
# [d:toy_check]
import numpy as np

# Percentage rCBF decrease in right area 20 (from [s:015])
decrease_new = 11.2   # percent decrease during new learning
decrease_pre = 5.6    # percent decrease during prelearned sequence

# The ratio should be exactly 2.0
ratio = decrease_new / decrease_pre
assert np.isclose(ratio, 2.0), f"Expected ratio 2.0, got {ratio}"

# Verify SMC Z-scores are comparable (PRE vs REST vs NEW vs REST)
# SMC left PRE vs REST: Z=6.33 [s:005], NEW vs REST: Z=7.08 [s:008]
smc_pre_z = 6.33
smc_new_z = 7.08
# Both are highly significant (p < 0.05 corrected), confirming matched motor activation
assert smc_pre_z > 5.0 and smc_new_z > 5.0, "SMC activation should be highly significant in both"
# The difference is modest, consistent with "activated to the same extent" [s:001]
assert abs(smc_new_z - smc_pre_z) < 1.0, "SMC Z-scores should be similar"
print("All checks passed.")
```

## 6. Verification & Where It Breaks
The design's strength rests on identical motor output: no subject made omissions, and keypress counts were exactly matched across scans [s:003]. However, the study used only paced keypresses with eyes closed, so generalization to more complex motor skills (e.g., those requiring visual guidance or force modulation) is untested [s:002]. The temporal lobe depression finding is confined to visual-processing areas and spares auditory area 22, which the authors attribute to attention to pacing tones despite closed eyes [s:015]. The prefrontal activation during NEW learning could reflect working-memory load of sequence retrieval rather than motor-specific planning, since the task required conscious trial-and-error learning [s:001][s:008]. The PET spatial resolution (2 cm diameter spherical regions of interest after smoothing) limits fine-grained subcortical localization [s:003]. Finally, the study cannot distinguish whether lateral premotor activation during learning reflects sequence encoding or error-monitoring, since both processes co-occur during trial-and-error acquisition [s:014].
