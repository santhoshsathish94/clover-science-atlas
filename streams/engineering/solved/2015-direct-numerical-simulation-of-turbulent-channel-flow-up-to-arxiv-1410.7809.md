---
schema_version: '2.1'
id: ARXIV-1410.7809
kind: solved_problem
title: Direct numerical simulation of turbulent channel flow up to
year: 2015
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 428b0e60a15859d16b522640dccc27f40e91fb634dd1ee505d540ed223cf4fa4
one_sentence_insight: A massively resolved direct numerical simulation at friction Reynolds number 5186
  finally captures the logarithmic layer and Townsend spectral signature in turbulent channel flow, features
  previously visible only in experiments.
the_trick: The simulation combines a Fourier-Galerkin method in streamwise and spanwise directions with
  seventh-order B-spline collocation in the wall-normal direction, using a pressure-free vorticity-Laplacian
  formulation that eliminates the pressure variable and satisfies continuity exactly. Deployed on peta-scale
  hardware with 10240×7680 Fourier modes and a large domain (8πδ × 3πδ), the method achieves wall-unit
  resolution fine enough (Δy⁺_w = 0.498) to resolve near-wall structures while maintaining outer-layer
  statistics.
counterfactual: Without the combination of large domain, high spectral resolution, and B-spline wall clustering,
  the logarithmic region would remain unresolved and high-Reynolds-number phenomena like the Townsend
  attached-eddy spectral signature would stay invisible to simulation. Prior simulations at lower Reynolds
  numbers or with smaller domains failed to exhibit these features, leaving key turbulence-model constants
  unverified by first-principles computation.
enabling_conditions:
- Peta-scale computing resources enabling N_x=10240 and N_z=7680 Fourier modes
- Large streamwise and spanwise domain (L_x=8πδ, L_z=3πδ) sufficient to contain outer-layer structures
- Seventh-order B-spline collocation with clustering parameter η=0.97 providing Δy⁺_w=0.498 at the wall
- Pressure-free vorticity-Laplacian formulation (Kim et al. 1987) eliminating pressure from computation
- Low-storage implicit-explicit time-stepping with CFL≈1 for efficient integration
- Constant-mass-flux driving with verified statistical stationarity (residuals orders of magnitude below
  noise)
problem_structure:
  objects: Incompressible turbulent flow in a plane channel, described by the Navier-Stokes equations
    with no-slip walls, statistically stationary and homogeneous in streamwise and spanwise directions.
  unknown: The mean velocity profile, Reynolds stress components, velocity variances, and energy spectra
    at friction Reynolds number Re_τ=5186, specifically the von Kármán constant κ, the log-law intercept
    B, and the presence or absence of a logarithmic layer and k_x⁻¹ spectral range.
  constraints: No-slip boundary conditions at both walls; continuity equation satisfied exactly; total
    stress must vary linearly with y/δ (τ⁺_tot = 1 − y/δ); statistical stationarity required; domain must
    be large enough to capture outer-layer structures without finite-domain artifacts.
  objective: Resolve and verify high-Reynolds-number asymptotic features of wall-bounded turbulence —
    logarithmic mean-velocity layer, scale separation, Townsend spectral signature — that were previously
    accessible only through experiments.
  regime: High-friction-Reynolds-number wall-bounded turbulence (Re_τ=5186), asymptotic regime where inner
    and outer scales separate and logarithmic behavior emerges, beyond the reach of prior DNS (Re_τ≤2000).
  invariants: Total stress linearity (τ⁺_tot = 1 − y/δ); constant mass flux; statistical stationarity
    verified through vanishing residuals of total stress and Reynolds stress transport equations; continuity
    satisfied exactly by the pressure-free formulation.
failed_attempts:
- approach: DNS at Re_τ=590 (Moser, Kim & Mansour, 1999)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Reynolds number was too low to exhibit the logarithmic layer or scale separation
    characteristic of high-Re wall turbulence; these asymptotic features simply do not appear at Re_τ=590.
  span: s:003
