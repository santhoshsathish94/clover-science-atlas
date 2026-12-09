---
schema_version: '2.1'
id: PMC-6913580
kind: solved_problem
title: Distributed coding of choice, action and engagement across the mouse brain
year: 2019
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f6dd18023ac670e94da53a9fe19c9cbbde65097f3bce1ea5b669c2031f282700
one_sentence_insight: Neurons encoding non-selective action are found globally across nearly all 42 recorded
  brain regions, while neurons encoding specific choices are rare and restricted to a small subset of
  regions.
the_trick: The experimenters designed a two-alternative unforced choice task where the same visual stimulus
  could lead to a left turn, a right turn, or no action at all, which allowed them to dissociate neural
  correlates of visual stimuli, action initiation, and action selection simultaneously. By fitting each
  neuron with separate Action and Choice kernels and applying a nested statistical test, they could cleanly
  separate neurons that fire for any movement from those selective for a specific direction.
counterfactual: Without this multi-alternative design, neurons that nonspecifically fire for any movement
  would be indistinguishable from neurons selective for a specific choice, collapsing the distinction
  between global action correlates and localized choice coding. A simple Go/NoGo task has only one possible
  movement direction, making it impossible to separate "fires for action" from "fires for a particular
  action."
enabling_conditions:
- Neuropixels probes enabling simultaneous recording of hundreds of neurons across multiple brain regions
  per session (384 sites per 1 cm shank)
- Multi-alternative unforced choice task design dissociating vision, action initiation, and action selection
- Kernel-fitting approach with nested statistical test isolating Vision, Action, and Choice contributions
  per neuron at 0.33% false-positive rate
- Histological reconstruction of probe tracks to assign anatomical labels to 42 distinct brain regions
- Large-scale sample of 29,134 localizable neurons across 92 probe insertions in 39 sessions from 10 mice
problem_structure:
  objects: Individual neurons (29,134 total) recorded across 42 brain regions, each characterized by spike
    activity time-locked to visual stimuli, movement onset, and choice outcome. Each neuron is modeled
    as a linear combination of six stimulus-locked kernels (one per contrast value per side) plus two
    movement-locked kernels (Action and Choice).
  unknown: The spatial map of which brain regions contain neurons selective for vision, action, choice,
    and engagement — specifically, which of the eight kernel components each neuron requires, and how
    the distribution of each component type varies across anatomical regions and between forebrain and
    midbrain.
  constraints: Analysis restricted to pre-movement activity to avoid confounding with movement-related
    firing. Nested statistical test controls false-positive rate at 0.33% on shuffled data. Cerebellum
    and brainstem excluded from survey. Choice-selective neurons must predict the chosen action before
    movement onset, not merely correlate with it.
  objective: Identify which neurons in each of 42 brain regions encode vision, action, choice, or engagement,
    and determine whether these encoding types follow distinct spatial distribution principles across
    the brain.
  regime: 'In-vivo mouse electrophysiology at brain-wide scale: ~30,000 neurons across 42 regions, head-fixed
    two-alternative visual discrimination task, single-trial kernel-fitting with nested model selection.'
  invariants: Midbrain choice-selective neurons are almost exclusively contralateral-preferring (53/54,
    98%), a near-invariant asymmetry. Vision-encoding neurons are confined to classical visual pathway
    regions. Action-encoding neurons are globally distributed across all recorded regions regardless of
    anatomical class.
failed_attempts:
- approach: Single-region isolated studies of frontal cortex, parietal cortex, basal ganglia, thalamus,
    cerebellum, or superior colliculus
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior studies examined individual brain regions in isolation, making it impossible to
    map the full spatial landscape of choice, action, and engagement coding across the brain. Even when
    activity was observed in multiple regions, a neural signal that merely correlates with action does
    not necessarily correlate with action selection — a region must contain neurons whose firing selectively
    predicts the chosen action before the action occurs.
  span: s:003
- approach: Simple Go/NoGo task designs with a single possible movement direction
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Simple Go/NoGo tasks cannot distinguish neurons that nonspecifically fire for any action
    from neurons selective for specific choices, because there is only one possible movement direction.
    This confound makes it impossible to separate global action correlates from localized choice coding.
  span: s:026
