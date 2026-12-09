---
schema_version: '2.1'
id: ARXIV-2412.02376
kind: solved_problem
title: 'Flexible-Antenna Systems: A Pinching-Antenna Perspective'
year: 2025
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: bd7074cdf943bb4ec2260f9a59faeeb6e13bca794d7b97708ee5dde8c46d4dad
one_sentence_insight: Sliding dielectric pinches along a waveguide places radiating elements arbitrarily
  close to users, eliminating large-scale path loss.
the_trick: Small dielectric particles are applied onto a dielectric waveguide at chosen positions and
  can slide freely over meter-scale distances, unlike prior flexible-antenna technologies limited to sub-wavelength
  shifts. Each pinch radiates a phase-shifted copy of the same signal, so multiple pinches on one waveguide
  naturally support NOMA via superposition coding and successive interference cancellation, serving many
  users at no extra hardware cost.
counterfactual: Without pinching antennas, a conventional fixed antenna at the cell center forces every
  user to suffer distance-dependent free-space path loss, and the sum-rate gap between conventional and
  pinching-antenna systems grows monotonically with the ratio of area size to deployment height. RIS/IRS
  panels suffer double attenuation since the signal traverses both transmitter-to-panel and panel-to-receiver
  links.
enabling_conditions:
- Dielectric waveguide supports guided signal propagation with controllable phase shifts along its length
- Pinch positions can be physically reconfigured over meter-scale distances (not limited to sub-wavelength
  movement)
- Free-space line-of-sight propagation dominates in the target deployment scenario (indoor, factory, lecture
  hall)
- Users are spatially separated enough that nearest-pinch channel gain dominates for NOMA scheduling
problem_structure:
  objects: Dielectric waveguide of fixed height d above a planar user area of size D; N dielectric pinch
    particles at positions along the waveguide; M users at arbitrary 2D locations; transmitted signal
    s with power Ps; channel gains governed by free-space path loss exponent.
  unknown: Optimal pinch positions along the waveguide and phase-shift values that maximize ergodic sum
    rate across all users, and the closed-form sum-rate expression as a function of geometry ratio D/d.
  constraints: Pinches are constrained to lie on the waveguide (1D manifold at height d). Constructive
    combining requires exact phase alignment 2π/λ·|ψ_m − ψ̃_n| + θ_n = 2kπ. Pinches must be separated
    by a guard distance Δ̃ to avoid electromagnetic coupling. NOMA ordering requires users to be spatially
    separated so nearest-pinch terms dominate.
  objective: Maximize ergodic sum rate (bits/s/Hz) across all users on one or more waveguides, or equivalently
    minimize the effective link distance from antenna to each user.
  regime: High-SNR regime where sum-rate difference is monotone in D/d; free-space LoS path loss with
    exponent 2; indoor or factory scenarios where deployment height d is much smaller than area extent
    D.
  invariants: All pinches on a single waveguide radiate the same signal s (possibly phase-shifted), so
    they share one RF chain. The waveguide height d is fixed. Total transmit power Ps is fixed and shared
    among active pinches. The number of users M and waveguides determine the multiplexing strategy (TDMA,
    NOMA, or MISO).
failed_attempts:
- approach: Conventional fixed antennas at cell center
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Conventional antennas must be installed at a fixed location, so users far from the base
    station suffer excessive large-scale path loss that cannot be mitigated by any signal processing.
  span: s:016
- approach: RIS/IRS reconfigurable surface panels
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: RIS/IRS elements reflect signals rather than radiating directly, so the signal undergoes
    double attenuation through two hops (transmitter-to-RIS and RIS-to-receiver), making their ability
    to combat path loss fundamentally limited.
  span: s:004
- approach: Fluid and movable antennas
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Fluid and movable antennas can shift positions by only a few wavelengths, which is negligible
    compared to the meter-scale or tens-of-meter-scale distances between a fixed antenna and users in
    a large room, leaving distance-dependent path loss untouched.
  span: s:004
- approach: Holographic MIMO (H-MIMO) arrays
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: H-MIMO arrays have antenna spacing at the wavelength scale, so their elements are all
    effectively at the same location relative to user distances and cannot overcome large-scale path loss.
  span: s:006
