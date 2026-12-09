---
schema_version: '2.1'
id: PMC-6575512
kind: solved_problem
title: 'Selective and divided attention during visual discriminations of shape, color,
  and speed: functional anatomy by positron emission tomography'
year: 1991
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 501a8af982c3187a42ecac5e4850f9a2d690f4fd792ed39b5f124de51be7fa3d
one_sentence_insight: Attending to shape, color, or speed each boosts a distinct extrastriate
  cortex zone, while dividing attention recruits a qualitatively different frontoparietal
  network.
the_trick: 'The authors ran a two-level subtraction: first active-minus-passive to
  capture all task-engaged regions, then selective-minus-divided to cancel out general
  arousal and visual-engagement components, leaving only the feature-specific cortical
  signal. This second subtraction was the key move—it revealed that shape, color,
  and speed each enhance spatially distinct extrastriate zones that would otherwise
  be buried under non-specific activation.'
counterfactual: Without the divided-attention control condition, the extrastriate
  activations seen during selective attention would have been confounded with general
  arousal and visual-task engagement, making it impossible to claim that any particular
  region is specifically modulated by a particular attended feature.
enabling_conditions:
- Individual psychometric threshold calibration per subject per feature (Day 1) to
  ensure each selective task taxed a specific discrimination pathway at matched difficulty
- A divided-attention condition matched for visual and motor activity but differing
  only in attentional focus, enabling the critical selective-minus-divided subtraction
- Multi-feature stimulus design where irrelevant variation in unattended attributes
  forced genuine filtering, not just passive viewing
problem_structure:
  objects: Three visual stimulus features (shape, color, speed) presented simultaneously;
    five experimental conditions (three selective-attention, one divided-attention,
    one passive fixation); regional cerebral blood flow measured via PET as a scalar
    per voxel per condition.
  unknown: The cortical map assigning each attended feature to its specific extrastriate
    modulation zone—i.e., which brain regions show activation that is selective for
    shape versus color versus speed, after removing general task-engagement effects.
  constraints: PET spatial resolution limits precise localization; hemispheric asymmetry
    in sampling may reflect methodological artifacts rather than true anatomical differences;
    overlapping feature tuning (e.g., V4 neurons respond to both chromatic and spatial
    information) means some regions are not exclusively dedicated to a single feature.
  objective: Identify which extrastriate cortical regions are differentially modulated
    by selective attention to each feature, isolating feature-specific signals from
    general arousal and visual-engagement components.
  regime: Human in-vivo neuroimaging regime with limited spatial resolution (PET voxel-level),
    moderate sample sizes, and reliance on group-average subtraction statistics rather
    than single-trial or single-unit resolution.
  invariants: Early visual cortex (area 17, lingual gyrus) is activated across all
    active conditions regardless of attended feature, serving as a stable baseline
    of general visual engagement; subcortical regions (caudate, thalamus) are consistently
    engaged during selective but not divided attention.
failed_attempts:
- approach: Single-unit recording and lesion studies in non-human primates to map
    feature-specific attention to cortical areas.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Animal studies suggested that occipitotemporal areas V4 and inferotemporal
    cortex are gated by spatial attention, but they could not directly map the human
    cortical anatomy of feature-specific attention, leaving the question of which
    human extrastriate regions correspond to which attended feature unresolved.
  span: s:002
- approach: Early PET activation studies comparing active tasks against passive fixation
    baselines (active-minus-passive subtraction).
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The active-passive subtraction conflated three distinct factors—arousal
    changes, modality-specific visual engagement, and feature-specific attentional
    modulation—making it impossible to determine whether, for example, collateral
    sulcus activation was specific to color processing or merely reflected general
    visual attention.
  span: s:007
