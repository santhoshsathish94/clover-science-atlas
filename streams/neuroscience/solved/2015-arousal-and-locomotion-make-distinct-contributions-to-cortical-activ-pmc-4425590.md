---
schema_version: '2.1'
id: PMC-4425590
kind: solved_problem
title: Arousal and Locomotion Make Distinct Contributions to Cortical Activity Patterns
  and Visual Encoding
year: 2015
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9fb65a850c2e4e52f2f5dccf7ff69855e1ec24bcd2f995d6ed7d613a4a1fe2c6
one_sentence_insight: Arousal suppresses spontaneous cortical firing and sharpens
  visual encoding, while locomotion independently drives anticipatory and movement-related
  firing increases in mouse V1.
the_trick: Exploit the natural temporal offset between pupil dilation (arousal proxy)
  and locomotion onset/offset — pupil diameter rises before movement begins and stays
  elevated for ~40 s after it stops — creating epochs where arousal and locomotion
  occur together, separately, or not at all. Subdivide post-locomotion quiescence
  into early, middle, and late windows to track arousal decay without motor confounds,
  then causally induce arousal via air puffs during quiescence to confirm independence.
counterfactual: Without the temporal dissociation between pupil dilation and locomotion,
  the confound between motor feedback and neuromodulatory arousal would remain unresolvable,
  and the suppressive effect of arousal on spontaneous firing would be invisible because
  it is masked by locomotion-driven firing increases.
enabling_conditions:
- Natural temporal offset between pupil dilation and locomotion onset/offset (~40
  s post-locomotion arousal window)
- Simultaneous single-unit and LFP recordings from layers 2–6 of V1 with continuous
  pupil monitoring
- Causal air-puff manipulation to independently induce arousal without locomotion
- Head-fixed running wheel preparation enabling precise locomotion detection and controlled
  arousal induction
problem_structure:
  objects: Simultaneously recorded single-unit firing rates (RS and FS populations),
    local field potentials (LFP power spectra), pupil diameter (continuous arousal
    proxy), and wheel speed (locomotion proxy) from mouse primary visual cortex (V1)
    across defined behavioral epochs.
  unknown: The independent causal contributions of arousal versus locomotion to cortical
    firing rate changes, LFP spectral shifts, and visual encoding quality (SNR and
    noise correlations).
  constraints: Locomotion and arousal are temporally correlated at transition points;
    neurons fire in anticipation of speed changes creating nonlinear speed-firing
    relationships; linear regression with lagged terms cannot fully resolve the confound;
    only male wild-type mice aged 4–6 months used.
  objective: Causally dissociate arousal-driven from locomotion-driven cortical effects
    on firing rates, oscillatory power, and visual encoding fidelity in V1.
  regime: In vivo mouse V1, head-fixed running paradigm, single-unit and LFP recordings
    across quiescent, arousal-only, locomotion-only, and combined epochs.
  invariants: Pupil diameter remains a monotonic proxy for arousal level across all
    behavioral states; the temporal offset between pupil dilation and locomotion is
    consistent; the SNRI formula (FR_stim − FR_ITI)/(FR_stim + FR_ITI) is bounded
    in [−1, +1] and increases when stimulus-driven firing rises and spontaneous firing
    falls.
failed_attempts:
- approach: Epoch-based comparison of quiescent versus locomotion states
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Simply comparing inactive versus active behavioral states could not
    distinguish whether elevated firing during locomotion reflected motor planning,
    visual-motor integration, or neuromodulatory arousal effects, because locomotion
    and arousal are consistently correlated at transition points.
  span: s:005
- approach: Linear regression model Activity(t) = a₁·speed(t) + a₂·pupil_diameter(t)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Neurons fire in anticipation of speed changes, creating a nonlinear
    relationship between locomotion speed and firing rate that a linear model cannot
    capture, making the two predictors statistically inseparable.
  span: s:035
- approach: Adding lagged terms to the linear regression (summing across various lags
    s)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Adding lagged terms only coarsens time resolution without fully resolving
    the confound between arousal and locomotion, leaving the nonlinear anticipatory
    firing relationship unresolved.
  span: s:035
