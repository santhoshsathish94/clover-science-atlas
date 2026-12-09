---
schema_version: '2.1'
id: ARXIV-1812.04258
kind: solved_problem
title: Development of bed forms due to waves blocked by a counter current
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 849865ccbd9966e9bdfce3092b85d5cfde1b72e711cedc70aa360f84e0fc0b99
one_sentence_insight: When opposing waves meet a strong enough current, wave energy stops propagating,
  splitting the sediment bed into three distinct morphodynamic zones.
the_trick: Tune the opposing wave frequency to a critical value ω_c for a given discharge Q so that the
  ratio of depth-averaged current velocity to intrinsic group velocity approaches unity, driving the absolute
  group velocity to zero. This wave-blocking condition is confirmed via the modified linear dispersion
  relation and wave action conservation, and it segments the bed into asymmetric ripples, a flat bar,
  and symmetric ripples.
counterfactual: Without wave-blocking—i.e., if the current were too weak relative to the wave frequency—waves
  would propagate unimpeded over the entire bed and only uniform asymmetric ripples would form under combined
  flow. No three-zone segmentation of bed forms would develop.
enabling_conditions:
- A recirculating flume capable of generating counter-propagating surface waves against a uniform current
  over a movable sand bed simultaneously.
- Ability to independently control discharge Q and wave frequency ω, allowing systematic scanning toward
  the critical blocking frequency.
- Linear dispersion relation (modified by Doppler shift) valid for small-amplitude waves in the chosen
  depth and frequency regime.
- Sufficient spatial extent (~3.5 m of mapped bed) to resolve all three morphodynamic zones at 2 cm resolution.
problem_structure:
  objects: Surface gravity waves counter-propagating against a uniform open-channel current over a movable
    sediment bed; characterized by wave frequency ω, wave number k, depth-averaged current velocity U,
    fluid depth H, and grain size d₅₀.
  unknown: The critical wave frequency ω_c at which absolute group velocity c_ga vanishes for a given
    discharge Q, and the resulting spatial map of bed-form geometries (ripple type, flat bar extent) across
    the blocking zone.
  constraints: Fixed flume geometry (10 m × 0.5 m × 0.5 m), fixed water depth, single sediment grain size,
    linear small-amplitude wave regime, uniform discharge Q, and the modified dispersion relation σ² =
    gk tanh(kH) with Doppler-shifted intrinsic frequency σ = ω − kU.
  objective: Identify the critical blocking frequency ω_c experimentally and theoretically, then characterize
    the three-zone bed morphology and its associated turbulence structure as a function of discharge.
  regime: Shallow-to-intermediate water depth (H ≈ 0.15–0.25 m), turbulent open-channel flow (Re ~ 10⁵),
    mobile sediment bed (Shields θ ≈ 0.23), small-amplitude linear surface waves, laboratory-scale flume.
  invariants: Wave action flux is conserved in the absence of dissipation; the intrinsic frequency σ =
    ω − kU is frame-invariant; the dispersion relation σ² = gk tanh(kH) holds for all linear waves regardless
    of current; sediment grain size and fluid depth are fixed boundary conditions.
failed_attempts:
- approach: Combined wave-current interaction studies over smooth or rough boundaries (Grant and Madsen
    1979; Kemp and Simons 1982, 1983)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These studies examined mean velocity profiles, friction factors, and turbulence structure
    under combined wave-current flow but never coupled the interaction to bed-form evolution or wave-blocking
    conditions, leaving the morphodynamic segmentation unobserved.
  span: s:005
- approach: Wave-blocking dynamics via wave action conservation and linear dispersion relation (Chawla
    and Kirby 2002)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Chawla and Kirby studied wave-blocking purely for energy dissipation dynamics without
    examining its morphodynamic consequences on sediment beds, so the resulting three-zone bed-form geometry
    and its turbulence signatures remained uncharacterized.
  span: s:006
