---
schema_version: '2.1'
id: PMC-5815856
kind: solved_problem
title: Strong Loophole-Free Test of Local Realism
year: 2015
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 71ab064ad07bf8660a49d06a4a371d4f9bc10908c0dad9509765110404e8793a
one_sentence_insight: By simultaneously closing the locality, freedom-of-choice, and fair-sampling loopholes
  with high-efficiency detectors, fast randomness, and spacelike separation, this experiment ruled out
  local realism at p-values as small as 5.9 × 10⁻⁹.
the_trick: The experiment combined three independent technological breakthroughs—superconducting nanowire
  single-photon detectors exceeding 74.7% system efficiency, fast random number generators whose choices
  are fixed before any light-speed signal could reach the other party, and precise GPS-surveyed geometry
  ensuring all critical events are spacelike separated—so that no local hidden-variable model can exploit
  detection inefficiency, subluminal signaling, or setting predictability to fake quantum correlations.
  A martingale-based binomial hypothesis test with pre-determined stopping criteria then converts the
  observed violation into a rigorous p-value without distributional assumptions.
counterfactual: If any single loophole remains open, a local hidden-variable theory can still reproduce
  the observed correlations by exploiting undetected events, signaling between measurement sites, or predicting
  setting choices in advance, making the violation inconclusive. Only the simultaneous closure of all
  three loopholes forces nature itself to abandon local realism.
enabling_conditions:
- System detection efficiencies (74.7% and 75.6%) exceeding the 72.5% fair-sampling threshold via superconducting
  nanowire single-photon detectors
- Fast random number generators (optical phase diffusion, single-photon sampling, pseudorandom sources
  XORed together) producing measurement choices within the spacelike-separation window
- GPS and surveying to sub-meter uncertainty ensuring all four critical events are spacelike separated
- Martingale binomial hypothesis test with pre-determined stopping criteria eliminating post-hoc statistical
  selection
- Polarization-entangled photon source with visibility 0.999 ± 0.001 from PPKTP crystal pumped at 79.3
  MHz
problem_structure:
  objects: Polarization-entangled photon pairs shared between two distant measurement stations (Alice
    and Bob), each choosing among discrete measurement settings and recording binary detection outcomes,
    with joint probability distributions P(outcome_A, outcome_B | setting_A, setting_B).
  unknown: Whether the observed joint probability distribution violates a Clauser-Horne inequality bound
    imposed by local realism, i.e., whether the CH combination exceeds zero with statistical significance.
  constraints: All measurement-setting choices must be spacelike separated from the other party's measurement
    completion; all detection events must be spacelike separated from the other party's setting choice;
    detection efficiency must exceed the fair-sampling threshold; random number generators must be physically
    independent of the photon source properties.
  objective: Demonstrate a statistically significant violation of the Clauser-Horne inequality (CH value
    > 0) with a p-value small enough to reject the local-realism hypothesis, while bounding residual predictability
    ε of the random sources.
  regime: Single-photon-level quantum optics with high-efficiency detection (>72.5% system efficiency),
    macroscopic spacelike separation (tens of meters), and enough accumulated events (millions of pump
    pulses) to achieve nanoscale p-values.
  invariants: Polarization visibility of the entangled source (0.999 ± 0.001); spacelike-separation margins
    between all critical events; detection efficiency thresholds; XOR-combined randomness predictability
    bounded by ε.
failed_attempts:
- approach: Freedman-Clauser experiment (early Bell test with calcium cascade photons)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The experiment demonstrated Bell inequality violation but could not close the locality
    loophole because measurement settings were not changed fast enough to ensure spacelike separation,
    and detector efficiencies were far below the threshold needed to avoid fair-sampling assumptions.
  span: s:006
- approach: Aspect et al. experiments with time-varying analyzers
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: While these landmark experiments demonstrated Bell violations and addressed the locality
    loophole by switching analyzer orientations during photon flight, they still relied on the fair-sampling
    assumption because detector efficiencies were too low, and the freedom-of-choice loophole remained
    open because setting choices were not generated by truly unpredictable fast randomness.
  span: s:006
