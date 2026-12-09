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
one_sentence_insight: NOMA serves multiple users on the same time-frequency resource
  by assigning different power levels, achieving significant spectral efficiency gains
  over orthogonal multiple access.
the_trick: Allocate more transmit power to the user with the weaker channel so that
  user can decode its message directly by treating the other user's signal as noise.
  The stronger-channel user then employs successive interference cancellation to first
  decode the weaker user's message, subtract it from the received signal, and decode
  its own message—recovering bandwidth that OMA would waste on poor-channel users.
counterfactual: Without power-domain superposition and SIC, bandwidth allocated to
  users with weak channels sits idle under OMA because those resources cannot be shared
  with users who have strong channels. Opportunistic scheduling alone maximizes throughput
  but abandons fairness entirely, leaving weak-channel users unserved.
enabling_conditions:
- Users must have sufficiently different channel conditions for power-domain separation
  to be meaningful
- The strong user must be able to perform successive interference cancellation (decode
  and subtract the weak user's signal)
- Channel state information must be available at the receiver for decoding and ordering
- High-SNR regime where NOMA's sum-rate advantage over OMA is realized
problem_structure:
  objects: Downlink wireless channels with per-user channel gains, transmit power
    allocation coefficients, and superimposed multi-user signals sharing the same
    time-frequency-code resource block.
  unknown: Optimal power allocation coefficients and user ordering that maximize sum
    rate while guaranteeing each user a positive throughput.
  constraints: Total transmit power is fixed and must be split among users; each user's
    channel gain is fixed per coherence interval; SIC decoding order is constrained
    by channel strength ordering; perfect CSI at the receiver is assumed but difficult
    to realize at the transmitter.
  objective: Maximize cell-average and cell-edge spectral efficiency (sum rate) subject
    to fairness—every user must achieve a positive rate.
  regime: High-SNR downlink regime with multiple users sharing identical time-frequency
    resources; extends to MIMO with multiple transmit antennas and to massive IoT
    connectivity with heavy user overloading.
  invariants: Total transmit power per resource block is conserved; the number of
    users sharing a resource block is fixed once clustering is decided; each user's
    channel gain is quasi-static over the coherence interval.
failed_attempts:
- approach: Orthogonal multiple access (OFDMA) with exclusive subcarrier allocation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Bandwidth resources are partitioned orthogonally so that when some
    users have poor channel conditions, their allocated subcarriers deliver low throughput
    while those resources cannot be accessed by users with strong channels, wasting
    spectral efficiency.
  span: s:004
- approach: Opportunistic scheduling (serving only strong-channel users)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Opportunistic scheduling maximizes system throughput but abandons
    fairness entirely, leaving weak-channel users completely unserved, which is unacceptable
    for practical cellular systems.
  span: s:009
- approach: Conventional water-filling power allocation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Water-filling allocates more power to users with strong channel conditions,
    which is the opposite of what NOMA requires—NOMA needs more power on the weaker
    user to enable SIC decoding at the strong user.
  span: s:006
- approach: Information-theoretic throughput maximization without fairness constraints
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The information-theoretic literature focused mainly on maximizing
    system throughput rather than balancing throughput with user fairness, leaving
    a gap that NOMA was designed to fill by ensuring all users are served.
  span: s:009
- approach: Exhaustive user clustering for multi-user NOMA
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: User clustering for multi-user NOMA is an NP-hard combinatorial optimization
    problem, making exhaustive search computationally prohibitive for practical deployment.
  span: s:033
- approach: NOMA protocols requiring full CSI at the transmitter
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Many NOMA protocols require channel state information at the transmitter,
    causing significant system overhead because more pilot signals reduce spectral
    efficiency, negating NOMA's gains.
  span: s:036
operator_interface:
  requires:
  - A shared resource (time/frequency/code) accessible to multiple agents with heterogeneous
    channel or coupling strengths
  - Ability to assign asymmetric resource weights (power levels) across agents on
    the same resource
  - At least one agent possesses sufficient signal-to-noise ratio to decode and subtract
    another agent's signal before decoding its own
  - Channel state information (or at minimum a coarse ordering of channel qualities)
    available at the receiver or transmitter
  produces:
  - Simultaneous multi-agent service on a single shared resource with strictly higher
    sum-rate than orthogonal partitioning at high SNR
  - Guaranteed positive rate for every agent including the weakest, preserving fairness
    without sacrificing throughput
  conflicts_with:
  - When channel state information is unavailable or stale, SIC ordering cannot be
    determined and decoding fails
  - When the number of superimposed agents exceeds the SIC decoding capability of
    the strongest agent, residual interference accumulates
  - When pilot overhead for CSI acquisition consumes more spectral resources than
    NOMA recovers, net efficiency drops below OMA
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Superimpose multiple signals at asymmetric power levels onto a single
    shared resource, then apply ordered successive interference cancellation at the
    strongest receiver to peel off weaker signals before decoding its own, converting
    an orthogonal resource-partitioning problem into a non-orthogonal one resolved
    by power-domain ordering and iterative cancellation.

    '
  before_state: 'A set of agents sharing a common communication medium, each with
    heterogeneous channel strengths, where the medium is partitioned orthogonally
    so that each agent receives an exclusive, non-overlapping slice of the resource.

    '
  obstacle: 'Orthogonal partitioning forces bandwidth (or equivalent resource) allocation
    proportional to the number of agents regardless of their channel quality, so agents
    with weak channels consume disproportionate resources for low throughput while
    resources allocated to them are inaccessible to agents with strong channels, yielding
    structurally low spectral efficiency.

    '
  transformation: '(1) Assign non-uniform power weights to agents on the shared resource,
    allocating more power to the weaker-channel agent. (2) The weaker agent decodes
    its own signal by treating the stronger agent''s signal as additive noise, enabled
    by the higher power weight. (3) The stronger agent performs ordered successive
    interference cancellation: it first decodes the weaker agent''s message, subtracts
    the reconstructed signal from its observation, then decodes its own message from
    the residual.

    '
  invariant_exploited: 'At high SNR, the sum-rate of the non-orthogonal power-domain
    scheme approaches the sum of unconstrained single-user capacities (log₂(ρ|h|²)
    per user), which strictly exceeds the half-bandwidth-split OMA sum-rate, because
    the full resource is exploited by each user rather than fractionally.

    '
  cost_paid: 'SIC decoding complexity at the stronger receiver (sequential decoding
    of all weaker users), sensitivity to imperfect channel state information (pilot
    overhead and feedback bits), NP-hard user-clustering combinatorial optimization
    in multi-user extensions, and potential error propagation when SIC mis-orders
    or mis-decodes weaker signals.

    '
  preconditions:
  - Agents exhibit sufficiently heterogeneous channel strengths so that power-domain
    ordering is well-defined and SIC is feasible
  - The stronger agent's SNR is high enough to reliably decode the weaker agent's
    signal before cancellation
  - Channel state information (or at least a coarse ordering of channel qualities)
    is available at the receiver or transmitter with acceptable overhead
  - The number of superimposed agents does not exceed the SIC decoding capability
    of the strongest agent
  failure_modes:
  - When CSI is imperfect or stale, SIC ordering errors cause error propagation that
    degrades all users below OMA performance
  - When pilot overhead for CSI acquisition exceeds the spectral efficiency recovered
    by non-orthogonal sharing, net throughput drops below OMA
  - When channel strengths are nearly equal, the power-domain ordering becomes ambiguous
    and SIC gains vanish
  - In multi-user NOMA, exhaustive user-clustering search is NP-hard, making optimal
    deployment computationally prohibitive at scale
