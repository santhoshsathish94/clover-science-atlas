---
schema_version: '2.1'
id: ARXIV-1212.5406
kind: solved_problem
title: Relaying Protocols for Wireless Energy Harvesting and Information Processing
year: 2013
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9cb3cae1017a1aa2bdb0e05407ecbf4c39e99ad1cc3099e537729daef1a470f8
raw_observation:
  what_was_getting_in_the_way: Energy-constrained relay nodes in wireless cooperative networks cannot
    sustain long-term operation because battery replacement or recharging is costly, hazardous, or physically
    impossible in embedded or toxic environments [s:003]. Prior point-to-point energy harvesting designs
    assumed an ideal receiver that could simultaneously decode information and extract power from the
    same signal, but practical RF harvesting circuits cannot decode carried information directly [s:004].
  what_changed: The authors adopted a practically realizable receiver architecture with separate information
    decoding and energy harvesting paths at the relay, then designed two concrete relaying protocols —
    Time Switching-Based Relaying (TSR) and Power Splitting-Based Relaying (PSR) — built on top of the
    standard amplify-and-forward (AF) relaying framework [s:006].
  what_moved: Analytical closed-form expressions for outage probability (delay-limited mode) and ergodic
    capacity (delay-tolerant mode) were derived for both protocols, revealing that TSR outperforms PSR
    at higher rates, lower SNR, and lower harvesting efficiency — a result that contrasts with point-to-point
    systems where PS always dominates [s:008].
one_sentence_insight: Splitting the relay's time or power between harvesting and forwarding creates a
  throughput trade-off whose optimum depends on protocol, channel statistics, and harvesting efficiency
  in ways that differ from point-to-point harvesting.
the_trick: Map the physically realizable time-switching and power-splitting receiver architectures onto
  the well-known amplify-and-forward relaying protocol, then derive the end-to-end SNR at the destination
  as an explicit function of the harvesting fraction (α for TSR, ρ for PSR), system parameters, and random
  channel gains. This yields closed-form outage probability and ergodic capacity expressions that reveal
  a fundamental throughput trade-off absent in point-to-point energy harvesting systems.
counterfactual: Without separating the energy harvesting and information processing paths at the relay,
  the analysis would require an ideal simultaneous-decode-and-harvest receiver that does not exist in
  practice, making the derived throughput expressions physically unrealizable [s:004].
enabling_conditions:
- Quasi-static block-fading Rayleigh channels with constant gain over block time T
- Channel state information available only at the destination (no transmitter-side CSI)
- No direct source-to-destination link (relay is mandatory)
- Practical receiver with separate information decoding and energy harvesting chains (TS or PS architecture)
- Amplify-and-forward relaying with negligible relay processing power relative to transmit power
- Energy conversion efficiency η < 1 explicitly modeled at the harvesting circuit
problem_structure:
  objects: Source, relay, and destination nodes in a three-node wireless cooperative network; quasi-static
    block-fading Rayleigh channel gains h (source-to-relay) and g (relay-to-destination); harvested energy
    E_h as a function of channel gain, time/power fraction, and path loss; amplify-and-forward relay signal
    model with noise variances at both hops.
  unknown: Closed-form outage probability (delay-limited mode) and ergodic capacity (delay-tolerant mode)
    as explicit functions of the harvesting fraction α (TSR) or ρ (PSR), mean channel gains λ_h and λ_g,
    transmit power, path loss exponents, and target rate R.
  constraints: Relay is energy-constrained and must harvest all its transmit energy from the source signal;
    no direct source-to-destination link exists; CSI is known only at the destination; practical harvesting
    circuits cannot decode information and extract power simultaneously; relay processing power is negligible
    relative to transmit power.
  objective: Maximize throughput τ (bits per second per Hertz) by optimizing the harvesting fraction α
    or ρ, subject to the energy causality constraint at the relay and the end-to-end SNR structure imposed
    by AF relaying.
  regime: Finite-SNR, finite-SNR-per-hop regime with Rayleigh block-fading; delay-limited mode (fixed
    rate, outage-limited) and delay-tolerant mode (ergodic capacity averaged over fading); practical harvesting
    efficiency η < 1.
  invariants: Energy causality at the relay (transmit energy ≤ harvested energy); total block time T is
    fixed and partitioned between harvesting and information phases (TSR) or signal power is partitioned
    at every instant (PSR); the AF relay gain structure links the two-hop SNR multiplicatively through
    |h|² and |g|².