- approach: Individual loophole closures (locality-only or fair-sampling-only experiments)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Locality and fair-sampling loopholes had been closed individually in different experimental
    systems, but no experiment simultaneously closed all three loopholes, leaving open the possibility
    that a local hidden-variable theory could exploit the unaddressed loophole to reproduce the observed
    correlations.
  span: s:009
operator_interface:
  requires:
  - A bipartite system with two spatially separated parties whose measurement events can be enforced spacelike
    separated
  - A binary-outcome inequality (e.g., Clauser-Horne) whose violation bound is sensitive to detection
    efficiency
  - Access to a randomness source with bounded predictability ε, fast enough to fire within the spacelike-separation
    window
  - Detection system efficiency exceeding the inequality-specific threshold (here >72.5%)
  produces:
  - A statistically significant violation of a local-realism inequality with all major loopholes simultaneously
    closed
  - A p-value upper-bounding the probability that a local hidden-variable model reproduces the observed
    correlations
  conflicts_with:
  - System detection efficiency below the inequality-specific threshold (fair-sampling loophole reopens)
  - Randomness generation latency exceeding the light-travel time between parties (locality loophole reopens)
  - Inability to verify spacetime coordinates of measurement events to sub-lightcone precision
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: simultaneous_loophole_closure_via_spacelike_separation
  abstract_form: 'Simultaneously enforce three independent structural constraints (causal isolation, unpredictability
    of choices, and completeness of observation) on a bipartite correlation experiment so that no single
    escape route remains for a local-realistic model, then apply a distribution-free statistical test
    to certify violation.

    '
  before_state: 'A bipartite correlation experiment where each of three potential escape routes for a
    local-realistic explanation (signaling between sites, predictable setting choices, non-random discarding
    of undetected events) is individually or jointly exploitable, preventing any single experiment from
    ruling out local realism conclusively.

    '
  obstacle: 'Three independent loopholes—locality, freedom-of-choice, and fair-sampling—each permit a
    local hidden-variable model to reproduce apparent violations of a Bell-type inequality. Closing any
    one in isolation is insufficient; closing all three simultaneously requires satisfying mutually incompatible
    engineering constraints (high detection efficiency, fast randomness, and large spatial separation)
    at once.

    '
  transformation: '(1) Enforce spacelike separation of all four critical events by precise geodetic positioning
    and timing so no subluminal signal connects any party''s setting choice to the other''s measurement
    completion. (2) Generate measurement settings from multiple independent fast random sources XORed
    together, with predictability bounded by ε, fired within the causal-isolation window. (3) Achieve
    system detection efficiency above the inequality-specific threshold (72.5%) using high-efficiency
    detectors and tight temporal windows to suppress background, eliminating the fair-sampling assumption.
    (4) Apply a martingale-based binomial hypothesis test with pre-determined stopping criteria to compute
    p-values without distributional assumptions.

    '
  invariant_exploited: 'The Clauser-Horne inequality''s detection-efficiency threshold: when system efficiency
    exceeds a calculable bound (here 72.5%), the inequality holds for all local-realistic models regardless
    of which events are detected, making fair-sampling assumptions unnecessary. The spacelike-separation
    condition enforces that no local-realistic model can coordinate outcomes via subluminal signaling.

    '
  cost_paid: 'Requires extreme engineering precision (sub-meter geodetic positioning, sub-nanosecond timing,
    >72% detection efficiency simultaneously); reduced event rate due to tight temporal windows; residual
    freedom-of-choice loophole bounded but never fully closed (predictability ε > 0); aggregate-pulse
    strategy introduces slot-to-slot fluctuations from device instability.

    '
  preconditions:
  - Two parties separated by a distance D such that the light-travel time D/c is shorter than the total
    latency from randomness generation to measurement completion
  - A Bell-type inequality with a known detection-efficiency threshold below the achievable system efficiency
  - Multiple independent, fast randomness sources whose combined predictability ε is small enough that
    adjusted p-values remain significant
  - Precise spatiotemporal calibration of all critical events to verify spacelike separation post-hoc
  failure_modes:
  - System detection efficiency drops below the inequality-specific threshold, reopening the fair-sampling
    loophole
  - Randomness generation latency exceeds the causal-isolation window, reopening the locality loophole
  - Correlated failure of supposedly independent randomness sources, inflating effective predictability
    beyond ε
  - Timing or positional calibration errors that make claimed spacelike separation unverifiable
  - Background counts or detector afterpulsing that degrade effective efficiency below threshold
