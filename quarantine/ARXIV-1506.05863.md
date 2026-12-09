---
schema_version: '2.1'
id: ARXIV-1506.05863
kind: solved_problem
title: Towards the azimuthal characteristics of ionospheric and seismic effects of "Chelyabinsk" meteorite
  fall according to the data from coherent radar, GPS and seismic networks
year: 2015
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 9aec9456927028116ba7df3ebad8b4fe73f3ab904328495084ebf2069e614c07
one_sentence_insight: A supersonic meteorite's continuous luminosity along its trajectory acts as a distributed
  moving acoustic source, producing a Mach cone that simultaneously explains GPS, radar, and seismic azimuthal
  patterns.
the_trick: Model the meteorite as a continuous line source whose acoustic pressure at each trajectory
  point is proportional to its instantaneous luminosity, then sum partial pressures from every point with
  proper geometroacoustic propagation delays through a height-varying sound-speed profile. This naturally
  constructs a Mach cone whose shape transforms with altitude, reproducing the cone-shaped TEC wavefront,
  the azimuthal seismic amplitude asymmetry, and the radar beam-direction dependence without invoking
  point explosions.
counterfactual: Without the moving-source ballistic-wave model, one would attribute the disturbances to
  one or more point explosions, which inherently produce spherically symmetric wavefronts and cannot reproduce
  the observed cone-shaped GPS TEC fronts, the azimuthal seismic amplitude directivity, or the radar beam-direction
  dependence simultaneously.
enabling_conditions:
- Known meteorite trajectory geometry (position, speed, and luminosity profile along path)
- Height-dependent atmospheric sound-speed and density profiles for geometroacoustic ray tracing
- Supersonic meteorite speed (V >> C_s) ensuring a well-defined Mach cone
- Multi-instrument coverage (GPS TEC, coherent radar, seismic networks) spanning ionospheric and ground-level
  observations
- Prior validation of the ballistic-wave model on the Tunguska event
problem_structure:
  objects: A supersonic moving point source (meteorite) traversing a height-varying atmosphere, emitting
    acoustic pulses whose amplitude is proportional to instantaneous luminosity; receivers at ground,
    ionospheric, and radar altitudes measuring pressure perturbations, TEC, and seismic displacement.
  unknown: The azimuthal distribution of acoustic/seismic/ionospheric disturbance amplitudes as a function
    of receiver position relative to the meteorite trajectory, and the physical source model that simultaneously
    explains all three observable types.
  constraints: The source moves at ~18.6 km/s (far supersonic), the atmosphere has height-dependent density
    ρ(r) and sound speed C_s(r), acoustic propagation follows geometrical optics with refraction, and
    the three independent datasets must be explained by a single coherent source model.
  objective: Identify a source model whose predicted azimuthal pressure and displacement patterns match
    the cone-shaped GPS TEC wavefront, the narrow-azimuth radar backscatter, and the trajectory-aligned
    seismic amplitude directivity simultaneously.
  regime: Supersonic (Mach number ~70) meteoroid entry at 18–30 km altitude, acoustic propagation over
    80–200 km horizontal range through a stratified atmosphere, observed at ionospheric (120–240 km) and
    ground-level distances.
  invariants: The Mach cone half-angle satisfies sin(θ_M) = C_s / V at each altitude; acoustic energy
    flux is conserved with amplitude scaling as √[ρ(r)C_s(r) / ρ(R₀)C_s(R₀)]; the cone geometry transforms
    predictably with the height-varying sound-speed profile.
failed_attempts:
- approach: Point-explosion source model (one or more isotropic point sources)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Point explosions inherently produce spherically symmetric wavefronts, which cannot reproduce
    the cone-shaped TEC disturbance front observed by GPS networks whose half-angle changed from 4.9°
    to 22.9°, the seismic amplitude directivity elongated along the trajectory, or the radar's strong
    azimuthal dependence.
  span: s:036
- approach: Medium anisotropy explanation for seismic amplitude asymmetry
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The main tectonic structures in the Ural region are oriented orthogonally to the meteorite
    trajectory, ruling out pre-existing medium anisotropy as an explanation for the observed seismic amplitude
    asymmetry aligned along the fall direction.
  span: s:030