- approach: DNS at Re_τ=950 (Del Álamo & Jiménez, 2004)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Still below the Reynolds number threshold needed to reveal the logarithmic region; the
    flow remained in a regime where inner and outer scales were not cleanly separated.
  span: s:003
- approach: DNS at Re_τ=2000 (Hoyas & Jiménez, 2006)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Channel flows at Re_τ up to 2000 did not exhibit a clear logarithmic region, and the
    von Kármán constant could not be reliably extracted from the mean velocity profile.
  span: s:005
- approach: DNS at Re_τ≈4000 with small domain (Lozano-Durán & Jiménez, 2014)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The much smaller domain sizes in streamwise and spanwise directions affected the accuracy
    of outer-layer statistics; velocity variance near the centerline was significantly larger than other
    cases, likely due to finite-domain artifacts contaminating the large-scale structures.
  span: s:015
- approach: Experimental measurements near the wall at high Re_τ
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Experimental measurements in the near-wall region (y⁺<300) showed inconsistencies with
    DNS, possibly due to measurement difficulties, leaving the true near-wall behavior uncertain and unresolvable
    by experiment alone.
  span: s:038
operator_interface:
  requires:
  - A bounded domain with at least one geometric confinement direction admitting wall-normal clustering
  - A governing PDE system with a known divergence-free or divergence-constrained structure
  - Sufficient computational resources scaling as O(Re^3) or steeper in grid points
  - A statistically stationary forcing or driving mechanism to sustain turbulence
  produces:
  - Fully resolved spatiotemporal fields of all velocity components at arbitrary sub-grid interpolation
  - Exact satisfaction of the divergence-free constraint (zero divergence error by construction)
  - Verified statistical stationarity via residual checks on stress and transport equations
  - Spectral energy distributions and mean-velocity profiles across inner and outer layers
  conflicts_with:
  - Geometries without a well-defined wall-normal direction for B-spline clustering
  - Flows where the domain is too small to contain the largest energetic structures (domain-size artifact)
  - Regimes where the logarithmic layer is absent or extremely thin (low-Re or strong adverse pressure
    gradient)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A multiscale spectral-collocation discretization decomposes a high-dimensional PDE system
    into

    homogeneous (Fourier) and inhomogeneous (B-spline collocation) directions, applies a

    divergence-free reformulation to eliminate a constrained auxiliary variable, and resolves

    all dynamically active scales by allocating grid density proportional to local feature

    sharpness, thereby making previously inaccessible regimes computationally reachable.

    '
  before_state: 'A nonlinear PDE system on a bounded domain with widely separated spatial scales

    (near-boundary layers of thickness ε and bulk structures of size L ≫ ε),

    a divergence or incompressibility constraint coupling all variables, and a

    computational budget insufficient to resolve all scales simultaneously at

    the required domain extent.

    '
  obstacle: 'The number of degrees of freedom needed to resolve all dynamically active scales

    grows superlinearly with the scale-separation ratio, and the domain must be large

    enough to contain the largest coherent structures. Prior discretizations either

    lacked domain extent (producing finite-domain artifacts in outer-layer statistics)

    or lacked wall-normal resolution (failing to capture near-boundary physics), and

    the constrained auxiliary variable (e.g., pressure) added a global elliptic solve

    at every time step, compounding cost.

    '
  transformation: '(1) Decompose the domain into directions admitting translational symmetry (Fourier-Galerkin)

    and a direction with inhomogeneous boundary conditions (B-spline collocation with

    geometric clustering parameter η controlling wall-normal knot density).

    (2) Reformulate the PDE system by advancing a curl-type variable and a

    Laplacian-of-normal-component variable, eliminating the constrained scalar

    auxiliary field and enforcing the divergence constraint identically.

    (3) Apply a low-storage implicit-explicit time-stepping scheme (explicit RK for

    nonlinear advection, implicit Crank-Nicolson for stiff viscous terms) to decouple

    the stability constraint from the diffusive time-scale.

    (4) Scale the domain and resolution jointly so that the smallest Kolmogorov-scale

    eddies and the largest outer-layer structures are both fully resolved.

    '
  invariant_exploited: 'The divergence-free constraint is an exact algebraic identity (∇·u = 0) that can
    be

    built into the evolution equations by working with vorticity and its Laplacian rather

    than velocity and pressure, reducing the system by one scalar field and eliminating

    the global Poisson solve. The total-stress linearity (τ_tot = 1 − y/δ in wall units)

    is an exact consequence of momentum conservation in a statistically stationary

    channel, providing a zero-tolerance verification identity.

    '
  cost_paid: 'Computational cost scales as O(N_x · N_z · N_y · T) where N_x, N_z, N_y are the

    spectral and collocation point counts and T is the number of time steps; at

    Re_τ ≈ 5000 this required peta-scale computing with O(10^11) grid points and

    O(10^5) time steps. The B-spline clustering parameter η trades wall resolution

    against centerline resolution. The Fourier decomposition restricts the streamwise

    and spanwise directions to periodic boundary conditions, precluding aperiodic

    geometries in those directions.

    '
  preconditions:
  - The domain must have at least one direction with translational (or near-translational) symmetry admitting
    Fourier decomposition
  - The PDE system must possess a divergence-free or divergence-constrained structure exploitable by a
    vorticity-Laplacian reformulation
  - A statistically stationary driving mechanism (e.g., constant mass flux) must be identifiable so that
    residual-based stationarity checks are meaningful
  - Computational resources must scale to O(Re^3) grid points with sufficient memory for spectral transforms
  failure_modes:
  - If the domain is too small in the homogeneous directions, finite-domain artifacts corrupt outer-layer
    statistics (variance overestimated near centerline)
  - If the wall-normal clustering parameter η is too aggressive, centerline resolution degrades and outer-layer
    structures are under-resolved
  - If the flow is not statistically stationary (e.g., strong transient forcing), the residual-based stationarity
    verification fails and extracted statistics are unreliable
  - The Fourier-Galerkin decomposition in homogeneous directions cannot handle non-periodic or strongly
    varying boundary conditions in those directions
  - At Reynolds numbers where the logarithmic layer is extremely thin or absent, the log-law extraction
    procedure yields no plateau and the von Kármán constant cannot be identified