sources:
- id: PMC-5815856
  title: Strong Loophole-Free Test of Local Realism
  url: https://doi.org/10.1103/physrevlett.115.250402
solves:
- P-strong-loophole-free-test-of-local-realism
uses:
- spacelike-separation-enforcement
- fast-randomness-generation
- high-efficiency-detection-above-threshold
- martingale-statistical-hypothesis-testing
- aggregate-pulse-rate-boosting
breaks_obstacle:
- locality-loophole
- freedom-of-choice-loophole
- fair-sampling-loophole
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 57.21
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-19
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
- **One-Sentence Insight:** By combining high-efficiency single-photon detectors, fast random number generators, and precise spacelike separation of all measurement events, this experiment achieved a loophole-free violation of local realism with p-values as small as 5.9 × 10⁻⁹ [s:002].
- **The Trick:** The experiment simultaneously closed the locality, freedom-of-choice, and fair-sampling loopholes by ensuring all relevant events are spacelike separated, using fast random number generators triggered in the short time before a signal could travel between parties, and achieving system detection efficiencies (74.7% and 75.6%) well above the 72.5% threshold needed to avoid fair-sampling assumptions [s:014].
- **Counterfactual:** Without closing all three loopholes simultaneously, a local hidden-variable theory could still reproduce the observed correlations by exploiting detection inefficiency, signaling between measurement sites, or predicting setting choices in advance [s:009].

