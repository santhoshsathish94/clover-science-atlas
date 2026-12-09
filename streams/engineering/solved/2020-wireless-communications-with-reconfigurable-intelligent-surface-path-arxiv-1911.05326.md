---
schema_version: '2.1'
id: ARXIV-1911.05326
kind: solved_problem
title: 'Wireless Communications With Reconfigurable Intelligent Surface: Path Loss Modeling and Experimental
  Measurement'
year: 2020
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 51253304904d306ed59d61b398026cbb148c9e36397b1461a50fef265e3dd152
one_sentence_insight: RIS-assisted free-space path loss follows three distinct scaling laws — quartic
  in the far field and quadratic in near-field broadcasting — governed by the surface's electrical size
  relative to the near-far-field boundary.
the_trick: Derive a single general electromagnetic formula (Theorem 1) that accounts for the physical
  dimensions of the RIS, the radiation patterns of both antennas and each unit cell, and the per-cell
  reflection coefficients, then specialize it into tractable closed-form path loss models by analyzing
  near-field versus far-field regimes and beamforming versus broadcasting scenarios.
counterfactual: Without electromagnetic grounding, engineers would continue treating the RIS as a simple
  diagonal phase-shift matrix, yielding path loss predictions that ignore RIS physical size, near-field
  focusing effects, and unit-cell radiation patterns — leading to fundamentally wrong link budgets and
  system designs.
enabling_conditions:
- Free-space propagation regime with no multipath or clutter between transmitter, RIS, and receiver
- Known and fixed RIS physical geometry (unit cell count, cell size, total aperture dimensions)
- Well-defined near-field/far-field boundary at L = 2D²/λ separating the two propagation regimes
- Continuous or sufficiently fine discrete phase-shift control across unit cells
- Measured radiation patterns for both the antennas and individual RIS unit cells
problem_structure:
  objects: A transmitter antenna, a receiver antenna, and a reconfigurable intelligent surface modeled
    as an N×M grid of sub-wavelength unit cells with tunable reflection coefficients and known radiation
    patterns, all embedded in free space.
  unknown: The closed-form path loss (received signal power as a function of distances d₁, d₂, RIS dimensions,
    wavelength, and unit-cell properties) for each propagation regime.
  constraints: Free-space propagation only; direct transmitter-receiver link ignored; RIS lies in the
    x-y plane; unit cells are sub-wavelength; phase shifts are applied per-cell; the near-field/far-field
    boundary is fixed at L = 2D²/λ.
  objective: Derive a general electromagnetic formula for received power, then specialize it into tractable
    path loss scaling laws (far-field beamforming, near-field beamforming, near-field broadcasting) validated
    against measurements.
  regime: Free-space electromagnetic propagation at a single carrier frequency, spanning both near-field
    (distance < 2D²/λ) and far-field (distance > 2D²/λ) regimes, with RIS electrical size ranging from
    small to large relative to wavelength.
  invariants: The total RIS aperture area and unit-cell geometry are fixed; the wavelength is fixed; energy
    conservation holds across the reflection process; the far-field boundary L = 2D²/λ is invariant once
    RIS dimensions and wavelength are set.
failed_attempts:
- approach: Treating the RIS as a simplistic diagonal phase-shift matrix ignoring physical dimensions
    and electromagnetic properties
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Most prior works modeled the RIS purely as a diagonal matrix of phase shift values, completely
    ignoring physical factors such as the actual size of the RIS and the near-field/far-field effects
    that fundamentally govern how electromagnetic waves interact with the surface, making algorithm designs
    and performance predictions based on oversimplified assumptions that did not reflect real electromagnetic
    behavior.
  span: s:007
- approach: Relying on theoretical claims without any experimental channel measurements for validation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No channel measurements existed to validate any path loss model, leaving a complete gap
    between theoretical claims and physical reality, so system designers had no experimentally grounded
    way to predict coverage or plan deployments.
  span: s:007
