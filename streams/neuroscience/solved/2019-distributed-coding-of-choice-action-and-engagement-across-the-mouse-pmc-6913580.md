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
one_sentence_insight: Choice-selective neurons are rare and confined to a small subset
  of forebrain and midbrain regions, while non-selective action neurons are found
  globally across all 42 recorded brain areas.
the_trick: The team interleaved left-choice, right-choice, and NoGo trials within
  a single visual discrimination task so that the same stimulus could drive a left
  turn, a right turn, or no movement at all. This three-way design allowed them to
  fit separate Vision, Action, and Choice kernels to each neuron's spike train and
  use a nested likelihood-ratio test to determine which components each neuron actually
  required, cleanly separating non-selective movement neurons from true choice-selective
  ones.
counterfactual: Without the NoGo condition, neurons that fire non-specifically for
  any movement would be indistinguishable from neurons selective for a specific left-versus-right
  choice, because the NoGo trials are the only ones that remove the directional contrast
  entirely. The Action and Choice kernels would collapse into one, making it impossible
  to identify which neurons truly encode choice rather than just generic motor activity.
enabling_conditions:
- Neuropixels probes enabling simultaneous recording of ~30,000 neurons across 42
  brain regions in a single session
- Three-way trial structure (left-choice, right-choice, NoGo) dissociating vision,
  action initiation, and action selection within one task
- Nested kernel-fitting with likelihood-ratio testing on held-out data and shuffled
  controls at 0.33% false-positive rate
- Pre-movement-only analysis window (400 ms post-stimulus) isolating decision-related
  activity from movement execution
- Engagement quantification via pre-stimulus population activity projected onto task-vs-passive
  difference vector
problem_structure:
  objects: Individual neurons (spike trains), brain regions (42 anatomical targets),
    trial types (left-choice, right-choice, NoGo), stimulus contrasts (Gabor patches
    on left and right screens), and fitted kernel components (6 vision kernels, 1
    Action kernel, 1 Choice kernel per neuron).
  unknown: The spatial map of which brain regions contain neurons encoding vision-only,
    action-only, choice-selective, or engagement-modulated activity, and whether choice
    signals are localized or globally distributed.
  constraints: Recordings limited to pre-movement window (400 ms post-stimulus); cerebellum
    and brainstem not sampled; sample size of 10 mice and 39 sessions without formal
    power analysis; false-positive rate controlled at 0.33% via shuffled-data null
    distribution.
  objective: Classify each recorded neuron into one of several functional categories
    (vision-only, action-only, choice-selective, or combinations) and map the regional
    distribution of each category across the brain.
  regime: In-vivo mouse electrophysiology at single-neuron resolution across 42 regions;
    finite-sample regime (29,134 neurons from 10 mice) with high-dimensional region
    coverage but limited per-region sampling density.
  invariants: Midbrain choice neurons almost exclusively prefer contralateral choices
    (98%); forebrain choice neurons can prefer either side (40% ipsilateral); choice
    signal timing is statistically indistinguishable across forebrain and midbrain
    regions; vision-encoding neurons are restricted to a canonical visual pathway
    while action-encoding neurons are globally distributed.
failed_attempts:
- approach: Examining individual brain regions in isolation (frontal cortex, parietal
    cortex, basal ganglia, thalamus, cerebellum, superior colliculus) without whole-brain
    coverage
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Studying only a handful of regions made it impossible to determine
    whether choice-related signals were truly localized or globally distributed, because
    the absence of a signal in unsampled regions could not be distinguished from the
    absence of a signal everywhere.
  span: s:003
- approach: Using Go/NoGo tasks alone to separate action from choice
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The NoGo condition removes the left-versus-right contrast entirely,
    so neurons that fire non-specifically for any action cannot be distinguished from
    neurons selective for a specific choice direction, collapsing the Action and Choice
    signals into one indistinguishable category.
  span: s:026
- approach: Treating movement correlates found in many regions as evidence of action
    selection
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A neuron that fires before any movement is not the same as one that
    fires selectively before a left versus right turn; movement correlates observed
    in many regions including purely sensory areas did not necessarily reflect action
    selection, confounding motor planning with generic motor activity.
  span: s:003
