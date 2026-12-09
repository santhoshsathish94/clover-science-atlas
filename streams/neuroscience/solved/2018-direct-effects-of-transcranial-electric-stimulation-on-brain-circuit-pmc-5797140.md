---
schema_version: '2.1'
id: PMC-5797140
kind: solved_problem
title: Direct effects of transcranial electric stimulation on brain circuits in rats
  and humans
year: 2018
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 690bcf6667c2059ac28e8c691effe8c0584e018fe2770b0ce11c7a26023fd1f5
one_sentence_insight: Scalp-applied transcranial electric stimulation loses roughly
  75% of its current to soft tissue and skull, requiring at least 1 mV/mm intracerebral
  field to directly alter neuronal spiking.
the_trick: The authors designed an Intersectional Short Pulse (ISP) method that fires
  brief microsecond-width pulses sequentially through multiple independently programmable
  electrode pairs, exploiting the neuron's ~10 ms membrane time constant so that neurons
  at the intersection of current-flow axes integrate all stimuli while off-target
  neurons receive only partial input. Because ISP's high-frequency short pulses do
  not saturate EEG amplifiers, simultaneous stimulation and recording became possible
  for the first time, enabling direct demonstration of phase-dependent alpha modulation
  in humans.
counterfactual: Without ISP, conventional alternating-current protocols saturate EEG
  amplifiers with artifacts thousands of times larger than the neural signal, making
  it impossible to distinguish genuine brain responses from residual stimulation artifacts.
  Additionally, conventional currents below 2 mA cannot reach the ~1 mV/mm threshold
  needed to bias local circuits, leaving therapeutic parameters as guesswork.
enabling_conditions:
- Direct intracerebral voltage-gradient measurements in vivo (rat) and ex vivo (human
  cadaver) quantifying tissue-layer attenuation
- Neuron membrane time constant (~10 ms) long enough to temporally integrate sequentially
  delivered short pulses
- Multiple independently programmable electrode pairs enabling spatially asymmetric
  current configurations
- Short-pulse waveform (2.5–10 µs) whose high-frequency content avoids saturating
  EEG/MEG amplifiers
- Linear ohmic tissue conductivity allowing predictable current-scaling predictions
  across layers
problem_structure:
  objects: Scalp-applied electric currents, layered tissue conductivities (skin, subcutaneous
    fat, skull, cerebrospinal fluid, cortex), intracerebral voltage gradients, neuronal
    membrane potentials, and multi-electrode stimulation configurations.
  unknown: The minimum intracerebral electric-field gradient (mV/mm) required to directly
    depolarize or hyperpolarize neuronal membranes, the fraction of scalp current
    that survives each tissue layer, and a stimulation protocol that spatially focuses
    induced fields to a target region while remaining compatible with simultaneous
    EEG recording.
  constraints: Approximately 75% of scalp-applied current is shunted by soft tissue
    and skull before reaching cortex; skull serial resistance varies with thickness;
    tissue conductivity is linear (ohmic) but differs between postmortem and in vivo
    states; EEG amplifiers saturate when electric fields exceed artifact thresholds;
    scalp charge density is bounded by pain and sensation limits.
  objective: Determine the minimum field strength reaching cortical neurons, design
    a stimulation waveform that spatially focuses induced fields to a target brain
    region, and demonstrate direct neuromodulation simultaneously with EEG recording.
  regime: In vivo rat somatosensory/visual cortex and human cadaver and living human
    scalp; quasi-static electric fields in the 0–10 mA applied-current range; frequencies
    low enough for membrane integration but pulse-based to avoid amplifier saturation.
  invariants: Ohmic linearity of tissue conductivity (voltage gradient scales linearly
    with applied current); approximately constant ~75% attenuation fraction across
    tissue layers; neuron membrane time constant ~10 ms provides a fixed temporal
    integration window independent of stimulation configuration.