operator_interface:
  requires:
  - A planar programmable-aperture array with known element spacing, physical extent, and operating wavelength
  - A well-defined near-field/far-field boundary L = 2D²/λ separating the two propagation regimes
  - Known or estimable radiation patterns for both endpoints and individual aperture elements
  produces:
  - Closed-form path-loss scaling laws (quartic in far-field, quadratic in near-field broadcasting) parameterized
    by aperture geometry and regime
  - Per-element phase-shift profiles that steer or focus the reflected field to a target direction or
    sector
  conflicts_with:
  - Multipath-rich or cluttered environments where the free-space assumption is violated
  - Hardware with discrete phase quantization too coarse for the continuous phase-gradient design to hold
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: programmable_aperture_regime_dependent_path_loss
  abstract_form: 'A planar array of individually programmable sub-wavelength elements is modeled via electromagnetic
    theory to derive regime-dependent closed-form path-loss scaling laws, where the electrical size of
    the aperture relative to the operating wavelength determines whether the received power scales as
    the product of endpoint distances squared or their sum squared.

    '
  before_state: 'A programmable planar aperture whose interaction with propagating waves is modeled only
    as a simple diagonal phase-shift matrix, ignoring physical extent, element radiation patterns, and
    near-field/far-field regime boundaries.

    '
  obstacle: 'Without accounting for the aperture''s physical dimensions and the near-field/far-field transition
    at L = 2D²/λ, path-loss predictions are fundamentally wrong — the quartic distance dependence of the
    far-field regime and the quadratic dependence of the near-field broadcasting regime are both missed,
    yielding invalid link budgets.

    '
  transformation: 'Derive a general electromagnetic formula for received power as a function of aperture
    geometry, element patterns, reflection coefficients, and endpoint distances; then partition the parameter
    space at the near-field/far-field boundary L = 2D²/λ and specialize into distinct closed-form scaling
    laws for each regime (far-field beamforming, near-field beamforming, near-field broadcasting).

    '
  invariant_exploited: 'The far-field/far-field boundary L = 2D²/λ is an invariant geometric property
    of any planar aperture of maximum dimension D at wavelength λ; beyond it, wavefront curvature is negligible
    and the phase gradient for steering is linear, while within it, spherical wavefront curvature demands
    a position-dependent phase correction — this dichotomy is invariant across all aperture sizes and
    frequencies.

    '
  cost_paid: 'The model assumes free-space propagation (no multipath or clutter), continuous phase-shift
    values (no hardware quantization), and known radiation patterns for all elements; the direct transmitter-receiver
    link is explicitly excluded.

    '
  preconditions:
  - Free-space or near-free-space propagation environment with no dominant multipath
  - Aperture electrical size D/λ is known and the near-field/far-field boundary L = 2D²/λ is well-defined
  - Element-level radiation patterns and reflection coefficients are available or estimable
  failure_modes:
  - In cluttered or multipath-rich environments the free-space path-loss formula underestimates total
    received power and misattributes scattering
  - Discrete hardware phase quantization introduces beam-pointing errors and grating lobes not captured
    by the continuous-phase model
  - For very large apertures at very short ranges, higher-order near-field effects beyond the geometric-optics
    mirror-image approximation may become significant
sources:
- id: ARXIV-1911.05326
  title: 'Wireless Communications With Reconfigurable Intelligent Surface: Path Loss Modeling and Experimental
    Measurement'
  url: https://doi.org/10.1109/twc.2020.3024887