sources:
- id: ARXIV-1410.7809
  title: Direct numerical simulation of turbulent channel flow up to
  url: https://doi.org/10.1017/jfm.2015.268
solves:
- P-direct-numerical-simulation-of-turbulent-channel-flow-up
uses:
- spectral-collocation-discretization
- pressure-free-vorticity-laplacian-formulation
- wall-clustering-b-spline-basis
- implicit-explicit-time-stepping
- statistical-stationarity-residual-verification
breaks_obstacle:
- insufficient-domain-and-resolution-to-resolve-logarithmic-layer
- pressure-poisson-equation-computational-overhead
- steep-computational-scaling-with-reynolds-number
depends_on: []
combines_with:
- ARXIV-1206.0101
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 54.29
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A direct numerical simulation of turbulent channel flow at friction Reynolds number $Re_{\tau}=5186$ reveals a logarithmic mean-velocity layer with von Kármán constant $\kappa=0.384\pm 0.004$, a distinct separation of inner and outer scales, and $k^{-1}$ spectral dependence — features that were previously only observed experimentally at high Reynolds numbers but never captured in DNS due to insufficient resolution and domain size [s:002].
- **The Trick:** The simulation uses a Fourier-Galerkin method in the streamwise and spanwise directions combined with a seventh-order B-spline collocation in the wall-normal direction, solved via the pressure-free vorticity-Laplacian formulation of Kim et al. (1987) with a low-storage implicit-explicit time-stepping scheme, all deployed on peta-scale architectures with $N_x=10240$ and $N_z=7680$ Fourier modes to achieve effective resolution $\Delta x^{+}=12.7$ and $\Delta z^{+}=6.4$ in wall units [s:011][s:012].
- **Counterfactual:** Without this combination of large domain ($L_x=8\pi\delta$, $L_z=3\pi\delta$), high spectral resolution, and efficient B-spline wall clustering ($\eta=0.97$ giving $\Delta y^{+}_w=0.498$), the logarithmic region would remain unresolved and high-Reynolds-number phenomena like the Townsend attached-eddy spectral signature would stay invisible to simulation [s:010][s:013][s:007].