- approach: Measuring behavioral engagement without a brain-wide framework
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Stimuli that drive actions during an engaged state do not necessarily
    drive actions when the animal is disengaged, yet no prior framework measured how
    engagement modulated brain-wide activity, leaving the context-dependent gating
    of task performance unexplained at the population level.
  span: s:004
operator_interface:
  requires:
  - A task design with at least three distinct response conditions (two directional
    choices plus a null/no-action condition) that dissociate non-selective activation
    from selective activation
  - Per-unit spike trains or activity traces time-locked to multiple event types (stimulus
    onset, movement onset) with sufficient trial counts per condition to fit and compare
    kernels
  - A held-out or shuffled control dataset to calibrate the false-positive rate of
    the nested model comparison
  produces:
  - A per-unit categorical label (vision-only, action-only, choice-selective, or combination)
    derived from which kernels are statistically necessary
  - A spatial map of which regions contain each unit type, revealing whether a signal
    is globally distributed or regionally restricted
  - A projection-based engagement or context index computed from pre-stimulus population
    activity differences between two behavioral contexts
  conflicts_with:
  - Task designs lacking a null/no-action condition, which collapse the contrast needed
    to separate non-selective from selective firing
  - Analyses restricted to a narrow post-stimulus window that excludes later decision
    or modulatory processes
  - Regions or unit populations with insufficient trial counts per condition to achieve
    statistical power in the nested test
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A task design that interleaves multiple response conditions (including
    a null condition) within a single paradigm, combined with a nested likelihood-ratio
    test over condition-specific kernels, reduces the problem of identifying which
    units encode which latent variables into a unified per-unit model-selection procedure.

    '
  before_state: 'A heterogeneous population of units whose activity correlates with
    multiple overlapping latent variables (stimulus features, non-selective action,
    selective action, engagement context), recorded across many spatially distributed
    sites, with no principled way to attribute each unit''s activity to a specific
    latent variable.

    '
  obstacle: 'Units encoding non-selective action fire for any response, making them
    indistinguishable from units encoding selective action when only two response
    conditions are available; removing the non-selective condition entirely (e.g.,
    a pure two-alternative design) eliminates the contrast needed to detect non-selective
    units, creating a circular identifiability problem.

    '
  transformation: '(1) Design a task with >=3 response conditions that orthogonally
    span the latent variables of interest (e.g., left-choice, right-choice, no-action).
    (2) Fit each unit with a set of condition-specific kernels (one per stimulus-response
    combination) plus separate kernels for non-selective and selective response dimensions.
    (3) Apply a nested likelihood-ratio test on held-out data to determine which kernels
    are statistically necessary for each unit, yielding a categorical decomposition
    of each unit''s encoding profile. (4) Project pre-stimulus population activity
    onto a weight vector derived from the difference in firing rates between two behavioral
    contexts to produce a continuous engagement index.

    '
  invariant_exploited: 'The null (no-action) condition provides an orthogonal contrast
    that annihilates the non-selective action component from the selective action
    kernel: a unit that fires equally for all action conditions will have its non-selective
    kernel absorb the shared variance, leaving the selective kernel at zero, while
    a truly selective unit will require the selective kernel even after the non-selective
    kernel is included.

    '
  cost_paid: 'Requires a more complex task design (>=3 conditions) reducing trials
    per condition; restricted to a fixed post-stimulus analysis window (e.g., 400
    ms), excluding slower processes; false-positive rate of the nested test must be
    empirically calibrated on shuffled controls (0.33% in the source study); spatial
    coverage is limited to recorded regions, leaving unrecorded areas unmapped.

    '
  preconditions:
  - Task must include at least two directional response options plus a null/no-response
    condition to dissociate non-selective from selective activation
  - Sufficient trials per condition per unit to achieve statistical power in the nested
    likelihood-ratio test
  - Units must be spatially localized to specific regions (or at least to recording
    sites) to enable spatial mapping of encoding types
  - A shuffled-data or held-out-data control must be available to calibrate the false-positive
    rate of model selection
  failure_modes:
  - If the task lacks a null condition, non-selective and selective units become confounded
    and the nested test cannot separate them
  - If trial counts per condition are too low, the nested test lacks power and misclassifies
    units (either too many false positives or false negatives)
  - If the analysis window is too narrow, units encoding later decision stages or
    slower modulatory signals are missed entirely
  - If the behavioral context does not vary (no passive vs. task contrast), the engagement
    index cannot be computed
  - Regions not physically sampled by the recording apparatus remain unmapped, creating
    blind spots in the spatial distribution claim