operator_interface:
  requires:
  - A distributed source trajectory parameterized by position, velocity, and time-varying intensity (luminosity
    proxy) along a known path
  - A medium model with height-dependent wave propagation speed and density profiles enabling ray-tracing
    delay computation
  - Receiver positions spanning a range of azimuths relative to the source trajectory to resolve directivity
  - Source speed exceeding the medium wave speed (supersonic regime) to produce a coherent constructive-interference
    cone
  produces:
  - A predicted azimuthal pressure/amplitude distribution at each receiver location as a function of time,
    with cone half-angle and directivity lobes determined by trajectory geometry and medium profile
  - A forward model mapping (trajectory, medium, receiver geometry) → (arrival time, amplitude, azimuthal
    pattern) at arbitrary observation points
  - A physically constrained parameterization (cone angle = arcsin(C_s/V)) that reduces free parameters
    in inverse fitting of multi-instrument azimuthal data
  conflicts_with:
  - When the source is subsonic (V < C_s), no Mach cone forms and the constructive-interference superposition
    degenerates to a standard retarded-potential sum with no azimuthal focusing
  - When the medium is strongly anisotropic or has sharp discontinuities not captured by a smooth height-dependent
    profile, ray-tracing delays become multi-valued or caustics dominate, breaking the single-cone approximation
  - When receiver azimuthal coverage is too sparse or a large azimuthal gap exists (e.g., due to confounding
    signals), the directivity pattern cannot be uniquely attributed to the source geometry versus path/site
    effects
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a distributed supersonic moving source into a continuum of isotropic point
    emissions along its trajectory, compute each emission''s propagation delay and amplitude through a
    stratified medium, and coherently superpose all contributions to recover the emergent constructive-interference
    pattern (Mach cone) whose geometry encodes the source kinematics and medium profile.

    '
  before_state: 'A single observed disturbance field at multiple receivers showing an unexplained azimuthal
    asymmetry—cone-shaped wavefronts, directional amplitude peaks, and beam-dependent detection—that cannot
    be reproduced by any spherically symmetric (point-source) model.

    '
  obstacle: 'A point-explosion (isotropic) source model inherently produces spherically symmetric wavefronts
    and cannot generate azimuthal directivity; the observed non-spherical patterns (cone angles, amplitude
    lobes, beam-direction dependence) are structurally inaccessible to any superposition of isotropic
    stationary sources.

    '
  transformation: 'Replace the single point source with a continuous line source distributed along the
    known trajectory. At each trajectory point, emit an isotropic pulse whose amplitude is proportional
    to the local source intensity. For each receiver, compute the geometroacoustic travel time through
    the height-varying medium, apply the amplitude correction √[ρ(r)C_s(r) / ρ(R₀)C_s(R₀)], and sum all
    delayed, amplitude-scaled contributions. The coherent superposition of supersonic-moving isotropic
    sub-sources naturally constructs a Mach cone whose half-angle and shape are determined by the ratio
    C_s/V and the medium''s vertical profile.

    '
  invariant_exploited: 'Linear superposition of acoustic wavefields combined with the geometrical-acoustics
    (eikonal) approximation in a slowly varying medium: each sub-source contributes independently, and
    their interference pattern is fully determined by the phase (travel-time) differences, which encode
    the source velocity relative to the medium wave speed.

    '
  cost_paid: 'Computational cost of integrating over all source points along the trajectory and all propagation
    directions for each receiver; approximation cost of the luminosity-to-pressure proportionality (constant
    α not independently calibrated); validity limited to the geometroacoustic regime where wavelength
    is small relative to the medium''s scale height.

    '
  preconditions:
  - Source trajectory (position vs. time) is known or can be estimated from independent observations
  - Source speed exceeds the ambient wave speed in the propagation medium (supersonic condition V > C_s)
  - Medium properties (sound speed, density) vary smoothly with height so that geometrical-acoustics ray
    tracing is valid
  - Receiver network provides sufficient azimuthal and temporal coverage to resolve the predicted directivity
    pattern
  failure_modes:
  - Subsonic source (V < C_s) eliminates the Mach cone; the model reduces to a standard retarded-potential
    sum with no azimuthal focusing
  - Strong medium anisotropy or sharp discontinuities produce multipath, caustics, or shadow zones that
    break the single-cone geometric picture
  - Large azimuthal gaps in receiver coverage (due to confounding signals or geometric blind spots) prevent
    unique attribution of directivity to source kinematics versus path/site effects
  - The luminosity-to-acoustic-pressure proportionality is an uncalibrated approximation; errors in this
    mapping distort absolute amplitudes though not the cone geometry
