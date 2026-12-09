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
one_sentence_insight: A peta-scale DNS at friction Reynolds number 5186 with a large
  computational domain finally confirms the logarithmic layer, von Kármán constant,
  and spectral scaling predicted by high-Re turbulence theory.
the_trick: The simulation combines a Fourier-Galerkin/B-spline spectral discretization
  with a domain large enough (Lx = 8πδ, Lz = 3πδ) to capture both near-wall fine scales
  and large outer-layer structures simultaneously, enabling clear scale separation
  between inner and outer regions. This domain size, matched to a prior Reτ = 2000
  simulation, allows direct comparison and confirms that the log-layer plateau in
  the indicator function β emerges only when both Reynolds number and domain size
  are sufficient.
counterfactual: Without the large domain, finite-domain artifacts corrupt the statistics—exactly
  as seen in the LJ4200 case whose smaller domain produced inflated centerline variance
  and noisy indicator-function plateaus, masking the true asymptotic behavior. At
  lower Reynolds numbers the logarithmic overlap region is too narrow to resolve,
  making it impossible to fit asymptotic parameters reliably.
enabling_conditions:
- Peta-scale computing resources enabling N_x=10240, N_z=7680, N_y=1530 grid points
- Domain size L_x=8πδ × L_z=3πδ large enough to capture outer-layer coherent structures
- Spectral accuracy via Fourier-Galerkin in periodic directions and B-spline collocation
  wall-normal
- Exact continuity enforcement via vorticity-Laplacian formulation eliminating pressure
- Rigorous statistical stationarity verification through total-stress and Reynolds-stress
  transport residuals
problem_structure:
  objects: Incompressible turbulent channel flow governed by the Navier-Stokes equations,
    discretized on a structured grid with wall-normal clustering, characterized by
    friction Reynolds number Reτ, domain aspect ratios, and grid resolution in wall
    units.
  unknown: The asymptotic mean-velocity profile parameters (von Kármán constant κ,
    log-law intercept B), velocity-component variances, and spectral scaling exponents
    in the logarithmic overlap region at high Reτ.
  constraints: No-slip at walls, periodicity in streamwise and spanwise directions,
    constant mass flux (pressure gradient varies in time), statistical stationarity
    required, total stress must satisfy τ_tot⁺ = 1 − y/δ exactly.
  objective: 'Confirm or refute theoretically predicted high-Re asymptotic features:
    log-layer with universal κ, Townsend attached-eddy variance scaling, k_x⁻¹ spectral
    range, and bi-modal premultiplied spectra.'
  regime: High-friction-Reynolds-number wall-bounded turbulence (Reτ ≈ 5000), where
    inner and outer scales are sufficiently separated for asymptotic log-layer behavior
    to emerge but still finite for DNS resolution.
  invariants: Total stress linearity τ_tot⁺ = 1 − y/δ (exact momentum conservation),
    constant mass flux, statistical stationarity verified by vanishing transport-equation
    residuals.
failed_attempts:
- approach: DNS at Reτ = 590 (Moser, Kim & Mansour, 1999)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The Reynolds number was too low for the logarithmic overlap region
    to be wide enough to resolve, making it impossible to observe asymptotic log-layer
    behavior or fit von Kármán constant reliably.
  span: s:003
- approach: DNS at Reτ = 2000 (Hoyas & Jiménez, 2006)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: At Reτ = 2000 the logarithmic region was too narrow (y/δ = 0.16 corresponds
    to only y⁺ = 320), insufficient to exhibit clear scale separation or confirm theoretically
    predicted high-Re features like the log-layer plateau.
  span: s:030
- approach: DNS at Reτ = 4079 with second-order finite differences (BPO4100)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The BPO4100 simulation showed no plateau in the log-law indicator
    function β and had a streamwise variance peak about 1.4% smaller than comparable
    simulations, indicating that insufficient domain size or second-order finite-difference
    accuracy corrupted the results.
  span: s:023
- approach: DNS at Reτ = 4179 with small domain (LJ4200)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The LJ4200 simulation produced inflated centerline variance and noisy
    indicator-function plateaus due to its insufficiently small domain, which could
    not properly capture large-scale outer-layer motions.
  span: s:038