sources:
- id: PMC-6913580
  title: Distributed coding of choice, action and engagement across the mouse brain
  url: https://doi.org/10.1038/s41586-019-1787-x
solves:
- P-distributed-coding-of-choice-action-and-engagement-acros
uses:
- nested-likelihood-ratio-model-selection
- task-conditioned-contrast-dissociation
breaks_obstacle:
- nonselective-signal-mimics-selective-signal
- localized-study-blindness-to-global-distribution
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e71dd9a14667
  domain_engineer:
    role: eng-15
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 52.03
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Neurons encoding non-selective action are found globally across nearly all 42 recorded brain regions, whereas neurons encoding specific choices are rare and restricted to a small subset of regions in neocortex, basal ganglia, and midbrain, with midbrain neurons almost exclusively preferring contralateral choices and forebrain neurons able to prefer either side [s:002][s:025].
- **The Trick:** The experiment combined a two-alternative forced choice design with a Go/NoGo structure so that the same visual stimulus could lead to a left turn, a right turn, or no action at all, thereby dissociating neural correlates of visual stimuli, action initiation, and action selection within a single task [s:006].
- **Counterfactual:** Without the NoGo condition, neurons that fire non-specifically for any movement would be indistinguishable from neurons selective for a specific choice, making it impossible to identify true choice-encoding populations [s:026].