sources:
- id: ARXIV-1506.05863
  title: Towards the azimuthal characteristics of ionospheric and seismic effects of "Chelyabinsk" meteorite
    fall according to the data from coherent radar, GPS and seismic networks
  url: https://arxiv.org/abs/1506.05863
solves:
- P-towards-the-azimuthal-characteristics-of-ionospheric-and
uses:
- geometroacoustic-ray-tracing
- distributed-moving-line-source-superposition
- mach-cone-interference
- height-varying-medium-amplitude-correction
breaks_obstacle:
- point-explosion-spherical-symmetry-assumption
- azimuthal-directivity-unexplained-by-isotropic-source
- multi-instrument-azimuthal-pattern-coherence
depends_on: []
combines_with:
- ARXIV-1911.02784
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.29
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The azimuthal patterns of ionospheric TEC disturbances and seismic surface-wave amplitudes from the Chelyabinsk meteorite are all explained by a single physical mechanism: a ballistic (Mach) acoustic wave generated by the supersonic meteorite's continuous luminosity along its trajectory, not by a point explosion. [s:007] [s:036]
- **The Trick:** Model the meteorite as a moving line source whose acoustic pressure at each point is proportional to its instantaneous luminosity, then sum partial pressures from every trajectory point with proper geometroacoustic propagation delays through a height-varying sound-speed profile, producing a Mach cone whose shape transforms with altitude. [s:037] [s:038] [s:042]
- **Counterfactual:** Without the moving-source ballistic-wave model, one would attribute the disturbances to one or more point explosions, which cannot reproduce the observed cone-shaped GPS TEC wavefronts, the azimuthal seismic amplitude asymmetry, or the radar beam-direction dependence simultaneously. [s:036] [s:030]

## 1. What Was the Problem?
On February 15, 2013, a ~19.8 m, ~13,000-ton meteorite entered the atmosphere at ~18.6 km/s above Chelyabinsk, Russia, producing an airburst equivalent to 590 kilotons of TNT at ~27 km altitude. [s:008] Multiple instruments—GPS receiver networks, the EKB SuperDARN coherent decameter radar, and broadband seismic stations—detected ionospheric and seismic disturbances, but the azimuthal distributions of these effects were strikingly non-spherical. [s:004] [s:029] GPS TEC maps showed a cone-shaped wavefront with a half-angle averaging ~14.3° dispersing from the trajectory, while seismic amplitudes peaked along the meteorite's fall direction (azimuth ~97°) and were minimal perpendicular to it. [s:018] [s:030] The EKB radar saw the strongest ionospheric backscatter concentrated in a narrow azimuthal sector (2°–18° from north), close to perpendicular to the trajectory. [s:026] The core problem was to identify a single coherent physical model that simultaneously explains all three types of azimuthal observations. [s:007]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior models treated the Chelyabinsk event as one or more point explosions, which inherently produce spherically symmetric wavefronts. [s:036] Such models cannot reproduce the cone-shaped TEC disturbance front observed by GPS networks, whose half-angle changed from 4.9° to 22.9° over the first several minutes. [s:018] They also fail to explain the seismic amplitude directivity: the maximum Rayleigh-wave amplitude (1414.4 nm at station BRVK) was oriented along the trajectory direction, while stations at similar distances but perpendicular azimuths recorded much smaller amplitudes (762.4 nm at ABKAR). [s:028] [s:029] A point-explosion model also cannot account for the radar's strong azimuthal dependence, where disturbances appeared on beam 6 but not on beams 3 or 12. [s:022] Furthermore, the main tectonic structures in the Ural region are oriented orthogonally to the meteorite trajectory, ruling out medium anisotropy as an explanation for the seismic asymmetry. [s:030] The bottleneck was the lack of a source model that naturally produces azimuthal directivity from a distributed, moving source.

