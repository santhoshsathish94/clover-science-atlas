---
schema_version: '2.1'
id: PMC-5516547
kind: solved_problem
title: 'Restoration of reaching and grasping movements through brain-controlled muscle stimulation in
  a person with tetraplegia: a proof-of-concept demonstration'
year: 2017
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 4789a0da975c0980cc802bccc018516a0f1622bd06874dbc63d50c4ee0a14d12
raw_observation:
  what_was_getting_in_the_way: People with high cervical spinal cord injury (C4, ASIA A) had no volitional
    arm or hand movement, so their only available command channels—sip-and-puff, eye tracking, or residual
    head/neck movements—were unintuitive, scaled poorly for multi-joint control, and interfered with intact
    head and face function [s:005][s:006][s:007].
  what_changed: The participant used two 96-channel intracortical microelectrode arrays in the hand area
    of motor cortex to drive a neural decoder that translated cortical firing rates and high-frequency
    spectral power into command signals for 36 percutaneous FES electrodes stimulating elbow, wrist, hand,
    and shoulder muscles, plus a motorized mobile arm support (MAS) [s:003][s:008][s:009].
  what_moved: The participant achieved 80–100% accuracy on single-joint and multi-joint point-to-point
    target acquisitions and successfully completed 11 of 12 self-paced coffee-drinking attempts in a single
    session, the first combined FES+iBCI demonstration of both reaching and grasping in a person with
    chronic tetraplegia [s:004][s:016][s:020].
one_sentence_insight: A linear decoder mapping two neural features to three continuous movement commands
  can drive multi-joint FES-actuated arm movements with enough accuracy for functional tasks like self-feeding
  [s:010][s:020].
the_trick: Calibrating the decoder with neural data recorded during actual FES-actuated movements rather
  than virtual reality reduced the visual-feedback mismatch that otherwise degraded command accuracy on
  the physical arm [s:014]. The linear decoder extracted two features per electrode—threshold-crossing
  firing rates and 250–3000 Hz spectral power in 20 ms windows—and mapped them to three continuous commands,
  which were then converted to graded pulse widths (0–200 μs) across 36 electrodes via predefined stimulation
  patterns [s:010][s:031]. Daily recalibration accounted for day-to-day neural variability, keeping the
  decoder aligned with the participant's evolving cortical signal [s:010].
counterfactual: Without the iBCI, the participant's residual shoulder girdle motion produced only small,
  uncontrolled elbow jerks and could not move his hand at all, making any goal-directed reaching or grasping
  impossible [s:021]. Without FES-specific calibration, the visual-feedback mismatch between virtual and
  physical arm movements caused neural activity to shift, degrading command accuracy and preventing reliable
  task completion [s:014].
enabling_conditions:
- Two 96-channel intracortical microelectrode arrays implanted in the hand area of the precentral gyrus
  of motor cortex providing 192 recording channels [s:008]
- 36 percutaneous FES electrodes placed in shoulder, elbow, wrist, and hand muscles with fixed 20 mA amplitude
  and 12.5 Hz frequency, variable pulse width 0–200 μs [s:009]
- Motorized mobile arm support (MAS) providing gravitational assistance and motorized humeral ab/adduction
  under cortical command [s:009]
- Daily decoder recalibration at the beginning of each session to account for day-to-day neural variability
  [s:010]
- FES-specific decoder initialization using neural data recorded during actual FES-actuated movements
  rather than virtual reality [s:014]
- Cyclical electrical stimulation exercise of implanted muscles starting 142 days post-implant to improve
  strength, range-of-motion, and fatigue resistance [s:008]