- approach: Characterizing engagement or vigilance as a single global brain state
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Varying levels of behavioral engagement or vigilance within a task produce varying probabilities
    of responding promptly and accurately, but the brain-wide neural signature of engagement had not been
    characterized. It remained unclear whether context-dependent gating occurs globally or involves multiple
    brain systems differentially.
  span: s:004
operator_interface:
  requires:
  - A task design with >=2 distinct action alternatives plus a no-action option, enabling dissociation
    of non-specific action firing from choice-selective firing
  - Simultaneous high-density recordings spanning a spatially distributed set of subsystems, with post-hoc
    anatomical localization of each recording site
  - Per-unit time-locked event kernels (stimulus-locked and movement-locked) that can be individually
    tested for significance via nested model comparison
  produces:
  - A per-unit classification into {vision-selective, action-selective, choice-selective, engagement-selective}
    with a controlled false-positive rate, mapped onto a spatial atlas of subsystems
  - A directional-preference profile (contralateral vs. ipsilateral) per subsystem, revealing anatomical
    asymmetry in coding polarity
  conflicts_with:
  - Tasks with only one possible action direction (Go/NoGo), which collapse action-selective and choice-selective
    units into a single indistinguishable class
  - Subsystems not covered by the recording array, for which no spatial inference is possible
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: multi_alternative_selectivity_dissociation
  abstract_form: 'A task design with multiple distinct action alternatives plus a null option, combined
    with per-unit kernel-fitting and nested model selection, decomposes each unit''s activity into separable
    stimulus, non-specific action, and choice-selective components, then maps their spatial distribution
    across a wide array of subsystems.

    '
  before_state: 'A set of recording sites distributed across many subsystems, each yielding time-series
    activity during a task with only a single possible action direction, making it impossible to distinguish
    units that fire for any action from units selective for a specific action.

    '
  obstacle: 'With a single action alternative, any unit that fires upon action initiation is indistinguishable
    from a unit selective for a specific choice; additionally, recording from isolated subsystems in isolation
    cannot reveal whether coding is global or localized.

    '
  transformation: '(1) Replace the single-alternative task with a multi-alternative design (>=2 action
    directions + null). (2) Fit each unit''s pre-movement activity with stimulus-locked and movement-locked
    kernels. (3) Apply a nested statistical test (with controlled false-positive rate) to classify each
    unit as stimulus-selective, action-selective, or choice-selective. (4) Map the resulting classification
    onto the spatial layout of all recorded subsystems.

    '
  invariant_exploited: 'The algebraic independence of stimulus identity, action initiation, and action
    direction as separable task dimensions: a unit can be selective for any one, any two, or all three,
    and the multi-alternative design ensures these three axes are not collinear, so kernel-fitting can
    attribute variance to each axis without confounding.

    '
  cost_paid: 'Requires a substantially more complex behavioral paradigm (multi-alternative + null) and
    high-density simultaneous multi-region recording with post-hoc histological reconstruction; excludes
    subsystems not covered by the probe array; sample sizes not determined by formal power analysis.

    '
  preconditions:
  - Task must offer >=2 distinct action directions plus a no-action (null) option so that action-selective
    and choice-selective components are not collinear
  - Recording array must span a spatially distributed set of subsystems with sufficient density to assign
    each unit to an anatomical region
  - Pre-movement time window must be separable from movement-locked activity to avoid circular confound
    between action and choice kernels
  failure_modes:
  - If the task collapses to a single action direction, choice-selective and action-selective units become
    indistinguishable (the original bottleneck)
  - Subsystems outside the recording array's spatial coverage yield no inference, leaving organizing principles
    in uncovered regions unknown
  - If pre-movement and movement-locked windows overlap, the Action and Choice kernels become collinear
    and the nested test loses power to separate them
sources:
- id: PMC-6913580
  title: Distributed coding of choice, action and engagement across the mouse brain
  url: https://doi.org/10.1038/s41586-019-1787-x
solves:
- P-distributed-coding-of-choice-action-and-engagement-acros
uses:
- kernel-fitting-nested-model-selection
- multi-alternative-task-dissociation
breaks_obstacle:
- single-alternative-task-confound
- region-isolated-sampling-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 35233d92bb67
  domain_engineer:
    role: eng-15
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 59.29
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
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