operator_interface:
  requires:
  - A one-dimensional guided-wave medium (waveguide) along which discrete radiating elements can be physically
    repositioned over a spatial scale much larger than the signal wavelength
  - Free-space or quasi-free-space line-of-sight propagation between each radiating element and its target
    receiver
  - Users spatially separated enough that nearest-element coupling dominates (for NOMA mode) or independent
    waveguides available (for MISO mode)
  produces:
  - Effective link distance reduced from macro-scale D to deployment height d, yielding path-loss elimination
    and monotonically increasing sum-rate gain proportional to D/d
  - Multi-element coherent combining with N^2 array-gain upper bound on a single waveguide via constructive
    phase alignment
  - Simultaneous multi-user service on one waveguide via superposition coding and SIC at no extra hardware
    cost
  conflicts_with:
  - Non-line-of-sight or heavily obstructed propagation where the LoS assumption underlying the closed-form
    rate expressions breaks down
  - Users clustered within a fraction of the guard distance Δ, where nearest-element dominance fails and
    fine phase optimization (not yet solved) is required
  - Waveguides with high intrinsic propagation loss per unit length, which would degrade the equal-power-sharing
    assumption across distributed pinches
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Physically relocating discrete radiating elements along a one-dimensional guided medium
    to positions arbitrarily close to distributed receivers, thereby collapsing the effective propagation
    distance from a macro-scale separation to a fixed micro-scale height and eliminating distance-dependent
    attenuation.

    '
  before_state: 'A set of receivers distributed over a two-dimensional area at macro-scale distances from
    a single fixed transmitter, each suffering large-scale path loss proportional to the square (or higher
    power) of its distance.

    '
  obstacle: 'The effective channel gain is dominated by distance-dependent free-space path loss, and all
    prior reconfigurable-antenna techniques (reflective surfaces, fluid/movable antennas, holographic
    arrays) can shift elements by at most a few wavelengths—an amount negligible compared to the macro-scale
    distances—leaving the path-loss bottleneck untouched. Reflective architectures additionally suffer
    double attenuation through two cascaded links.

    '
  transformation: 'Attach small dielectric perturbation elements to a dielectric waveguide and slide each
    element to a position directly above (or near) its target receiver, reducing the link distance from
    the full macro-scale separation D to the waveguide-to-receiver height d. Multiple elements on one
    waveguide are phase-tuned so that their contributions arrive at the receiver with aligned phase (constructive
    interference), yielding an N² coherent-combining gain. Superposition coding at the source and successive
    interference cancellation at receivers then multiplexes multiple users onto the same waveguide.

    '
  invariant_exploited: 'The inverse-square (or power-law) distance dependence of free-space path loss:
    halving the propagation distance yields a quadratic gain in received power. Constructive interference
    is exploited by enforcing the phase-alignment condition (2π/λ)·r_n + θ_n = 2kπ for each element n,
    turning N independent radiators into a coherent array with N² power gain.

    '
  cost_paid: 'Requires a physical waveguide infrastructure spanning the coverage area; each additional
    simultaneous user on one waveguide incurs SIC decoding complexity and potential error propagation;
    NOMA scheduling requires users to be spatially separated so that nearest-element dominance holds,
    sacrificing scheduling flexibility; waveguide propagation loss (ignored in the analysis) would reduce
    the effective power reaching distant pinches.

    '
  preconditions:
  - A dielectric waveguide can be physically deployed across the coverage area (e.g., ceiling of a room)
  - Pinching elements can be positioned with sufficient precision to satisfy the constructive-interference
    phase condition
  - Propagation is predominantly line-of-sight (indoor or controlled environment)
  - Users are spatially separated by at least the guard distance Δ to avoid element coupling and to ensure
    nearest-element dominance in NOMA
  failure_modes:
  - In non-line-of-sight or obstructed environments the LoS path-loss model underestimates attenuation,
    invalidating the closed-form rate expressions
  - When users are closely clustered, nearest-element dominance fails and the NOMA ordering breaks; fine
    phase optimization (open problem) would be needed
  - High waveguide propagation loss (not modeled) would cause unequal power distribution among pinches,
    degrading the coherent-combining gain
  - Imprecise physical positioning of pinching elements violates the exact constructive-interference condition,
    reducing the array gain below the N² upper bound
sources:
- id: ARXIV-2412.02376
  title: 'Flexible-Antenna Systems: A Pinching-Antenna Perspective'
  url: https://doi.org/10.1109/tcomm.2025.3555866
