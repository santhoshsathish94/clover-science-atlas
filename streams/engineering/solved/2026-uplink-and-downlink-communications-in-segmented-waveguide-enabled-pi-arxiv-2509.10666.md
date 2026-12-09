---
schema_version: '2.1'
id: ARXIV-2509.10666
kind: solved_problem
title: Uplink and Downlink Communications in Segmented Waveguide-Enabled Pinching-Antenna Systems (SWANs)
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 0a285dec433449c4ad2062817c06ce6029758db67ed097b7aaf6f69cba523248
raw_observation:
  what_was_getting_in_the_way: When multiple pinching antennas share a single continuous waveguide, a
    signal captured by one antenna re-radiates through others along the same guide — the inter-antenna
    radiation effect — making the multi-antenna uplink signal model mathematically intractable [s:008].
    Additionally, a single long waveguide accumulates in-waveguide propagation loss proportional to the
    full service-region length, which becomes a major limiting factor in large-scale deployments [s:009].
  what_changed: The authors replaced the single continuous waveguide with M short dielectric waveguide
    segments arranged end-to-end but not physically interconnected, each with its own feed point relayed
    to the base station via lossless wired links [s:011][s:020]. By activating only one pinching antenna
    per segment, the inter-antenna radiation effect is eliminated entirely, yielding a tractable multi-antenna
    uplink signal model [s:012].
  what_moved: The average in-waveguide propagation gain increases monotonically with M and approaches
    1 as M→∞; for a concrete example with D_x=100 m and κ=0.08 dB/m, only M≥9 segments are needed to ensure
    the gain is at least 0.9 [s:040][s:041].
one_sentence_insight: Segmenting a long waveguide into independent short segments with dedicated feed
  points eliminates inter-antenna radiation and makes in-waveguide loss vanish as segments multiply.
the_trick: Activate exactly one pinching antenna per segment so that no signal captured by one antenna
  can re-radiate through another antenna on the same waveguide, then connect each segment's feed point
  independently to the base station via lossless wired links. This bounds the effective in-waveguide propagation
  distance by the segment length L=D_x/M rather than the full span D_x, converting a recursive multi-antenna
  problem into a sum of independent single-antenna problems.
counterfactual: Without segmentation, a conventional single-waveguide system must either restrict to single-antenna
  operation — forfeiting array gain — or accept an oversimplified model that ignores inter-antenna radiation,
  yielding physically inconsistent results [s:008]. In-waveguide loss also scales with the full deployment
  length, degrading performance in large-area deployments [s:009].
enabling_conditions:
- Each waveguide segment must be physically isolated from its neighbors (no interconnection), so signals
  cannot propagate across segment boundaries.
- Each segment must have its own dedicated feed point connected to the base station via a low-loss wired
  link (optical fiber or coaxial cable).
- Exactly one pinching antenna is activated per segment in uplink to guarantee the inter-antenna radiation
  effect is eliminated by construction.
- The free-space line-of-sight channel model holds, which is appropriate for the high-frequency bands
  where pinching-antenna systems are envisioned.
problem_structure:
  objects: A set of M dielectric waveguide segments, each of length L=D_x/M, with one or more reconfigurable
    pinching antennas whose positions along the segment are tunable. Each segment has a dedicated feed
    point connected to the base station via a lossless wired link. The physical domain is a 1-D linear
    array spanning total length D_x.
  unknown: Optimal pinching-antenna placement positions along each segment and the resulting received
    SNR (uplink) or transmitted SNR (downlink), expressed as closed-form functions of segment count M,
    segment length L, and user location.
  constraints: Exactly one active pinching antenna per segment in uplink (to eliminate inter-antenna radiation).
    Free-space line-of-sight channel model. Single-antenna user in a single time-frequency resource block.
    Wired links assumed lossless. In-waveguide attenuation follows exponential decay with coefficient
    α=κ ln10/20 per meter.
  objective: Maximize average received SNR at the base station (uplink) or at the user (downlink) by optimizing
    pinching-antenna placement and segment protocol selection, while characterizing the scaling law of
    in-waveguide propagation gain with respect to M.
  regime: Finite but large deployment regime where D_x is much larger than the wavelength and the in-waveguide
    attenuation coefficient κ is non-negligible over the full span. The key asymptotic is M→∞ where segment
    length L→0 and in-waveguide loss vanishes.
  invariants: Total service-region span D_x is fixed. The number of active pinching antennas equals the
    number of segments in uplink (one per segment). The in-waveguide propagation gain A_SS^ul is a concave,
    monotonically increasing function of M that equals the conventional single-waveguide gain at M=1 and
    approaches 1 as M→∞.