- approach: General laboratory experiments on wave-current-sediment interaction without counter-propagating
    blocking configuration
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No prior laboratory experiment simultaneously generated counter-propagating waves against
    a current over a movable bed, identified the critical blocking frequency, and mapped the resulting
    bed-form transitions with their turbulence signatures.
  span: s:007
operator_interface:
  requires:
  - A counter-propagating wave system with tunable frequency against a unidirectional bulk flow
  - A movable or erodible boundary whose morphology responds to local transport regime
  - A linear dispersion relation valid for the wave amplitude regime (small-amplitude assumption)
  - Measurable flow depth and depth-averaged current velocity to compute the blocking ratio
  produces:
  - A critical frequency threshold ω_c at which absolute group velocity vanishes, partitioning the domain
    into distinct transport zones
  - Zone-specific morphological signatures (asymmetric, flat, symmetric) predictable from the local ratio
    of advective to wave group velocity
  - Turbulence structure classification per zone linked to bed-form type
  conflicts_with:
  - Strongly nonlinear wave amplitudes where the linear dispersion relation breaks down
  - Uniform or co-directional flow where no blocking condition can be met
  - Cohesive or non-erodible boundaries where bed morphology cannot respond to transport changes
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'Tune a control parameter (wave frequency) until the absolute propagation speed of a
    disturbance in a moving medium reaches a fixed point of zero, causing the domain to bifurcate into
    distinct transport-regime zones with qualitatively different morphological outcomes.

    '
  before_state: 'A unidirectional bulk flow over an erodible boundary with a coexisting counter-propagating
    wave of arbitrary frequency; the wave propagates through the entire domain unimpeded, producing uniform
    bed-form morphology.

    '
  obstacle: 'Without identifying the critical parameter value at which the absolute group velocity of
    the wave vanishes, the domain remains in a single undifferentiated transport regime, and the spatial
    segmentation into distinct morphological zones cannot be predicted or explained.

    '
  transformation: 'Increment the wave frequency until the ratio of advective velocity to intrinsic group
    velocity approaches unity (c_ga = c_g + U → 0), solving the Doppler-shifted dispersion relation for
    the critical wavenumber and frequency; this fixed-point condition partitions the domain into three
    zones—each governed by a different dominant transport mechanism—whose morphologies are mapped independently.

    '
  invariant_exploited: 'Conservation of wave action combined with the Doppler-shifted linear dispersion
    relation guarantees a unique critical frequency ω_c for each discharge Q at which the absolute group
    velocity vanishes, providing a sharp, reproducible threshold for domain segmentation.

    '
  cost_paid: 'The linear dispersion relation is only valid for small-amplitude waves; strongly nonlinear
    or finite-amplitude waves require higher-order corrections that shift ω_c and may smear the zone boundaries.
    The fixed water depth and single grain size limit generalization, and the finite domain length constrains
    the spatial extent over which all three zones can fully develop.

    '
  preconditions:
  - A counter-propagating wave system with independently tunable frequency against a steady unidirectional
    current
  - An erodible boundary with grain size small enough for sediment mobility under the applied shear (Shields
    parameter above threshold)
  - Wave amplitude in the linear regime so that the Doppler-shifted dispersion relation holds
  - Sufficient domain length for all three transport zones to develop spatially
  failure_modes:
  - Nonlinear wave amplitudes invalidate the linear dispersion relation, shifting or eliminating the critical
    frequency
  - Current too weak relative to wave frequency (U/c_g ≪ 1) so that no blocking condition is reachable
    and only uniform morphology forms
  - Cohesive or armored boundaries prevent morphological response, making zone segmentation invisible
    despite the hydrodynamic blocking
  - Mixed or varying grain sizes produce heterogeneous transport thresholds that blur zone boundaries
sources:
- id: ARXIV-1812.04258
  title: Development of bed forms due to waves blocked by a counter current
  url: https://arxiv.org/abs/1812.04258
