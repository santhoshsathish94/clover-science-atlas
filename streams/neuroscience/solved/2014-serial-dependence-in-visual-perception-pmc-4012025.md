---
schema_version: '2.1'
id: PMC-4012025
kind: solved_problem
title: Serial dependence in visual perception
year: 2014
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a242f75801ce8d1c2ee9d1a7202be9f841188ee81baeddfa1e2c49d5e998dba3
one_sentence_insight: Visual perception is systematically pulled toward the orientation seen seconds earlier,
  revealing a serial dependence that stabilizes perception but cannot be explained by adaptation, priming,
  or motor carryover.
the_trick: The authors isolated serial dependence from confounds by randomizing response-bar start angles
  each trial (eliminating motor carryover), inserting no-response trials (eliminating motor execution),
  and using a two-alternative forced-choice illusion paradigm (eliminating decision-level bias). Together
  these controls proved the attraction is a genuine perceptual shift requiring no explicit recall of past
  stimuli.
counterfactual: Without these controls, one might attribute the attraction effect to negative aftereffects,
  hysteresis in ambiguous stimuli, or statistical artifacts of trial-sequence autocorrelation, all of
  which were explicitly ruled out by the experimental design.
enabling_conditions:
- Suprathreshold unambiguous Gabor stimuli (25% Michelson contrast) presented for 500 ms with ~5 s inter-trial
  interval
- Randomized response-bar start angles eliminating motor serial dependence
- No-response trials confirming perceptual (not motor) origin of the effect
- Two-alternative forced-choice illusion paradigm proving genuine perceptual shift
- Attentional gating via cued-location manipulation isolating spatial attention's role
- Noise patches between stimuli to minimize negative aftereffects
problem_structure:
  objects: Suprathreshold Gabor gratings (oriented sinusoidal patterns) presented sequentially at fixed
    eccentricity, with orientation as the continuous feature dimension. Each trial pairs a current stimulus
    with a previous-trial stimulus whose orientation may differ by an arbitrary angle.
  unknown: The shape, amplitude, and spatial tuning of the perceptual bias function mapping previous-trial
    orientation to current-trial perceptual error, and whether this bias is genuinely perceptual rather
    than motor, decisional, or artifactual.
  constraints: Stimuli are unambiguous and suprathreshold (no perceptual rivalry). Inter-trial interval
    is ~5 seconds (too long for retinal aftereffects). Motor responses must be decoupled from perception.
    Attention must be controlled via cued-location manipulation. Trial order must not introduce statistical
    artifacts.
  objective: Demonstrate and characterize a positive perceptual attraction (serial dependence) toward
    recent stimuli, distinct from negative aftereffects, and prove it is a genuine perceptual phenomenon
    via multiple orthogonal controls.
  regime: Single-trial, short-duration (500 ms), suprathreshold regime with multi-second inter-stimulus
    intervals—distinct from long-exposure statistical learning or retinal adaptation regimes.
  invariants: The derivative-of-Gaussian shape of the error-vs-previous-orientation curve is antisymmetric
    (f(-x) = -f(x)), crosses zero at x=0, and has a single positive and negative peak. The effect is gated
    by spatial attention and follows a Gaussian spatial kernel whose width decreases with lag.
failed_attempts:
- approach: Hysteresis studies using ambiguous or rivalrous stimuli
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior hysteresis work relied on ambiguous or rivalrous stimuli where perception is inherently
    unstable, making it impossible to separate genuine serial dependence from stimulus-level ambiguity
    or bistable switching.
  span: s:007
- approach: Statistical learning paradigms with repeated displays
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Statistical learning effects require repeated displays and long exposure durations, operating
    in a fundamentally different regime from the brief, single-trial influence demonstrated here, so they
    cannot account for the observed serial dependence.
  span: s:017
- approach: Priming explanations based on repetition benefit
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Priming improves reaction time or discriminability for repeated stimuli but does not
    alter the perceived appearance of a simultaneously presented comparison stimulus, so it cannot explain
    the perceptual attraction observed.
  span: s:009
- approach: Chopin and Mamassian long-term aftereffect model
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The reported long-term aftereffects could arise as a statistical artifact of random trial-sequence
    fluctuations combined with negative tilt aftereffects, leaving the genuine perceptual attraction confounded
    with known retinal mechanisms.
  span: s:018