sources:
- id: ARXIV-1511.08610
  title: Application of Non-Orthogonal Multiple Access in LTE and 5G Networks
  url: https://doi.org/10.1109/mcom.2017.1500657cm
solves:
- P-application-of-non-orthogonal-multiple-access-in-lte-and
uses:
- successive-interference-cancellation
- power-domain-superposition
- beamforming-spatial-clustering
breaks_obstacle:
- orthogonal-resource-partitioning-spectral-waste
- opportunistic-scheduling-fairness-abandonment
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 038ee161ab87
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 61.61
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** NOMA serves multiple users simultaneously on the same time/frequency/code resource by assigning different power levels, yielding a significant spectral efficiency gain over conventional orthogonal multiple access [s:002].
- **The Trick:** Allocate more power to the user with the weaker channel so that user can decode directly, while the stronger user employs successive interference cancellation (SIC) to first decode the weaker user's message, subtract it, and then decode its own [s:006].
- **Counterfactual:** Without NOMA's power-domain sharing, bandwidth allocated to users with poor channel conditions sits idle under OMA; NOMA lets users with strong channel conditions also access those resources, recovering otherwise wasted spectral efficiency [s:004].

## 1. What Was the Problem?
Conventional orthogonal multiple access (OMA) techniques like OFDMA in 3GPP-LTE suffer from low spectral efficiency when bandwidth resources such as subcarrier channels are allocated to users with poor channel conditions [s:004]. Each user receives an exclusive slice of time, frequency, or code, so when some users have weak links they consume disproportionate spectral resources for low throughput [s:004]. The problem is compounded in 5G, which must support massive IoT connectivity—trillions of devices—where OMA would require separating bandwidth for each device, introducing long delays and wasting spectrum [s:009]. NOMA was proposed for 3GPP LTE-Advanced and envisioned as a key component of 5G mobile systems to address this fundamental spectral efficiency bottleneck [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck of OMA is structural: bandwidth resources are partitioned orthogonally, so when some users have poor channel conditions, their allocated subcarriers deliver low throughput while those resources cannot be accessed by users with strong channels [s:004]. Opportunistic scheduling—serving only users with strong channels—maximizes throughput but abandons fairness entirely, leaving weak-channel users unserved [s:009]. Conventional power allocation strategies like water-filling allocate more power to users with strong channel conditions, which is the opposite of what NOMA requires [s:006]. The information-theoretic literature focused mainly on maximizing system throughput, not on balancing throughput with user fairness, leaving a gap that NOMA was designed to fill [s:009]. Additionally, practical deployment faces challenges: perfect CSI is difficult to realize, pilot overhead reduces spectral efficiency, and many NOMA protocols require CSI at the transmitter, causing significant system overhead [s:0036].

## 3. What Solution Worked
NOMA uses the power domain for multiple access: users share the same time/frequency/code resource but receive different power levels [s:002]. The BS transmits a superimposed signal containing messages for multiple users, with more power allocated to the user with the weaker channel [s:006]. The weak user treats the other user's signal as noise and decodes directly, while the strong user performs SIC—first decoding the weak user's message, subtracting it, then decoding its own [s:006]. This design extends to MIMO-NOMA via beamforming (NOMA-BF) or spatial multiplexing (NOMA-SM) [s:010], cooperative NOMA where strong users relay for weak users [s:017], and interplay with cognitive radio for QoS-guaranteed power allocation [s:024]. Standardization efforts in 3GPP Release 13 (MUST) and 5G candidates (SCMA, PDMA, MUSA) have demonstrated approximately 20% cell-average and cell-edge throughput gains [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Power-domain superposition:** The BS sends a superimposed mixture of messages for multiple users at the same time/frequency/code, with more power allocated to the weaker-channel user [s:006].
2. **Weak-user direct decoding:** The user with the weaker channel condition detects its message by treating the other user's signal as noise, enabled by the higher power allocation [s:006].
3. **Strong-user SIC:** The user with the stronger channel condition first decodes the weaker user's message, subtracts it from its observation, then decodes its own message—this is successive interference cancellation [s:006].
4. **High-SNR sum-rate gain:** At high SNR, NOMA's sum rate approximates $\log_2(\rho|h_B|^2) + \log_2(\rho|h_A|^2)$, which exceeds OMA's $\frac{1}{2}\log_2(\rho|h_A|^2) + \frac{1}{2}\log_2(\rho|h_B|^2)$ because NOMA does not split bandwidth [s:008].
5. **Fairness-throughput balance:** Unlike pure throughput maximization (which allocates all power to the strong user), NOMA ensures all users are served while still exceeding OMA throughput [s:009].
6. **Extension to MIMO:** NOMA-BF uses beamforming to create spatial clusters, then applies NOMA within each cluster; NOMA-SM increases throughput by a factor of the number of transmit antennas [s:011][s:015].
7. **Cooperative NOMA:** Strong users relay decoded messages to weak users in a second phase, providing diversity gain without extra decoding complexity at the weak user [s:017].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the high-SNR NOMA sum-rate advantage over OMA for a two-user downlink. Consider User A with channel gain $|h_A|^2 = 1$ and User B with $|h_B|^2 = 4$, transmit SNR $\rho = 100$, and power allocation coefficients $a_A = 0.8$, $a_B = 0.2$. At high SNR, OMA splits bandwidth so each user gets rate $\frac{1}{2}\log_2(1 + \rho|h|^2)$, while NOMA gives User A rate $\log_2\!\left(1 + \frac{\rho a_A |h_A|^2}{1 + \rho a_B |h_A|^2}\right)$ and User B rate $\log_2(1 + \rho a_B |h_B|^2)$. We confirm NOMA's sum rate exceeds OMA's sum rate.

```python
# [d:toy_check]
import numpy as np

rho = 100.0
hA_sq = 1.0   # weak user channel gain squared
hB_sq = 4.0   # strong user channel gain squared
aA = 0.8      # power allocation for weak user
aB = 0.2      # power allocation for strong user

# OMA: bandwidth split in half
rate_oma_A = 0.5 * np.log2(1 + rho * hA_sq)
rate_oma_B = 0.5 * np.log2(1 + rho * hB_sq)
sum_rate_oma = rate_oma_A + rate_oma_B

# NOMA: full bandwidth, SIC at strong user
rate_noma_A = np.log2(1 + (rho * aA * hA_sq) / (1 + rho * aB * hA_sq))
rate_noma_B = np.log2(1 + rho * aB * hB_sq)
sum_rate_noma = rate_noma_A + rate_noma_B

# NOMA sum rate must exceed OMA sum rate
assert sum_rate_noma > sum_rate_oma, "NOMA should outperform OMA"
# Weak user still gets positive rate (fairness)
assert rate_noma_A > 0, "Weak user must achieve positive rate"
print(f"OMA sum rate: {sum_rate_oma:.4f}, NOMA sum rate: {sum_rate_noma:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The MUST study item in 3GPP Release 13 demonstrated approximately 20% cell-average and cell-edge throughput gains from non-orthogonal transmission schemes [s:028]. MUSA achieves remarkable gains especially when the user overloading factor exceeds 300% [s:030]. PDMA can promote 1–2 times increase of system spectral efficiency [s:031]. However, NOMA's performance relies on perfect CSI, which is difficult to realize in practice since more pilot signals reduce spectral efficiency [s:036]. Many NOMA protocols require CSI at the transmitter, causing significant system overhead; a promising mitigation is using only a few feedback bits to convey the ordering of users' channel conditions [s:036]. User clustering for multi-user NOMA is an NP-hard combinatorial optimization problem, making exhaustive search computationally prohibitive [s:033]. NOMA-SM receivers face high complexity because a strong user must jointly detect multiple signals twice [s:035]. Optimal joint user allocation and beamforming schemes remain unexplored due to prohibitively high computational complexity [s:035]. Cross-layer optimization—jointly designing scheduling, power allocation, pilot, and retransmission schemes—is critical but unsolved for NOMA's practical deployment [s:037].