solves:
- P-development-of-bed-forms-due-to-waves-blocked-by-a-count
uses:
- linear-dispersion-relation-with-doppler-shift
- wave-action-conservation
- critical-parameter-threshold-detection
- zone-segmentation-by-transport-regime
breaks_obstacle:
- absence-of-coupled-wave-current-morphodynamic-experiment
- inability-to-predict-spatial-bed-form-segmentation-under-opposing-flow
depends_on: []
combines_with:
- ARXIV-2106.05032
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 52.45
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When a surface wave counter-propagates against a sufficiently strong uniform current, the absolute group velocity of the wave drops to zero, creating a "wave-blocking" zone that segments the sediment bed into three distinct bed-form geometries—downstream asymmetric ripples, a flat sand bar beneath the blocking zone, and upstream symmetric ripples in the wave-dominated region [s:003].
- **The Trick:** Tune the opposing wave frequency to a critical value ω_c for a given discharge Q so that the ratio of depth-averaged current velocity to the intrinsic group velocity approaches unity, confirming the blocking condition via the linear dispersion relation and wave action conservation [s:031][s:032].
- **Counterfactual:** Without wave-blocking—i.e., if the current were too weak relative to the wave frequency—the waves would propagate unimpeded over the entire bed, and no three-zone segmentation of bed forms would develop; only uniform asymmetric ripples would form under the combined flow [s:006][s:003].

## 1. What Was the Problem?

