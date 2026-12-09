---
schema_version: '2.1'
id: ARXIV-1511.08610
kind: solved_problem
title: Application of Non-Orthogonal Multiple Access in LTE and 5G Networks
year: 2017
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 54a8a35623967d55222f080a46f133202ca011e51f58c56c2b8e917fe322e4d4
one_sentence_insight: NOMA serves multiple users on the same time-frequency resource by assigning different
  power levels and using successive interference cancellation to decode each message.
the_trick: Allocate more transmit power to the user with the weaker channel so that user can decode its
  own message by treating the stronger user's signal as noise. The strong user first decodes the weak
  user's higher-power message, subtracts it via SIC, then decodes its own message at near-full SNR — reversing
  conventional water-filling power allocation.
counterfactual: Without NOMA, bandwidth assigned to weak-channel users is locked and cannot be reused
  by strong-channel users, causing spectral efficiency to drop significantly. Opportunistic scheduling
  recovers throughput but sacrifices fairness by abandoning weak users entirely.
enabling_conditions:
- Users must have sufficiently heterogeneous channel gains for power-domain separation to be meaningful
- The strong user must be able to perform SIC (decode and subtract the weak user's message before decoding
  its own)
- Channel state information must be available at the transmitter for power allocation and user ordering
- High SNR regime where the strong user's post-SIC rate approaches full single-user capacity
problem_structure:
  objects: Downlink wireless channels with heterogeneous gains, transmit power allocation coefficients,
    superimposed multi-user signals, and receiver-side SIC decoders.
  unknown: Optimal power allocation coefficients and user ordering that maximize sum rate while ensuring
    every user is served on the same resource block.
  constraints: Orthogonal resource assignment in OMA forces a bandwidth-splitting factor (e.g., 1/2 for
    two users). Power allocation must satisfy a total power budget. SIC ordering is determined by power
    levels, not channel quality alone.
  objective: Maximize sum rate (spectral efficiency) across all users sharing the same time/frequency/code
    resource while maintaining user fairness.
  regime: High-SNR downlink regime with two or more users sharing a single resource block; extends to
    MIMO and multi-cluster scenarios.
  invariants: Total transmit power is conserved across users. Each user's message is recoverable at its
    intended receiver. The SIC decoding order is fixed by the power allocation hierarchy.
failed_attempts:
- approach: Orthogonal Multiple Access (OFDMA) with dedicated subcarrier slices per user
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: OMA assigns each user a dedicated, non-overlapping slice of time, frequency, or code,
    so bandwidth allocated to a weak-channel user is locked and cannot be exploited by a strong-channel
    user, causing spectral efficiency to drop significantly.
  span: s:004
- approach: Opportunistic scheduling (serving only strong-channel users)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Opportunistic scheduling improves throughput by serving only users with strong channels
    but sacrifices user fairness entirely, abandoning weak-channel users and violating the requirement
    that every user must be served.
  span: s:004
- approach: Conventional water-filling power allocation (more power to stronger channels)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Water-filling allocates more power to users with stronger channels, which maximizes throughput
    but starves weak users — the opposite of what fairness demands — and if throughput alone were the
    goal, all power would go to the strong user and the weak user would not be served at all.
  span: s:006
- approach: OMA scaling to massive IoT connectivity (trillions of devices)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: OMA's one-resource-per-user model cannot scale to massive IoT because connecting thousands
    of IoT devices requires prohibitively many orthogonal resources, making the approach computationally
    and spectrally infeasible.
  span: s:009
