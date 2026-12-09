---
schema_version: '2.1'
id: ARXIV-1906.03949
kind: solved_problem
title: 'Intelligent Reflecting Surface Versus Decode-and-Forward: How Large Surfaces
  are Needed to Beat Relaying?'
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3bf0e6a685d5647590f36f487ffe1d086a4457c54e2a5fa7bd0f11b365fb40b4
one_sentence_insight: An IRS needs hundreds of passive elements just to match a simple
  decode-and-forward relay because its per-element double path loss is negligibly
  small.
the_trick: Derive closed-form optimal transmit powers and achievable rates for both
  IRS and DF relaying under identical average power constraints, then compare them
  analytically to find the exact crossover number of IRS elements N. Extend the comparison
  to total energy efficiency by including hardware dissipation terms, yielding a closed-form
  optimal N from Proposition 3.
counterfactual: Without this fair analytical comparison against DF relaying, the field
  might have assumed IRS trivially outperforms all relaying, wasting resources on
  massive surfaces when a compact relay would suffice for most practical rates.
enabling_conditions:
- Single-antenna source and destination with deterministic flat-fading channels enabling
  closed-form rate expressions
- Identical average transmit power constraint applied to both IRS and DF relay systems
  for fair comparison
- Known channel state information at the transmitter for optimal phase alignment at
  the IRS
- Hardware power dissipation models (P_e per IRS element, P_r for relay) available
  for energy-efficiency optimization
problem_structure:
  objects: Passive IRS with N sub-wavelength reconfigurable elements applying phase
    shifts; half-duplex decode-and-forward relay; direct source-destination link;
    three deterministic flat-fading channel gains (beta_sd, beta_sr, beta_rd).
  unknown: The minimum number of IRS elements N required to achieve a target rate
    or energy efficiency exceeding that of an optimally power-allocated DF relay.
  constraints: Identical average transmit power p for both systems; half-duplex pre-log
    penalty of 1/2 for DF; per-element IRS gain bounded by beta_sr * beta_rd; hardware
    dissipation P_s, P_d, P_r, P_e with power amplifier efficiency nu.
  objective: Minimize total power consumption P_total (or equivalently maximize energy
    efficiency) over transmit power and N, then find the crossover N where IRS matches
    or exceeds DF performance.
  regime: Finite-SNR regime with practical channel gains ranging from -70 to -110
    dB; low-SNR regime demands very large N (e.g., N > 963 at -110 dB direct link),
    while high-SNR regime favors IRS for any N >= 1.
  invariants: Optimal IRS phase alignment sums all element contributions coherently
    (constructive interference); DF optimal power allocation balances two-hop SNRs;
    total average power constraint p = (p1 + p2)/2 is preserved across both systems.
failed_attempts:
- approach: Comparing IRS against amplify-and-forward (AF) relaying instead of decode-and-forward
    (DF) relaying
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work compared IRS only against AF relays, which are known to
    underperform DF relaying in achievable rates, making the comparison misleading
    and overstating IRS advantages in energy efficiency.
  span: s:004
- approach: Optimizing IRS reflections without accounting for the fundamental double
    path loss penalty per element
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The source signal must traverse two wireless channels (source-to-IRS
    and IRS-to-destination) to reach the destination, yielding a per-element channel
    gain beta_sr * beta_rd that is extremely small (e.g., -130 to -170 dB), making
    the IRS SNR almost identical to AF without amplification.
  span: s:035