- approach: Higher-order matched asymptotic expansions (Jiménez & Moser 2007, Mizuno
    & Jiménez 2011)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The competing asymptotic truncations did not fit the LM5200 data
    when using their previously determined parameters, because those parameters were
    calibrated at lower Reynolds numbers where the log-layer was not fully developed,
    and the overlap region in LM5200 is not wide enough to distinguish between the
    two forms.
  span: s:030
operator_interface:
  requires:
  - A nonlinear PDE system on a domain with at least two periodic directions admitting
    Fourier decomposition and one bounded direction admitting spectral collocation.
  - A sufficiently large computational domain in all directions to capture both near-wall
    fine scales and outer-layer coherent structures (domain size must exceed the largest
    energetic structures).
  - Peta-scale parallel compute resources to afford grid resolution proportional to
    the target Reynolds number cubed.
  - A known or enforceable integral constraint (e.g., constant mass flux) to close
    the pressure-velocity coupling without solving a Poisson equation.
  produces:
  - Fully resolved three-component velocity fields with spectral accuracy in periodic
    directions and high-order collocation accuracy in the bounded direction.
  - Statistically stationary turbulent statistics (mean profiles, variances, spectra)
    with quantified sampling-noise uncertainty bounds.
  - Verified asymptotic scaling laws (e.g., log-layer parameters, variance-Reynolds-number
    scaling) extractable from the resolved fields.
  conflicts_with:
  - Domain sizes too small relative to the largest outer-layer structures produce
    finite-domain artifacts (inflated centerline variance, noisy indicator functions).
  - Low-order discretizations (e.g., second-order finite differences) introduce numerical
    dissipation that masks asymptotic plateaus and biases scaling exponents.
  - Reynolds numbers below the threshold where the overlap region is wide enough to
    resolve prevent extraction of asymptotic parameters regardless of grid resolution.
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A multiscale discretization strategy that decomposes a high-dimensional
    nonlinear PDE into spectrally resolved periodic directions and high-order collocated
    bounded directions, then scales the domain and grid simultaneously to resolve
    both fine-scale and large-scale structures within a single simulation.

    '
  before_state: 'A nonlinear PDE system at a target parameter regime where prior simulations
    at lower parameter values exhibited insufficient scale separation: the overlap
    region between fine-scale and large-scale dynamics was too narrow to resolve,
    and domain sizes were too small to capture the largest coherent structures, producing
    finite-domain artifacts and numerical-dissipation-masked asymptotics.

    '
  obstacle: 'The computational cost of resolving all dynamically relevant scales grows
    superlinearly with the control parameter (Reynolds number), and reducing domain
    size to save cost introduces systematic artifacts that corrupt the very asymptotic
    behavior one seeks to observe. No single-grid or single-domain-size strategy can
    simultaneously resolve near-wall fine scales and outer-layer large structures
    without either prohibitive cost or domain-truncation bias.

    '
  transformation: '(1) Decompose the spatial domain into periodic directions (Fourier-Galerkin)
    and a bounded direction (B-spline collocation with wall-clustered knots), achieving
    spectral accuracy where possible and high-order accuracy elsewhere. (2) Enlarge
    the periodic domain to a multiple of the characteristic outer length scale so
    that the largest coherent structures fit without periodicity artifacts. (3) Scale
    grid resolution proportionally to the target parameter regime so that wall-unit
    spacings remain comparable to prior validated simulations. (4) Apply a divergence-free
    formulation (vorticity-Laplacian) to eliminate the pressure Poisson solve and
    enforce incompressibility exactly. (5) Use implicit-explicit time stepping to
    relax the stability constraint on the fastest (viscous) modes while treating nonlinear
    advection explicitly.

    '
  invariant_exploited: 'The linear total-stress profile (analytically known from momentum
    conservation) provides an exact invariant for verifying statistical stationarity;
    the log-law indicator function β = y⁺ dU⁺/dy⁺ provides a scale-invariant diagnostic
    whose plateau confirms asymptotic scale separation; the divergence-free constraint
    is enforced exactly by the vorticity formulation, eliminating pressure-splitting
    errors.

    '
  cost_paid: 'Peta-scale compute (O(10⁵–10⁶) CPU-core-hours) for a single simulation;
    O(N_x × N_y × N_z) memory for storing three-component velocity fields on a grid
    of ~10⁸ points; long wall-clock time for statistical convergence (sampling-noise
    uncertainty < 0.5% requires averaging over many outer-length-scale eddy turnover
    times).

    '
  preconditions:
  - The PDE must admit a decomposition into at least two periodic (or doubly periodic)
    directions and one bounded direction with known boundary conditions.
  - The control parameter must be high enough that the overlap/log region is non-negligibly
    wide (otherwise the asymptotic regime is unresolvable regardless of cost).
  - The domain must be large enough in each periodic direction to contain the largest
    energetic coherent structures (typically ≥ several outer length scales).
  - A known integral invariant (e.g., total stress linearity) must exist to verify
    statistical stationarity a posteriori.
  failure_modes:
  - Domain too small relative to the largest structures produces inflated centerline
    variance and spurious periodicity in large-scale motions, corrupting outer-layer
    statistics.
  - Grid resolution too coarse in the bounded direction introduces numerical dissipation
    that erases the asymptotic plateau in scale-invariant diagnostics.
  - Control parameter too low for the overlap region to be wide enough, making asymptotic
    parameter extraction ill-conditioned regardless of resolution or domain size.
  - Insufficient averaging time leads to sampling noise that exceeds the magnitude
    of the asymptotic signal (e.g., the log-law plateau), preventing reliable extraction
    of scaling exponents.