solves:
- P-wireless-communications-with-reconfigurable-intelligent-
uses:
- close-in-free-space-reference-subtraction
- programmable-aperture-phase-gradient-steering
breaks_obstacle:
- missing-empirical-directional-channel-models
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6ad6e44aaa52
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 61.82
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The free-space path loss of an RIS-assisted wireless link follows three distinct scaling laws — proportional to $(d_1 d_2)^2$ in the far-field case and proportional to $(d_1 + d_2)^2$ in the near-field broadcasting case — governed by the RIS's electrical size and the near-field/far-field boundary at $L = 2D^2/\lambda$ [s:025] [s:040].
- **The Trick:** Derive a single general formula (Theorem 1) from electromagnetic theory that accounts for the physical dimensions of the RIS, the radiation patterns of both antennas and unit cells, and the reflection coefficients, then specialize it into tractable closed-form path loss models by analyzing near-field versus far-field regimes and beamforming versus broadcasting scenarios [s:008] [s:009] [s:019].
- **Counterfactual:** Without this electromagnetic grounding, engineers would continue treating the RIS as a simple diagonal phase-shift matrix, yielding path loss predictions that ignore RIS physical size, near-field focusing effects, and unit-cell radiation patterns — leading to fundamentally wrong link budgets and system designs [s:007].

## 1. What Was the Problem?