- **One-Sentence Insight:** Neurons encoding non-selective action are found globally across nearly all 42 recorded brain regions, while neurons encoding specific choices are rare and restricted to a small subset of regions in neocortex, basal ganglia, and midbrain, with midbrain neurons almost exclusively preferring contralateral choices and forebrain neurons able to prefer either side [s:002][s:025].
- **The Trick:** The experimenters used a two-alternative unforced choice task where the same visual stimulus could lead to a left turn, a right turn, or no action at all, which allowed them to dissociate neural correlates of visual stimuli, action initiation, and action selection — something a simple Go/NoGo task cannot do [s:006][s:026].
- **Counterfactual:** Without this multi-alternative design, neurons that fire non-specifically for any movement would be indistinguishable from neurons selective for a specific choice, collapsing the distinction between global action correlates and localized choice coding [s:026].

## 1. What Was the Problem?

It was unknown how neurons mediating perceptual decision-making — processing sensory information, selecting actions, and executing them — are spatially distributed across the brain, and whether they rely on shared or distinct circuits [s:003]. Most prior studies focused on individual regions such as frontal cortex, parietal cortex, basal ganglia, thalamus, cerebellum, and superior colliculus, but neural correlates of movements, rewards, and other task variables had been observed in many regions, including areas previously considered purely sensory [s:003]. A further complication was that successful task performance depends not only on selecting the correct action but also on being engaged in the task in the first place, and it remained unclear whether this context-dependent gating occurs globally or involves multiple brain systems differentially [s:004]. The core challenge was to delineate the spatial distribution of neurons encoding vision, choice, action, and engagement simultaneously, at brain-wide scale [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior studies examined individual brain regions in isolation, making it impossible to map the full spatial landscape of choice, action, and engagement coding [s:003]. Even when activity was observed in multiple regions, a neural signal that merely correlates with action does not necessarily correlate with action selection — a region must contain neurons whose firing selectively predicts the chosen action before the action occurs [s:003]. Simple Go/NoGo tasks cannot distinguish neurons that nonspecifically fire for any action from neurons selective for specific choices, because there is only one possible movement direction [s:026]. Additionally, varying levels of behavioral engagement or vigilance within a task produce varying probabilities of responding promptly and accurately, but the brain-wide neural signature of engagement had not been characterized [s:004]. Recording from enough neurons across enough regions to resolve these distinctions required a new technological and analytical approach [s:008].

## 3. What Solution Worked

The team used Neuropixels probes to record from approximately 30,000 neurons across 42 brain regions in mice performing a visual discrimination task that combined two-alternative forced choice and Go/NoGo designs [s:002][s:006]. Across 92 probe insertions over 39 sessions in 10 mice, they recorded 29,134 neurons, of which 22,458 were localizable to one of 42 brain regions [s:008]. They applied a kernel-fitting approach: each neuron's activity was fit with six stimulus-locked kernels (one per contrast value per side) plus two movement-locked kernels — an Action kernel for any-direction movement and a Choice kernel capturing left-versus-right differences [s:015]. A nested statistical test determined which kernels were required for each neuron, with a false-positive error rate of 0.33% on shuffled data [s:016]. This revealed that neurons encoding vision were confined to a classical visual pathway, neurons encoding action were global, and neurons encoding choice were rare and localized to specific regions [s:017][s:018][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Mice were head-fixed and performed a visual discrimination task where Gabor patches of varying contrast appeared on left and right screens; they earned water reward by turning a wheel toward the higher-contrast side, or by holding still when no stimulus was present [s:006][s:034].
2. Neuropixels probes (384 selectable recording sites per 1 cm shank) were inserted to record simultaneously from hundreds of neurons across multiple brain areas per session, with probe tracks later reconstructed histologically to assign anatomical labels [s:008][s:042].
3. Average activity analysis showed that trial onset triggered widespread activation in nearly all regions when the mouse moved, but this activity failed to propagate globally on Miss trials, especially for ipsilateral stimuli [s:012].
4. Kernel fitting with a nested test isolated Vision, Action, and Choice contributions per neuron, applied only to pre-movement activity to avoid confounding with movement-related firing [s:015][s:016].
5. Vision-encoding neurons were found primarily in classical visual areas (VIS, thalamus, superficial SC), while Action-encoding neurons were spread throughout all recorded regions, and Choice-encoding neurons were rare and restricted to frontal cortex, basal ganglia, higher-order thalamus, motor SC, MRN, and ZI [s:017][s:018][s:019].
6. Midbrain choice-selective neurons (53/54, 98%) preferred contralateral choices, while forebrain choice-selective neurons could prefer either side (19/48, 40% preferred ipsilateral, significantly more than midbrain, p<10⁻⁵) [s:021].
7. Choice signals emerged with indistinguishable timing across forebrain and midbrain regions, confirmed by both population decoding and a novel joint Peri-Event Canonical Correlation (jPECC) analysis [s:020].
8. Pre-stimulus brain-wide activity predicted engagement: subcortical areas showed enhanced activity and neocortical areas showed suppressed activity during engaged (Go) versus disengaged (Miss) trials, with the engagement index differing between Go and Miss trials (paired t-test, p<10⁻⁴) [s:024][s:028].

## 5. Concrete Walkthrough / Core Equation

The paper reports that in midbrain regions, 53 out of 54 choice-selective neurons (98%) preferred contralateral choices, while in forebrain regions, 19 out of 48 (approximately 40%) preferred ipsilateral choices [s:021]. We can verify the reported proportions and the directional asymmetry as a simple algebraic identity [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Midbrain choice-selective neurons: 53/54 contralateral-preferring
midbrain_total = 54
midbrain_contra = 53
midbrain_frac_contra = midbrain_contra / midbrain_total  # should be ~0.98

# Forebrain choice-selective neurons: 19/48 ipsilateral-preferring
forebrain_total = 48
forebrain_ipsi = 19
forebrain_frac_ipsi = forebrain_ipsi / forebrain_total  # should be ~0.396

# Verify midbrain contralateral fraction matches reported 98%
assert np.isclose(midbrain_frac_contra, 53 / 54, atol=1e-10), \
    f"Midbrain contra fraction mismatch: {midbrain_frac_contra}"
assert midbrain_frac_contra > 0.97, "Midbrain contra fraction should be ~98%"

# Verify forebrain ipsilateral fraction matches reported ~40%
assert np.isclose(forebrain_frac_ipsi, 19 / 48, atol=1e-10), \
    f"Forebrain ipsi fraction mismatch: {forebrain_frac_ipsi}"
assert forebrain_frac_ipsi > 0.39, "Forebrain ipsi fraction should be ~40%"

# Verify midbrain suppression rate: 29/54 (54%) showed directionally-opposed activity
midbrain_suppressed = 29
midbrain_frac_suppressed = midbrain_suppressed / midbrain_total
assert np.isclose(midbrain_frac_suppressed, 29 / 54, atol=1e-10), \
    f"Midbrain suppression fraction mismatch: {midbrain_frac_suppressed}"

# Forebrain suppression: 10/48 (21%)
forebrain_suppressed = 10
forebrain_frac_suppressed = forebrain_suppressed / forebrain_total
assert np.isclose(forebrain_frac_suppressed, 10 / 48, atol=1e-10), \
    f"Forebrain suppression fraction mismatch: {forebrain_frac_suppressed}"

print(f"Midbrain contra-preferring: {midbrain_frac_contra:.4f} (reported ~98%)")
print(f"Forebrain ipsi-preferring: {forebrain_frac_ipsi:.4f} (reported ~40%)")
print(f"Midbrain suppressed: {midbrain_frac_suppressed:.4f} (reported ~54%)")
print(f"Forebrain suppressed: {forebrain_frac_suppressed:.4f} (reported ~21%)")
```

## 6. Verification & Where It Breaks

The kernel-fitting nested test achieved a false-positive error rate of 0.33% on shuffled data, providing strong statistical grounding for classifying neurons as Vision-, Action-, or Choice-selective [s:016]. The distinction between midbrain and forebrain choice coding was validated with Fisher's exact tests showing significant differences in both contralateral preference (p<10⁻⁵) and suppression patterns (p<10⁻³) [s:021]. The engagement index prediction of Go versus Miss trials was confirmed with a paired t-test yielding p<10⁻⁴, and this effect could not be fully explained by variability in pupil diameter or overt body movements [s:024]. However, the study's sample sizes (n=10 mice, n=39 sessions, n=29,134 neurons) were not determined with a power analysis [s:030]. The survey omitted cerebellum and brainstem, so whether similar organizing principles govern those regions remains unknown [s:029]. The circuit mechanisms that enforce the observed spatial distribution principles — why midbrain neurons are almost exclusively contralateral while forebrain neurons can prefer either side — were not identified and remain open questions [s:027][s:029].