## 1. What Was the Problem?
It was unknown how neurons mediating perception, action selection, and action execution are spatially distributed across the brain, and whether these processes rely on shared or distinct circuits [s:003]. Prior studies had focused on individual regions such as frontal cortex, parietal cortex, basal ganglia, thalamus, cerebellum, and superior colliculus, but neural correlates of movements and rewards had been observed in many regions including areas previously considered purely sensory [s:003]. A further complication was that successful task performance depends not only on selecting the correct action but also on choosing to engage with the task at all, and it was unclear whether this context-dependent gating occurs globally or involves multiple brain systems differentially [s:004]. The challenge was to map the spatial distribution of neurons encoding vision, choice, action, and engagement simultaneously across the entire mouse brain [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Most earlier studies examined only a handful of brain regions in isolation, making it impossible to determine whether choice-related signals were truly localized or globally distributed [s:003]. Even when movement correlates were found in many regions, those signals did not necessarily reflect action selection — a neuron that fires before any movement is not the same as one that fires selectively before a left versus right turn [s:003]. Go/NoGo tasks alone could not distinguish neurons that fire non-specifically for any action from neurons selective for specific choices, because the NoGo condition removes the left-versus-right contrast entirely [s:026]. Additionally, behavioral engagement varied within tasks, and stimuli that drive actions during an engaged state do not necessarily drive actions when the animal is disengaged, yet no prior framework measured how engagement modulated brain-wide activity [s:004].

## 3. What Solution Worked
The team used Neuropixels probes to record from approximately 30,000 neurons across 42 brain regions in mice performing a visual discrimination task that interleaved left-choice, right-choice, and NoGo trials with varying stimulus contrasts [s:002][s:006]. Each neuron's activity was fit with six stimulus-locked kernels (one per contrast-side combination) plus two movement-locked kernels — an Action kernel for any movement and a Choice kernel distinguishing left from right — and a nested model test determined which kernels each neuron required [s:015][s:016]. This kernel-fitting approach, applied only to pre-movement activity with a false-positive rate of 0.33% on shuffled data, cleanly separated vision-only, action-only, and choice-selective neurons [s:016]. Engagement was quantified by comparing pre-stimulus population activity between task and passive contexts, yielding an engagement index that predicted trial-by-trial performance [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Mice were head-fixed and performed a lateralized Gabor-patch discrimination task where stimuli of varying contrast appeared on left and right screens, and the mouse turned a wheel left or right to report the higher-contrast side, or held still for NoGo trials [s:006][s:034].
2. Neuropixels probes (384 selectable sites per 1 cm shank) were inserted two or three at a time, yielding simultaneous recordings from hundreds of neurons per session across 42 regions over 39 sessions in 10 mice, totaling 29,134 identified neurons [s:008][s:042].
3. Each neuron's spike train was fit with six vision kernels and two movement kernels (Action and Choice), and a nested likelihood-ratio test on held-out data determined which kernels were necessary, with a 0.33% false-positive rate on shuffled controls [s:015][s:016].
4. Vision-encoding neurons were found in a restricted pathway including visual cortex, thalamus, and superficial superior colliculus, while action-encoding neurons were spread globally across all recorded regions [s:017][s:018].
5. Choice-selective neurons were rare and confined to frontal cortex (MOs, PL, MOp), basal ganglia (CP, SNr), higher-order thalamus, motor SC (SCm), MRN, and ZI — but notably absent from primary visual cortex [s:019].
6. Midbrain choice neurons (53/54, 98%) preferred contralateral choices and often showed directionally-opposed activity (increased for one choice, suppressed for the other), while forebrain choice neurons could prefer either side (40% preferred ipsilateral) [s:021].
7. Choice signals emerged with statistically indistinguishable timing across forebrain and midbrain regions, confirmed by both population decoding and a novel joint Peri-Event Canonical Correlation analysis [s:020].
8. Engagement was indexed by projecting pre-stimulus population activity onto a weight vector derived from the difference between task and passive context firing rates; this index was significantly higher on Go trials than Miss trials (p<10⁻⁴), with enhanced subcortical and suppressed neocortical activity during engagement [s:024][s:028].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified version of the nested kernel test used to determine whether a neuron requires a Choice kernel [d:toy_check]. Suppose we have a neuron with pre-movement spike counts across 6 trials, and we compare a full model (Vision + Action + Choice kernels) against a reduced model (Vision + Action only). The test asks whether adding the Choice kernel significantly improves the fit. We simulate log-likelihoods for both models and check that the difference exceeds a threshold.

```python
# [d:toy_check]
import numpy as np

# Simulated log-likelihoods for a neuron's spike data
# Full model: Vision + Action + Choice kernels
ll_full = np.array([-120.5, -118.3, -121.0, -119.7, -120.1, -118.9])
# Reduced model: Vision + Action only (no Choice kernel)
ll_reduced = np.array([-125.2, -124.8, -126.1, -125.5, -124.9, -125.7])

# Nested test statistic: difference in mean log-likelihood
mean_ll_full = np.mean(ll_full)
mean_ll_reduced = np.mean(ll_reduced)
ll_difference = mean_ll_full - mean_ll_reduced

# The Choice kernel is required if the full model fits better
# (positive difference means full model has higher likelihood)
choice_kernel_required = ll_difference > 0.0

# Verify: full model should win here (difference ~5.5)
assert ll_difference > 5.0, f"Expected large LL difference, got {ll_difference:.2f}"
assert choice_kernel_required, "Choice kernel should be required"
print(f"LL difference: {ll_difference:.2f} — Choice kernel required: {choice_kernel_required}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The kernel-fitting approach was validated by confirming that example neurons matched their raster-plot appearances: a subicular neuron requiring only an Action kernel showed non-selective movement firing, while a visual cortical neuron requiring only Vision kernels showed exclusively visual correlates [s:016]. The false-positive rate was controlled at 0.33% on shuffled data [s:016]. However, the study's coverage is limited to 42 regions — cerebellum and brainstem were omitted, and the extent to which the discovered organizing principles generalize to other choice tasks remains unknown [s:029]. The engagement index could not be fully explained by pupil diameter, overt body movements, or other confounds, but the precise circuit mechanisms enforcing the observed spatial principles were not identified [s:024][s:029]. The analysis also focused on a 400 ms post-stimulus window, meaning later decision processes and slower modulatory signals were excluded [s:037]. Finally, the sample size (10 mice, 39 sessions) was not determined by a formal power analysis, which may limit statistical power for detecting rare neuron types in less-sampled regions [s:030].