operator_interface:
  requires:
  - A set of conditions sharing a common baseline and common nuisance components (general
    engagement, arousal, motor)
  - At least one control condition that matches all nuisance components but differs
    only in the factor of interest
  - Additive or near-additive signal model where nuisance components are shared across
    conditions
  produces:
  - Isolation of the factor-specific component by cancelling shared nuisance components
    via differential subtraction
  - A residual signal attributable solely to the manipulated factor, free of general
    engagement confounds
  conflicts_with:
  - When nuisance components are non-additive or interact multiplicatively with the
    factor of interest, subtraction yields residual confounds
  - When the control condition does not fully match nuisance components (e.g., different
    motor demands), cancellation is incomplete
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'A two-level differential subtraction scheme isolates a factor-specific
    signal by first removing a shared baseline and then removing a matched control
    condition that shares all nuisance components but differs only in the factor of
    interest, thereby orthogonalizing the factor-specific component from general engagement
    effects.

    '
  before_state: 'A measured signal in each condition is a superposition of a baseline,
    a shared nuisance component (general engagement/arousal), and a factor-specific
    component, but the nuisance and factor-specific components are inseparable in
    any single active-vs-baseline contrast.

    '
  obstacle: 'The nuisance component (general arousal, modality engagement, motor activity)
    is collinear with the factor-specific component in the active-minus-baseline contrast,
    making it impossible to attribute activation to the factor of interest without
    a matched control that cancels the nuisance.

    '
  transformation: 'Compute a second subtraction (selective condition minus matched
    control condition) after the first subtraction (active minus baseline). The second
    subtraction cancels the shared nuisance component, leaving only the factor-specific
    component (attenuated by the degree to which the control condition dilutes the
    factor).

    '
  invariant_exploited: 'Additive separability of signal components: the nuisance component
    is invariant across selective conditions and is present in the control condition,
    so differencing two conditions that share the nuisance cancels it exactly, analogous
    to residualization in a Frisch–Waugh–Lovell decomposition where a covariate is
    partialled out by projecting onto its orthogonal complement.

    '
  cost_paid: 'The factor-specific signal in the residual is attenuated by the dilution
    factor of the control condition (if the control partially engages the factor,
    the residual is reduced by that fraction); additionally, the double-subtraction
    scheme amplifies noise relative to a single subtraction because variance from
    two measurements is combined, and any mismatch in nuisance components between
    conditions introduces residual confounds proportional to the mismatch magnitude.

    '
  preconditions:
  - A control condition exists that matches all nuisance components (visual, motor,
    arousal) but differs only in the factor of interest
  - The signal model is approximately additive (nuisance and factor-specific components
    sum linearly)
  - The same baseline measurement is available for all conditions
  failure_modes:
  - If the control condition does not fully match nuisance components (e.g., different
    cognitive load), the subtraction leaves residual nuisance confounds
  - If nuisance and factor-specific components interact non-additively (e.g., multiplicative
    gating), the linear subtraction does not cleanly cancel the nuisance
  - If the control condition partially engages the factor of interest, the residual
    factor-specific signal is attenuated and may fall below detection threshold
  - Double subtraction amplifies measurement noise, reducing statistical power relative
    to single subtraction designs
sources:
- id: PMC-6575512
  title: 'Selective and divided attention during visual discriminations of shape,
    color, and speed: functional anatomy by positron emission tomography'
  url: https://doi.org/10.1523/jneurosci.11-08-02383.1991
solves:
- P-selective-and-divided-attention-during-visual-discrimina
uses:
- selective-minus-divided-subtraction
breaks_obstacle:
- non-specific-arousal-confound-in-subtraction
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b946bc99a34a
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 64.69
  clarity_editor:
    role: eng-08
    exec_on: eng-18
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Selective attention to a single visual feature (shape, color, or speed) modulates activity in distinct, feature-specific regions of extrastriate cortex, while divided attention recruits a qualitatively different set of extravisual regions including anterior cingulate, dorsolateral prefrontal cortex, and inferior parietal lobe [s:013][s:016].
- **The Trick:** By subtracting a divided-attention PET scan from each selective-attention scan, the authors isolated feature-specific extrastriate activations from general arousal and visual-engagement effects, revealing that shape, color, and speed each enhance a spatially distinct cortical zone [s:007][s:013].
- **Counterfactual:** Without the divided-attention control condition, the extrastriate activations seen in selective conditions would have been confounded with non-specific arousal and general visual-task engagement, making it impossible to claim feature-specific cortical modulation [s:014][s:016].

