---
schema_version: '2.1'
id: ARXIV-1107.1276
kind: solved_problem
title: Experiment-Driven Characterization of Full-Duplex Wireless Systems
year: 2012
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b3947d5f61600dbf64aafc7df625f665c390f64d50028b880a53cddbfda6e862
one_sentence_insight: In full-duplex wireless, raising transmit power at constant signal-to-interference
  ratio increases the achievable link rate because active self-interference cancellation scales linearly
  with received interference power.
the_trick: Apply digital cancellation selectively—only on frames where training-based estimation shows
  it reduces self-interference (α_DC,i[f] > 0)—rather than unconditionally on every frame. When analog
  cancellation already achieves strong suppression (>32 dB), the noise in estimating the already-tiny
  residual channel coefficient dominates, so unconditional digital cancellation paradoxically increases
  residual self-interference.
counterfactual: Without selective digital cancellation, frames where analog cancellation already exceeds
  ~32 dB suppression suffer increased self-interference from digital estimation noise, lowering the achievable
  rate and degrading the worst-case per-frame rate floor.
enabling_conditions:
- Passive antenna separation providing ~34 dB isolation at 8.5 m node distance
- Analog cancellation chain (DAC, transmitter radio, 35 dB RF attenuator, passive RF adder) reducing residual
  before digital stage
- Linear scaling of analog cancellation with received self-interference power (Result 1)
- Per-frame training-based estimation of digital cancellation coefficient α_DC,i[f] to gate selective
  application
- Ricean channel model validated via KL-distance CDFs confirming fit quality
problem_structure:
  objects: Self-interference channel h_I,i[f], auxiliary channel h_Z,i[f], analog cancellation coefficient
    κ_AC,i[f], digital cancellation coefficient κ_DC,i[f], received self-interference power P_RI,i, per-frame
    cancellation factors α_AC,i and α_DC,i, SINR and achievable rate per frame.
  unknown: The functional relationship between received self-interference power and total active cancellation
    (analog + digital), and the resulting achievable full-duplex rate as a function of transmit power.
  constraints: Self-interference channel follows a Ricean distribution whose K-factor decreases as cancellation
    suppression increases; digital cancellation estimation noise grows relative to residual signal when
    analog suppression is strong; per-frame variability is significant and invisible to average-only analyses.
  objective: Maximize average achievable sum rate and raise the worst-case per-frame rate floor by determining
    optimal cancellation strategy and characterizing rate-vs-power scaling.
  regime: Finite experimental regime with 48 data points across varying antenna distances (8.5 m and 10
    cm), transmit powers, and node identities; 800 frames per experiment with 100 QPSK symbols per frame.
  invariants: Signal-to-interference ratio at the antenna side (SIR_AS) is held constant when varying
    transmit power; the Ricean channel model structure persists before and after cancellation; the linear
    fit of cancellation vs. received interference power holds across all tested configurations.
failed_attempts:
- approach: Prior claim that full-duplex rate performance is independent of transmitter power
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The conclusion held only for their particular model and implementation and does not generalize
    because no one had measured how active cancellation scales as a function of received self-interference
    power, making it impossible to predict rate behavior under varying power levels.
  span: s:003
- approach: Unconditional digital cancellation applied after analog cancellation on every frame
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: When analog cancellation already achieves strong suppression (>30 dB average, >32 dB
    per frame), the noise in estimating the already-small residual channel coefficient dominates, so adding
    digital cancellation can increase the residual self-interference rather than reduce it.
  span: s:012
- approach: Average-only analysis of cancellation performance ignoring per-frame variability
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Frame-by-frame variability in cancellation effectiveness was invisible to prior average-only
    analyses, masking the fact that digital cancellation helps on some frames and hurts on others depending
    on the analog cancellation level achieved in that specific frame.
  span: s:012