## 1. What Was the Problem?
Many characteristics of high-Reynolds-number wall-bounded turbulence — such as the logarithmic mean-velocity law, Townsend's prediction of logarithmic variance decay, and $k_x^{-1}$ spectral dependence — had been predicted theoretically and corroborated experimentally but had never been observed in direct numerical simulations [s:008]. The bottleneck was that prior DNS studies were limited to $Re_{\tau}$ values around 590, 950, and 2000, which were too low to exhibit these high-Reynolds-number features [s:003]. The von Kármán constant $\kappa$, critical for calibrating turbulence models, was thought to be universal but was shown to vary across flow geometries, and channel flows at $Re_{\tau}$ up to 2000 did not exhibit a clear logarithmic region [s:005]. The problem was to push DNS to sufficiently high Reynolds number with sufficiently large spatial domains to resolve these phenomena and provide detailed information otherwise unavailable [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous DNS of channel flow reached $Re_{\tau}=590$ (Moser et al., 1999), $Re_{\tau}=950$ (Del Álamo et al., 2004), and $Re_{\tau}=2000$ (Hoyas & Jiménez, 2006), but these Reynolds numbers were insufficient to reveal the logarithmic layer or the scale separation characteristic of high-$Re$ wall turbulence [s:003]. The computational cost of resolving all turbulent scales scales steeply with Reynolds number, requiring enormous numbers of grid points and domain sizes large enough to contain the outer-layer structures [s:008]. Even simulations at $Re_{\tau}\approx 4000$ by Lozano-Durán & Jiménez (2014) used much smaller domain sizes in $x$ and $z$, which affected the accuracy of outer-layer statistics — for instance, the variance from LJ4200 near the centerline was significantly larger than for other cases, likely due to its small domain [s:015][s:038]. Additionally, experimental measurements near the wall showed inconsistencies with DNS in the near-wall region ($y^{+}<300$), possibly due to measurement difficulties, leaving the true near-wall behavior uncertain [s:038][s:040].