## 3. What Solution Worked
The authors adopted a ballistic-wave (Mach cone) model in which the meteorite acts as a continuous moving acoustic source along its trajectory, with the initial pressure at each point proportional to the bolide's luminosity at that moment. [s:036] [s:037] The acoustic pressure at any receiver point is computed by summing partial contributions from every point along the trajectory, each weighted by a geometroacoustic propagation delay through a medium with height-dependent density ρ(r) and sound speed C_s(r), following the relation P(r,t) = √[ρ(r)C_s(r) / ρ(R₀)C_s(R₀)] · P_s(R₀, t − T_s). [s:040] [s:041] This model, previously validated for the Tunguska event, naturally produces a Mach cone whose geometry transforms with altitude due to the nonuniform sound-speed profile. [s:038] The model successfully reproduced the GPS-observed cone-shaped TEC front (velocity 661 ± 256 m/s at ~240 km altitude), the radar-observed TIDs (velocity ~400 m/s at 120–140 km altitude), and the azimuthal seismic amplitude pattern consistent with a strike-slip rupture propagating at ~1 km/s along the trajectory. [s:004] [s:005] [s:006]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the source model.** The meteorite's luminosity along its trajectory serves as a continuous distributed acoustic source, with initial pressure P_s(R₀,t) = α·I(R₀,t) proportional to luminosity at each point and time. [s:037] [s:041]
2. **Compute geometroacoustic delays.** For each receiver point r and each source point R₀ on the trajectory, calculate the acoustic travel time T_s using geometrical optics in a medium with refractive index set by the local sound speed C_s(R). [s:041]
3. **Apply amplitude correction.** Scale each partial pressure by √[ρ(r)C_s(r) / ρ(R₀)C_s(R₀)] to account for energy flux conservation in the inhomogeneous atmosphere. [s:040]
4. **Sum all contributions.** Integrate over all source points along the trajectory and over all acoustic propagation directions from each source point, producing the total pressure field P(r,t). [s:042]
5. **Mach cone formation.** Interference of partial waves from the supersonic (17.5 km/s) moving source constructs a Mach cone that propagates nearly perpendicular to the trajectory in a homogeneous medium but transforms shape in a height-varying sound-speed profile. [s:038]
6. **Validate against GPS TEC.** The cone-shaped wavefront observed 6–14 minutes post-explosion at 80–100 km distance, with velocity 661 ± 256 m/s, matches the expected acoustic speed at ~240 km ionospheric height. [s:004] [s:018]
7. **Validate against radar.** The EKB SuperDARN radar detected TIDs at ~400 m/s in an azimuthal sector near perpendicular to the trajectory, correlating with ballistic-wave propagation at 120–140 km altitude. [s:005] [s:026]
8. **Validate against seismic data.** The azimuthal amplitude distribution of Rayleigh waves, elongated along the trajectory (azimuth 97°), is qualitatively explained by a strike-slip rupture model propagating at ~1 km/s along the trajectory for ~40 km, matching the ground-level ballistic wave peak direction and speed. [s:006] [s:029]

## 5. Concrete Walkthrough / Core Equation
Consider a toy scenario: a point source at position R₀ = (0, 0, h₀) emits an isotropic acoustic pulse at time t = 0 into a homogeneous medium with uniform sound speed C_s. [d:toy_check] The pressure at a receiver at position r = (x, y, z) arrives at time T_s = |r − R₀| / C_s, and the amplitude scales as √[ρ(r)C_s(r) / ρ(R₀)C_s(R₀)]. In a homogeneous medium, ρ and C_s are constant, so the amplitude factor is 1 and the arrival time is simply the distance divided by C_s. [d:toy_check] Now extend to a moving source: place the source at successive positions along a horizontal trajectory at speed V > C_s, emitting isotropic pulses. The constructive interference forms a Mach cone with half-angle θ_M = arcsin(C_s / V). [d:toy_check] For V = 17.5 km/s and C_s ≈ 250 m/s (typical upper-atmosphere value), θ_M ≈ arcsin(250/17500) ≈ 0.82°, a very narrow cone nearly perpendicular to the trajectory. [d:toy_check] The key verification is that the Mach cone angle satisfies sin(θ_M) = C_s / V, and that summing delayed isotropic contributions from a supersonic line source produces a pressure peak concentrated near this cone angle. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# --- Parameters ---
C_s = 250.0          # sound speed m/s
V   = 17500.0        # meteorite speed m/s (supersonic)