failed_attempts:
- approach: Single-PA-only operation on a conventional continuous waveguide
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Restricting to a single pinching antenna avoids the inter-antenna radiation problem but
    throws away the array gain that motivates multi-antenna deployment in the first place, leaving the
    system unable to exploit spatial diversity or beamforming benefits [s:008].
  span: s:008
- approach: Multi-PA operation on a conventional continuous waveguide with inter-antenna radiation ignored
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Neglecting the inter-antenna radiation effect produces an oversimplified signal model
    that is physically inconsistent — the captured signal from one antenna genuinely re-radiates through
    others along the shared waveguide, so ignoring this coupling yields results that do not reflect real
    system behavior [s:008].
  span: s:008
- approach: Single long continuous waveguide covering the full service region
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: In-waveguide propagation loss scales proportionally with the full waveguide length D_x,
    which becomes a major limiting factor for large-area deployments; existing prototypes use waveguides
    of only 0.4–1.2 m, confirming that long waveguides are not yet practical [s:009][s:012].
  span: s:009
operator_interface:
  requires:
  - A single continuous medium supporting bidirectional signal propagation between multiple nodes
  - A per-node coupling mechanism that can be independently activated or deactivated
  - A lossless or low-loss external relay path from each partition boundary to the central processor
  - A line-of-sight or deterministic propagation channel model
  produces:
  - A tractable multi-node signal model decomposable into independent single-node sub-problems
  - A propagation gain that approaches unity as the number of partitions increases, with provable concavity
    (diminishing returns)
  - A scaling law where effective loss depends on partition length rather than total span
  conflicts_with:
  - Activating multiple nodes per partition reintroduces the original inter-node coupling
  - Rich-scattering or non-line-of-sight channels invalidate the deterministic placement lemma
  - If external relay links incur significant loss, the advantage over the monolithic architecture diminishes
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'A single continuous medium of total extent D is partitioned into M disjoint
    segments of extent L = D/M, each with an independent boundary-to-central-processor relay. Activating
    exactly one node per segment creates a two-level hierarchy: within-segment (single-node, no inter-node
    coupling) and across-segment (independent sub-problems combined at the central processor via selection,
    aggregation, or multiplexing).

    '
  abstract_form: 'Partition a single continuous propagation medium into M disjoint segments with independent
    boundary-to-processor relays, activate exactly one coupling node per segment to eliminate intra-segment
    re-radiation, reducing a coupled multi-node problem to M independent single-node sub-problems whose
    combined propagation gain approaches unity as M increases.

    '
  before_state: 'A single continuous medium of total extent D supporting bidirectional signal propagation
    between multiple nodes, where each node''s signal can re-radiate through other nodes along the same
    medium before reaching the central processor, creating a recursive coupling with no closed-form solution
    for multi-node configurations.

    '
  obstacle: 'Intra-segment re-radiation creates recursive inter-node coupling that renders the multi-node
    signal model intractable, while the monolithic medium''s propagation loss scales proportionally with
    the full extent D, becoming a dominant limiting factor at large deployment scales.

    '
  transformation: 'Partition the continuous medium into M disjoint segments of extent L = D/M, each with
    its own independent feed point connected to the central processor via a lossless external relay. Activate
    exactly one node per segment so that no captured signal can re-radiate through a second node on the
    same segment. The multi-node problem decomposes into M independent single-node sub-problems, each
    with propagation distance bounded by L rather than D.

    '
  invariant_exploited: 'The exponential attenuation function (1 − e^{−2αL})/(2αL) is monotonically increasing
    and concave in L, so partitioning a fixed total extent D into M equal segments of extent L = D/M yields
    a combined gain that increases with M and approaches 1 as M → ∞, with diminishing returns guaranteed
    by the negative second derivative.

    '
  cost_paid: 'M independent feed points and M external relay links (optical fiber or coaxial cable) replace
    a single feed point; M-fold hardware complexity in feed infrastructure. The concavity of the gain
    function means diminishing returns beyond a moderate M (e.g., M ≥ 9 suffices for ≥ 90% gain at D =
    100 m, κ = 0.08 dB/m). External relay links are assumed lossless, which is an approximation.

    '
  preconditions:
  - The medium supports bidirectional signal propagation with exponential attenuation characterized by
    a known coefficient α
  - Coupling nodes can be independently activated or deactivated per segment
  - A lossless or low-loss external relay path exists from each segment boundary to the central processor
  - The propagation channel is line-of-sight or deterministic enough for closed-form placement optimization
  failure_modes:
  - Activating more than one node per segment reintroduces intra-segment re-radiation, destroying the
    decomposition
  - In rich-scattering or non-line-of-sight environments, the deterministic placement lemma and closed-form
    gain expressions no longer hold
  - If external relay links incur significant loss, the net gain advantage over the monolithic architecture
    diminishes or reverses
  - Multi-user scenarios with inter-user interference are not addressed by the single-user decomposition