operator_interface:
  requires:
  - A set of agents sharing a single resource dimension but exhibiting heterogeneous channel/signal strengths
    (ordered by a measurable quality metric)
  - A receiver with sufficient dynamic range to resolve and subtract a stronger interfering component
    from a composite signal
  - Channel-state information (or at minimum a user-ordering) available at the transmitter for power-allocation
    design
  produces:
  - Simultaneous full-bandwidth access for all agents on a single shared resource, with sum-rate strictly
    exceeding orthogonal partitioning at high SNR
  - A strict ordering of decoding complexity proportional to the number of superimposed agents (sequential
    SIC)
  conflicts_with:
  - When channel-state information is unavailable or stale, power allocation and SIC ordering fail
  - When the number of superimposed agents grows large, SIC complexity and error propagation become prohibitive
  - When agents have homogeneous channel strengths, the power-domain separation vanishes and SIC cannot
    distinguish layers
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Superimpose multiple signals at distinct power levels onto a single shared resource,
    then apply ordered sequential cancellation at each receiver to peel off stronger components and recover
    weaker ones, converting a resource-partitioning problem into a power-domain decomposition with interference
    subtraction.

    '
  before_state: 'N agents each require access to a single shared resource dimension, but their channel/signal
    strengths are heterogeneous and ordered; orthogonal partitioning assigns each agent a disjoint slice,
    wasting capacity on the resource allocated to the weakest agent.

    '
  obstacle: 'The orthogonality constraint forces a one-to-one mapping between agents and resource slices,
    so bandwidth (or equivalent resource) allocated to a weak agent cannot be reused by a strong agent,
    capping sum throughput and sacrificing fairness when channel qualities are disparate.

    '
  transformation: '(1) Allocate power asymmetrically — more power to the weaker agent — so that the composite
    signal is ordered by decodability. (2) The weakest agent decodes its own message by treating all others
    as noise. (3) Each stronger agent sequentially decodes and subtracts (cancels) the messages of all
    weaker agents via successive interference cancellation, then decodes its own message at residual-free
    SNR. This replaces orthogonal resource splitting with power-domain superposition plus ordered cancellation.

    '
  invariant_exploited: 'The strict ordering of channel/signal strengths across agents creates a natural
    decoding hierarchy: the strongest interfering component is always the most reliably decodable, enabling
    perfect (or near-perfect) cancellation before the next layer is decoded — an ordered annihilation
    of interference analogous to Gram-Schmidt orthogonalization but in the power domain rather than a
    vector-space basis.

    '
  cost_paid: '(1) SIC complexity scales linearly with the number of superimposed agents (sequential decoding).
    (2) Error propagation: a decoding failure at any layer corrupts all subsequent layers. (3) Requires
    channel-state information at the transmitter for power allocation and at receivers for SIC ordering,
    incurring pilot/feedback overhead. (4) User clustering for >2 agents is NP-hard in general. (5) The
    weak agent''s rate is reduced by treating stronger agents'' signals as noise (SINR loss).

    '
  preconditions:
  - Agents exhibit strictly ordered and measurable channel/signal strengths (heterogeneity is essential)
  - Transmitter has channel-state information (or at least a reliable ordering) to set power allocation
    coefficients
  - Receiver dynamic range and processing capability suffice to resolve and subtract the strongest interfering
    component
  - Number of superimposed agents is small enough that SIC complexity and error propagation remain manageable
  failure_modes:
  - When channel strengths are nearly equal, power-domain separation vanishes and SIC cannot reliably
    decode and cancel layers
  - When CSI is stale or absent, power allocation is suboptimal and SIC ordering may be wrong, causing
    cascading decoding failures
  - When the number of superimposed agents is large, SIC depth and error accumulation degrade all but
    the last-decoded layer
  - When the weak agent's SINR (after treating stronger signals as noise) falls below the decoding threshold,
    the weakest agent is effectively dropped
sources:
- id: ARXIV-1511.08610
  title: Application of Non-Orthogonal Multiple Access in LTE and 5G Networks
  url: https://doi.org/10.1109/mcom.2017.1500657cm