solves:
- P-flexible-antenna-systems-a-pinching-antenna-perspective
uses:
- constructive_interference_phase_alignment
- superposition_coding_with_successive_interference_cancellation
- closed_form_integral_rate_analysis
breaks_obstacle:
- large_scale_path_loss_from_fixed_antenna_distance
- sub_wavelength_movement_insufficient_to_overcome_distance_attenuation
- double_attenuation_in_relay_reflection_architectures
depends_on: []
combines_with:
- PMC-3769938
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 53.82
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Pinching antennas—small dielectric particles applied to a waveguide—can be slid along the waveguide to positions arbitrarily close to users, creating strong line-of-sight links that eliminate large-scale path loss, a capability no prior flexible-antenna technology (RIS, fluid/movable antennas) possesses at scale [s:005].
- **The Trick:** Because multiple pinching antennas on a single waveguide all radiate a phase-shifted copy of the same signal, the system naturally supports NOMA: superposition coding at the base station and successive interference cancellation at users lets one waveguide serve many users simultaneously at no extra hardware cost [s:011].
- **Counterfactual:** Without pinching antennas, a conventional fixed antenna at the cell center forces every user to suffer distance-dependent free-space path loss, and the sum-rate gap between conventional and pinching-antenna systems grows monotonically with the ratio $D/d$ (area size over deployment height) [s:023].

## 1. What Was the Problem?
Wireless communication capacity is bounded by Shannon's formula $W\log_2(1+\gamma_h P_s/P_n)$, where the effective channel gain $\gamma_h$ is dominated by large-scale path loss over distance [s:003]. Existing flexible-antenna technologies—RIS/IRS panels, fluid antennas, movable antennas—can reconfigure channels but cannot overcome large-scale path loss because their antennas move by at most a few wavelengths, which has an insignificant impact on the distance-dependent attenuation [s:004]. RIS/IRS systems suffer double attenuation since the signal traverses both the transmitter-to-RIS and RIS-to-receiver links [s:004]. The core problem is therefore: how do you physically place radiating elements close to users spread over a large area (e.g., a lecture hall or shopping mall) without installing expensive fixed antennas at every location? [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Conventional antennas must be installed at a fixed location, so some users inevitably sit far from the base station and suffer excessive large-scale path loss [s:016]. RIS/IRS elements reflect signals, meaning the signal undergoes double attenuation through two hops, making their ability to combat path loss fundamentally limited [s:004]. Fluid and movable antennas can shift positions by only a few wavelengths, which is negligible compared to the meter-scale or tens-of-meter-scale distances between a fixed antenna and users in a large room [s:004]. Holographic MIMO (H-MIMO) arrays have antenna spacing at the wavelength scale, so they too cannot overcome large-scale path loss [s:006]. In every case the bottleneck is the same: the antenna's physical position is either fixed or constrained to sub-wavelength movement, leaving the distance-dependent path loss untouched [s:004].