sources:
- id: ARXIV-2509.10666
  title: Uplink and Downlink Communications in Segmented Waveguide-Enabled Pinching-Antenna Systems (SWANs)
  url: https://doi.org/10.1109/tcomm.2026.3653885
solves:
- P-uplink-and-downlink-communications-in-segmented-waveguid
uses:
- ARXIV-2412.02376
breaks_obstacle:
- inter-antenna-radiation-in-shared-waveguide-uplink
- proportional-waveguide-loss-scaling-with-deployment-span
depends_on:
- id: ARXIV-2412.02376
  span: s:033
  reason: Optimal PA placement lemma from prior pinching-antenna work is invoked to prove that the optimal
    location aligns with the user projection under the segmented architecture.
combines_with: []
provenance:
  memory_snapshot_sha: 0827d4f9cfe2
  domain_engineer:
    role: eng-06
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 63.24
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** In conventional pinching-antenna systems (PASS) with a single long waveguide, signals captured by one pinching antenna (PA) can re-radiate through other PAs along the same waveguide — the inter-antenna radiation (IAR) effect — making the multi-PA uplink signal model mathematically intractable [s:008]. Additionally, a single long waveguide increases in-waveguide propagation loss proportionally to the full service-region length $D_x$, which becomes a major limiting factor in large-scale deployments [s:009].

- **What Changed:** The authors replaced the single continuous waveguide with $M$ short dielectric waveguide segments arranged end-to-end but not physically interconnected, each with its own feed point relayed to the base station via lossless wired links (optical fiber or coaxial cable) [s:011][s:020]. By activating only one PA per segment, the IAR effect is eliminated entirely, yielding a tractable multi-PA uplink signal model [s:012].

- **What Moved:** The average in-waveguide propagation gain $A_{\rm SS}^{\rm ul}$ increases monotonically with $M$ and approaches 1 as $M \to \infty$, meaning in-waveguide loss becomes negligible [s:040]. For a concrete example with $D_x = 100$ m and $\kappa = 0.08$ dB/m, only $M \geq 9$ segments are needed to ensure $A_{\rm SS}^{\rm ul} \geq 0.9$ [s:041].

- **One-Sentence Insight:** Segmenting a long waveguide into independent short segments with dedicated feed points eliminates both the inter-antenna radiation effect in uplink and the scaling of in-waveguide loss with total deployment length, converting a previously intractable multi-PA uplink problem into a solvable one with provably diminishing attenuation [s:012][s:039].

- **The Trick:** Activate exactly one PA per segment so that no signal captured by one PA can re-radiate through another PA on the same waveguide, then connect each segment's feed point independently to the base station via lossless wired links, so that the effective in-waveguide propagation distance is bounded by the segment length $L = D_x / M$ rather than the full span $D_x$ [s:012][s:020].

- **Counterfactual:** Without segmentation, a conventional single-waveguide PASS must accept either (a) single-PA-only operation to avoid IAR, forfeiting array gain, or (b) multi-PA operation with an oversimplified model that ignores IAR, yielding physically inconsistent results [s:008]. Furthermore, in-waveguide loss scales with the full $D_x$, degrading performance in large-area deployments [s:009].

---

## 1. What Was the Problem?

Pinching-antenna systems (PASS) use a dielectric waveguide with small dielectric particles ("pinching antennas") attached at reconfigurable positions to radiate or receive signals, enabling antennas to be placed close to users and reducing large-scale path loss [s:005]. However, existing PASS architectures face three critical problems that block practical deployment at scale [s:007].

First, the uplink signal model for multi-PA PASS is mathematically intractable. When multiple PAs are deployed along a single continuous waveguide, a signal captured by one PA can re-radiate through other PAs as it propagates toward the feed point — the inter-antenna radiation (IAR) effect [s:008]. Most existing uplink studies either restrict to single-PA deployments or neglect IAR entirely, producing oversimplified models [s:008]. No tractable and physically consistent multi-PA uplink signal model existed prior to this work [s:008].

Second, deploying a single long waveguide to cover a large service region increases in-waveguide propagation loss proportionally to the full waveguide length, which becomes a major limiting factor at scale [s:009]. Third, long waveguides are fragile and difficult to maintain — a single point of damage can be hard to detect and requires replacing the entire waveguide [s:010].