solves:
- P-application-of-non-orthogonal-multiple-access-in-lte-and
uses:
- power-domain-superposition
- successive-interference-cancellation
- asymmetric-power-allocation
breaks_obstacle:
- orthogonal-resource-partitioning
- weak-channel-spectral-waste
depends_on: []
combines_with:
- ARXIV-2310.02559
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 58.12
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
    exec_on: eng-13
    box: BoxD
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
- **One-Sentence Insight:** NOMA achieves higher spectral efficiency than OMA by serving multiple users on the same time/frequency/code resource but at different power levels, then using successive interference cancellation (SIC) at the strong-user receiver to peel off and decode each message [s:002][s:006].
- **The Trick:** Allocate *more* power to the user with the *weaker* channel so that user can decode directly by treating the other's signal as noise, while the strong user first decodes the weak user's message, subtracts it, and then decodes its own — a reversal of conventional water-filling power allocation [s:006].
- **Counterfactual:** Without NOMA, bandwidth allocated to users with poor channel conditions is wasted because OMA splits resources orthogonally; NOMA lets strong-channel users reuse those same resources, recovering spectral efficiency that OMA forfeits [s:004].

## 1. What Was the Problem?
Conventional orthogonal multiple access (OMA) techniques such as OFDMA, used in 3GPP-LTE, split bandwidth resources (e.g., subcarriers) among users so that each user occupies an orthogonal slice of time, frequency, or code [s:004]. When some users have poor channel conditions, the bandwidth allocated to them yields low data rates, and that spectrum cannot be reused by users with strong channels — spectral efficiency drops significantly [s:004]. Opportunistic scheduling helps throughput but sacrifices user fairness by serving only users with strong channels [s:004]. For 5G, which must support massive IoT connectivity (trillions of devices), OMA's one-resource-per-user model cannot scale: connecting thousands of IoT devices under OMA requires prohibitively many orthogonal resources [s:009]. The core problem is therefore how to serve users with heterogeneous channel conditions on the same resource while maintaining both high throughput and fairness [s:004][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
OMA's fundamental constraint is orthogonality: each user gets a dedicated, non-overlapping slice of time, frequency, or code, which means bandwidth allocated to a weak-channel user is effectively locked and cannot be exploited by a strong-channel user [s:004]. Conventional power-allocation strategies like water-filling allocate *more* power to users with *strong* channels, which maximizes throughput but starves weak users — the opposite of what fairness demands [s:006][s:009]. If throughput alone were the goal, all power would go to the strong user and the weak user would not be served at all [s:009]. The bottleneck is that OMA cannot simultaneously achieve high spectral efficiency and user fairness because its orthogonal resource assignment prevents any spectral reuse among users with disparate channel quality [s:004][s:009].