- approach: Noradrenergic and cholinergic pharmacological manipulations to mimic arousal
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These manipulations replicated locomotion-associated cortical changes
    without motor output, suggesting arousal as a confound, but no study had causally
    dissociated the two factors within the same preparation using a naturalistic arousal
    proxy.
  span: s:005
operator_interface:
  requires:
  - Two or more candidate confounded state variables whose temporal dynamics are measurably
    distinct (different onset/offset kinetics)
  - A continuous proxy signal for at least one confounded variable enabling epoch-level
    tracking
  - Sufficient temporal resolution to detect sub-epoch dissociation windows
  produces:
  - Causal attribution of observed effects to each confounded variable independently
  - Isolated epochs where each variable is active while the other is quiescent, enabling
    single-factor causal tests
  conflicts_with:
  - When the two confounded variables share identical temporal kinetics (zero dissociation
    window)
  - When the proxy signal for one variable is itself driven by the other variable's
    activity
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Exploit a measurable temporal offset between two correlated confounded
    processes to create natural dissociation epochs, then apply an independent causal
    perturbation to one process in isolation, enabling attribution of observed effects
    to each process separately.

    '
  before_state: 'Two processes (A, B) are consistently co-active with correlated onset/offset
    times; their individual contributions to an observed outcome cannot be separated
    by epoch-based comparison alone.

    '
  obstacle: 'Temporal confounding: A and B are correlated at transition boundaries,
    and the outcome variable responds nonlinearly to at least one of them, making
    linear or lagged regression models insufficient to disentangle their effects.

    '
  transformation: '(1) Identify a measurable temporal offset in the dynamics of A
    vs B (e.g., A rises before B and decays after B stops), creating epochs where
    A is active without B. (2) Subdivide post-B quiescence into graded sub-epochs
    to track A''s decay. (3) Independently perturb A during B-quiescent epochs via
    an external stimulus, confirming causal direction.

    '
  invariant_exploited: 'The temporal offset (A leads B at onset, A lags B at offset)
    is a structural asymmetry in the dynamics of the two processes that persists even
    when their amplitudes are correlated, providing a natural instrumental variable
    for causal separation.

    '
  cost_paid: 'Requires a continuous, high-temporal-resolution proxy for at least one
    confounded variable; the dissociation window is finite (limited by the temporal
    offset magnitude); the external perturbation used for causal confirmation may
    not fully replicate the natural perturbation''s magnitude or downstream effects.

    '
  preconditions:
  - Two confounded processes must have measurably different temporal kinetics (different
    onset/offset profiles)
  - A continuous proxy signal must exist for at least one process to define dissociation
    epochs
  - The outcome variable must be measurable at sufficient temporal resolution to resolve
    epoch-level differences
  - An independent means of perturbing one process without the other must be available
    for causal confirmation
  failure_modes:
  - If the two processes share identical temporal dynamics (no dissociation window
    exists), the method cannot separate them
  - If the external perturbation only partially replicates the natural perturbation's
    effects, causal attribution remains incomplete
  - If the proxy signal for one variable is itself influenced by the other variable,
    the dissociation epochs are contaminated
  - If the outcome variable has long-lasting residual effects from the confounded
    period, post-dissociation epochs are not clean baselines
sources:
- id: PMC-4425590
  title: Arousal and Locomotion Make Distinct Contributions to Cortical Activity Patterns
    and Visual Encoding
  url: https://doi.org/10.1016/j.neuron.2015.03.028