operator_interface:
  requires:
  - Two competing transmission architectures sharing identical average power constraint
    and channel model
  - Closed-form or tractable rate expressions for both architectures as functions
    of their respective design parameters
  - Known channel gains for all relevant links (direct and indirect)
  produces:
  - Exact crossover threshold in the design parameter (e.g., number of passive elements)
    above which one architecture dominates the other
  - Closed-form optimal resource allocation (power, element count) for each architecture
    under the shared constraint
  - Energy-efficiency-optimal operating point including hardware dissipation costs
  conflicts_with:
  - When the direct link gain dominates both indirect paths, neither architecture
    outperforms direct transmission
  - When channel state information is unavailable or highly uncertain, the deterministic
    optimization framework loses validity
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Two competing resource-allocation architectures are jointly optimized
    under an identical average-power constraint via Lagrangian duality, yielding closed-form
    optimal allocations and an exact crossover threshold in a structural scaling parameter
    that separates their performance regimes.

    '
  before_state: 'Two distinct system architectures (one passive, one active) competing
    to deliver information over a shared set of links, each with its own design parameter
    (element count vs. relay power split), but previously compared only against weaker
    baselines or under unequal constraints.

    '
  obstacle: 'The passive architecture suffers a multiplicative double-hop path-loss
    penalty per element, making its per-element gain negligibly small; prior comparisons
    used a weaker active baseline (amplify-and-forward) that also suffers noise amplification,
    masking the true performance gap and preventing identification of the exact structural
    parameter threshold where the passive architecture becomes competitive.

    '
  transformation: 'Formulate both architectures'' achievable rates as explicit functions
    of their design parameters under a shared average-power constraint; apply Lagrangian
    optimization (balance two-hop SNRs for the active architecture; coherent phase
    alignment for the passive architecture) to obtain closed-form optimal allocations;
    then analytically invert the rate-equality condition to extract the exact crossover
    threshold in the passive architecture''s scaling parameter.

    '
  invariant_exploited: 'Under optimal phase alignment, the coherent array gain scales
    as $N^2$ (not $N$), exploiting the algebraic identity that the square of a sum
    of $N$ aligned phasors equals $N^2$ times the individual phasor magnitude squared—this
    quadratic scaling is what eventually overcomes the multiplicative path-loss penalty.

    '
  cost_paid: 'The passive architecture must deploy $O(1/\sqrt{\beta_{\text{indirect}}})$
    elements to compensate for the double-hop path loss, which at practical gain levels
    ($-70$ to $-110$ dB) requires hundreds of elements; additionally, the active architecture
    pays a factor-of-2 pre-log penalty from half-duplex two-hop transmission, which
    is the fundamental cost that the passive architecture avoids but compensates for
    only through massive element counts.

    '
  preconditions:
  - Deterministic or slowly-varying flat-fading channel model with known gains on
    all links
  - Identical average transmit power constraint applied to both architectures
  - Passive architecture elements are sub-wavelength and individually controllable
    in phase
  - Direct link gain is not dominant over both indirect paths (otherwise direct transmission
    is optimal)
  failure_modes:
  - When the direct link gain exceeds both indirect path gains, both architectures
    are suboptimal relative to direct transmission
  - At very low transmit power, the required element count for the passive architecture
    diverges, making it impractical
  - The deterministic channel assumption breaks under fast fading or when channel
    estimation error is significant, particularly for the passive architecture which
    is more sensitive to estimation overhead
  - The quadratic array gain scaling assumes i.i.d. or deterministic element gains;
    correlated or random element gains reduce the effective gain and shift the crossover
    threshold upward
sources:
- id: ARXIV-1906.03949
  title: 'Intelligent Reflecting Surface Versus Decode-and-Forward: How Large Surfaces
    are Needed to Beat Relaying?'
  url: https://doi.org/10.1109/lwc.2019.2950624
solves:
- P-intelligent-reflecting-surface-versus-decode-and-forward
uses:
- fair-constrained-rate-comparison
- coherent-array-scaling-law
breaks_obstacle:
- unfair-baseline-comparison
- passive-double-hop-path-loss
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f9260cba9797
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 63.92
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** An intelligent reflecting surface (IRS) needs hundreds of sub-wavelength reconfigurable elements just to match the performance of a classic decode-and-forward (DF) relay, because the passive double-hop path loss $\beta_{\mathrm{sr}}\beta_{\mathrm{rd}}$ per element is so small that the SNR is almost the same as amplify-and-forward without amplification [s:035].
- **The Trick:** Optimize both technologies analytically—compute optimal transmit powers and optimal number of IRS elements $N$—under identical average power constraints, then compare achievable rates and total energy efficiency including hardware dissipation, revealing the exact crossover points [s:005].
- **Counterfactual:** Without this fair analytical comparison, the field might have assumed IRSs trivially outperform relaying, wasting resources on massive surfaces when a simple relay (fitting in a mobile phone) would suffice for most practical rates [s:033].