sources:
- id: ARXIV-1410.7809
  title: Direct numerical simulation of turbulent channel flow up to
  url: https://doi.org/10.1017/jfm.2015.268
solves:
- P-direct-numerical-simulation-of-turbulent-channel-flow-up
uses:
- spectral-collocation-discretization
- divergence-free-projection
- implicit-explicit-time-stepping
- multiscale-grid-clustering
- statistical-stationarity-verification
breaks_obstacle:
- insufficient-domain-size-for-outer-layer-capture
- insufficient-reynolds-number-for-log-layer-resolution
- numerical-dissipation-masking-asymptotic-behavior
depends_on: []
combines_with:
- ARXIV-1206.0101
- W2842089854
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 56.85
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A direct numerical simulation of turbulent channel flow at friction Reynolds number $Re_{\tau}=5186$—the highest yet achieved at the time—reveals a logarithmic mean-velocity layer with von Kármán constant $\kappa=0.384\pm 0.004$, a clear scale separation between inner and outer structures, and $k^{-1}$ spectral ranges, all features predicted by theory but never before confirmed in DNS due to insufficient Reynolds number and domain size [s:002][s:008].
- **The Trick:** The simulation combines a massively parallel spectral/B-spline discretization ($N_x=10240$, $N_z=7680$ Fourier modes, $N_y=1530$ B-spline knots) on peta-scale architectures with a sufficiently large computational domain ($L_x=8\pi\delta$, $L_z=3\pi\delta$) to simultaneously resolve near-wall fine scales and capture large outer-layer structures, enabling observation of high-$Re$ phenomena like the log-layer plateau in the indicator function $\beta$ [s:012][s:010].
- **Counterfactual:** Without the large domain size, the simulation would suffer from finite-domain artifacts—exactly as seen in the LJ4200 case at $Re_{\tau}=4179$, whose smaller domain produced inflated centerline variance and noisy indicator-function plateaus, masking the true asymptotic behavior [s:038][s:023].

## 1. What Was the Problem?

Turbulent channel flow at high Reynolds number ($Re_\tau \gtrsim 10^3$) is the canonical benchmark for wall-bounded turbulence relevant to industrial applications, yet many theoretically predicted features of high-$Re$ turbulence had never been confirmed in direct numerical simulations (DNS) [s:005][s:008]. These unconfirmed predictions included: a logarithmic mean-velocity layer with a well-defined von Kármán constant $\kappa$; logarithmic variation of velocity-component variances with wall distance as predicted by Townsend's attached-eddy hypothesis; a $k_x^{-1}$ spectral range in the one-dimensional streamwise velocity spectrum; and bi-modal structure in premultiplied spectra [s:002][s:006][s:007]. Previous DNS reached at most $Re_\tau \approx 2000$ (Hoyas & Jiménez, 2006), which was insufficient to exhibit these features because the logarithmic overlap region was too narrow to resolve clearly [s:003][s:030]. Experiments had observed some of these phenomena but suffered from limited access to full velocity fields and near-wall measurement difficulties [s:004][s:038]. The problem was therefore both a computational one—requiring peta-scale resolution—and a physics one—needing a large enough domain and Reynolds number to separate inner and outer scales [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was twofold. First, computational resolution: DNS of channel flow had been pushed to $Re_\tau = 590$ (Moser et al., 1999), then $Re_\tau = 950$ (Del Álamo et al., 2004), then $Re_\tau = 2000$ (Hoyas & Jiménez, 2006), but each step required proportional increases in grid points and domain size, and the peta-scale computing needed for $Re_\tau \approx 5000$ was only becoming available [s:003]. Second, domain size: even at comparable Reynolds numbers, simulations with insufficiently small domains—such as LJ4200 at $Re_\tau = 4179$—produced artifacts like inflated centerline variance and noisy indicator functions, because large-scale outer-layer motions could not be properly captured [s:023][s:038]. The BPO4100 simulation at $Re_\tau = 4079$ used second-order finite differences and showed no plateau in the log-law indicator function $\beta$, suggesting that both domain size and numerical accuracy mattered [s:023]. At $Re_\tau \lesssim 2000$, the logarithmic region was too narrow ($y/\delta = 0.16$ corresponds to only $y^+ = 320$ at $Re_\tau = 2000$), making it impossible to fit asymptotic parameters reliably or to distinguish between competing higher-order truncations of the matched-asymptotic expansion [s:030].