failed_attempts:
- approach: Conventional alternating-current transcranial alternating current stimulation
    (tACS) with simultaneous EEG recording
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Large electric fields induced by conventional tACS saturated EEG,
    MEG, and BOLD recording amplifiers, producing stimulus artifacts several thousand-fold
    larger than the scalp signal itself, making it impossible to distinguish genuine
    neural entrainment from residual artifacts or harmonics.
  span: s:006
- approach: Computational models of current flow through scalp and skull to estimate
    intracerebral field strength
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Computational models relied on uncertain assumptions about tissue
    conductivity values that had never been directly measured in vivo or in human
    cadavers, leaving researchers unable to determine whether conventional currents
    below 2 mA could ever produce the ~1 mV/mm field needed to affect neuronal firing.
  span: s:020
- approach: Low-current conventional tDCS/tACS protocols (below 2 mA applied scalp
    current)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Because approximately 75% of scalp-applied current is attenuated
    by soft tissue and skull shunting, currents below 2 mA produce intracerebral gradients
    well under the ~1 mV/mm threshold required to directly alter neuronal spiking,
    meaning claimed effects could only arise through indirect peripheral pathways
    or placebo mechanisms.
  span: s:039
operator_interface:
  requires:
  - A passive medium with a low-pass temporal integration window (time constant τ)
    that sums sub-threshold inputs over a window >> individual pulse duration
  - Multiple independently addressable input ports whose field contributions can be
    geometrically arranged to intersect at a target region
  - A linear (ohmic) transmission medium with quantifiable attenuation, so that applied
    intensity can be calibrated to reach a threshold at the target
  - Pulse duration and repetition rate chosen so that the duty cycle keeps peak instantaneous
    amplitude below the recording amplifier saturation limit
  produces:
  - Spatially focused sub-threshold field modulation at the intersection of multiple
    input axes, with off-target regions receiving only partial (non-integrating) input
  - '{''Simultaneous recording compatibility'': ''the high-frequency short-pulse waveform
    does not saturate recording amplifiers, enabling concurrent measurement of system
    response''}'
  - A calibrated input-intensity-to-target-field-strength mapping accounting for medium
    attenuation
  conflicts_with:
  - Target region geometry incompatible with available electrode placement (no feasible
    intersection point)
  - Medium attenuation so high that required input intensity exceeds safety or comfort
    thresholds at the entry surface
  - System integration window τ too short relative to pulse delivery rate, preventing
    temporal summation at the target
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: temporal_intersectional_focusing
  abstract_form: 'Sequentially deliver brief sub-threshold pulses through multiple
    independently controlled input ports, exploiting a passive medium''s temporal
    integration window so that only elements at the geometric intersection of all
    input axes receive summed supra-threshold input, while off-target elements receive
    non-integrating partial input.

    '
  before_state: 'A single-channel input applied through a lossy medium delivers a
    spatially diffuse field below the activation threshold at every target element;
    simultaneous recording is impossible because the input amplitude saturates the
    measurement channel.

    '
  obstacle: 'The lossy medium attenuates ~75% of applied input before it reaches the
    target layer, so conventional single-channel protocols cannot deliver supra-threshold
    field strength at the target without exceeding surface safety limits; additionally,
    the large continuous field required for conventional stimulation saturates recording
    amplifiers, preventing concurrent measurement of system response.

    '
  transformation: 'Decompose the stimulation into K brief pulses (duration << τ) delivered
    sequentially through K independently programmable electrode pairs arranged in
    spatially asymmetric configurations. At the intersection of all K current-flow
    axes, the medium''s integration window (τ ≈ 10 ms) sums the sub-threshold contributions
    into a supra-threshold effective field. Off-target elements, receiving only a
    subset of the K beams, remain below threshold. The high pulse repetition rate
    and short duration keep the instantaneous duty cycle low enough to avoid amplifier
    saturation, enabling simultaneous recording.

    '
  invariant_exploited: 'Linear superposition of sub-threshold field contributions
    within the medium''s temporal integration window τ: the membrane potential integrates
    inputs arriving within ~τ, so K pulses delivered faster than τ sum linearly at
    the intersection while off-target elements (receiving fewer beams) do not reach
    threshold.

    '
  cost_paid: '~75% of applied current is lost to medium attenuation (skin/soft-tissue
    shunting and serial resistance), requiring ~3–4× higher surface intensity than
    the target threshold alone would suggest; surface charge density at effective
    intensities produces adverse sensory effects (skin irritation, vestibular reactions);
    the method modulates activity only during stimulation with no reported post-stimulation
    aftereffect; spatial focusing with only K=3 electrode pairs remains coarse, requiring
    ~32 electrodes for finer resolution.

    '
  preconditions:
  - Medium attenuation factor is approximately constant and quantifiable (ohmic/linear
    regime)
  - Target elements possess a temporal integration window τ sufficiently long relative
    to inter-pulse interval to enable summation
  - Multiple input ports can be placed to create a geometric intersection at or near
    the target region
  - Recording amplifier bandwidth and saturation limit accommodate the high-frequency
    short-pulse waveform
  failure_modes:
  - If medium attenuation is highly variable or nonlinear (e.g., tissue heterogeneity,
    anisotropy from structural boundaries), the calibrated input-to-target mapping
    breaks down and focusing degrades
  - If the temporal integration window is too short relative to pulse delivery rate,
    summation fails and no element reaches threshold
  - If required surface intensity exceeds safety or comfort limits (as observed with
    only 3 electrode pairs), the method cannot be deployed at effective doses
  - If electrode geometry cannot produce a feasible intersection at the target (e.g.,
    deep or laterally displaced targets), spatial focusing is lost
  - No lasting aftereffect: if the target must remain modulated after stimulation
      ceases, this operator alone is insufficient