Wireless communications face exponentially growing data traffic demands, projected by the ITU to reach 5 zettabytes per month by 2030, driven by applications like virtual reality, holographic projection, and autonomous systems [s:003]. Reconfigurable intelligent surfaces (RISs) — metasurfaces comprised of sub-wavelength tunable unit cells — emerged as a promising technology to manipulate electromagnetic waves and make the wireless environment programmable and controllable [s:004] [s:005]. However, a critical gap existed: there was no experimentally validated path loss model for RIS-assisted wireless communications, even in simple free-space propagation [s:007]. Without reliable path loss models, system designers could not accurately predict coverage, plan deployments, or optimize RIS configurations for real-world scenarios [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The major limitation of existing research was the lack of tractable and reliable physical and electromagnetic models for RISs [s:007]. Most prior works treated the RIS as a simplistic diagonal matrix with phase shift values, completely ignoring physical factors such as the actual size of the RIS and the near-field/far-field effects that fundamentally govern how electromagnetic waves interact with the surface [s:007]. This abstraction meant that algorithm designs and performance predictions were based on oversimplified assumptions that did not reflect real electromagnetic behavior [s:007]. No channel measurements existed to validate any path loss model, leaving a gap between theoretical claims and physical reality [s:007]. The bottleneck was not algorithmic cleverness but the absence of a physics-grounded electromagnetic model connecting RIS physical parameters — unit cell size, RIS dimensions, radiation patterns — to the received signal power [s:008].

## 3. What Solution Worked

The authors introduced a system model rooted in electromagnetic theory that accounts for the physical dimension of the RIS and the radiation pattern of unit cells, deriving a general formula (Theorem 1) for free-space path loss [s:008]. From this general formula, three specialized path loss models were developed: a far-field formula where path loss scales as $(d_1 d_2)^2$, a near-field beamforming formula, and a near-field broadcasting formula where path loss scales as $(d_1 + d_2)^2$ [s:009] [s:025] [s:040]. The key design insight is that intelligent reflection — programming per-unit-cell phase shifts $\phi_{n,m}$ — enables beamforming to any desired direction in the far field or broadcasting to a desired sector in the near field [s:028] [s:037]. Three fabricated RISs of various sizes were then used in the world's first experimental measurements, which showed good agreement with the modeling results [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the system geometry:** Place the RIS in the $x$-$y$ plane with $N \times M$ unit cells of size $d_x \times d_y$, and define the transmitter-to-RIS distance $d_1$ and receiver-to-RIS distance $d_2$ [s:016].
2. **Establish the far-field boundary:** The boundary between near-field and far-field is $L = 2D^2/\lambda$, where $D$ is the largest RIS dimension and $\lambda$ is the wavelength; beyond this distance, the incident wave is approximately planar [s:011].
3. **Derive the general formula (Theorem 1):** The received signal power is proportional to $P_t$, $G_t$, $G_r$, unit cell gain, unit cell area $d_x d_y$, and $\lambda^2$, modulated by the combined radiation patterns $F_{n,m}^{\text{combine}}$ and the reflection coefficients $\Gamma_{n,m}$ [s:019] [s:020].
4. **Far-field beamforming (Propositions 1–2):** When both transmitter and receiver are in the far field, path loss is proportional to $(d_1 d_2)^2$; intelligent reflection with phase gradient $\delta_1(m - \frac{1}{2})d_x + \delta_2(n - \frac{1}{2})d_y = \frac{\lambda \phi_{n,m}}{2\pi}$ steers the beam to any desired direction [s:025] [s:027] [s:028].
5. **Near-field beamforming (Proposition 3):** When transmitter or receiver is in the near field, the phase gradient design changes to account for spherical wavefront curvature, and the path loss dependence on $d_1$ and $d_2$ differs from the far-field case [s:030] [s:031].
6. **Near-field broadcasting (Propositions 4–5):** When the transmitter is in the near field of a large-electrical-size RIS, path loss becomes proportional to $(d_1 + d_2)^2$ instead of $d_1^2 d_2^2$, because the RIS acts like a mirror image of the transmitter via geometric optics [s:040] [s:035].
7. **Validate experimentally:** Three fabricated RISs of various sizes were measured, confirming the modeling predictions and also measuring power consumption and incident angle effects [s:010].

## 5. Concrete Walkthrough / Core Equation

Let us verify the far-field path loss scaling law. In the far-field case, the path loss is proportional to $(d_1 d_2)^2$ [s:025]. We construct a small numerical check: given a transmitter at distance $d_1 = 5$ m from the RIS and a receiver at distance $d_2 = 10$ m, the path loss scaling factor should be $(d_1 \cdot d_2)^2 = (50)^2 = 2500$. If we double both distances, the scaling factor should increase by a factor of 16 (since $(2d_1 \cdot 2d_2)^2 / (d_1 \cdot d_2)^2 = 16$). This confirms the quartic distance dependence unique to the far-field RIS regime [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Far-field RIS path loss scaling: proportional to (d1 * d2)^2
d1, d2 = 5.0, 10.0  # meters
scaling = (d1 * d2) ** 2
assert scaling == 2500.0, f"Expected 2500, got {scaling}"

# Doubling both distances should yield 16x increase
d1b, d2b = 2 * d1, 2 * d2
scaling_b = (d1b * d2b) ** 2
ratio = scaling_b / scaling
assert ratio == 16.0, f"Expected ratio 16, got {ratio}"

# Near-field broadcasting scaling: proportional to (d1 + d2)^2
scaling_nf = (d1 + d2) ** 2
assert scaling_nf == 225.0, f"Expected 225, got {scaling_nf}"

# Verify near-field scaling is NOT quartic: doubling gives 4x, not 16x
scaling_nf_b = (d1b + d2b) ** 2
ratio_nf = scaling_nf_b / scaling_nf
assert ratio_nf == 4.0, f"Expected ratio 4, got {ratio_nf}"
```

## 6. Verification & Where It Breaks

The path loss models were validated through extensive numerical simulations using three different RIS configurations and two antenna types matching the experimental setup [s:042]. The world's first experimental measurements using three fabricated metasurfaces of various sizes showed good agreement with the modeling results, confirming the theoretical predictions [s:010]. The models also captured the effect of incident angle and RIS power consumption [s:010]. However, the models assume free-space propagation — the direct link between transmitter and receiver is explicitly ignored, and multipath or cluttered environments are not covered [s:016]. The far-field broadcasting case is noted as not suitable for wireless communications because the path loss of every individual link is very large ($\propto (d_1 d_2)^2$), making beamforming necessary rather than broadcasting [s:041]. The phase shift design assumes continuous $\phi_{n,m}$ values, whereas practical RIS hardware has discrete phase-shifting capabilities, which introduces quantization effects not captured in the analytical models [s:006].