## 3. What Solution Worked
NOMA solves this by using the power domain as a multiple-access dimension: multiple users share the same time/frequency/code resource but transmit at different power levels [s:002][s:006]. The base station sends a superimposed signal containing all users' messages. The weak user treats the strong user's signal as noise and decodes its own message directly. The strong user employs SIC: it first decodes the weak user's message (which has higher power), subtracts it from the received signal, and then decodes its own message [s:006]. This yields a sum rate strictly larger than OMA at high SNR while ensuring every user is served [s:008][s:009]. The concept extends to MIMO-NOMA (beamforming or spatial multiplexing), cooperative NOMA (strong users relay for weak users), and interplay with cognitive radio [s:005][s:010][s:017][s:022]. Standardization efforts (3GPP MUST in Release 13) have confirmed approximately 20 % cell-average and cell-edge throughput gains [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The BS superimposes messages for multiple users at different power levels on the same time/frequency/code resource, allocating *more* power to the user with the weaker channel [s:006].
2. The weak user (User A, $|h_A|^2 < |h_B|^2$) treats the strong user's signal as noise and decodes its own message directly, because the high power $a_A$ on its message ensures sufficient SINR [s:006][s:008].
3. The strong user (User B) first decodes User A's message (which has higher power), then performs SIC — subtracting User A's decoded signal from the composite received signal — and finally decodes its own message at full SNR [s:006].
4. At high SNR, User B's rate approaches $\log_2(\rho|h_B|^2)$ (full bandwidth, no splitting), while User A's rate approaches $\log_2(\rho a_A |h_A|^2)$, yielding a NOMA sum rate that exceeds the OMA sum rate of $\frac{1}{2}\log_2(\rho|h_A|^2) + \frac{1}{2}\log_2(\rho|h_B|^2)$ [s:008].
5. The gain arises because NOMA gives each user access to the full bandwidth (no $\frac{1}{2}$ splitting factor), and the power-domain superposition plus SIC converts the strong user's channel advantage into an interference-cancellation capability rather than a resource-allocation advantage [s:004][s:008].
6. This framework extends to MIMO via beamforming (spatial clustering + intra-cluster NOMA) or spatial multiplexing (multiple independent streams per antenna), to cooperative NOMA (strong users relay decoded messages for weak users), and to cognitive radio (strong user acts as secondary user on primary user's band) [s:011][s:015][s:017][s:022].

## 5. Concrete Walkthrough / Core Equation
We verify the high-SNR NOMA sum-rate advantage over OMA for a two-user downlink. Consider User A with channel gain $|h_A|^2 = 1$ and User B with $|h_B|^2 = 4$, power allocation $a_A = 0.8$, $a_B = 0.2$, and transmit SNR $\rho = 100$ [s:008]. At high SNR, OMA splits bandwidth so each user gets rate $\frac{1}{2}\log_2(1 + \rho|h|^2)$, while NOMA gives User A rate $\log_2\!\bigl(1 + \frac{\rho a_A |h_A|^2}{1 + \rho a_B |h_A|^2}\bigr)$ and User B rate $\log_2(1 + \rho a_B |h_B|^2)$ [s:008]. We check that NOMA sum rate exceeds OMA sum rate. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

rho = 100.0
hA2 = 1.0   # |h_A|^2
hB2 = 4.0   # |h_B|^2
aA  = 0.8   # power coeff for weak user A
aB  = 0.2   # power coeff for strong user B

# OMA: each user gets half the bandwidth
rate_oma_A = 0.5 * np.log2(1 + rho * hA2)
rate_oma_B = 0.5 * np.log2(1 + rho * hB2)
sum_rate_oma = rate_oma_A + rate_oma_B

# NOMA: full bandwidth for both users
# User A decodes treating B's signal as noise
rate_noma_A = np.log2(1 + (rho * aA * hA2) / (1 + rho * aB * hA2))
# User B decodes A's message first (SIC), then its own at full SNR
rate_noma_B = np.log2(1 + rho * aB * hB2)
sum_rate_noma = rate_noma_A + rate_noma_B

# Verify NOMA sum rate > OMA sum rate
assert sum_rate_noma > sum_rate_oma, "NOMA should exceed OMA"
# Verify individual rates: NOMA gives User B full bandwidth advantage
assert rate_noma_B > rate_oma_B, "Strong user should benefit from full bandwidth"
print(f"OMA sum rate: {sum_rate_oma:.4f}, NOMA sum rate: {sum_rate_noma:.4f}")
```

The assertion confirms that NOMA's sum rate exceeds OMA's because both users access the full bandwidth instead of splitting it, and the power-domain superposition with SIC at the strong user recovers the interference cost [s:008][d:toy_check].

## 6. Verification & Where It Breaks
The 3GPP MUST study item (Release 13) confirmed approximately 20 % cell-average and cell-edge throughput gains from non-orthogonal transmission schemes, validating the theoretical gain in practical link-level and system-level evaluations [s:028]. However, several conditions limit the approach. First, most existing work assumes perfect CSI at both transmitter and receiver, which is difficult to realize because sending more pilot signals to improve channel estimation accuracy reduces spectral efficiency [s:036]. Second, many NOMA protocols require CSI at the transmitter, causing significant system overhead; a promising mitigation is using only a few feedback bits to convey the ordering of users' channel conditions [s:036]. Third, extending NOMA beyond two users introduces a combinatorial user-clustering problem that is NP-hard, making exhaustive search computationally prohibitive [s:033]. Fourth, in NOMA with spatial multiplexing, the strong user must jointly detect multiple signals twice, which can be computationally demanding at the receiver [s:035]. Finally, power allocation coefficients critically impact performance, and optimal power allocation for cooperative NOMA remains an open research topic [s:020].