## 1. What Was the Problem?
Bell's theorem states that if a hidden variable theory is local, it cannot reproduce all predictions of quantum mechanics, and if it agrees with quantum mechanics, it cannot be local [s:003]. Einstein and others believed quantum mechanics was incomplete, perhaps governed by hidden variables that would restore determinism [s:004]. Bell's theorem allows us to test whether nature is governed by local realism—the principle that all pre-existing values depend only on events in the past lightcone [s:005]. A Bell test compares joint probability distributions of measurement choices and outcomes between two distant parties, Alice and Bob, against constraints imposed by local realism [s:005]. Violating a Bell inequality implies either local realism is false or one or more experimental assumptions are violated [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Landmark experiments by Freedman-Clauser and Aspect et al. demonstrated Bell inequality violations but were forced to make additional assumptions due to technological constraints [s:006]. Three critical loopholes remained open: the **locality loophole** (if Alice's choice could signal Bob before his measurement completes), the **freedom-of-choice loophole** (if hidden variables could predict measurement settings), and the **detector/fair-sampling loophole** (if undetected events are discarded non-randomly) [s:007][s:008][s:009]. Eberhard showed that at least 2/3 of particles must be detected to violate a Bell inequality without fair-sampling assumptions [s:009]. While locality and fair-sampling loopholes had been closed individually in different systems, no experiment had simultaneously closed all loopholes until this work and concurrent experiments using nitrogen vacancy centers in diamonds [s:009].

## 3. What Solution Worked
The experiment used polarization-entangled photon pairs generated via spontaneous parametric downconversion in a PPKTP crystal pumped by a 79.3 MHz Ti:Sapphire laser [s:013]. Alice and Bob were placed far enough apart to ensure spacelike separation of all relevant events [s:002]. Fast random number generators—combining optical phase diffusion, single-photon sampling, and predetermined pseudorandom sources—produced measurement choices in the short time before any signal could travel between parties [s:016]. High-efficiency superconducting nanowire single-photon detectors achieved system efficiencies of 74.7% and 75.6%, exceeding the 72.5% threshold needed to close the fair-sampling loophole even with background counts [s:014]. A Clauser-Horne inequality was tested using a martingale binomial hypothesis test that makes no assumptions about event distributions [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Entangled photon source:** A mode-locked Ti:Sapphire laser at 79.3 MHz pumps a PPKTP crystal in a polarization-based Mach-Zehnder interferometer, producing polarization-entangled photon pairs at 1550 nm with visibility 0.999 ± 0.001 [s:013].
2. **Spacelike separation:** Alice, Bob, and the source positions were measured with GPS and surveying to < 1 m uncertainty, ensuring all four critical events (measurement choices fixed before photon arrival, measurements completed before signal from other party's choice) are spacelike separated [s:019].
3. **Fast random number generation:** Three independent random bit sources at each location (optical phase diffusion, single-photon sampling, predetermined pseudorandom) are XORed to produce measurement decisions, with predictability bounded by parameter ε [s:016][s:018].
4. **High-efficiency detection:** SNSPDs with 74.7% and 75.6% system efficiency, combined with tight temporal windows (625 ps and 781 ps) to reject background counts, raise the fair-sampling threshold from 2/3 to 72.5% [s:014].
5. **Statistical hypothesis testing:** A martingale binomial technique computes p-values without distributional assumptions, with pre-determined stopping criteria Nstop to avoid post-hoc selection [s:012][s:030].
6. **Aggregate pulses:** Multiple pump pulses (up to 7) are aggregated to increase event rate while maintaining spacelike separation for pulses 2–11, achieving p-values as small as 5.9 × 10⁻⁹ [s:017][s:026].

## 5. Concrete Walkthrough / Core Equation
The Clauser-Horne inequality tested is: |P(++|ab) − P(++|ab′) + P(++|a′b) + P(++|a′b′)| − P(0+|a′b) − P(+0|ab′) ≤ 0 [s:011]. Local realism constrains this combination of joint detection probabilities. Let's verify with a toy dataset where quantum mechanics predicts violation: [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy probabilities for maximally entangled state violating CH inequality
# P(++|ab) = 0.45, P(++|ab') = 0.05, P(++|a'b) = 0.05, P(++|a'b') = 0.45
# P(0+|a'b) = 0.05, P(+0|ab') = 0.05
p_aa = 0.45  # P(++|ab)
p_ab = 0.05  # P(++|ab')
p_a_b = 0.05  # P(++|a'b)
p_bb = 0.45  # P(++|a'b')
p_0b = 0.05  # P(0+|a'b)
p_a0 = 0.05  # P(+0|ab')

# CH inequality: |p_aa - p_ab + p_a_b + p_bb| - p_0b - p_a0 <= 0
ch_value = abs(p_aa - p_ab + p_a_b + p_bb) - p_0b - p_a0

# Quantum mechanics predicts violation: ch_value > 0
assert ch_value > 0, f"Expected CH violation, got {ch_value}"
assert abs(ch_value - 0.80) < 0.01, f"Expected ~0.80, got {ch_value}"
```

The computed value 0.80 > 0 demonstrates a clear violation of the Clauser-Horne inequality, consistent with quantum mechanical predictions for entangled states [d:toy_check].

## 6. Verification & Where It Breaks
The experiment achieved p-values as small as 5.9 × 10⁻⁹ for five aggregate pulses, with an adjusted p-value of 2.3 × 10⁻⁷ accounting for estimated predictability of the random number generators [s:002][s:029]. Timing margins ranged from 63.5 ± 3.7 ns (single pulse) to 25.7 ± 3.7 ns (seven pulses), with minimum distances from lightcone boundaries of 9.2 m to 3.5 m respectively [s:029]. The statistical significance does not appear to depend strongly on spacelike separation, though slot-to-slot fluctuations suggest Pockels cell voltage instability [s:021]. The remaining assumptions—reliable measurement of locations and times, fixed outcomes at time taggers, and physical independence of random number generators from photon properties—cannot be eliminated even in principle [s:023]. The freedom-of-choice loophole can never be fully closed, but predictability is bounded by ε, and the adjusted p-values remain highly significant [s:018][s:028].