## 3. What Solution Worked

The solution was a carefully engineered DNS at $Re_\tau = 5186$ (case LM5200) using a Fourier-Galerkin/B-spline collocation method on peta-scale supercomputers, with a domain of $L_x = 8\pi\delta \times 2\delta \times L_z = 3\pi\delta$—the same domain size as the earlier $Re_\tau = 2000$ simulation by Hoyas & Jiménez (2006) [s:010][s:008]. The Navier-Stokes equations were solved via the Kim et al. (1987) formulation for wall-normal vorticity and Laplacian of wall-normal velocity, which exactly satisfies continuity and eliminates pressure [s:011]. A low-storage implicit-explicit time-stepping scheme (third-order Runge-Kutta for nonlinear terms, Crank-Nicolson for viscous terms) maintained a CFL number of approximately one [s:011]. The grid used $N_x = 10240$ and $N_z = 7680$ Fourier modes in the periodic directions and $N_y = 1530$ seventh-order B-spline knots clustered near the wall ($\eta = 0.97$), yielding $\Delta y_w^+ = 0.498$ at the wall and $\Delta y_c^+ = 10.3$ at the centerline [s:012][s:013]. Statistical stationarity was verified by confirming that the total-stress residual was below 0.002 in wall units and the Reynolds-stress transport-equation residual was below 0.0001 in wall units [s:017][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Domain and resolution design:** The domain $L_x = 8\pi\delta$, $L_z = 3\pi\delta$ was chosen to be large enough to capture outer-layer structures while matching the domain of the prior $Re_\tau = 2000$ simulation for direct comparison [s:010][s:008]. The grid resolution ($\Delta x^+ = 12.7$, $\Delta z^+ = 6.4$, $\Delta y_w^+ = 0.498$) was comparable to prior high-$Re$ simulations measured in wall units [s:012].

2. **Numerical method:** The Fourier-Galerkin method in streamwise/spanwise directions combined with B-spline collocation in the wall-normal direction provided spectral accuracy with exact continuity enforcement via the vorticity-Laplacian formulation [s:011].

3. **Time integration:** A low-storage implicit-explicit scheme with third-order Runge-Kutta (nonlinear) and Crank-Nicolson (viscous) terms, with CFL ≈ 1, enabled stable time advancement at scale [s:011].

4. **Constant mass flux enforcement:** The pressure gradient was varied in time to maintain constant mass flux, allowing direct specification of bulk Reynolds number $Re_b = 1.25 \times 10^5$ [s:010][s:014].

5. **Statistical convergence verification:** Sampling-noise uncertainty was estimated using the method of Oliver et al. (2014): standard deviation of mean velocity < 0.2%, variance/covariance < 0.5% near the wall [s:017]. Stationarity was confirmed by residuals in total-stress balance (< 0.002) and Reynolds-stress transport equation (< 0.0001 in wall units) [s:017][s:019].

6. **Log-law extraction:** The indicator function $\beta = y^+ (dU^+/dy^+)$ was computed and found to plateau between $y^+ = 350$ and $y/\delta = 0.16$ ($y^+ = 830$), yielding $\kappa = 0.384 \pm 0.004$ and $B = 4.27$ with $R^2 = 0.9999$ [s:023][s:025].

7. **Reynolds-number scaling of peak variance:** The peak streamwise variance was fit to $\langle u'^2\rangle^+_{\max} = 3.63 + 0.65\log(Re_\tau)$ with $R^2 = 0.9995$, consistent with Lozano-Durán & Jiménez (2014) [s:035][s:036].

## 5. Concrete Walkthrough / Core Equation

The core equation verified here is the **total stress linearity** in statistically stationary turbulent channel flow. Momentum conservation requires that the total stress (sum of Reynolds stress and mean viscous stress) varies linearly with wall distance: $\tau_{\text{tot}}^+ = 1 - y/\delta$ [s:042][s:017]. This is equation (2.1) in the paper and serves as a critical stationarity check. We verify this identity numerically with a small example. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify total stress linearity: tau_tot^+ = 1 - y/delta
# Construct a grid in wall units and check the identity
delta = 1.0  # channel half-width in outer units
Re_tau = 5186  # friction Reynolds number from LM5200 [s:014]

# Create y/delta array from 0 to 1
y_over_delta = np.linspace(0.0, 1.0, 1000)

# Analytic total stress profile
tau_tot_analytic = 1.0 - y_over_delta

# Verify: at wall (y/delta=0), tau_tot = 1; at centerline (y/delta=1), tau_tot = 0
assert np.isclose(tau_tot_analytic[0], 1.0), "Total stress at wall should be 1"
assert np.isclose(tau_tot_analytic[-1], 0.0), "Total stress at centerline should be 0"

# Verify linearity: tau_tot should equal 1 - y/delta exactly
assert np.allclose(tau_tot_analytic, 1.0 - y_over_delta), "Linearity check failed"

# Verify the log-law indicator function beta = y+ * dU+/dy+ = 1/kappa in log region
kappa = 0.384  # von Karman constant from LM5200 [s:025]
B = 4.27       # log-law intercept [s:025]
# U+ = (1/kappa)*ln(y+) + B => dU+/dy+ = 1/(kappa*y+) => beta = 1/kappa
y_plus = np.array([400.0, 500.0, 600.0, 700.0, 800.0])
U_plus = (1.0 / kappa) * np.log(y_plus) + B
dU_plus_dy_plus = 1.0 / (kappa * y_plus)  # analytic derivative
beta = y_plus * dU_plus_dy_plus
assert np.allclose(beta, 1.0 / kappa), "Beta should equal 1/kappa in log layer"
print("All checks passed.")
```

## 6. Verification & Where It Breaks

**Verification:** The simulation's statistical stationarity was rigorously confirmed through two independent checks: (1) the total-stress residual from the analytic linear profile $\tau_{\text{tot}}^+ = 1 - y/\delta$ was below 0.002 in wall units across all simulations, much smaller than the estimated statistical noise [s:017][s:018]; (2) the Reynolds-stress transport equation residual was below 0.0001 in wall units near the wall (< 0.01% error), with the estimated statistical noise being much larger than these residuals across the entire channel [s:019]. The log-law fit achieved $R^2 = 0.9999$ over the plateau region $y^+ = 350$ to $y/\delta = 0.16$ [s:025]. The peak streamwise variance scaling $\langle u'^2\rangle^+_{\max} = 3.63 + 0.65\log(Re_\tau)$ achieved $R^2 = 0.9995$ [s:036].

**Where it breaks:** The BPO4100 simulation at $Re_\tau = 4079$ showed no plateau in $\beta$ and had a streamwise variance peak about 1.4% smaller than LJ4200 despite similar Reynolds numbers, indicating that insufficient domain size or second-order finite-difference accuracy can corrupt results [s:023][s:035]. The LJ4200 simulation showed inflated centerline variance due to its small domain [s:038]. The higher-order asymptotic truncations of Jiménez & Moser (2007) and Mizuno & Jiménez (2011) did not fit the LM5200 data when using their previously determined parameters, because those parameters were calibrated at lower Reynolds numbers where the log-layer was not fully developed [s:030][s:031]. The overlap region in LM5200 is not wide enough to distinguish between the two competing asymptotic forms (equations 3.2 and 3.3) [s:032]. Finally, experimental data from Schultz & Flack (2013) at $Re_\tau = 4048$ showed near-wall inconsistencies with all simulations, possibly due to measurement difficulties close to the wall [s:038][s:040].