failed_attempts:
- approach: Ideal simultaneous decode-and-harvest receiver assumption
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior work assumed a receiver that could simultaneously observe and extract power from
    the same received signal, but practical circuits for harvesting energy from RF signals are not yet
    able to decode the carried information directly, making the assumption physically unrealizable [s:004].
  span: s:004
- approach: Point-to-point energy harvesting with separate receiver chains applied to cooperative relay
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Separate information decoding and energy harvesting receiver chains were practically
    realizable but had only been studied in point-to-point systems, leaving the cooperative relay scenario
    with its two-hop AF structure and energy causality constraint largely unaddressed [s:004], [s:005].
  span: s:005
- approach: MIMO relay system with internal energy source
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: A prior study considered a MIMO relay system but assumed the relay had its own internal
    energy source and did not need external charging, sidestepping the core problem of sustaining an energy-constrained
    relay through ambient RF harvesting [s:010].
  span: s:010
- approach: Multi-user and multi-hop systems with perfect CSI and simultaneous decode-and-harvest
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Another study investigated multi-user and multi-hop systems but assumed perfect channel
    state information at the transmitter (often impractical) and assumed the relay could decode information
    and extract power simultaneously, compounding two unrealistic assumptions [s:010].
  span: s:010
operator_interface:
  requires:
  - A two-hop relay architecture where a source transmits to a destination via an intermediate node with
    no direct source–destination link
  - A practical receiver that physically separates the energy-harvesting path from the information-decoding
    path (non-ideal simultaneous decode-and-harvest)
  - A known or estimable energy-conversion efficiency η ∈ (0,1) at the harvesting circuit
  - A block-fading channel model with quasi-static gains over the block duration T
  produces:
  - Closed-form outage probability expressions (delay-limited mode) as functions of the splitting fraction,
    channel statistics, and system parameters
  - Closed-form ergodic capacity expressions (delay-tolerant mode) as functions of the same parameters
  - A throughput-vs-splitting-fraction trade-off curve whose optimum depends on rate target, SNR, and
    harvesting efficiency
  conflicts_with:
  - Systems requiring a direct source–destination link (the relay-only topology assumption breaks)
  - Scenarios where relay processing power is non-negligible relative to transmit power (short-range regime)
  - Systems requiring perfect CSI at the transmitter (this operator assumes CSI only at the destination)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: resource_splitting_throughput_tradeoff
  abstract_form: 'Split a single resource stream (time or power) between two incompatible consumption
    modes at an intermediate node, derive the end-to-end performance metric as an explicit function of
    the splitting fraction, and optimize the fraction to reveal a throughput trade-off that inverts the
    ordering of splitting strategies relative to the point-to-point baseline.

    '
  before_state: 'An intermediate node must simultaneously harvest energy from an incoming signal and forward
    information to a downstream node, but the physical hardware cannot perform both operations on the
    same signal portion at the same instant. No analytical throughput expressions exist for this constrained
    relay scenario under realistic (non-ideal) receiver assumptions.

    '
  obstacle: 'The hardware constraint that energy harvesting and information decoding require separate
    signal paths (time or power) creates a fundamental resource contention: allocating more resource to
    harvesting starves information forwarding and vice versa, and prior analyses assumed an ideal simultaneous
    receiver that does not exist in practice, making their throughput expressions physically unrealizable.

    '
  transformation: 'Map two concrete resource-splitting protocols (time-switching with fraction α, power-splitting
    with fraction ρ) onto a standard amplify-and-forward relay framework. Express the harvested energy
    as a deterministic function of the splitting fraction, channel gain, and efficiency. Substitute into
    the AF signal model to obtain the end-to-end SNR as an explicit function of the splitting fraction
    and random channel gains. Derive closed-form outage probability and ergodic capacity by integrating
    over the channel distribution. Optimize the splitting fraction to maximize throughput.

    '
  invariant_exploited: 'The energy conservation identity at the relay: harvested energy E_h = η × (splitting
    fraction) × (received signal energy) is a deterministic linear function of the splitting fraction
    under fixed channel realization, enabling the relay transmit power and hence the destination SNR to
    be written in closed form as a rational function of the splitting fraction and channel gains.

    '
  cost_paid: 'Throughput is strictly reduced relative to a non-energy-harvesting relay (the splitting
    fraction α or ρ is consumed by harvesting and cannot contribute to information forwarding). The optimal
    splitting fraction depends on channel statistics and system parameters, requiring CSI at the destination.
    The analysis is restricted to quasi-static block-fading channels and neglects relay processing power.

    '
  preconditions:
  - Two-hop relay topology with no direct source–destination link
  - Receiver hardware with physically separate energy-harvesting and information-decoding paths
  - Known energy-conversion efficiency η at the harvesting circuit
  - Quasi-static block-fading channel with gains constant over block duration T
  - CSI available at the destination (not necessarily at the transmitter)
  failure_modes:
  - If a direct source–destination link exists, the relay-only throughput model is invalid and the splitting
    optimization changes qualitatively
  - If relay processing power is significant relative to transmit power (short-range scenarios), the energy
    budget model underestimates relay power consumption
  - If the channel is not quasi-static over the block duration, the harvested energy and SNR expressions
    lose their closed-form tractability
  - If the harvesting efficiency η is unknown or time-varying, the optimal splitting fraction cannot be
    computed analytically