operator_interface:
  requires:
  - A two-stage cancellation cascade (coarse then fine) where the fine stage estimates a residual channel
    from noisy observations
  - Per-frame training-based estimation of the fine-stage cancellation coefficient with known noise floor
  - A measurable operating variable (e.g., power level) whose variation reveals the scaling law of coarse-stage
    cancellation
  produces:
  - A per-instance gating rule that applies or skips the fine cancellation stage based on estimated benefit
    sign
  - A raised worst-case (minimum) performance floor across heterogeneous instances
  - A verified monotone relationship between operating intensity and net cancellation quality
  conflicts_with:
  - When the coarse stage is so weak that the fine stage is always beneficial (gating never triggers skip)
  - When per-frame estimation noise is so large that the sign test is unreliable even for frames where
    the fine stage would help
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: conditional_cascade_stage_gating
  abstract_form: 'In a multi-stage cancellation cascade, apply each successive stage only when a per-instance
    noisy estimate of its net benefit is positive, rather than unconditionally, because estimation noise
    in the fine stage can amplify residual error when the coarse stage already achieves strong suppression.

    '
  before_state: 'A multi-stage cancellation pipeline where each stage is applied unconditionally to every
    instance, and the residual after coarse cancellation is assumed to always benefit from fine cancellation.

    '
  obstacle: 'The fine cancellation stage estimates an already-small residual channel; when the coarse
    stage achieves high suppression, the estimation noise in the fine stage dominates the residual signal,
    causing the fine stage to increase rather than decrease the net residual—making unconditional application
    strictly worse than skipping it on those instances.

    '
  transformation: 'For each instance, compute a training-based estimate of the fine-stage cancellation
    coefficient; apply the fine stage if and only if the estimated net benefit (α_DC) is positive; skip
    it otherwise. This converts an unconditional cascade into a conditional cascade with per-instance
    gating.

    '
  invariant_exploited: 'The SINR decomposition SINR = 1/(1/(α·SIR_AS) + 1/SNR) is monotone increasing
    in both α and SNR, so any stage that reduces α or SNR on a given instance is strictly harmful; the
    sign of the estimated cancellation coefficient is a sufficient statistic for whether the stage helps
    or hurts on that instance.

    '
  cost_paid: 'Per-instance training overhead to estimate the gating coefficient; a small fraction of instances
    where the fine stage would have helped marginally but the noisy estimate gives a negative sign (false-skip
    cost); the gating rule is heuristic, not provably optimal per instance.

    '
  preconditions:
  - A two-stage (or multi-stage) cancellation cascade where stages operate on the same signal with different
    precision
  - Per-instance variability in coarse-stage performance sufficient to create a regime where fine-stage
    estimation noise dominates
  - Availability of a training signal or pilot per instance to estimate the fine-stage coefficient
  - The coarse-stage cancellation scales with operating intensity (measurable, not constant)
  failure_modes:
  - When coarse-stage cancellation is uniformly weak, the fine stage always helps and gating adds overhead
    without benefit
  - When per-frame estimation noise is so large that the sign test is uninformative (false-skip and false-apply
    rates both high)
  - When the total cancellation budget (passive + analog + digital) is insufficient relative to the desired
    link budget, no gating rule recovers the deficit
  - When the operating intensity is held constant, the linear scaling of coarse-stage cancellation with
    intensity cannot be exploited, removing the key lever
sources:
- id: ARXIV-1107.1276
  title: Experiment-Driven Characterization of Full-Duplex Wireless Systems
  url: https://doi.org/10.1109/twc.2012.102612.111278
solves:
- P-experiment-driven-characterization-of-full-duplex-wirele
uses:
- unclassified_novel
breaks_obstacle:
- cancellation-stage-application-assumed-unconditionally-beneficial
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 23eda91ae870
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 64.84
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In full-duplex wireless, the average amount of active self-interference cancellation *increases* as the received self-interference power increases, so raising transmit power at constant signal-to-interference ratio actually *increases* the full-duplex link rate rather than degrading it [s:001][s:017].
- **The Trick:** Apply digital cancellation *selectively*—only on frames where training-based estimation shows it reduces self-interference (α_DC,i[f] > 0)—rather than unconditionally, because unconditional digital cancellation after strong analog cancellation can paradoxically *increase* the residual self-interference [s:018][s:019].
- **Counterfactual:** Without selective digital cancellation, frames where analog cancellation already achieves >32 dB suppression suffer increased self-interference from digital cancellation, lowering the achievable rate and raising the worst-case per-frame rate floor [s:013][s:019].

## 1. What Was the Problem?

Full-duplex wireless—simultaneous same-band bidirectional communication—suffers from massive self-interference: a node's own transmitted signal overwhelms the desired signal from a distant antenna by a huge margin [s:002]. This self-interference consumes most of the dynamic range of the analog-to-digital converter, dramatically increasing quantization noise on the signal of interest [s:002]. Prior experimental work reported measured values of cancellation achieved by specific mechanisms, but no study characterized how the *amount* of active cancellation scales with the received self-interference power, nor how that scaling affects achievable rate [s:003]. Without this characterization, system designers could not determine whether increasing transmit power helps or hurts full-duplex performance, leaving a critical design question unanswered [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Earlier work claimed that full-duplex rate performance is independent of transmitter power, but that conclusion held only for their particular model and implementation and does not generalize [s:003]. The real bottleneck was twofold. First, no one had measured how active cancellation (analog and digital) scales as a function of received self-interference power, making it impossible to predict rate behavior under varying power levels [s:003]. Second, digital cancellation applied after analog cancellation was assumed to always help, but the authors' experiments revealed that when analog cancellation already achieves strong suppression (>30 dB on average, >32 dB per frame), adding digital cancellation can *increase* the residual self-interference because the noise in estimating the already-small residual channel coefficient dominates [s:012][s:013]. This frame-by-frame variability was invisible to prior average-only analyses [s:012].

## 3. What Solution Worked