operator_interface:
  requires:
  - A continuous scalar feature space with a well-defined angular or parametric distance metric between
    successive observations
  - A mechanism to randomize or control motor response parameters across trials to isolate perceptual
    from motor contributions
  - A paradigm where the same feature dimension is probed on consecutive trials with controlled inter-trial
    interval
  - Attentional focus held constant (or systematically varied) at the stimulus location across trials
  produces:
  - A derivative-of-Gaussian-shaped antisymmetric bias kernel quantifying the magnitude and spatial tuning
    of serial attraction toward prior observations
  - A continuity field (CF) parameterization describing the spatiotopic region over which perceptual stabilization
    operates
  - A dissociation between perceptual attraction (positive bias) and adaptation (negative bias) as a function
    of attentional state
  conflicts_with:
  - When attention shifts between consecutive trials, the attraction effect vanishes and negative aftereffects
    dominate instead
  - When inter-trial intervals are too short, retinally specific negative aftereffects may confound the
    spatiotopic serial dependence signal
  - When stimuli are ambiguous or rivalrous, serial dependence cannot be distinguished from stimulus-level
    hysteresis
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: temporal_attractor_bias_with_anti_adaptation_dissociation
  abstract_form: 'A sequential observation pipeline applies a derivative-of-Gaussian-shaped antisymmetric
    bias kernel that pulls each current perceptual estimate toward the immediately preceding observation,
    while simultaneously suppressing the canonical negative aftereffect that would otherwise repel the
    estimate away from the prior, with the sign of the bias gated by attentional constancy across trials.

    '
  before_state: 'A sequence of scalar feature estimates, each independently sampled from a noisy perceptual
    channel, with no systematic temporal coupling between consecutive estimates; the expected error distribution
    is zero-mean and symmetric.

    '
  obstacle: 'The perceptual channel''s output is contaminated by at least two opposing temporal biases—negative
    aftereffects (repulsive) and potential serial dependence (attractive)—plus motor hysteresis, decision-level
    priming, and statistical artifacts of trial-sequence autocorrelation, making it impossible to isolate
    any single temporal bias without a paradigm that simultaneously controls all confounds.

    '
  transformation: '(1) Randomize the motor response starting parameter on each trial to eliminate motor
    carryover. (2) Include no-response trials to decouple perceptual bias from motor execution. (3) Use
    a two-alternative forced-choice illusion paradigm to measure perceptual shift independent of decision
    criterion. (4) Fit the trial-by-trial error as a function of the previous-trial feature value with
    a derivative-of-Gaussian kernel y = a·x·exp(−(w·x)²), extracting amplitude and width parameters. (5)
    Gate by attentional state: hold or shift attention across trials to toggle between positive (attraction)
    and negative (aftereffect) bias regimes.

    '
  invariant_exploited: 'The antisymmetry of the derivative-of-Gaussian kernel (f(−x) = −f(x)) guarantees
    that the bias is zero when the previous and current stimuli are identical, peaks at a finite offset
    x = 1/(w√2), and reverses sign for stimuli on the opposite side—encoding a stable continuity field
    rather than a uniform shift. The attentional gating acts as a binary switch that flips the sign of
    the temporal coupling, exploiting the known dissociation between retinotopic adaptation (retinally
    specific) and spatiotopic perceptual stabilization.

    '
  cost_paid: 'Serial dependence introduces a systematic perceptual bias of amplitude ~8–9° in orientation
    estimation, reducing discriminability for small inter-trial differences (measured as shallower psychometric
    slopes in the 2AFC paradigm). This is a precision-for-stability tradeoff: the continuity field stabilizes
    perception over time at the cost of increased error for genuinely small changes, potentially contributing
    to change blindness.

    '
  preconditions:
  - Stimuli must be suprathreshold and unambiguous (not rivalrous or bistable) to avoid conflating serial
    dependence with perceptual hysteresis
  - Inter-trial interval must be long enough (~5 s) to minimize retinal negative aftereffects while remaining
    short enough for temporal coupling
  - The probed feature dimension must be continuous and metric (e.g., orientation angle) so that a meaningful
    angular distance exists between consecutive trials
  - Noise masking (e.g., noise patches post-stimulus) must be applied to suppress residual negative aftereffects
    that would oppose the attraction signal
  failure_modes:
  - When attention shifts between consecutive trials, the attraction effect vanishes and a trend toward
    negative aftereffect emerges (P = 0.059), collapsing the continuity field
  - When inter-stimulus orientation differences are very large, the derivative-of-Gaussian kernel approaches
    zero and serial dependence does not impair detection of large changes, but the effect may still contribute
    to change blindness for small, unnatural changes
  - The effect is specific to spatiotopic (not retinotopic) representations; if the paradigm inadvertently
    locks to retinal coordinates (e.g., via eye movements), the continuity field mapping breaks down