## 1. What Was the Problem?
The paper addresses whether intelligent reflecting surfaces (IRSs)—software-controlled metasurfaces that passively beamform reflected signals—can practically outperform classic decode-and-forward (DF) relaying in wireless communication systems [s:002]. An IRS consists of $N$ discrete sub-wavelength elements, each applying a controllable phase shift $\theta_n$ to impinging signals, enabling beamforming toward the destination without active amplification [s:003]. DF relaying, by contrast, uses a half-duplex relay that actively decodes, re-encodes, and retransmits the signal, achieving higher SNR at the cost of a pre-log penalty from two-hop transmission [s:004]. The core problem is determining how large an IRS must be to beat DF relaying, considering both transmit power minimization and energy efficiency including hardware dissipation [s:005]. Prior comparisons used amplify-and-forward relays, which are known to underperform DF relaying in achievable rates [s:004], making the comparison unfair to conventional relaying.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous work optimized IRS reflections but failed to compare against the stronger DF relaying benchmark [s:002]. The bottleneck is fundamental: the source's transmit power must traverse two wireless channels (source-to-IRS and IRS-to-destination) to reach the destination, yielding a per-element channel gain $\beta_{\mathrm{sr}}\beta_{\mathrm{rd}}$ that is extremely small in practice [s:035]. For example, typical channel gains range from $-70$ to $-110$ dB, while even a "large" gain is only $-60$ dB [s:028]. This double path loss means the IRS SNR is almost identical to amplify-and-forward relaying without amplification [s:035]. In contrast, DF relaying transmits over $\beta_{\mathrm{sr}}$ first, then retransmits over $\beta_{\mathrm{rd}}$, avoiding the multiplicative path loss penalty [s:035]. Prior comparisons against AF relaying showed large IRS energy efficiency gains [s:004], but AF is known to underperform DF in achievable rates [s:004], making those comparisons misleading for practical deployment decisions.