The authors built a full hardware full-duplex testbed with passive suppression (antenna separation achieving ~34 dB average at 8.5 m), analog cancellation (using a DAC, transmitter radio, 35 dB RF attenuator, and passive RF adder), and digital cancellation in baseband [s:005][s:006][s:013]. They characterized cancellation performance across 48 data points varying antenna distance, transmit power, and node identity, fitting both constant and linear models to the cancellation-vs-interference-power data and finding the linear fit captures behavior far better [s:011]. They established that the self-interference channel follows a Ricean distribution before and after cancellation, with the K-factor reducing as cancellation suppression increases [s:014][s:015]. Crucially, they derived **Design Rule 2 (Selective Digital Cancellation):** use training-based estimation of α_DC,i[f] per frame and apply digital cancellation only when α_DC,i[f] > 0, which yields the best overall full-duplex system and raises the worst-case per-frame rate floor [s:018][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Passive suppression** via antenna separation provides ~34 dB of isolation at 8.5 m node distance, reducing but not eliminating self-interference [s:013].
2. **Analog cancellation** constructs a cancelling signal −ĥ_Z,i[f]·κ̂_AC,i[f]·x_RF,i(t) added at an RF adder, where κ̂_AC,i[f] is estimated by averaging the 10 most recent channel estimates of both the self-interference channel h_I,i[f] and the auxiliary channel h_Z,i[f] [s:005][s:009].
3. **Linear scaling of cancellation with interference power:** Experiment data shows α_AC,i (analog cancellation in dB) increases linearly with received self-interference power P_RI,i, meaning stronger self-interference yields more cancellation—this is Result 1 [s:011].
4. **SINR decomposition** shows SINR_Φ,i = 1 / (1/(α_Φ,i · SIR_AS,i) + 1/SNR_i), so when SIR_AS is held constant and P_RI,i increases, both α_Φ,i and SNR_i increase, raising SINR and achievable rate—this is Result 5 [s:008][s:017].
5. **Digital cancellation** adds −κ̂_DC,i[f]·x_i[n,f] in baseband, where κ_DC,i[f] = h_I,i[f] − h_Z,i[f]·κ̂_AC,i[f] is the residual channel after analog cancellation [s:006].
6. **Selective application** uses training-based per-frame estimation of α_DC,i[f]; digital cancellation is applied only when α_DC,i[f] > 0, avoiding frames where analog cancellation already exceeds ~32 dB and digital estimation noise would increase interference [s:012][s:013][s:018].
7. **Rate verification:** The selective digital cancellation system (FD-ACSDC) achieves the highest average achievable sum rate and the highest worst-case per-frame rate among all tested configurations [s:019].

## 5. Concrete Walkthrough / Core Equation

Consider the SINR formula from equation (8): SINR_Φ = 1 / (1/(α_Φ · SIR_AS) + 1/SNR). We verify that increasing α_Φ (more cancellation) always increases SINR, and that increasing both α_Φ and SNR simultaneously (as happens when P_RI rises at constant SIR_AS) yields a larger SINR than either increase alone. We use fixed deterministic values to check the algebraic identity [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def sinr(alpha, sir_as, snr):
    """SINR from eq. (8): 1 / (1/(alpha*SIR_AS) + 1/SNR)"""
    return 1.0 / (1.0 / (alpha * sir_as) + 1.0 / snr)

# Fixed deterministic parameters
sir_as = 10.0   # constant signal-to-interference ratio (linear)
snr_lo = 5.0    # lower SNR
snr_hi = 20.0   # higher SNR (increased with P_RI)
alpha_lo = 30.0 # lower cancellation factor (linear)
alpha_hi = 50.0 # higher cancellation factor (linear)

# Baseline SINR
sinr_base = sinr(alpha_lo, sir_as, snr_lo)

# Increasing cancellation alone
sinr_alpha = sinr(alpha_hi, sir_as, snr_lo)
assert sinr_alpha > sinr_base, "More cancellation must increase SINR"

# Increasing both cancellation and SNR (Result 5 scenario)
sinr_both = sinr(alpha_hi, sir_as, snr_hi)
assert sinr_both > sinr_alpha, "Higher SNR + higher alpha must beat alpha alone"
assert sinr_both > sinr_base, "Both increases must beat baseline"

# Verify monotonicity: SINR increases with alpha for fixed SIR_AS, SNR
for a in [10, 20, 30, 40, 50, 100]:
    assert sinr(a, sir_as, snr_lo) > sinr_base or a <= alpha_lo
```

## 6. Verification & Where It Breaks

The authors validated their findings through 48 experimental data points across varying antenna distances, transmit powers, and nodes, using 800 frames per experiment with 100 QPSK symbols per frame [s:010]. The Ricean channel model was verified via Kullback-Leibler distance CDFs showing low divergence between empirical channel magnitude histograms and the fitted Ricean PDF [s:014]. The linear fit of cancellation vs. received interference power outperformed a constant fit, especially at low P_RI (< −40 dBm, constant fit overestimates) and high P_RI (> −25 dBm, constant fit underestimates) [s:011]. The selective digital cancellation design rule was verified by comparing achievable rate distributions: FD-ACSDC achieved the best average sum rate and the highest worst-case per-frame rate [s:019]. However, the results are based on a single hardware implementation at specific distances (8.5 m and 10 cm), and at 10 cm the total cancellation (~66 dB) was insufficient to achieve full-duplex gains over half-duplex at 8.5 m, showing the approach breaks when passive suppression is too high and total cancellation is too low relative to the desired link budget [s:018]. The authors note these results analyze fundamental characteristics but caution they stem from one implementation [s:020].