sources:
- id: ARXIV-1212.5406
  title: Relaying Protocols for Wireless Energy Harvesting and Information Processing
  url: https://doi.org/10.1109/twc.2013.062413.122042
solves:
- P-relaying-protocols-for-wireless-energy-harvesting-and-in
uses:
- power-splitting-resource-allocation
breaks_obstacle:
- simultaneous-decode-and-harvest-impossibility
depends_on:
- id: ARXIV-1205.0618
  span: s:004
  reason: Span s:004 explicitly cites the prior point-to-point architecture that cannot simultaneously
    decode information and extract power, which this paper extends to the relay/cooperative setting with
    TSR and PSR protocols.
combines_with: []
provenance:
  memory_snapshot_sha: 33b53c0e9036
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 62.03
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
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Energy-constrained relay nodes in wireless cooperative networks cannot sustain long-term operation because battery replacement or recharging is costly, hazardous, or physically impossible in embedded or toxic environments [s:003]. Prior point-to-point energy harvesting designs assumed an ideal receiver that could simultaneously decode information and extract power from the same signal, but practical RF harvesting circuits cannot decode carried information directly [s:004].

- **What Changed:** The authors adopted a practically realizable receiver architecture with separate information decoding and energy harvesting paths at the relay, then designed two concrete relaying protocols — Time Switching-Based Relaying (TSR) and Power Splitting-Based Relaying (PSR) — built on top of the standard amplify-and-forward (AF) relaying framework [s:006].

- **What Moved:** Analytical closed-form expressions for outage probability (delay-limited mode) and ergodic capacity (delay-tolerant mode) were derived for both protocols, revealing that TSR outperforms PSR at higher rates, lower SNR, and lower harvesting efficiency — a result that contrasts with point-to-point systems where PS always dominates [s:008].

- **One-Sentence Insight:** Splitting the relay's time or power between harvesting and forwarding creates a fundamental throughput trade-off whose optimum depends on the relaying protocol, channel statistics, and harvesting efficiency in ways that differ qualitatively from point-to-point energy harvesting [s:008].

- **The Trick:** Map the physically realizable TS and PS receiver architectures onto the well-known AF relaying protocol, then derive the end-to-end SNR at the destination as an explicit function of the harvesting fraction (α for TSR, ρ for PSR), system parameters, and random channel gains — yielding closed-form outage and ergodic capacity expressions [s:007].

- **Counterfactual:** Without separating the energy harvesting and information processing paths at the relay, the analysis would require an ideal simultaneous-decode-and-harvest receiver that does not exist in practice, making the derived throughput expressions physically unrealizable [s:004].

---

## 1. What Was the Problem?