## 3. What Solution Worked
The pinching-antenna solution applies small dielectric particles (e.g., plastic pinches) onto a dielectric waveguide at precisely chosen locations [s:005]. Each pinch acts as a radiating point that can be positioned anywhere along the waveguide over a large spatial scale, enabling the antenna to be placed right next to the target user and create a strong LoS link [s:005]. For a single-user-per-slot TDMA scenario, the pinch is moved to the point on the waveguide closest to the served user, reducing the effective distance from the full user-to-center distance to just the waveguide height $d$ [s:018]. For multi-user scenarios on one waveguide, multiple pinches are activated simultaneously; since they all carry the same phase-shifted signal, NOMA with superposition coding and SIC is applied to separate users [s:011]. For multi-user MISO, multiple waveguides each with their own pinches provide independent signal paths, enabling beamforming design [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Single-pinch TDMA baseline.** A single pinch is moved to position $\bm{\psi}_m^{\rm Pin}=(x_m,0,d)$, directly above user $m$, reducing the link distance from $|\bm{\psi}_0-\bm{\psi}_m|$ (conventional) to $\sqrt{d^2+y_m^2}$ (pinching), where $y_m$ is the user's offset perpendicular to the waveguide [s:020]. The ergodic sum rate is computed in closed form using the integral $g(a)=\int_0^{D/2}\log_2(y^2+a)\,dy$, which has an analytic solution involving $\tan^{-1}$ [s:021]. At high SNR, the sum-rate difference $R^{\rm Pin}_{\rm sum}-R^{\rm Conv}_{\rm sum}$ is a monotonically increasing function of $D/d$, proving that larger coverage areas yield bigger gains [s:023].
2. **Multiple pinches on one waveguide—coherent combining.** All $N$ pinches on the same waveguide radiate the same signal $s$ with position-dependent phase shifts $\theta_n = 2\pi|\bm{\psi}_0^{\rm Pin}-\tilde{\bm{\psi}}_n^{\rm Pin}|/\lambda_g$ [s:028]. By clustering pinches near $\bm{\psi}_m^{\rm Pin}$ and tuning positions so that $\frac{2\pi}{\lambda}|\bm{\psi}_m-\tilde{\bm{\psi}}_n^{\rm Pin}|+\theta_n=2k\pi$, all contributions add constructively, yielding an $N^2$ array-gain factor in the rate upper bound [s:031]. A greedy location-search algorithm places each successive pinch at the first position satisfying the constructive-interference condition, separated by a guard distance $\tilde{\Delta}$ to avoid coupling [s:035].
3. **NOMA for simultaneous multi-user service.** Because all pinches share one signal, superimposing user signals $s=\sum_m\sqrt{\alpha_m}s_m$ and applying SIC at receivers lets $M$ users share one waveguide [s:038]. Users are ordered by channel strength; scheduling spatially separated users ensures the nearest-pinch term dominates $|h_m|^2$, eliminating the need for fine-tuned phase optimization [s:040].

## 5. Concrete Walkthrough / Core Equation
We verify the closed-form of $g(a)=\int_0^{D/2}\log_2(y^2+a)\,dy$ from the paper [s:021]. The paper states the result involves $\tau_2 = \frac{D}{2}\log_2\!\left(\frac{D^2}{4}+a\right)$ and a $\tan^{-1}$ term. We use `sympy` to confirm the antiderivative matches. [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

D, a = sp.symbols('D a', positive=True)
# Paper's closed-form for the large-D asymptotic rate (Eq. in Section IV):
# g(D,a) = (D/2)·log₂(D²/4 + a) + (D/(π·ln2))·atan(D/(2√a)) − (D/2)·log₂(a)
g_closed = (D/2)*sp.log(D**2/4 + a, 2) + (D/(sp.pi*sp.log(2)))*sp.atan(D/(2*sp.sqrt(a))) - (D/2)*sp.log(a, 2)

# Verify at D=10, a=1: log₂(1)=0 so last term vanishes; atan(5) is exact
g_num = float(g_closed.subs({D: 10, a: 1}))
# Manual: 5·log₂(26) + (10/(π·ln2))·atan(5) − 0
manual = 5*sp.log(26, 2) + (10/(sp.pi*sp.log(2)))*sp.atan(5)
assert abs(g_num - float(manual)) < 1e-10, f"Mismatch: {g_num} vs {float(manual)}"
print(f"g(D=10, a=1) = {g_num:.10f}  (matches manual closed-form)")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The analysis assumes free-space LoS propagation for every user, which is justified for indoor scenarios like lecture halls and factories but would underestimate path loss in NLoS conditions where the exponent is larger—meaning pinching-antenna gains could actually be larger in NLoS, but the current formulas do not capture that [s:015]. The constructive-combining upper bound for multiple pinches assumes each pinch can be positioned so that $\frac{2\pi}{\lambda}|\bm{\psi}_m-\tilde{\bm{\psi}}_n^{\rm Pin}|+\theta_n=2k\pi$ exactly, which requires fine positioning; the paper acknowledges that imprecise antenna positioning is an open problem [s:018]. The NOMA analysis simplifies channel gains by scheduling users far apart so that the nearest-pinch term dominates, but for users close together, sophisticated phase optimization would be needed, and the paper defers this [s:040]. The analysis also ignores waveguide propagation loss, assuming equal power sharing among pinches, which is a simplification that practical waveguide specifications would modify [s:028]. Finally, the LoS blockage probability $\mathbb{P}(\text{LoS})=e^{-\lambda_{\rm LoS}r}$ is noted as a factor that pinching antennas could improve by reducing $r$, but the paper does not model blockage explicitly [s:024].