problem_structure:
  objects: 'A high-dimensional mapping from cortical population activity (192 electrodes, each contributing
    two features: threshold-crossing firing rate and 250–3000 Hz spectral power in 20 ms windows) to three
    continuous movement commands, which are then mapped via predefined stimulation patterns to pulse widths
    across 36 percutaneous FES electrodes actuating shoulder, elbow, wrist, and hand muscles plus a motorized
    MAS [s:008][s:009][s:010][s:031].'
  unknown: The linear transformation function (similar to a Kalman filter) that maps neural features to
    three continuous movement commands, and the stimulation-pattern mapping that converts each decoded
    command into appropriate pulse widths across multiple electrodes for coordinated multi-joint action
    [s:010][s:031].
  constraints: The participant has C4 ASIA A complete motor loss below the neck with no sensation, so
    no residual volitional movement or proprioceptive feedback is available [s:007]. FES stimulation is
    constrained to fixed amplitude (20 mA) and frequency (12.5 Hz) with variable pulse width (0–200 μs)
    [s:009]. The decoder must operate in real time with 20 ms feature windows and daily recalibration
    [s:010]. The participant lacks proprioception, requiring continuous visual feedback for meaningful
    movement [s:021].
  objective: Achieve accurate, continuous, multi-joint point-to-point target acquisition (joint angle
    within tolerance for 500 ms hold) and successful completion of functional self-feeding tasks (e.g.,
    coffee drinking, scooping food) via iBCI-commanded FES [s:016][s:020].
  regime: Single human subject with chronic high-cervical SCI (C4, ASIA A), 192-channel intracortical
    recording, 36-channel percutaneous FES, three continuous movement commands, 20 ms neural feature windows,
    daily recalibration regime [s:008][s:009][s:010].
  invariants: The linear decoder structure (Kalman-filter-like mapping from neural features to continuous
    commands) remains fixed within a session, recalibrated daily [s:010]. The stimulation pattern mapping
    from decoded command to pulse width is predefined and linear within each electrode's range [s:031].
    The fixed stimulation amplitude (20 mA) and frequency (12.5 Hz) are invariant; only pulse width varies
    [s:009].
failed_attempts:
- approach: Sip-and-puff, eye tracking, or residual head/neck movement command interfaces for FES
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These command channels were unintuitive, scaled poorly for commanding coordinated multi-joint
    movements, and interfered with intact head and face function, making them incapable of providing the
    high-dimensional continuous control signal needed for simultaneous multi-joint reaching and grasping
    [s:006].
  span: s:006
- approach: Prior iBCI research demonstrating cursor control and robotic-arm control in humans with paralysis
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These systems did not actuate the person's own limb, so they could not restore the embodied
    sensorimotor loop of reaching and grasping with one's own arm [s:006][s:022].
  span: s:006
- approach: Non-human-primate studies showing iBCI-commanded implanted FES for wrist and grasping movements
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These demonstrations were conducted only in temporarily paralyzed animals, leaving open
    whether the approach could bridge to a human with chronic, complete motor loss and the full complexity
    of real musculoskeletal dynamics [s:006].
  span: s:006
- approach: Human iBCI coupled with surface electrical stimulation for assistive hand grasping in a C5/C6
    individual
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The participant still retained volitional shoulder and elbow function, so the system
    did not address the command-channel bottleneck for high-cervical-SCI patients who have no residual
    volitional movement at all [s:006].
  span: s:006
- approach: Surface FES systems as an alternative to implanted-style FES
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Surface FES systems lack a history of widespread long-term clinical adoption compared
    to implanted systems, limiting their viability as a durable solution for chronic tetraplegia [s:024].
  span: s:024