Wireless cooperative and sensor networks rely on relay or sensor nodes that have limited battery reserves and may need external charging to remain active [s:005]. Replacing or recharging batteries is expensive, can be inconvenient or hazardous in toxic environments, and is highly undesirable for sensors embedded in building structures or inside the human body [s:003]. The majority of recent research on wireless energy harvesting had considered only point-to-point communication systems, leaving the cooperative relay scenario largely unaddressed [s:005]. The specific problem is: how can an energy-constrained relay node harvest energy from the ambient RF signal broadcast by a source and simultaneously use that harvested energy to forward information to a destination, given that practical harvesting circuits cannot decode information and extract power from the same signal at the same time [s:004]? The figure of merit is throughput, defined as the number of bits successfully delivered per second per Hertz of bandwidth [s:006].

---

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on RF energy harvesting fell into two camps. The first assumed an ideal receiver that could simultaneously observe and extract power from the same received signal, but this assumption does not hold in practice because practical circuits for harvesting energy from RF signals are not yet able to decode the carried information directly [s:004]. The second camp adopted separate information decoding and energy harvesting receiver chains, which is practically realizable but had only been studied in point-to-point systems [s:004]. In the cooperative relay context, one prior study considered a MIMO relay system but assumed the relay had its own internal energy source and did not need external charging [s:010]. Another study investigated multi-user and multi-hop systems but assumed perfect channel state information at the transmitter (often impractical) and assumed the relay could decode information and extract power simultaneously [s:010]. The real bottleneck was the absence of a practical relay protocol that combines a realizable receiver architecture with AF relaying and yields analytically tractable throughput expressions under realistic channel and hardware assumptions [s:006].

---

## 3. What Solution Worked

The authors proposed two relaying protocols built on the TS and PS receiver architectures applied to AF relaying [s:006]. In the **TSR protocol**, the relay spends a fraction α of the block time T harvesting energy from the source signal, then uses the remaining time — split equally between source-to-relay and relay-to-destination transmission — for information processing [s:019]. In the **PSR protocol**, the relay uses the full block time but splits the received signal power in a ρ : (1−ρ) ratio, sending the ρ fraction to the energy harvesting receiver and the (1−ρ) fraction to the information receiver [s:035]. For both protocols, the authors derived closed-form analytical expressions for outage probability in the delay-limited mode and ergodic capacity in the delay-tolerant mode, under Rayleigh block-fading channels with CSI known only at the destination [s:007], [s:016]. The key results are Proposition 1 (TSR outage), Proposition 2 (TSR ergodic capacity), and Proposition 3 (PSR outage via the same analytical machinery) [s:028], [s:032], [s:042].

---

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **System model setup.** A source S transmits to a destination D through an energy-constrained relay R with no direct S–D link. Channel gains h (S→R) and g (R→D) are quasi-static block-fading with Rayleigh distribution, constant over block time T [s:012], [s:015]. CSI is available only at the destination [s:016].

2. **TSR protocol — energy harvesting phase.** During the first αT seconds, the relay harvests energy from the received RF signal. The harvested energy is E_h = ηαT P_s |h|² / d₁^m, where η is the energy conversion efficiency, P_s is the source transmit power, and d₁ is the S–R distance [s:019], [s:021].

3. **TSR protocol — information forwarding phase.** During the remaining (1−α)T seconds, half is used for S→R and half for R→D. The relay amplifies the received signal using all harvested energy, giving relay transmit power P_r = E_h / [(1−α)T/2] = 2ηα P_s |h|² / [(1−α) d₁^m] [s:019], [s:025].

4. **TSR protocol — end-to-end SNR.** Substituting P_r into the AF relay signal model yields the destination SNR γ_D as an explicit function of P_s, η, α, d₁, d₂, |h|², |g|², and noise variances [s:026], [s:027].

5. **TSR throughput — delay-limited mode.** Outage probability p_out is computed as P(γ_D < γ₀) where γ₀ = 2^R − 1, yielding a closed-form expression involving the first-order modified Bessel function K₁(·) and the mean channel gains λ_h, λ_g [s:027], [s:028]. Throughput is τ = R(1 − p_out)(1−α)/2 [s:029].