---

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was architectural: conventional PASS uses a single continuous dielectric waveguide, which couples two problems that are impossible to disentangle in that topology [s:008][s:009].

For uplink, the IAR effect arises because PAs on a shared waveguide are electromagnetically coupled through the waveguide medium itself. A signal captured by one PA propagates along the waveguide and can be re-radiated by another PA before reaching the feed point [s:008]. This creates a recursive signal model with no closed-form solution for multi-PA configurations. The existing workaround — restricting to single-PA operation — throws away the array gain that motivates multi-PA deployment in the first place [s:008].

For downlink and general deployment, a single long waveguide means the propagation distance from any PA to the feed point can be as large as the full service-region span $D_x$. The in-waveguide attenuation factor $\kappa$ (in dB/m) then causes loss proportional to $D_x$, which numerical results show significantly degrades system performance for large deployments [s:009]. Existing prototypes by NTT DOCOMO use waveguides of only 0.4 m to 1.2 m, confirming that long waveguides are not yet practical [s:012].

No prior work had proposed an architectural change that simultaneously resolves both the IAR intractability and the long-waveguide loss scaling [s:008][s:009].

---

## 3. What Solution Worked

The authors proposed the Segmented Waveguide-enabled pinching-ANtenna system (SWAN), which replaces the single continuous waveguide with $M$ short dielectric waveguide segments arranged end-to-end but not physically interconnected [s:011]. Each segment has its own feed point, connected to the base station via lossless wired links such as optical fiber or coaxial cable [s:020].

Three operating protocols were introduced to process signals from different segments at baseband: **Segment Selection (SS)** — only one segment connected at a time via a simple switch; **Segment Aggregation (SA)** — all $M$ feed points connected to a single RF chain via a power splitter; and **Segment Multiplexing (SM)** — each segment connected to its own dedicated RF chain, enabling optimal digital processing like maximal-ratio combining (MRC) in uplink and maximal-ratio transmission (MRT) in downlink [s:027][s:028][s:029][s:031].

For uplink, activating exactly one PA per segment eliminates IAR, yielding a tractable signal model [s:012][s:025]. PA placement algorithms were developed for each protocol to maximize received SNR, and closed-form SNR expressions were derived with scaling laws with respect to the number of segments $M$ [s:014]. For downlink, multiple PAs can be activated within each segment, with placement methods optimizing received SNR [s:015].

---

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Segmentation eliminates IAR by construction.** By activating only one PA per segment, there is no second PA on the same waveguide for a captured signal to re-radiate through. This reduces the multi-PA uplink problem to a sum of independent single-PA problems, one per segment, each with a clean closed-form signal model [s:012][s:025].

2. **Segmentation shortens the in-waveguide propagation distance.** Each segment has length $L = D_x / M$, so the maximum distance from any PA to its feed point is $L$, not $D_x$. The in-waveguide propagation gain for SS-based SWAN is $A_{\rm SS}^{\rm ul} = \frac{1 - e^{-2\alpha D_x / M}}{2\alpha D_x / M}$, which increases monotonically with $M$ and approaches 1 as $M \to \infty$ [s:036][s:037][s:040].

3. **The scaling law changes from $D_x$-proportional to $L$-proportional.** In conventional PASS, average in-waveguide loss scales with the full side length $D_x$. In SWAN, it scales with $L = D_x / M$. Using a first-order Taylor expansion, $\lim_{M \to \infty}(1 - e^{-2\alpha D_x / M}) \simeq 2\alpha D_x / M$, confirming that loss vanishes as segments multiply [s:039].

4. **Concavity in $M$ means diminishing returns.** The second derivative of $A_{\rm SS}^{\rm ul}$ with respect to $M$ is negative, so improvement diminishes as $M$ grows. For $D_x = 100$ m and $\kappa = 0.08$ dB/m ($\alpha = 0.0092$ m$^{-1}$), only $M \geq 9$ segments suffice to achieve $A_{\rm SS}^{\rm ul} \geq 0.9$ [s:041].

5. **SWAN outperforms conventional PASS in both uplink and downlink.** The ratio $A_{\rm SS}^{\rm ul} / A^{\rm ul}$ is monotonically increasing in $M$ and also increases with the service-region size $D_x$, meaning the advantage of SWAN grows with deployment scale [s:042]. Among the three protocols, SM achieves the performance upper bound, followed by SA, then SS [s:016].

6. **Optimal PA placement aligns with the user's projection.** Under SS, the optimal PA location nearly coincides with the user's $x$-coordinate projected onto the waveguide, minimizing free-space path loss. This is proven via a lemma from prior work [32] and validated numerically [s:033][s:034].