sources:
- id: PMC-5797140
  title: Direct effects of transcranial electric stimulation on brain circuits in
    rats and humans
  url: https://doi.org/10.1038/s41467-018-02928-3
solves:
- P-direct-effects-of-transcranial-electric-stimulation-on-b
uses: []
breaks_obstacle:
- amplifier-saturation-by-stimulus-artifact
- spatial-focusing-of-through-tissue-electric-stimulation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: fb957e4d49a5
  domain_engineer:
    role: eng-15
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.27
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Scalp-applied transcranial electric stimulation loses roughly 75% of its current to soft tissue and skull before reaching the brain, meaning conventional protocols deliver far too little field strength to directly alter neuronal spiking, and at least 1 mV/mm voltage gradient is necessary to affect neuronal spiking and subthreshold currents in vivo [s:002][s:037].
- **The Trick:** The authors designed an "Intersectional Short Pulse" (ISP) stimulation method that exploits the neuron's ~10 ms membrane time constant to temporally integrate multiple rapidly rotating electric field "beams," so that neurons at the cross-section of current flow axes receive summed depolarization while off-target neurons do not, all while keeping scalp charge density and sensation relatively low [s:002][s:015][s:040].
- **Counterfactual:** Without ISP, conventional tACS or tDCS protocols produce large artifact contamination that prevents simultaneous EEG recording, and the currents typically used (below 2 mA) are insufficient to reliably reach the 1 mV/mm threshold needed to bias local circuits—requiring at least 4–6 mA applied to the scalp in humans [s:006][s:039][s:041].

## 1. What Was the Problem?