6. **TSR throughput — delay-tolerant mode.** Ergodic capacity C = E[log₂(1 + γ_D)] is derived in closed form, and throughput is τ = C(1−α)/2 [s:031], [s:033].

7. **PSR protocol — power splitting.** The received signal power P at the relay is split: fraction ρ goes to energy harvesting during the full T/2 source-to-relay phase, and fraction (1−ρ) drives the information receiver. Harvested energy is E_h = ηρ T P_s |h|² / (2 d₁^m), giving relay power P_r = ηρ P_s |h|² / [(1−ρ) d₁^m] [s:035], [s:036], [s:039].

8. **PSR throughput.** The destination SNR γ_D for PSR is derived analogously, and outage probability follows the same analytical structure as TSR (Proposition 3), with throughput τ = R(1 − p_out)/2 [s:040], [s:041], [s:042].

9. **Key comparative finding.** In delay-limited mode, TSR outperforms PSR at higher transmission rates, lower SNR, and lower harvesting efficiency — unlike point-to-point systems where PS always achieves larger rate-energy pairs [s:008]. Placing the relay closer to the source yields larger throughput for both protocols, contrasting with the non-harvesting AF case where the midpoint is optimal [s:009].

---

## 5. Concrete Walkthrough / Core Equation

We verify the TSR relay transmit power formula. The harvested energy is E_h = ηαT P_s |h|² / d₁^m, and the relay transmits for duration (1−α)T/2, so the relay power is P_r = E_h / [(1−α)T/2] = 2ηα P_s |h|² / [(1−α) d₁^m] [s:025], [s:019]. We check this algebraic identity with concrete numbers. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fixed parameters
eta = 0.8          # energy conversion efficiency
alpha = 0.3        # time fraction for harvesting
P_s = 1.0          # source transmit power (normalized)
h_sq = 2.0         # |h|^2 channel gain
d1_m = 3.0         # d1^m path loss factor
T = 1.0            # block time (normalized)

# Step 1: Harvested energy
E_h = eta * alpha * T * P_s * h_sq / d1_m

# Step 2: Relay transmit power = E_h / ((1-alpha)*T/2)
P_r = E_h / ((1 - alpha) * T / 2)

# Step 3: Direct formula check: P_r = 2*eta*alpha*P_s*|h|^2 / ((1-alpha)*d1^m)
P_r_direct = 2 * eta * alpha * P_s * h_sq / ((1 - alpha) * d1_m)

assert np.isclose(P_r, P_r_direct), f"Mismatch: {P_r} vs {P_r_direct}"
# Expected: E_h = 0.8*0.3*1*1*2/3 = 0.16, P_r = 0.16/(0.7*0.5) = 0.4571...
assert np.isclose(P_r, 2*0.8*0.3*2.0 / (0.7*3.0)), "Formula identity failed"
```

[d:toy_check]

---

## 6. Verification & Where It Breaks

The analytical derivations are verified by the closed-form expressions for outage probability (Proposition 1 for TSR, Proposition 3 for PSR) and ergodic capacity (Proposition 2 for TSR), all expressed in terms of the mean channel gains λ_h, λ_g, the modified Bessel function K₁(·), and the system parameters P_s, η, α (or ρ), d₁, d₂, R, and noise variances [s:028], [s:032], [s:042]. The numerical results confirm that TSR outperforms PSR in delay-limited mode at higher rates, lower SNR, and lower harvesting efficiency [s:008], and that placing the relay closer to the source is optimal for both protocols — a finding that reverses the classical AF result where the midpoint is best [s:009]. The analysis assumes quasi-static block-fading Rayleigh channels, perfect CSI at the destination only, negligible processing power at the relay, and no direct source–destination link [s:013], [s:014], [s:015], [s:016]. The model breaks down if the relay processing power becomes significant relative to transmit power (short-range scenarios), if the channel is not block-fading, if CSI is unavailable at the destination, or if a direct source–destination link exists. The practical harvesting efficiency η < 1 is explicitly modeled, but the assumption that the energy harvesting receiver can rectify the RF signal directly without decoding information is a hardware constraint that must hold for both protocols to be physically realizable [s:004], [s:020].