---

## 5. Concrete Walkthrough / Core Equation

We verify the key scaling-law identity: the average in-waveguide propagation gain $A_{\rm SS}^{\rm ul}$ for the SS protocol increases with the number of segments $M$ and approaches 1 as $M \to \infty$. The closed-form expression derived in the paper is [s:036][s:040]:

$$A_{\rm SS}^{\rm ul}(M) = \frac{1 - e^{-2\alpha D_x / M}}{2\alpha D_x / M}$$

where $\alpha = \kappa \ln 10 / 20$ and $D_x = LM$. We verify this identity numerically using the paper's own example parameters: $D_x = 100$ m, $\kappa = 0.08$ dB/m, giving $\alpha = 0.0092$ m$^{-1}$ [s:041]. We confirm that $A_{\rm SS}^{\rm ul} \geq 0.9$ for $M = 9$ and that the function is monotonically increasing in $M$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from paper: D_x=100 m, kappa=0.08 dB/m, alpha=0.0092 m^-1 [s:041]
D_x = 100.0
kappa = 0.08
alpha = kappa * np.log(10) / 20  # alpha = 0.0092 m^-1

# Closed-form average in-waveguide propagation gain [s:036]
def A_SS(M):
    x = 2 * alpha * D_x / M
    return (1 - np.exp(-x)) / x

# Verify monotonicity: A_SS increases with M
Ms = np.arange(1, 51)
A_vals = [A_SS(m) for m in Ms]
for i in range(1, len(Ms)):
    assert A_vals[i] > A_vals[i-1], f"Not monotone at M={Ms[i]}"

# Verify A_SS >= 0.9 for M >= 9 (paper's claim [s:041])
assert A_SS(9) >= 0.9, f"A_SS(9)={A_SS(9):.4f} < 0.9"

# Verify limit: A_SS -> 1 as M -> infinity
assert abs(A_SS(10000) - 1.0) < 1e-3, f"Limit not approaching 1: A_SS(10000)={A_SS(10000):.8f}"

# Verify A_SS(M=1) equals conventional PASS gain (paper states A^ul = A_SS^ul at M=1 [s:042])
A_conv = (1 - np.exp(-2 * alpha * D_x)) / (2 * alpha * D_x)
assert np.isclose(A_SS(1), A_conv), "M=1 should match conventional PASS"

# Verify the ratio A_SS/A_conv > 1 for M > 1 (SWAN beats conventional PASS [s:042])
for m in [2, 5, 10, 50]:
    assert A_SS(m) / A_conv > 1.0, f"Ratio <= 1 at M={m}"

print(f"A_SS(1)={A_SS(1):.6f}, A_SS(9)={A_SS(9):.6f}, A_SS(100)={A_SS(100):.6f}, A_SS(10000)={A_SS(10000):.8f}")
print("All assertions passed.")
```

---

## 6. Verification & Where It Breaks

**Verification.** The theoretical analysis is validated through numerical results showing that: (i) SM achieves the performance upper bound, followed by SA, then SS; (ii) SWAN outperforms conventional PASS in both uplink and downlink, with the gain increasing as the service-region side length $D_x$ grows; and (iii) in SA, activating all segments is not always optimal — there exists a segment number that maximizes system performance [s:016]. The concavity of $A_{\rm SS}^{\rm ul}$ in $M$ is proven analytically via the second derivative being negative, confirmed by the inequality $(1 + \frac{2\alpha D_x}{M})e^{-2\alpha D_x/M} < 1$ for $M > 0$ [s:037]. The optimal PA placement aligning with the user's projection is proven via a lemma from prior work [32] and validated numerically [s:034].

**Where it breaks.** The analysis assumes a free-space line-of-sight (LoS) channel model, which is appropriate for the high-frequency bands where PASS is envisioned but would not hold in rich-scattering or non-LoS environments [s:022]. The uplink tractability relies on activating exactly one PA per segment; activating multiple PAs per segment reintroduces the IAR effect that segmentation was designed to eliminate [s:025]. The wired links from feed points to the base station are assumed lossless, which is a simplification — in practice, optical fiber and coaxial cables do incur some loss, though the authors argue it is negligible compared to in-waveguide propagation loss [s:020]. The analysis considers a single-antenna user in a single time-frequency resource block; multi-user scenarios with inter-user interference are deferred to future work [s:019]. Finally, hybrid protocols (HSS/A, HSS/M) that combine features of SS, SA, and SM are identified as promising but not analyzed in this paper [s:032].