Transcranial electric stimulation (TES) is widely used to influence brain activity, but it remained fundamentally unclear whether commonly used protocols actually affect neuronal spiking directly or only through indirect peripheral pathways such as activation of nerves, retina, vestibular apparatus, astrocytes, or placebo effects [s:004]. For therapeutic applications—such as terminating epileptic seizures—neurons must be affected promptly and in a regionally constrained manner, which requires knowing exactly how much current reaches the brain and how to focus it spatially [s:005]. The core problem was threefold: (1) nobody had measured the actual voltage gradients reaching brain tissue through intact scalp and skull in vivo or in human cadavers; (2) conventional stimulation protocols could not be simultaneously recorded because large electric fields saturated EEG amplifiers; and (3) there was no method to spatially focus scalp-applied currents to a target brain region [s:006][s:007]. Without solving these three issues, TES remained a technique whose mechanisms were debated rather than understood, and whose therapeutic parameters were essentially guesswork [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two major bottlenecks blocked progress. First, large electric fields induced by conventional alternating current TES (tACS) saturated EEG, MEG, and BOLD recording amplifiers, making it impossible to measure brain responses during stimulation without removing massive stimulus artifacts that were several thousand-fold larger than the scalp signal itself [s:006]. This meant that claimed brain rhythm entrainment effects could be contaminated by residual artifacts or harmonics rather than reflecting genuine neural responses [s:006]. Second, nobody had directly quantified how much scalp-applied current actually survived attenuation through skin, subcutaneous tissue, and skull to reach cortical neurons. Computational models existed but relied on uncertain assumptions about tissue conductivity [s:020][s:038]. The scalp and subcutaneous tissue functioned as an effective shunt, reducing applied current intensity by at least 50%, and the serial resistance of the skull further reduced current flow by another 10–25% depending on skull thickness [s:038]. Without knowing these attenuation factors, researchers could not determine whether conventional currents (typically below 2 mA) could ever produce the ~1 mV/mm field strength needed to affect neuronal firing [s:039].

## 3. What Solution Worked

The authors deployed a three-part solution. First, they performed direct intracerebral measurements in anesthetized rats using implanted 6×5 electrode matrices and in human cadaver brains using 36 custom-made multisite electrodes (198 recording sites total), quantifying exactly how much current survived each tissue layer [s:009][s:020]. They found that approximately 75% of scalp-applied current was attenuated by soft tissue and skull, and that at least 1 mV/mm voltage gradient was necessary to affect neuronal spiking and subthreshold currents [s:002][s:010]. Second, they designed the Intersectional Short Pulse (ISP) stimulation method: brief pulses (2.5 or 10 µs pulse width) delivered sequentially through multiple independently programmable electrode pairs, exploiting the neuron's ~10 ms membrane integration window to spatially focus induced fields at the intersection of current flow axes [s:015][s:040]. Third, because ISP's high-frequency short pulses did not saturate recording amplifiers, they could simultaneously record EEG in human subjects during stimulation and demonstrate that ISP at 4.5–7.5 mA reliably modulated occipital alpha wave amplitude in a phase-dependent, hemisphere-specific manner [s:027][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Quantify tissue attenuation:** In human cadavers, subcutaneous stimulation (skull with scalp removed) elicited several-fold larger intracerebral gradients than transcutaneous stimulation, and extrapolation indicated approximately 6 mA transcutaneous current was needed to induce 1 mV/mm intracerebral electric field [s:021][s:022]. Approximately three-quarters of scalp-applied current was lost to shunting by skin/soft tissue and serial resistance of skull [s:024][s:038].

2. **Establish minimum field threshold in vivo:** Intracellular recordings in rat visual cortex showed that subcutaneous stimulation at 50 µA induced ~1 mV/mm fields sufficient to produce linear depolarization/hyperpolarization of membrane potential (R = 0.97, P < 0.001) and predictable changes in firing rate (R = 0.95, P < 0.001) [s:010][s:012].

3. **Design ISP focusing:** Multiple electrode pairs deliver short pulses sequentially with spatially asymmetric configurations; neurons at the intersection of beams integrate all stimuli due to their ~10 ms membrane time constant, while off-target neurons receive only partial input [s:014][s:015].

4. **Validate spatial selectivity in rats:** Of 18 ISP-driven hippocampal neurons, 8 (44%) responded differentially to left vs. right ISP configurations, compared to only 1 of 10 DC-driven neurons (10%) showing lateralized response (P < 0.05) [s:017].

5. **Demonstrate human EEG modulation:** ISP at 6 and 7.5 mA produced significant phase-dependent alpha amplitude modulation (P < 0.001) in 19 healthy human subjects, with effects alternating in phase between hemispheres according to current direction [s:026][s:027].

6. **Rule out peripheral confounds:** Shuffled ISP (adjacent electrodes with opposite polarity, canceling brain effects but increasing skin sensation) produced no significant alpha modulation, and abdominal stimulation produced no effect, confirming that EEG changes reflected direct brain stimulation rather than arousal or sensory artifacts [s:032][s:033][s:034].

## 5. Concrete Walkthrough / Core Equation

The key algebraic relationship from this paper is the linear (ohmic) voltage–current relationship through tissue layers. The paper establishes that approximately 75% of scalp-applied current is attenuated, meaning only ~25% reaches the brain. If ~6 mA transcutaneous current induces 1 mV/mm, then the effective "transmission fraction" through scalp+skull is approximately 25% [s:002][s:021][s:024]. We can verify the linear scaling identity: if subcutaneous 2 mA produces 1 mV/mm, and transcutaneous requires ~3× more current (due to the three-fold slope decrease), then transcutaneous ~6 mA produces 1 mV/mm [s:022][s:023].

```python
# [d:toy_check]
import numpy as np

# Core identity from paper: ~75% of scalp-applied current is attenuated,
# so only ~25% reaches the brain (transmission fraction = 0.25).
# Subcutaneous (skull-only) 2 mA induces 1 mV/mm [s:022].
# Transcutaneous slope is ~3x lower than subcutaneous slope [s:022].
# Therefore transcutaneous needs ~3x more current: 2 mA * 3 = 6 mA [s:021].

# Verify: transmission fraction matches 75% attenuation
transmission_fraction = 0.25
assert abs((1.0 - transmission_fraction) - 0.75) < 1e-10, "Attenuation fraction mismatch"

# Verify: subcutaneous slope (mV/mm per mA)
subcutaneous_current = 2.0   # mA [s:022]
subcutaneous_gradient = 1.0  # mV/mm [s:022]
slope_sub = subcutaneous_gradient / subcutaneous_current  # 0.5 mV/mm per mA

# Verify: transcutaneous slope is ~1/3 of subcutaneous (three-fold decrease) [s:022]
slope_trans = slope_sub / 3.0  # ~0.1667 mV/mm per mA

# Verify: transcutaneous current needed for 1 mV/mm = 1.0 / slope_trans = 6 mA
transcutaneous_current_needed = subcutaneous_gradient / slope_trans
assert abs(transcutaneous_current_needed - 6.0) < 1e-10, \
    f"Expected 6.0 mA, got {transcutaneous_current_needed}"

# Verify: at 6 mA transcutaneous, gradient = 1 mV/mm
gradient_at_6mA = slope_trans * 6.0
assert abs(gradient_at_6mA - 1.0) < 1e-10, \
    f"Expected 1.0 mV/mm, got {gradient_at_6mA}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The paper's findings were verified through multiple independent approaches that converged on consistent conclusions. Intracellular recordings in rats directly confirmed that ~1 mV/mm fields alter membrane potential and spiking [s:012]. Cadaver measurements in 11 human brains with 198 recording sites confirmed the ohmic linear relationship and ~75% attenuation [s:020][s:024]. Human EEG experiments showed that ISP at 4.5–7.5 mA reliably modulated alpha amplitude, consistent with the predicted threshold [s:027][s:041]. The shuffled-ISP control confirmed that effects were not due to peripheral sensory stimulation [s:032]. However, several limitations remain: postmortem tissue conductivity may differ from in vivo tissue (rat comparisons showed in vivo tissue may actually require larger currents due to stronger shunting by better-hydrated tissue) [s:023][s:039]. The ISP method with only three electrode pairs still produced adverse skin effects and vestibular reactions at effective intensities [s:042]. The authors note that cortical anisotropy from gyri and ventricles should be considered in human focusing, and that increasing to 32 electrodes could potentially reduce local currents below skin sensation threshold [s:040][s:042]. Finally, no post-stimulation aftereffects were reported, meaning the technique modulates activity only during stimulation [s:034].