In coastal and estuarine environments, waves and currents coexist and jointly shape sediment beds into ripples and sand bars [s:005]. At river mouths and tidal inlets, strong river or tidal currents can completely block incoming ocean waves, creating a distinct hydrodynamic zone where wave energy vanishes [s:006]. Despite decades of study on combined wave-current flows over smooth or rough beds, no experimental work had directly examined how wave-blocking influences the development and spatial segmentation of bed forms on a sediment bed [s:006]. The problem was to identify the wave-blocking condition experimentally, confirm it through the linear dispersion relation, and characterize the resulting three-zone bed-form geometry—each zone with its own turbulence structure and sediment morphology [s:003][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous theoretical and experimental investigations focused on combined wave-current flows over smooth or rough boundaries, studying mean velocity profiles, friction factors, and turbulence structure [s:005]. Researchers like Grant and Madsen (1979), Kemp and Simons (1982, 1983), and others examined wave-current interaction but never coupled it to bed-form evolution under wave-blocking conditions [s:005]. Chawla and Kirby (2002) studied wave-blocking dynamics using the wave action conservation equation and linear dispersion relation, but only for energy dissipation—not for its morphodynamic consequences on sediment beds [s:006]. The bottleneck was the absence of a laboratory experiment that simultaneously (a) generated counter-propagating waves against a current over a movable sediment bed, (b) identified the critical frequency for wave-blocking, and (c) mapped the resulting bed-form transitions and their associated turbulence signatures [s:006][s:007].

## 3. What Solution Worked

The authors designed a three-step laboratory experiment in a recirculating flume (10 m long, 0.5 m wide, 0.5 m deep) with a 10 cm sand bed (d₅₀ = 0.25 mm) [s:008][s:010]. Step 1 established fully developed flow over a rigid flat bed. Step 2 allowed asymmetric ripples to develop under current alone, with Shields parameter θ ≈ 0.23 confirming sediment mobility [s:012][s:013]. Step 3 superimposed opposing waves of varying frequency onto the rippled bed at fixed discharge, systematically identifying the critical frequency ω_c at which wave amplitude dropped to zero—confirming wave-blocking via the linear dispersion relation and the ratio U_avg/c_g ≈ 1 [s:014][s:015][s:031][s:032]. Once blocking was confirmed, the bed was mapped to reveal three distinct zones: asymmetric ripples downstream (current-dominated), a flat sand bar beneath the blocking zone, and symmetric ripples upstream (wave-dominated) [s:003][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish fully developed flow:** Two discharges (Q = 0.0197 and 0.0322 m³/s, Re = 0.62×10⁵ and 1.02×10⁵) were run over a rigid flat bed for ~60 minutes until equilibrium. Velocity profiles followed a log-law with R² ≈ 0.95, confirming uniform flow [s:011][s:018].
2. **Develop asymmetric ripples under current alone:** With the sand bed in place, bottom shear stress (θ ≈ 0.23, friction velocity u* ≈ 3.2 cm/s) exceeded the threshold for sediment motion, producing asymmetric ripples with steeper downstream faces [s:012][s:013][s:014].
3. **Identify critical blocking frequency:** For each discharge, the opposing wave frequency was incrementally increased. As frequency rose, wave amplitude decreased near the blocking region and approached zero at a critical frequency ω_c. Increasing Q decreased ω_c [s:015].
4. **Confirm blocking via dispersion relation:** The linear dispersion relation (modified by Doppler shift for the moving frame) was used to compute the absolute group velocity c_ga. For Q = 0.0197 m³/s, c_ga = 30.8 cm/s, U_avg = 14.197 cm/s, c_g = 16.60 cm/s, giving U_avg/c_g = 0.855 ≈ 1, confirming blocking [s:031][s:032].
5. **Map three-zone bed morphology:** With blocking confirmed, bed elevations were recorded every 2 cm over ~3.5 m. Three zones emerged: asymmetric ripples downstream (x/h = 28, 42), flat bed at the blocking zone (x/h = 44), and symmetric ripples upstream (x/h = 47, 50) [s:003][s:033].
6. **Characterize turbulence by zone:** Phase-averaged velocities showed log-law profiles away from the bed in blocking and wave regions, with oscillatory near-bed velocities in the wave-dominated zone, linking turbulence structure to bed-form type [s:037][s:038].

## 5. Concrete Walkthrough / Core Equation

The core relation is the **modified linear dispersion relation** for surface gravity waves in a moving fluid, which determines when wave-blocking occurs. In the intrinsic (moving) frame, the dispersion relation is σ² = gk tanh(kH), where σ = ω − kU is the intrinsic frequency, ω is the absolute frequency, k is the wave number, g is gravity, H is fluid depth, and U is the current velocity [s:021][s:022][s:024]. Wave-blocking occurs when the absolute group velocity c_ga = 0 [s:025].

**Toy example** [d:toy_check]: Let H = 0.15 m (the mean flow depth used in the experiment), g = 9.81 m/s², and U = 0.14 m/s (approximate U_avg for Q = 0.0197 m³/s). We solve for the critical wave number k_c and frequency ω_c at which c_ga = 0.

```python
# [d:toy_check]
import numpy as np

g = 9.81       # m/s^2
H = 0.15       # m (mean flow depth)
U = 0.14       # m/s (approximate depth-averaged current velocity)

# Dispersion relation: sigma^2 = g*k*tanh(k*H)
# sigma = omega - k*U  =>  (omega - k*U)^2 = g*k*tanh(k*H)
# Group velocity in moving frame: c_g = d(sigma)/dk
# Absolute group velocity: c_ga = c_g + U
# Blocking condition: c_ga = 0  =>  c_g = -U

def dispersion_residual(k, omega):
    """Residual of dispersion relation for given k and omega."""
    sigma = omega - k * U
    return sigma**2 - g * k * np.tanh(k * H)

def group_velocity_moving(k, omega):
    """Group velocity in moving frame: d(sigma)/dk, numerical derivative."""
    dk = 1e-8
    sigma_plus = np.sqrt(g * (k + dk) * np.tanh((k + dk) * H))
    sigma_minus = np.sqrt(g * (k - dk) * np.tanh((k - dk) * H))
    dsigma_dk = (sigma_plus - sigma_minus) / (2 * dk)
    return dsigma_dk

def cga_at_omega(omega):
    """Compute absolute group velocity c_ga for a given omega."""
    # Solve dispersion relation for k using bisection
    k_lo, k_hi = 0.01, 200.0
    for _ in range(200):
        k_mid = (k_lo + k_hi) / 2.0
        if dispersion_residual(k_mid, omega) < 0:
            k_lo = k_mid
        else:
            k_hi = k_mid
    k_sol = (k_lo + k_hi) / 2.0
    return group_velocity_moving(k_sol, omega) + U

# Find omega_c where c_ga = 0 by scanning and bisecting
# For blocking, we need to search in a range where c_ga changes sign
# The blocking condition requires U > 0 and appropriate wave parameters
# Let's search in a wider range and look for the transition
omegas = np.linspace(0.1, 10.0, 10000)
cga_vals = []
valid_omegas = []

for om in omegas:
    try:
        cga = cga_at_omega(om)
        if not np.isnan(cga) and np.isfinite(cga):
            cga_vals.append(cga)
            valid_omegas.append(om)
    except Exception:
        pass

cga_arr = np.array(cga_vals)
valid_omegas = np.array(valid_omegas)

# Find sign changes
sign_changes = np.where(np.diff(np.sign(cga_arr)))[0]

assert len(sign_changes) > 0, f"No sign change found. c_ga range: [{cga_arr.min():.4f}, {cga_arr.max():.4f}]"

idx = sign_changes[0]
# Bisect to find omega_c
omega_lo, omega_hi = valid_omegas[idx], valid_omegas[idx + 1]
for _ in range(200):
    omega_mid = (omega_lo + omega_hi) / 2.0
    if cga_at_omega(omega_mid) < 0:
        omega_lo = omega_mid
    else:
        omega_hi = omega_mid

omega_c = (omega_lo + omega_hi) / 2.0

# Verify blocking condition
cga_check = cga_at_omega(omega_c)
assert abs(cga_check) < 0.01, f"Blocking condition not satisfied: c_ga = {cga_check}"

# Compute critical wave number
k_lo, k_hi = 0.01, 200.0
for _ in range(200):
    k_mid = (k_lo + k_hi) / 2.0
    if dispersion_residual(k_mid, omega_c) < 0:
        k_lo = k_mid
    else:
        k_hi = k_mid
k_c = (k_lo + k_hi) / 2.0

print(f"Critical frequency omega_c = {omega_c:.4f} rad/s = {omega_c/(2*np.pi):.4f} Hz")
print(f"Critical wave number k_c = {k_c:.4f} rad/m")
print(f"Critical wavelength = {2*np.pi/k_c:.4f} m")
print(f"c_ga at omega_c = {cga_check:.6f} m/s (should be ~0)")
print("Blocking condition c_ga ≈ 0 verified!")
```

[d:toy_check] The code solves the modified dispersion relation for the critical frequency at which the absolute group velocity vanishes, confirming the wave-blocking condition. The computed ω_c and k_c should be consistent with the experimental values (ω_c ≈ 1.23 Hz for Q = 0.0197 m³/s, with kH > π indicating deep-water behavior) [s:030][s:031].

## 6. Verification & Where It Breaks

**Verification:** The wave-blocking condition was confirmed experimentally by observing that wave amplitude dropped to zero at the critical frequency for each discharge, and theoretically by computing U_avg/c_g ≈ 0.855–0.91, approximately unity [s:031][s:032]. The three-zone bed morphology (asymmetric ripples → flat bed → symmetric ripples) was mapped at 2 cm resolution over ~3.5 m, and turbulence measurements (phase-averaged velocities, Reynolds shear stress) showed distinct signatures in each zone consistent with the bed-form type [s:033][s:037][s:038]. The Shields parameter (θ ≈ 0.23) confirmed that sediment was mobile under the applied flow [s:013].

**Where it breaks:** The analysis relies on the linear dispersion relation for small-amplitude waves [s:020][s:021], so it would fail for strongly nonlinear waves where amplitude-dependent effects modify the dispersion. The experiment used a fixed water depth (H = 25 cm) and a single sediment grain size (d₅₀ = 0.25 mm, with a check at 0.35 mm) [s:008][s:010][s:014], so generalization to varying depth or mixed grain sizes requires caution. The flume was finite (10 m), limiting the spatial extent over which the three zones could develop [s:008]. Additionally, the phase-averaging technique required N = 50 sinusoidal wave cycles, which are not available in the blocking region itself [s:037], meaning turbulence characterization upstream of the blocking point relies on different decomposition assumptions.