solves:
- P-arousal-and-locomotion-make-distinct-contributions-to-co
uses:
- elastic-net-penalized-regression
breaks_obstacle:
- temporal_confounding_of_correlated_states
depends_on: []
combines_with:
- PMC-6575512
provenance:
  memory_snapshot_sha: 4b95d16dd472
  domain_engineer:
    role: eng-15
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 58.23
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
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-09
    box: BoxC
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Arousal and locomotion make distinct contributions to cortical activity patterns and visual encoding in mouse V1, with arousal suppressing spontaneous firing and restructuring temporal patterning while locomotion specifically drives anticipatory and movement-related firing increases [s:002][s:031].
- **The Trick:** Exploit the natural temporal dissociation between pupil dilation (arousal proxy) and locomotion onset/offset — pupil diameter rises before locomotion begins and remains elevated for ~40 s after locomotion stops — creating epochs where arousal and locomotion occur together, separately, or not at all, enabling causal dissection [s:009][s:006].
- **Counterfactual:** Without this temporal separation, the confound between motor feedback and neuromodulatory arousal would remain unresolvable, and the suppressive effect of arousal on spontaneous firing would be invisible because it is masked by locomotion-driven firing increases [s:005][s:016].

## 1. What Was the Problem?
Cortical activity in mouse primary visual cortex (V1) differs dramatically between quiescence and locomotion, but it was unclear whether these differences were caused by motor feedback signals or by changes in global arousal levels [s:002][s:003]. Prior studies contrasted inactive versus active behavioral states and found profound differences in firing rates, low-frequency LFP fluctuations, and gamma-band oscillations, yet could not attribute these changes to either locomotion or arousal specifically [s:004]. The most commonly studied active states involve a substantial motor component, making it impossible to determine whether cortical changes reflect motor output or recruitment of neuromodulatory systems that regulate arousal [s:005]. This ambiguity extended to visual encoding: locomotion increases the gain of visual responses, but whether this reflects multimodal motor-visual integration or a general arousal-dependent shift in sensory processing remained unresolved [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was temporal confounding: locomotion onset and pupil dilation (arousal) are consistently correlated at transition points, making it impossible to separate their effects using standard epoch-based comparisons [s:009]. A linear regression model of the form Activity(t) = a₁·speed(t) + a₂·pupil_diameter(t) fails because neurons fire in anticipation of speed changes, creating a nonlinear relationship between locomotion speed and firing rate [s:035]. Even adding lagged terms (summing across various lags s) only coarsens time resolution without fully resolving the confound [s:035]. Previous studies that simply compared quiescent versus locomotion epochs could not distinguish whether elevated firing during locomotion reflected motor planning, visual-motor integration, or neuromodulatory arousal effects [s:005]. Noradrenergic and cholinergic manipulations replicated locomotion-associated cortical changes without motor output, suggesting arousal as a confound, but no study had causally dissociated the two factors in the same preparation [s:005][s:006].

## 3. What Solution Worked
The authors used a three-pronged strategy: (1) analysis of naturally occurring state transitions at locomotion onset and offset, exploiting the temporal offset between pupil dilation and movement to isolate arousal-only epochs [s:006][s:009]; (2) subdivision of post-locomotion quiescence into early (QE, 1–5 s after offset, high arousal), middle (QM, 5–20 s), and late (QL, >40 s, low arousal) epochs to track arousal decay without motor confounds [s:017]; and (3) causal induction of arousal via air puffs delivered during quiescence, producing a 1.6-fold increase in pupil diameter without locomotion [s:024][s:025]. Simultaneous single-unit and LFP recordings from layers 2–6 of V1 in head-fixed running mice (n=88 sessions, 28 mice) with continuous pupil monitoring provided the data [s:008]. This design revealed that arousal suppresses spontaneous firing, reduces low-frequency LFP power (2.5-fold decrease), increases gamma-band power, and improves visual encoding SNR and noise correlations — effects replicated by air puffs in the absence of movement [s:026][s:030][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Mice were head-fixed on a spring-mounted wheel with continuous pupil diameter monitoring via infrared camera, enabling simultaneous tracking of locomotion speed and arousal level [s:008][s:042].
2. Locomotion onset and offset were detected from wheel speed signal statistics with high temporal resolution, defining transition points for analysis [s:008].
3. Pupil diameter was found to increase before locomotion onset and remain elevated for ~40 s after locomotion offset, creating a window of high arousal without movement [s:009].
4. During this post-locomotion high-arousal quiescent window, both RS and FS firing rates decreased rather than increased, demonstrating that arousal suppresses spontaneous firing — the opposite of the locomotion-associated increase [s:016][s:017].
5. LFP low-frequency (1–4 Hz) power showed a strong linear correlation with pupil diameter (Pearson's R = −0.93, p=4.1×10⁻⁵), and gamma power (55–65 Hz) showed a strong positive correlation (Pearson's R = 0.94, p=2.4×10⁻⁶), confirming arousal as the primary driver of LFP spectral shifts [s:011].
6. Air puffs during quiescence causally induced arousal (1.6-fold pupil increase), replicating the 2.5-fold decrease in low-frequency LFP power and a 1.25-fold increase in gamma power, confirming arousal's independent cortical effects [s:025][s:026].
7. Air puffs caused a significant long-lasting decrease in spontaneous firing rates, with suppression particularly strong in RS cells with high burst propensity, and spontaneous-arousal and induced-arousal modulations were significantly negatively correlated across cells [s:027][s:028].
8. Visual encoding SNRI increased and noise correlations decreased following induced arousal without locomotion, demonstrating that arousal alone replicates locomotion's effects on visual encoding [s:030][s:023].
9. In contrast, the anticipatory and movement-period firing rate increases were attributable specifically to locomotion, not arousal, as these increases disappeared when comparing locomotion to the early high-arousal quiescent period [s:019][s:031].

## 5. Concrete Walkthrough / Core Equation
The paper defines a signal-to-noise ratio index (SNRI) for visual encoding: SNRI = (FR_stim − FR_ITI) / (FR_stim + FR_ITI) [s:021]. This is a normalized measure bounded between −1 and +1 that quantifies how strongly a neuron encodes a visual stimulus relative to its spontaneous activity. We verify a key algebraic identity: if arousal increases FR_stim by a factor α and decreases FR_ITI by a factor β (both α, β > 1), then SNRI must increase. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Baseline: FR_stim = 10 Hz, FR_ITI = 5 Hz
FR_stim_base, FR_ITI_base = 10.0, 5.0
SNRI_base = (FR_stim_base - FR_ITI_base) / (FR_stim_base + FR_ITI_base)

# After arousal: FR_stim multiplied by alpha=1.5, FR_ITI divided by beta=2.0
alpha, beta = 1.5, 2.0
FR_stim_aroused = FR_stim_base * alpha
FR_ITI_aroused = FR_ITI_base / beta
SNRI_aroused = (FR_stim_aroused - FR_ITI_aroused) / (FR_stim_aroused + FR_ITI_aroused)

# Verify SNRI increases with arousal
assert SNRI_aroused > SNRI_base, "SNRI must increase under arousal"
# Verify exact values
assert np.isclose(SNRI_base, 1/3), f"Expected 1/3, got {SNRI_base}"
assert np.isclose(SNRI_aroused, (15.0 - 2.5)/(15.0 + 2.5)), f"Expected 12.5/17.5, got {SNRI_aroused}"
# Verify SNRI is bounded in [-1, 1]
assert -1 <= SNRI_base <= 1 and -1 <= SNRI_aroused <= 1
```

## 6. Verification & Where It Breaks
The causal air-puff manipulation provides strong evidence that arousal independently drives LFP spectral shifts, firing rate suppression, and improved visual encoding [s:026][s:030]. The linear relationship between pupil diameter and LFP power (R = 0.94 for gamma, R = −0.93 for low-frequency) provides quantitative validation of pupil diameter as an arousal proxy [s:011]. However, the gamma-band power increase during locomotion (~40%) exceeded the arousal-only increase (~20%), suggesting locomotion contributes additional gamma amplification beyond arousal, possibly through increased local RS and FS cell drive [s:037]. The air-puff arousal effect did not replicate the full gamma increase seen during locomotion, indicating the dissociation is not complete [s:037]. The study used only male wild-type mice aged 4–6 months, and the post-locomotion arousal period (~40 s) may represent a non-standard arousal state influenced by residual motor modulation [s:035][s:041]. The finding that a subset of both RS and FS cells showed enhanced rather than suppressed firing during arousal indicates population heterogeneity that a single-mechanism model cannot fully capture [s:034].