## 1. What Was the Problem?

The brain processes multiple visual features—shape, color, and speed—simultaneously, yet humans can selectively attend to one feature while filtering out others, or divide attention across several features at once [s:001]. The core problem was identifying which specific neural populations in the visual system are modulated by each type of attentional focus [s:001]. Psychophysical evidence already indicated that sensitivity for discriminating subtle stimulus changes in a same-different matching task was higher when subjects selectively attended to one attribute than when they divided attention among the attributes [s:001]. However, the functional anatomy of these attentional modulations—specifically which extrastriate cortical regions correspond to which attended feature—remained unresolved [s:002]. Prior single-unit and lesion data in primates suggested a distinction between the site of selective effects and the source of signals producing them, but the human cortical topography of feature-specific attention was unmapped [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior approaches relied on single-unit recording and lesion studies in non-human primates, which suggested that occipitotemporal areas V4 and inferotemporal cortex are gated by spatial attention, and that the collicular-pulvinar-parietal system may serve as the "source" of spatial filtering signals [s:002]. However, these animal studies could not directly map the human cortical anatomy of feature-specific attention [s:002]. On the human side, early PET activation studies compared active tasks against passive fixation baselines, but this subtraction conflated three distinct factors: (1) changes in arousal level from passive to active states, (2) modality-specific visual engagement effects, and (3) feature-specific changes in specialized visual areas [s:007]. Without a control condition that matched visual and motor activity but differed only in attentional focus, it was impossible to disentangle which extrastriate activations reflected feature-specific attentional modulation versus general task engagement [s:007][s:014]. The active-passive subtraction alone could not reveal whether, for example, collateral sulcus activation was specific to color processing or merely reflected general visual attention [s:014].

## 3. What Solution Worked

The authors designed a multi-condition PET paradigm with four active tasks—selective attention to shape, selective attention to color, selective attention to speed, and divided attention across all three features—plus a passive fixation baseline [s:001][s:003]. In selective-attention blocks, subjects responded to changes in a single feature while irrelevant variation in unattended attributes forced filtering [s:003]. In the divided-attention condition, subjects monitored all three features simultaneously [s:003]. The critical methodological innovation was a two-level subtraction scheme: (1) active-minus-passive subtractions to identify all regions engaged by any visual task, and (2) selective-minus-divided subtractions to isolate feature-specific extrastriate activations from general arousal and visual-engagement effects [s:007][s:014]. This second subtraction revealed that shape discrimination enhanced collateral sulcus, fusiform and parahippocampal gyri, and superior temporal sulcus; speed enhanced inferior parietal lobule; and color enhanced collateral sulcus and dorsolateral occipital cortex [s:013]. Meanwhile, regions activated during all selective conditions (caudate, thalamus, insular cortex, lateral orbitofrontal cortex) were relatively hypoperfused during divided attention [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Psychophysical threshold calibration:** Individual psychometric functions were obtained for each stimulus feature (shape, speed, red, green) on Day 1, establishing discrimination thresholds (d' values) for each subject [s:004]. Speed and shape discrimination yielded very high sensitivity, and a luminance control confirmed that chromatic rather than luminance information was the major cue for color discrimination [s:004][s:005].

2. **Selective-attention task design:** On Day 2, subjects were instructed to respond to changes in a single feature per block, with irrelevant variation in unattended attributes forcing filtering and ignoring of other stimulus attributes [s:003]. This ensured that each selective condition taxed a specific feature-discrimination pathway [s:003].

3. **Divided-attention task design:** In divided-attention blocks, subjects monitored all three features simultaneously, creating a condition matched for visual and motor activity but differing in attentional focus [s:003][s:014].

4. **Active-passive subtraction:** Each active condition minus passive fixation identified all regions engaged by visual task performance, including early visual cortex (area 17, lingual gyrus) across all conditions [s:006][s:013]. This subtraction captured arousal, modality-specific engagement, and feature-specific effects combined [s:007].

5. **Selective-minus-divided subtraction (the critical step):** Using the divided-attention scan as control for each selective condition isolated feature-specific extrastriate activations [s:007][s:013]. For shape, this revealed left collateral sulcus, fusiform, and parahippocampal gyri activations [s:013]. For speed, only the left inferior parietal lobule remained significant [s:010]. For color, left collateral sulcus and dorsolateral occipital cortex activations persisted [s:013].

6. **Reciprocal extravisual pattern:** Regions commonly activated across selective tasks (caudate, thalamus, insular cortex, lateral orbitofrontal cortex) were relatively hypoperfused during divided attention, while anterior cingulate, dorsolateral prefrontal cortex, and inferior parietal lobe were activated specifically in the divided condition [s:016]. This demonstrated that selective and divided attention were treated by the brain as qualitatively distinct tasks, not merely different quantitative levels of the same system [s:016].

## 5. Concrete Walkthrough / Core Equation

The core experimental logic is a two-level subtraction design that isolates feature-specific neural activation from general task effects [d:toy_check]. Consider a simplified model where each brain region's measured PET signal is the sum of a baseline, a general visual-engagement component, and a feature-specific attentional component. The active-passive subtraction yields (general + feature-specific), while the selective-minus-divided subtraction isolates the feature-specific component alone [d:toy_check]. We can verify this algebraically with a small fixed-array example [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simulated PET signal components for a hypothetical region
baseline = 50.0          # passive fixation baseline
general_visual = 10.0    # general visual engagement (arousal + modality)
feature_shape = 8.0      # feature-specific shape attention
feature_color = 5.0      # feature-specific color attention
feature_speed = 3.0      # feature-specific speed attention
divided_scale = 0.4      # divided attention dilutes feature-specific signal

# Active condition signals
shape_active = baseline + general_visual + feature_shape
color_active = baseline + general_visual + feature_color
speed_active = baseline + general_visual + feature_speed
divided_active = baseline + general_visual + divided_scale * (feature_shape + feature_color + feature_speed)

# Subtraction 1: active - passive (captures general + feature-specific)
shape_minus_passive = shape_active - baseline
# Subtraction 2: selective - divided (isolates feature-specific)
shape_minus_divided = shape_active - divided_active

# Verify: selective-minus-divided isolates feature-specific signal
# shape_minus_divided = feature_shape - divided_scale*(feature_shape + feature_color + feature_speed)
expected = feature_shape - divided_scale * (feature_shape + feature_color + feature_speed)
assert np.isclose(shape_minus_divided, expected), f"Mismatch: {shape_minus_divided} vs {expected}"
assert shape_minus_passive == general_visual + feature_shape, "Passive subtraction should include general + feature"
print(f"Shape minus divided = {shape_minus_divided:.1f} (isolates feature-specific minus divided dilution)")
print(f"Shape minus passive = {shape_minus_passive:.1f} (general + feature-specific)")
```

## 6. Verification & Where It Breaks

The selective-minus-divided subtraction successfully revealed feature-specific extrastriate activations, but the authors noted important caveats [s:012]. First, physiological factors mean that the same region may show a small positive response in one active condition and a small negative response in another relative to passive baseline; neither focus might be significant against passive, but will be significant in the subtraction between two active tasks [s:012]. Second, methodological factors such as masking effects can influence the magnitude of responses when comparing complex subtractions (between two active conditions) versus simple subtractions (between one active and one passive condition) [s:012]. The collateral sulcus activation was enhanced for both color and shape discrimination, consistent with V4 neurons being tuned for both chromatic and spatial information, but this overlap means the region is not exclusively dedicated to a single feature [s:015]. The authors also noted that asymmetrical activations might reflect a sensitivity problem in detecting low-level signals or an inability to sample at exactly the same anatomical location in both hemispheres, rather than actual differences in the symmetry of anatomical organization [s:018]. Finally, the divided-attention condition placed additional demands on complex processing and visual short-term memory, which may explain right prefrontal activation through input from occipitoparietal regions that store more complete representations of visual scenes [s:017].