sources:
- id: PMC-4012025
  title: Serial dependence in visual perception
  url: https://doi.org/10.1038/nn.3689
solves:
- P-serial-dependence-in-visual-perception
uses:
- serial-parallel-search-mode-dichotomy
breaks_obstacle:
- serial-dependence-confounded-by-motor-decision-memory
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 55.22
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Perceived orientation of a suprathreshold Gabor is systematically attracted toward the orientation seen on the previous trial, even seconds later, revealing a serial dependence in visual perception that cannot be explained by adaptation, priming, or motor carryover [s:004].
- **The Trick:** The authors isolated serial dependence from confounds by randomizing response-bar start angles (eliminating motor carryover), testing no-response trials (eliminating motor execution), using a two-alternative forced-choice illusion paradigm (eliminating decision-level bias), and demonstrating that explicit recall of past stimuli is unnecessary for the effect [s:006][s:008][s:007].
- **Counterfactual:** Without these controls, one might attribute the attraction effect to negative aftereffects, hysteresis in ambiguous stimuli, or statistical artifacts of trial-sequence autocorrelation—all of which were explicitly ruled out [s:007][s:018].

## 1. What Was the Problem?
The visual system adapts to environmental properties like orientation, which optimizes sensitivity to change via negative aftereffects [s:002]. However, the physical world is largely stable and continuous, making the recent past a good predictor of the present [s:002]. The question was whether the visual system introduces a positive bias—serial dependence—that pulls current perception toward recent input, thereby stabilizing perception over time [s:003]. No prior work had demonstrated serial dependence in perception of unambiguous, suprathreshold stimuli presented seconds apart [s:004]. The bottleneck was distinguishing genuine perceptual attraction from known confounds: motor hysteresis, negative aftereffects, priming, explicit memory, or statistical artifacts of trial ordering [s:007][s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on hysteresis used ambiguous or rivalrous stimuli where perception is inherently unstable, making it impossible to separate genuine serial dependence from stimulus-level ambiguity [s:007][s:017]. Statistical learning effects require repeated displays and long exposure durations, which differ from the brief, single-trial influence demonstrated here [s:017]. Priming improves reaction time or discriminability for repeated stimuli but does not alter the perceived appearance of a simultaneously presented comparison stimulus [s:009][s:020]. Chopin and Mamassian reported long-term aftereffects that could arise as a statistical artifact of random trial-sequence fluctuations combined with negative tilt aftereffects [s:018]. The critical gap was the absence of a paradigm using unambiguous stimuli with controls that simultaneously eliminated motor, decision, memory, and artifact explanations [s:004][s:007].

## 3. What Solution Worked
The authors designed a series of five experiments using suprathreshold (25% Michelson contrast) Gabor stimuli presented for 500 ms, separated by approximately five seconds [s:005][s:024]. Experiment 1 established serial dependence via an orientation adjustment task with randomized response-bar start angles [s:005][s:006]. Experiment 2 eliminated motor confounds by including no-response trials, confirming serial dependence persists without prior motor execution (amplitude ±8.75°, s.d. = ±0.93°, P = 5×10⁻⁶) [s:006]. Experiment 3 used a two-alternative forced-choice illusion paradigm showing that serial dependence shifts the point of subjective equality, proving a genuine perceptual illusion [s:008]. Experiment 4 demonstrated attentional gating: serial dependence occurred only when the cued location remained constant across trials [s:010]. Experiment 5 mapped spatial tuning, showing a Gaussian spatial kernel with standard deviation of 15.2° for one-back trials [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Subjects viewed Gabor gratings (25% Michelson contrast, 0.33 cycles/degree spatial frequency, 1.5° s.d. Gaussian envelope) for 500 ms at 6.5° eccentricity, followed by noise patches to minimize negative aftereffects [s:024][s:026].
2. Subjects adjusted a response bar to report perceived orientation; the bar started at a random angle each trial, eliminating motor serial dependence [s:006][s:024].
3. Trial-by-trial errors (reported minus true orientation) were plotted against the orientation difference between current and previous trials, revealing a derivative-of-Gaussian (DoG) shaped attraction curve with amplitude ±8.19° [s:005][s:028].
4. In no-response trials, serial dependence amplitude was ±8.75° (s.d. = ±0.93°, P = 5×10⁻⁶), confirming the effect is perceptual, not motor [s:006].
5. In the 2AFC illusion paradigm, an "inducer" Gabor shifted the point of subjective equality, and separating trials by inducer direction improved discrimination slopes, proving serial dependence reduces discriminability rather than improving it (unlike priming) [s:008][s:009].
6. Attention modulated the effect: when the cued location changed between trials, serial dependence vanished and a trend toward negative aftereffect emerged (P = 0.059) [s:010].
7. Spatial tuning followed a Gaussian kernel with standard deviation of 15.2° for one-back trials and 8.6° for two-back trials (P = 2×10⁻⁷ for the width difference) [s:011].
8. The continuity field (CF) describes the spatial region within which perception is attracted toward previous stimuli, facilitating perceptual continuity over time [s:013][s:022].

## 5. Concrete Walkthrough / Core Equation

The core equation is the derivative-of-Gaussian (DoG) fit to the error-vs-previous-orientation curve [d:toy_check]. The formula is y = ax·exp(−(wx)²), where x is the relative orientation of the previous trial, a is the amplitude of the curve peaks, and w controls the width [s:028]. Below is a deterministic verification that the DoG function produces the expected antisymmetric shape with a single positive peak and a single negative peak, and that the peak amplitude occurs at x = 1/(w√2):

```python
# [d:toy_check]
import numpy as np

def dog(x, a, w):
    """Derivative-of-Gaussian: y = a * x * exp(-(w*x)**2)"""
    return a * x * np.exp(-(w * x)**2)

# Parameters from Experiment 1: amplitude ~8.19 degrees [s:005]
a = 8.19
w = 0.05  # arbitrary width parameter for shape verification

# Verify antisymmetry: f(-x) = -f(x)
x_test = np.array([10.0, 20.0, 30.0])
assert np.allclose(dog(-x_test, a, w), -dog(x_test, a, w)), "DoG must be antisymmetric"

# Verify peak location: maximum at x = 1/(w*sqrt(2))
x_peak = 1.0 / (w * np.sqrt(2))
assert np.isclose(dog(x_peak, a, w), a * x_peak * np.exp(-0.5)), "Peak value mismatch"

# Verify peak is a maximum (second derivative negative at x_peak)
h = 1e-6
d2 = (dog(x_peak + h, a, w) - 2*dog(x_peak, a, w) + dog(x_peak - h, a, w)) / h**2
assert d2 < 0, "Must be a maximum at x_peak"

# Verify zero-crossing at x=0
assert np.isclose(dog(0.0, a, w), 0.0), "DoG must be zero at x=0"
```
[d:toy_check]

## 6. Verification & Where It Breaks
Serial dependence was verified across multiple controls: it persists without motor responses (Experiment 2), produces a genuine perceptual illusion measurable via 2AFC (Experiment 3), is gated by attention (Experiment 4), and shows spatial tuning consistent with a continuity field kernel [s:006][s:008][s:010][s:011]. The effect does not occur when stimulus orientation changes dramatically between trials, suggesting it does not impair detection of large changes [s:021]. However, serial dependence may contribute to change blindness for small, unnatural changes in object properties [s:021]. The effect is distinct from negative aftereffects, which require longer stimulus durations and are retinally specific rather than spatiotopic [s:014]. The labeled-line model confirms that serial dependence is consistent with known neural mechanisms such as gain changes or tuning shifts in orientation-selective channels [s:016]. The phenomenon breaks down when attention shifts between trials, at which point negative aftereffects dominate instead [s:010][s:014].