## 3. What Solution Worked
The solution is an analytical optimization framework that computes closed-form expressions for achievable rates, optimal transmit powers, and optimal IRS size $N$ under identical constraints [s:005]. For IRS-supported transmission, the capacity is $R_{\mathrm{IRS}}(N) = \log_2(1 + p(\beta_{\mathrm{sd}} + 2\alpha N\sqrt{\beta_{\mathrm{IRS}}} + N^2\alpha^2\beta_{\mathrm{IRS}})/\sigma^2)$, achieved by aligning all phase shifts to $\theta_n = \arg(h_{\mathrm{sd}}) - \arg([\mathbf{h}_{\mathrm{sr}}]_n[\mathbf{h}_{\mathrm{rd}}]_n)$ [s:011]. For DF relaying, optimal power allocation is $p_1 = \frac{2p\beta_{\mathrm{rd}}}{\beta_{\mathrm{sr}} + \beta_{\mathrm{rd}} - \beta_{\mathrm{sd}}}$ and $p_2 = \frac{2p(\beta_{\mathrm{sr}} - \beta_{\mathrm{sd}})}{\beta_{\mathrm{sr}} + \beta_{\mathrm{rd}} - \beta_{\mathrm{sd}}}$ when $\beta_{\mathrm{sd}} \leq \beta_{\mathrm{sr}}$ [s:017]. The framework also optimizes total power consumption $P_{\mathrm{total}}$ including hardware dissipation, with IRS element power $P_{\mathrm{e}}$ and relay hardware power $P_{\mathrm{r}}$ [s:025]. The optimal number of IRS elements for energy efficiency is given in closed form by Proposition 3 [s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model both systems identically:** Single-antenna source and destination, deterministic flat-fading channels, same average transmit power $p$ [s:005].
2. **Derive IRS capacity:** With optimal phase alignment, the received signal combines coherently, yielding $R_{\mathrm{IRS}}(N) = \log_2(1 + p(\beta_{\mathrm{sd}} + 2\alpha N\sqrt{\beta_{\mathrm{IRS}}} + N^2\alpha^2\beta_{\mathrm{IRS}})/\sigma^2)$ [s:011].
3. **Derive DF rate:** Using repetition coding and maximum ratio combining, $R_{\mathrm{DF}} = \frac{1}{2}\log_2(1 + \min(p_1\beta_{\mathrm{sr}}/\sigma^2, p_1\beta_{\mathrm{sd}}/\sigma^2 + p_2\beta_{\mathrm{rd}}/\sigma^2))$ [s:014].
4. **Optimize DF power allocation:** When $\beta_{\mathrm{sd}} \leq \beta_{\mathrm{sr}}$, balance the two-hop SNRs to maximize $R_{\mathrm{DF}}$ under constraint $p = (p_1 + p_2)/2$ [s:017].
5. **Compare rates analytically:** IRS outperforms DF if and only if $N > \frac{-\sqrt{\beta_{\mathrm{sd}}} + \sqrt{4p\alpha^2\beta_{\mathrm{IRS}}/\sigma^2 + \beta_{\mathrm{sd}}}}{2\alpha\sqrt{\beta_{\mathrm{IRS}}}}$ (Equation 15) [s:019].
6. **Optimize total power:** Include hardware dissipation $P_{\mathrm{s}}, P_{\mathrm{d}}, P_{\mathrm{r}}, P_{\mathrm{e}}$ and power amplifier efficiency $\nu$, then minimize $P_{\mathrm{total}}^{\mathrm{IRS}}(N)$ over $N$ [s:025].
7. **Numerical validation:** Using 3GPP Urban Micro channel model at 3 GHz, simulations show $N > 164$ elements needed to beat DF at $\bar{R} = 4$ bit/s/Hz and $d_1 = 80$ m [s:031].

## 5. Concrete Walkthrough / Core Equation
Let's verify the optimal power allocation formula for DF relaying from Proposition 1 [d:toy_check]. Consider a scenario where $\beta_{\mathrm{sd}} = 0.01$, $\beta_{\mathrm{sr}} = 0.1$, $\beta_{\mathrm{rd}} = 0.05$, and total power $p = 1$. The optimal allocation should balance the two-hop SNRs.

```python
# [d:toy_check]
import numpy as np

# Given parameters
beta_sd = 0.01
beta_sr = 0.1
beta_rd = 0.05
p_total = 1.0

# Optimal power allocation from Proposition 1
p1_opt = 2 * p_total * beta_rd / (beta_sr + beta_rd - beta_sd)
p2_opt = 2 * p_total * (beta_sr - beta_sd) / (beta_sr + beta_rd - beta_sd)

# Verify constraint: p = (p1 + p2) / 2
assert np.isclose((p1_opt + p2_opt) / 2, p_total), "Power constraint violated"

# Verify SNR balance: p1*beta_sr = p1*beta_sd + p2*beta_rd
snr_hop1 = p1_opt * beta_sr
snr_hop2 = p1_opt * beta_sd + p2_opt * beta_rd
assert np.isclose(snr_hop1, snr_hop2), "SNR balance violated"

# Compute DF rate
R_DF = 0.5 * np.log2(1 + min(snr_hop1, snr_hop2))
print(f"Optimal p1: {p1_opt:.4f}, p2: {p2_opt:.4f}")
print(f"DF rate: {R_DF:.4f} bit/s/Hz")
```
The assertion checks confirm that the optimal power allocation satisfies both the average power constraint and the SNR balance condition derived in Proposition 1 [s:017]. [d:toy_check]

## 6. Verification & Where It Breaks
The analytical framework assumes deterministic flat-fading channels, which is ideal for IRS since it is less capable of handling channel estimation and frequency-selective fading than relays [s:007]. In practice, channel estimation for IRS-supported transmission is non-trivial, though recent methods exist [s:010]. The analysis assumes each IRS element has the same size as the relay's antenna, leading to $\beta_{\mathrm{IRS}} = \beta_{\mathrm{sr}}\beta_{\mathrm{rd}}$ in line-of-sight scenarios [s:021]. However, if IRS elements are i.i.d. random variables, then $\beta_{\mathrm{IRS}} \to \mathbb{E}\{|[\mathbf{h}_{\mathrm{sr}}]_n[\mathbf{h}_{\mathrm{rd}}]_n|\}$ as $N \to \infty$ by the law of large numbers [s:027]. The framework breaks down when the direct source-destination channel $\beta_{\mathrm{sd}}$ is much stronger than $\beta_{\mathrm{sr}}$, because then SISO transmission outperforms both IRS and DF relaying [s:019]. At high SNR ($p \to \infty$), IRS always achieves the largest rate for any $N \geq 1$ [s:022], but at low SNR ($p \to 0$), the required $N$ can be very large—for example, $N > 963$ for $\alpha = 1$, $\beta_{\mathrm{sd}} = -110$ dB, $\beta_{\mathrm{sr}} = -80$ dB, $\beta_{\mathrm{rd}} = -60$ dB [s:023]. The simulations use 3GPP Urban Micro models with 5 dBi antennas at source and relay, 0 dBi at destination, and bandwidth $B = 10$ MHz [s:028], [s:031].