operator_interface:
  requires:
  - A multi-electrode neural recording array with sufficient spatial coverage to isolate population-level
    features encoding distinct motor variables
  - A peripheral actuation system (electrical, mechanical, or otherwise) whose input can be parameterized
    by a small set of continuous command channels
  - A calibration protocol that records neural activity during the same actuation modality that will be
    used at deployment (not a surrogate)
  - Daily recalibration capability to track non-stationary neural signal drift
  produces:
  - Continuous multi-channel command signals derived from neural population features, each mapped to graded
    actuation of a distinct effector
  - Sufficient command fidelity (80–100% single-joint accuracy) for goal-directed sequential multi-joint
    tasks
  conflicts_with:
  - When the actuation system introduces strong nonlinearities (dead zones, saturation) in the command-to-effector
    mapping, linear decoding accuracy degrades disproportionately
  - When the calibration domain differs from the deployment domain (e.g., virtual vs. physical feedback),
    neural activity shifts invalidate the decoder weights
  - When peripheral actuation suffers from fatigue or dynamic coupling between effectors, the open-loop
    linear command mapping cannot compensate without additional feedback
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A linear decoder maps multi-feature neural population activity to a small set of continuous
    command channels, each of which is converted through a calibrated linear gain into graded actuation
    of a distinct physical effector, with daily recalibration and domain-matched initialization to maintain
    accuracy despite non-stationary signals and actuator dynamics.

    '
  before_state: 'A system with intact peripheral actuators but no volitional command pathway: the actuators
    can be electrically or mechanically driven, but no available input channel provides intuitive, high-dimensional,
    continuous control signals that bypass the damaged upstream pathway.

    '
  obstacle: 'The command-channel bottleneck: the number of independent control dimensions required (multiple
    joints, each with continuous gradation) far exceeds the bandwidth and intuitiveness of any residual
    or auxiliary input channel available when the natural descending command pathway is severed.

    '
  transformation: '(1) Extract two complementary features per recording site from a dense neural array
    (threshold-crossing firing rate and high-frequency spectral power in fixed-width temporal windows).
    (2) Apply a linear transformation (Kalman-filter-style) mapping the full feature vector to a small
    set of continuous command channels, each targeting one effector degree of freedom. (3) Convert each
    decoded command to graded actuation via a linear pulse-width (or equivalent) mapping with fixed amplitude
    and frequency. (4) Initialize and recalibrate the decoder using neural data recorded during the actual
    actuation modality (not a surrogate), and recalibrate daily to track signal drift.

    '
  invariant_exploited: 'The linear relationship between population-level neural features and intended
    movement kinematics is approximately stationary over short timescales and is preserved across calibration
    and deployment domains when the calibration domain matches the deployment domain; additionally, the
    linear command-to-actuation gain preserves proportionality (superposition holds within the operating
    range).

    '
  cost_paid: 'Daily recalibration overhead; dependence on continuous visual feedback to compensate for
    absent proprioceptive feedback; nonlinear regions of the actuation mapping create dead zones or overshoot
    that the linear decoder cannot correct; muscle fatigue and inter-joint dynamic coupling introduce
    errors that accumulate over multi-joint sequences; the linear decoder cannot exploit higher-order
    neural features without increasing model complexity and calibration burden.

    '
  preconditions:
  - Dense multi-electrode neural recording from a region encoding the target motor variables
  - Peripheral actuators that respond monotonically and approximately linearly to a single graded command
    parameter within the operating range
  - A calibration protocol that can record neural activity during the same actuation modality used at
    deployment
  - Sufficient daily recalibration to track non-stationary neural signal drift
  - Continuous external sensory feedback (e.g., vision) to compensate for lost proprioception
  failure_modes:
  - Nonlinear actuation regions (dead zones, saturation) cause the linear command-to-actuation mapping
    to produce zero or excessive effector response, dominating single-joint failure modes
  - Calibration-domain mismatch (e.g., calibrating on virtual feedback but deploying on physical actuation)
    shifts neural activity patterns, degrading decoder accuracy
  - Inter-effector dynamic coupling (e.g., one effector's motion perturbing another) violates the assumption
    of independent command channels, causing cascading multi-joint failures
  - Peripheral actuator fatigue reduces effective gain over time, requiring either rest intervals or adaptive
    recalibration
  - Absence of continuous external feedback makes it impossible to correct accumulated positional errors,
    rendering meaningful goal-directed movement impossible
sources:
- id: PMC-5516547
  title: 'Restoration of reaching and grasping movements through brain-controlled muscle stimulation in
    a person with tetraplegia: a proof-of-concept demonstration'
  url: https://doi.org/10.1016/s0140-6736(17)30601-3
solves:
- P-restoration-of-reaching-and-grasping-movements-through-b
uses:
- neural-population-rate-to-command-decoding
- linear-command-to-graded-actuation-mapping
breaks_obstacle:
- high-dimensional-command-channel-bottleneck
- calibration-domain-mismatch
depends_on:
- id: PMC-3640850
  span: s:006
  reason: Prior iBCI robotic-arm control demonstrated the same neural decoding pipeline but actuated an
    external robotic arm rather than the person's own limb via FES; this paper extends that decoder to
    drive implanted-style electrical stimulation of the biological arm.
- id: PMC-261882
  span: s:010
  reason: Parallel linear decoders mapping cortical ensembles to distinct motor variables (the Kalman-filter-style
    architecture) are directly adopted as the decoding backbone for FES command generation.
combines_with:
- PMC-5797140
provenance:
  memory_snapshot_sha: 3ab13d21289e
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.17
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** People with high cervical spinal cord injury (C4, ASIA A) had no volitional arm or hand movement, so they could not command a functional electrical stimulation (FES) system to produce coordinated reaching and grasping; their only available command channels—sip-and-puff, eye tracking, or residual head/neck movements—were unintuitive, scaled poorly for multi-joint control, and interfered with intact head and face function [s:005][s:006][s:007].
- **What Changed:** The participant used two 96-channel intracortical microelectrode arrays in the hand area of motor cortex to drive a neural decoder that translated cortical firing rates and high-frequency spectral power into command signals for 36 percutaneous FES electrodes stimulating elbow, wrist, hand, and shoulder muscles, plus a motorized mobile arm support (MAS) [s:003][s:008][s:009].
- **What Moved:** The participant achieved 80–100% accuracy on single-joint and multi-joint point-to-point target acquisitions and successfully completed 11 of 12 self-paced coffee-drinking attempts in a single session, the first combined FES+iBCI demonstration of both reaching and grasping in a person with chronic tetraplegia [s:004][s:016][s:020].
- **One-Sentence Insight:** A linear decoder mapping two neural features (threshold-crossing rates and 250–3000 Hz spectral power) to three continuous movement commands can drive multi-joint FES-actuated arm movements with enough accuracy for functional tasks like self-feeding [s:010][s:020].
- **The Trick:** Calibrating the decoder with neural data recorded during actual FES-actuated movements (not just virtual reality) reduced the visual-feedback mismatch that otherwise degraded command accuracy on the physical arm [s:014].
- **Counterfactual:** Without the iBCI, the participant's residual shoulder girdle motion produced only small, uncontrolled elbow jerks and could not move his hand at all, making any goal-directed reaching or grasping impossible [s:021].

## 1. What Was the Problem?
High cervical spinal cord injury at C4 (ASIA A) eliminates all descending motor commands below the neck, leaving the person with no volitional glenohumeral, elbow, or hand function and no sensation below the shoulder [s:007]. Functional electrical stimulation (FES) can reanimate paralyzed muscles by applying spatiotemporal patterns of charge-balanced, biphasic, constant-current stimulation through percutaneous electrodes, but FES systems require a command interface [s:005][s:009]. For persons with mid- to low-level cervical SCI who retain volitional shoulder and elbow movements, those residual movements can serve as command signals for FES grasp systems like the Freehand [s:005][s:006]. For persons with high cervical SCI, however, the few available command options—sip-and-puff tubes, eye tracking, or retained head/neck movements—are unintuitive, scale poorly for commanding coordinated multi-joint movements, and interfere with intact head and face function [s:006]. The core problem was therefore a command-channel bottleneck: the muscles could be electrically reanimated, but no intuitive, high-dimensional, continuous control signal existed to coordinate multiple joints simultaneously for reaching and grasping [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior iBCI research in humans with paralysis had demonstrated cursor control and robotic-arm control, but these systems did not actuate the person's own limb [s:006][s:022]. Non-human-primate studies had shown iBCI-commanded implanted FES for wrist and grasping movements, but only in temporarily paralyzed animals [s:006]. A more recent human study used an iBCI coupled with surface electrical stimulation to provide assistive hand grasping to a C5/C6 individual who still retained volitional shoulder and elbow function [s:006]. Surface FES systems, while simpler, lack a history of widespread long-term clinical adoption compared to implanted systems [s:024]. The specific gap for high-cervical-SCI patients was threefold: (1) no continuous, multi-joint command interface existed that bypassed the need for any residual volitional movement; (2) no study had combined an iBCI with implanted-style FES to restore both reaching and grasping in a person with complete loss of arm and hand function; and (3) the dynamics of a real FES-actuated arm—arm mass, muscle contractile properties, inter-joint interactions, and MAS motor dynamics—introduced control difficulties absent in virtual-arm or robotic-arm demonstrations [s:006][s:023][s:036].

## 3. What Solution Worked
The solution combined three components under a single neural decoder [s:009][s:031]. First, two 96-channel microelectrode arrays (Blackrock Microsystems) were implanted in the hand area of the precentral gyrus of motor cortex to record cortical population activity [s:008]. Second, a linear decoder—similar to a Kalman filter—mapped two neural features per electrode (unsorted threshold-crossing firing rates and average spectral high-frequency power in the 250–3000 Hz band, both computed in 20 ms windows) to three continuous movement commands [s:010]. Third, decoded commands drove 36 percutaneous FES electrodes (Synapse Biomedical) delivering fixed-amplitude (20 mA), fixed-frequency (12.5 Hz), variable-pulse-width (0–200 μs) biphasic charge-balanced stimulation to muscles of the shoulder, elbow, wrist, and hand, with stimulation patterns converting each decoded command into the appropriate pulse widths across multiple electrodes [s:009][s:031]. A motorized mobile arm support (MAS) provided gravitational assistance and motorized humeral ab/adduction under cortical command [s:009]. The decoder was recalibrated daily and, critically for functional tasks, was initialized using neural data recorded while the participant observed and attempted FES-actuated movements rather than virtual reality movements, reducing the visual-feedback mismatch [s:010][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Implantation and muscle stimulation setup.** Two 96-channel microelectrode arrays were implanted in the hand area of the precentral gyrus of motor cortex, and 36 percutaneous electrodes were placed in right upper and lower arm muscles to restore finger/thumb (lateral grasp), wrist, elbow, and shoulder movements [s:008]. All implanted muscles were exercised with cyclical electrical stimulation patterns starting 142 days post-implant to improve strength, range-of-motion, and fatigue resistance [s:008].
2. **Neural feature extraction.** From each of the 192 electrodes, the decoder extracted two features: unsorted threshold-crossing firing rates (counting all action potentials in a 20 ms window crossing a preset noise threshold) and average spectral high-frequency power (250–3000 Hz) in a 20 ms window [s:010]. Of the 192 electrodes, features coding for hand opening/closing were found on 15±2 electrodes, elbow flexion/extension on 25±2, wrist flexion/extension on 25±4, and humeral ab/adduction on 27±20 [s:015].
3. **Linear decoding to movement commands.** A linear transformation function, similar to a Kalman filter, mapped the neural features to three movement commands [s:010]. For the FES arm, decoded commands determined the change in percent activation of stimulation patterns associated with elbow, wrist, or hand movements [s:010].
4. **Stimulation pattern mapping.** Each decoded command signal was converted into pulse widths applied to individual FES electrodes via predefined stimulation patterns, enabling coordinated action of multiple electrodes and muscles from a single command [s:031]. The stimulation used fixed current amplitude (20 mA) and frequency (12.5 Hz) with variable pulse duration (0–200 μs); pulse width at a given electrode determined the strength of muscle contraction [s:009].
5. **Daily recalibration and FES-specific calibration.** Decoders were calibrated daily at the beginning of each session to account for day-to-day variability in recorded activity [s:010]. For functional tasks, the decoder was initialized using neural data recorded while the participant observed and attempted FES-actuated (not VR) movements, which worked better because the difference in visual feedback between VR and physical reality caused neural activity to change [s:014].
6. **Task execution and performance.** The participant achieved 80–100% success rates for single-joint point-to-point target acquisitions (maintaining joint angle within tolerance for 500 ms, maximum movement time 8–12 seconds) [s:016]. For the coffee-drinking task, he required 20–40 seconds per attempt and succeeded in 11 of 12 attempts in one session [s:020]. For self-feeding, he consistently scooped forkfuls of mashed potatoes and navigated his hand to his mouth [s:020].
7. **Failure modes were characterized.** For single-joint movements, ~80% of failed trials were due to control interface challenges, predominantly inability to maintain a desired hand grasp posture when decoded commands mapped to highly nonlinear portions of the stimulation pattern [s:018]. For multi-joint movements, control interface challenges contributed to 67% of failures (mainly MAS movements causing undesired motion of other joints), decoding failure to 38%, and muscle fatigue to ~12% [s:019].

## 5. Concrete Walkthrough / Core Equation
The decoder maps neural features to movement commands via a linear transformation, and the stimulation pattern then maps each decoded command to a pulse width for each electrode [s:010][s:031]. A concrete toy example: suppose a single electrode's stimulation pattern maps a decoded command $c \in [0, 1]$ (percent activation) to a pulse width $w$ linearly between a minimum threshold $w_{\min}$ and maximum $w_{\max}$, so that $w = w_{\min} + c \cdot (w_{\max} - w_{\min})$. The paper specifies a pulse-width range of 0–200 μs [s:009]. We verify that at $c = 0$ the pulse width is 0 μs (no stimulation) and at $c = 1$ it is 200 μs (maximum stimulation), and that the mapping is linear at the midpoint. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Stimulation pattern: linear map from command c in [0,1] to pulse width w in [0, 200] us
w_min, w_max = 0.0, 200.0  # from [s:009]: pulse duration 0–200 μs

def command_to_pulse_width(c):
    """Linear stimulation pattern mapping."""
    return w_min + c * (w_max - w_min)

# Verify boundary conditions
assert command_to_pulse_width(0.0) == 0.0, "c=0 should give 0 μs"
assert command_to_pulse_width(1.0) == 200.0, "c=1 should give 200 μs"

# Verify linearity at midpoint
c_mid = 0.5
assert command_to_pulse_width(c_mid) == 100.0, "c=0.5 should give 100 μs"

# Verify superposition: w(c1) + w(c2) - w(0) == w(c1+c2) for c1+c2 <= 1
c1, c2 = 0.3, 0.4
assert np.isclose(command_to_pulse_width(c1) + command_to_pulse_width(c2),
                  command_to_pulse_width(c1 + c2)), "Linearity check failed"
```

This confirms the linear stimulation-pattern identity: the pulse width scales proportionally with the decoded command, which is the core mapping that converts a continuous neural command into a graded muscle contraction [s:009][s:031]. [d:toy_check]

## 6. Verification & Where It Breaks
The system's performance was verified by comparing FES-actuated arm movements to virtual-arm movements under the same decoder, using point-to-point target acquisition tasks with defined angular tolerances (e.g., 43.4°±6.0° for elbow, 24°±3.4° for wrist, 35.8°±5.8° for hand, 41.3°±5.1° for MAS) and a 500 ms hold requirement [s:016][s:033]. The participant achieved 80–100% success rates for single-joint movements, but FES movements were moderately slower and less accurate than virtual-arm movements, likely due to less practice time (15 vs. 65 hours) and the harder control task presented by real musculoskeletal dynamics [s:017][s:023]. The system breaks down in several identifiable ways: (1) muscle fatigue caused ~12% of multi-joint failures, mostly at the elbow and wrist [s:019]; (2) nonlinear portions of stimulation patterns created "dead space" or overshoot regions for hand grasp control, causing ~80% of single-joint failures [s:018]; (3) MAS movements caused undesired motion of other joints, contributing to 67% of multi-joint failures [s:019]; and (4) the participant required continuous visual feedback because lack of proprioception prevented knowledge of arm position, making meaningful movements impossible without sight [s:021]. The authors note that a feedback control system converting higher-level movement commands into lower-level muscle stimulations—incorporating joint angle sensors to reduce movement error—could address these dynamics challenges [s:023].