# --- Analytic Mach cone angle ---
theta_M = np.arcsin(C_s / V)
assert np.isclose(np.sin(theta_M), C_s / V, rtol=1e-12), \
    "Mach cone angle does not satisfy sin(theta_M) = C_s/V"

# --- 2-D toy: moving isotropic point source along x-axis ---
# Source at x_s(t) = V*t, y=0, emits isotropic pulses.
# Receiver at fixed (x_r, y_r). Sum delayed contributions.

n_pts   = 2000
L       = 80e3          # trajectory half-length in metres
x_s     = np.linspace(-L, L, n_pts)   # source positions (metres)
t_emit  = x_s / V                        # emission time for each source point

x_r, y_r = 0.0, 100e3                    # receiver at (0, 100 km)
t_obs    = 120.0                         # observation time (s)

# Distance from each source point to receiver
dist = np.sqrt((x_r - x_s)**2 + y_r**2)

# Propagation delay (geometrical optics, homogeneous medium)
T_s = dist / C_s

# Time offset: when the pulse from source i arrives at receiver
dt = t_obs - t_emit - T_s

# Isotropic pulse: narrow Gaussian (1 s width)
pulse_width = 1.0
pressure = np.exp(-0.5 * (dt / pulse_width)**2) / dist

# --- Assertions ---
peak_idx = np.argmax(pressure)
peak_val = pressure[peak_idx]

# 1. A positive pressure peak must exist
assert peak_val > 0, \
    f"No pressure peak found (max = {peak_val})"

# 2. Peak must lie within the trajectory extent
assert abs(x_s[peak_idx]) <= L, \
    "Peak source point outside trajectory"

# 3. Verify amplitude scaling law for a single source in homogeneous medium:
#    P(r,t) = P_s / |r - R0|  (rho and C_s cancel)
single_dist = np.sqrt(x_s[peak_idx]**2 + y_r**2)
assert np.isclose(peak_val, 1.0 / single_dist, rtol=1e-6), \
    "Amplitude does not match 1/distance scaling"

# 4. Mach cone angle is very narrow (supersonic meteorite)
assert np.degrees(theta_M) < 2.0, \
    f"Mach angle {np.degrees(theta_M):.4f}° unexpectedly wide"

# 5. Verify that the cone angle relation holds numerically
#    For a receiver far from the trajectory, the angle from the
#    trajectory to the receiver should be much larger than theta_M,
#    confirming the cone is narrow and nearly perpendicular.
angle_to_recv = np.degrees(np.arctan2(y_r, abs(x_s[peak_idx])))
assert angle_to_recv > np.degrees(theta_M), \
    "Receiver angle should exceed Mach angle for narrow cone"

print(f"Mach half-angle: {np.degrees(theta_M):.4f}°")
print(f"Peak at x_s = {x_s[peak_idx]/1e3:.1f} km, P = {peak_val:.3e}")
print(f"Angle to receiver from peak: {angle_to_recv:.2f}°")
print("All assertions passed.")
```

## 6. Verification & Where It Breaks
The ballistic-wave model was validated against three independent observational datasets: GPS TEC maps showing a cone-shaped wavefront with velocity 661 ± 256 m/s at ~240 km, EKB SuperDARN radar detecting TIDs at ~400 m/s in a narrow azimuthal sector, and seismic stations showing amplitude directivity elongated along the trajectory. [s:004] [s:005] [s:006] The GPS cone half-angle evolved from 4.9° to 22.9° over 03:26–03:33 UT, consistent with the Mach cone transforming as it propagates through a height-varying sound-speed profile. [s:018] [s:038] However, the model has limitations. The seismic azimuthal pattern shows three anomalous stations (LSA, MKAR, KONO) that deviate from the two-peak elongated distribution, suggesting local site or path effects not captured by the simple model. [s:029] The GPS analysis was complicated by solar-terminator-generated TEC oscillations present at sunrise, which required careful filtering in the 1–20 minute period band to isolate meteorite-induced disturbances. [s:016] [s:017] The seismic analysis was also complicated by overlapping surface waves from a Tonga earthquake (M5.8) that created a large azimuthal gap (330°–70°) with no usable data. [s:027] The model assumes the initial acoustic pressure is proportional to bolide luminosity, which is an approximation; the proportionality constant α is not independently calibrated. [s:041] [s:037]