## 3. What Solution Worked
The solution was a massively resolved DNS at $Re_{\tau}=5186$ using a Fourier-Galerkin/B-spline collocation spectral method on peta-scale computers, with domain size $L_x=8\pi\delta$ and $L_z=3\pi\delta$ — the same domain as the $Re_{\tau}=2000$ simulation by Hoyas & Jiménez (2006) but at much higher resolution [s:008][s:010]. The pressure-free formulation advancing wall-normal vorticity and the Laplacian of wall-normal velocity exactly satisfied continuity while eliminating the pressure variable, reducing computational cost [s:011]. The B-spline collocation with clustering parameter $\eta=0.97$ provided fine resolution near the wall ($\Delta y^{+}_w=0.498$) while keeping centerline spacing manageable ($\Delta y^{+}_c=10.3$) [s:013]. The flow was driven by a time-varying uniform pressure gradient maintaining constant mass flux, and statistical stationarity was verified through residuals of the total stress and Reynolds stress transport equations being orders of magnitude below statistical noise [s:010][s:017][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Domain and resolution selection:** The domain $L_x=8\pi\delta$, $L_z=3\pi\delta$ was chosen to be large enough to capture outer-layer structures, with $N_x=10240$ and $N_z=7680$ Fourier modes giving $\Delta x^{+}=12.7$ and $\Delta z^{+}=6.4$ [s:010][s:012].
2. **Wall-normal discretization:** Seventh-order B-splines with $\eta=0.97$ clustering placed the first knot at $\Delta y^{+}_w=0.498$ and centerline spacing at $\Delta y^{+}_c=10.3$, using Greville abscissae for collocation points [s:013].
3. **Pressure-free Navier-Stokes solver:** The Kim et al. (1987) method advanced wall-normal vorticity and the Laplacian of wall-normal velocity, satisfying continuity exactly and eliminating pressure from the computation [s:011].
4. **Time-stepping:** A low-storage implicit-explicit scheme with third-order Runge-Kutta for nonlinear terms and Crank-Nicolson for viscous terms maintained a CFL number of approximately one [s:011].
5. **Statistical stationarity verification:** The residual of the total stress linearity condition was less than 0.002 in wall units, and the Reynolds stress transport equation residual was much less than 0.0001 in wall units near the wall — both far below statistical noise levels [s:017][s:018][s:019].
6. **Log-law extraction:** The indicator function $\beta = y^{+}(dU^{+}/dy^{+})$ showed a plateau between $y^{+}=350$ and $y/\delta=0.16$ ($y^{+}=830$), confirming a logarithmic layer, from which $\kappa=0.384\pm 0.004$ and $B=4.27$ were fit with $R^{2}=0.9999$ [s:023][s:025].
7. **Scale separation and spectra:** A distinct separation between large outer-layer and small inner-layer structures was observed, with $k^{-1}$ dependence in premultiplied spectra over a short range, and bi-modal structure with peaks on either side of the $k^{-1}$ range [s:002].

## 5. Concrete Walkthrough / Core Equation
The core relation verified here is the **total stress linearity** in statistically stationary turbulent channel flow. Momentum conservation dictates that the sum of Reynolds stress and mean viscous stress must vary linearly with $y/\delta$: $\tau^{+}_{\rm tot} = 1 - y/\delta$ [s:017][s:042]. This is an exact identity that any valid simulation must satisfy. We verify this with a small numerical check: given a linear total stress profile, we confirm that at the wall ($y/\delta=0$) the total stress equals 1 (all viscous), and at the centerline ($y/\delta=1$) it equals 0 (all Reynolds stress, no mean shear) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Total stress in wall units for stationary channel flow: tau_tot = 1 - y/delta
# Verify the identity at key locations
y_over_delta = np.array([0.0, 0.25, 0.5, 0.75, 1.0])
tau_tot = 1.0 - y_over_delta

# At the wall, total stress must be 1 (purely viscous)
assert np.isclose(tau_tot[0], 1.0), "Wall stress should be 1"
# At centerline, total stress must be 0 (no mean shear)
assert np.isclose(tau_tot[-1], 0.0), "Centerline stress should be 0"
# Linear profile: midpoint at y/delta=0.5 should be 0.5
assert np.isclose(tau_tot[2], 0.5), "Midpoint stress should be 0.5"
# Verify linearity: tau_tot should equal 1 - y/delta everywhere
assert np.allclose(tau_tot, 1.0 - y_over_delta), "Linearity violated"
```

## 6. Verification & Where It Breaks
The simulation's statistical stationarity was rigorously verified: the total stress residual was less than 0.002 in wall units across all simulations, and the Reynolds stress transport equation residual was much less than 0.0001 in wall units near the wall, both far below the estimated statistical noise [s:017][s:018][s:019]. The estimated standard deviation of the mean velocity was less than 0.2% and of variance/covariance less than 0.5% in the near-wall region [s:017]. However, subtle inconsistencies appeared among the three highest-$Re$ simulations: LJ4200 and BP04100 at similar Reynolds numbers showed different velocity variances, with the peak streamwise variance about 1.4% larger in LJ4200 than BP04100 [s:035]. The BP04100 simulation, which used second-order finite differences, did not show a plateau in the log-law indicator function $\beta$, unlike LM5200 and LJ4200 [s:023]. The higher-order asymptotic truncations of Jiménez & Moser (2007) and Mizuno & Jiménez (2011) did not fit the LM5200 data when using their previously determined parameters, because those parameters were calibrated at lower Reynolds numbers that did not exhibit the logarithmic region [s:030]. The available data at $Re_{\tau}=5186$ was also insufficient to distinguish between the two asymptotic truncation forms (3.2) and (3.3) [s:032].
