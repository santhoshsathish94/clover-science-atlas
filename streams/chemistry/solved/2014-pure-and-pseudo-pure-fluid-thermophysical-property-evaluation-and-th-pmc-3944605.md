---
schema_version: '2.1'
id: PMC-3944605
kind: solved_problem
title: Pure and Pseudo-pure Fluid Thermophysical Property Evaluation and the Open-Source Thermophysical
  Property Library CoolProp
year: 2014
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: 9d3e0b50b18a1a572ce3a90f357bb1bab7caabb5c8c0d8a5e6063e27f107f7c0
one_sentence_insight: Encoding an entire fluid's thermodynamic surface into a single Helmholtz energy
  function whose analytic derivatives yield every property eliminates inter-property inconsistency and
  enables fast interpolation.
the_trick: Rather than fitting each thermodynamic property (pressure, enthalpy, entropy, speed of sound,
  etc.) with its own empirical correlation, the entire fluid surface is encoded in one nondimensionalized
  Helmholtz energy function α(δ, τ) split into an ideal-gas part α⁰ and a residual part αʳ built from
  six families of terms. Every other property falls out as a closed-form analytic partial derivative of
  α, so thermodynamic consistency is guaranteed by construction and higher-order derivatives needed for
  fast interpolation methods (TTSE, bicubic) are available for free.
counterfactual: Without the unified Helmholtz formulation, each property would require its own empirical
  correlation, creating thermodynamic inconsistencies between pressure, enthalpy, and entropy surfaces
  and making analytic derivatives for interpolation impossible. Transport property modeling would also
  lose its dependency anchor, since high-accuracy transport correlations require a high-accuracy equation
  of state to evaluate density at given conditions.
enabling_conditions:
- Multiparameter Helmholtz-energy-explicit equations of state with reference-quality accuracy already
  existed for many fluids
- All third-order analytic partial derivatives of the six residual-term families are pre-computed and
  implemented
- A C¹-continuous spline bridge handles the near-critical region where Newton–Raphson saturation solvers
  lose robustness
- Open-source C++ implementation allows broad access, collaboration, and community-driven extension beyond
  closed-source REFPROP
problem_structure:
  objects: Nondimensionalized Helmholtz energy α(δ, τ) as a sum of ideal-gas α⁰ and residual αʳ parts,
    where δ = ρ/ρ_c and τ = T_c/T; six families of analytic term types (exponential, Gaussian, polynomial,
    etc.) with fitted coefficients nᵢ, tᵢ, dᵢ; ancillary saturation-pressure equations; transport property
    decomposition terms (dilute-gas, residual, critical enhancement).
  unknown: The full thermophysical property surface—pressure, enthalpy, entropy, density, speed of sound,
    specific heats, viscosity, thermal conductivity, surface tension—as functions of temperature and density
    for pure and pseudo-pure fluids, plus fast interpolation tables for engineering-scale simulation.
  constraints: All properties must derive from a single thermodynamic potential (Helmholtz energy) to
    guarantee thermodynamic consistency; saturation conditions require equal pressure and equal Gibbs
    energy across phases; transport correlations depend on a pre-existing accurate equation of state;
    near the critical point, Newton–Raphson iteration loses robustness and requires a spline bridge.
  objective: Reproduce all available experimental thermophysical data within their stated uncertainties
    while providing analytic derivatives for fast interpolation, covering as many fluids as possible in
    an open-source library.
  regime: Subcritical through supercritical single-phase and two-phase regimes for pure fluids and pseudo-pure
    mixtures; transport properties span dilute-gas to dense-fluid regimes with a critical enhancement
    region near the critical point.
  invariants: Thermodynamic consistency (Maxwell relations, Gibbs–Duhem) is guaranteed by construction
    from the single Helmholtz potential; the critical point density and temperature are fixed reference
    values; the ideal-gas limit (δ → 0) recovers α⁰ exactly; the residual part αʳ vanishes in the zero-density
    limit.
failed_attempts:
- approach: Independent empirical correlations for each thermodynamic property
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Fitting each property separately with its own empirical correlation creates thermodynamic
    inconsistencies between pressure, enthalpy, and entropy surfaces, because there is no single underlying
    potential enforcing Maxwell relations or Gibbs–Duhem consistency across the property set.
  span: s:011
- approach: Direct evaluation of complex equations of state (e.g., IAPWS 1995 for water) in engineering
    simulations
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Direct evaluation of multiparameter Helmholtz-energy equations of state was too slow
    for engineering simulations requiring millions of property calls, with no built-in fast interpolation
    layer to amortize the cost.
  span: s:029
- approach: Newton–Raphson saturation solver applied uniformly from triple point to critical point
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Newton–Raphson methods lost robustness as temperature approached the critical point,
    with some fluids like refrigerants R11 and R14 failing at distances greater than 0.1 K from the critical
    temperature, requiring a C¹-continuous spline bridge to cover the near-critical regime.
  span: s:021
- approach: Transport property modeling without a high-accuracy equation of state dependency
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: High-accuracy transport property correlations require a high-accuracy equation of state
    to evaluate density at given temperature and pressure, creating a dependency chain; without this,
    transport models lagged years behind thermodynamics and suffered from a general shortage of experimental
    transport data.
  span: s:009
- approach: Closed-source REFPROP library as the sole reference-quality implementation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: REFPROP from NIST was closed-source, limiting collaboration, reproducibility, and broad
    access; existing open-source alternatives like FLUIDCAL covered only 70 fluids and Zittau only 34,
    far fewer than the 110+ fluids needed for practical engineering use.
  span: s:003
operator_interface:
  requires:
  - A scalar potential function φ(x) whose partial derivatives yield all target observables analytically
  - A parameterized functional form (sum of basis terms) fittable to empirical data within stated uncertainty
  - A regular tabular grid over the input domain for interpolation acceleration
  produces:
  - A self-consistent set of all derived properties from a single potential, with analytic first- and
    higher-order derivatives
  - A saturation solver with C¹-continuous bridging near singular boundaries
  - Greater than 100x speedup via tabular Taylor-series or bicubic interpolation at controlled accuracy
    loss
  conflicts_with:
  - Systems requiring composition-dependent phase equilibria (true mixtures) where a single scalar potential
    is insufficient
  - Regimes where Newton–Raphson convergence radius shrinks below the spline-bridge resolution
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduction of N independent empirical property correlations to a single scalar
    potential whose analytic partial derivatives recover all N properties, eliminating inter-property
    inconsistency
  abstract_form: 'Encode an entire multi-observable surface into one scalar potential function of reduced
    coordinates; derive every observable as an exact analytic partial derivative of that potential, eliminating
    independent empirical fits and their mutual inconsistencies.

    '
  before_state: 'N distinct empirical correlations, each independently fitted to a subset of experimental
    data, producing mutually inconsistent values for derived quantities (e.g., enthalpy from P-V-T data
    disagrees with calorimetric enthalpy).

    '
  obstacle: 'Independent empirical fits of correlated observables create thermodynamic inconsistencies
    (violated Maxwell relations, non-zero cyclic integrals), and numerical differentiation of noisy fits
    amplifies errors in higher-order derivatives needed for fast interpolation.

    '
  transformation: 'Construct a single nondimensionalized scalar potential α(δ, τ) = α⁰(τ) + αʳ(δ, τ) from
    six families of basis terms with coefficients fit to all available data simultaneously. Every thermodynamic
    observable is then an exact closed-form partial derivative: p = ρRT[1 + δ ∂αʳ/∂δ], h = RTτ[∂α⁰/∂τ
    + τ ∂αʳ/∂τ], etc. All third-order analytic derivatives are pre-computed, enabling tabular Taylor-series
    expansion (TTSE) that achieves >120x speedup over direct evaluation.

    '
  invariant_exploited: 'The exactness of mixed partial derivatives (Schwarz''s theorem): ∂²α/∂δ∂τ = ∂²α/∂τ∂δ
    guarantees that any two properties derived from α are automatically thermodynamically consistent—Maxwell
    relations hold identically, cyclic integrals vanish, and no empirical cross-validation between properties
    is needed.

    '
  cost_paid: '(1) All basis-term coefficients must be fit simultaneously to the full dataset, requiring
    a global optimization over a high-dimensional parameter space. (2) Tabular interpolation introduces
    a controlled accuracy loss (bicubic is orders of magnitude more accurate than TTSE but both are approximations).
    (3) Near critical points, Newton–Raphson saturation convergence degrades, requiring a C¹-continuous
    spline bridge that sacrifices exactness for robustness within ~0.1 K of T_c.

    '
  preconditions:
  - The observable surface must be derivable from a single scalar potential via partial derivatives (i.e.,
    the system is thermodynamically consistent by construction)
  - A parameterized functional form with sufficient flexibility exists to fit all experimental data within
    stated uncertainties
  - The input domain can be regularized into a tabular grid for interpolation acceleration
  - Ancillary saturation-pressure equations are available for initialization of the saturation solver
  failure_modes:
  - True mixtures with composition-dependent phase equilibria cannot be captured by a single-component
    scalar potential; only pseudo-pure (fixed-composition) approximations are valid
  - Newton–Raphson saturation solver fails within ~0.1 K of the critical point for fluids with poorly
    conditioned ancillary equations (e.g., refrigerants R11, R14)
  - Transport properties (viscosity, thermal conductivity) require a separate decomposition (dilute +
    residual + critical enhancement) and cannot be derived from the thermodynamic potential alone
sources:
- id: PMC-3944605
  title: Pure and Pseudo-pure Fluid Thermophysical Property Evaluation and the Open-Source Thermophysical
    Property Library CoolProp
  url: https://doi.org/10.1021/ie4033999
solves:
- P-pure-and-pseudo-pure-fluid-thermophysical-property-evalu
uses:
- analytic-derivative-unified-property-surface
- tabular-taylor-series-acceleration
breaks_obstacle:
- inter-property-thermodynamic-inconsistency
- slow-direct-equation-of-state-evaluation
- newton-raphson-saturation-failure-near-critical-point
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a3ed1d368f60
  domain_engineer:
    role: eng-12
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 64.34
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The most accurate thermodynamic properties of pure and pseudo-pure fluids come from multiparameter Helmholtz-energy-explicit formulations, where every other property—pressure, enthalpy, entropy, speed of sound, specific heats—is obtained through analytic derivatives of just two terms: the ideal-gas part α⁰ and the residual part αʳ [s:011].
- **The Trick:** Rather than fitting each thermodynamic property independently, the entire fluid surface is encoded in a single Helmholtz energy function α(δ, τ), and all properties fall out of closed-form partial derivatives, eliminating inter-property inconsistency and enabling analytic higher-order derivatives needed for fast interpolation [s:011][s:016].
- **Counterfactual:** Without this unified formulation, each property would require its own empirical correlation, creating thermodynamic inconsistencies between pressure, enthalpy, and entropy surfaces, and making analytic derivatives for interpolation methods like TTSE impossible [s:011][s:026].

## 1. What Was the Problem?

Researchers needed a way to evaluate thermophysical properties—pressure, enthalpy, entropy, density, speed of sound, specific heats, viscosity, thermal conductivity, and surface tension—for pure fluids and pseudo-pure mixtures with reference-level accuracy [s:002]. The most accurate thermodynamic formulations available were multiparameter Helmholtz-energy-explicit equations of state, but these were scattered across individual papers for different fluids, with no unified open-source implementation [s:002][s:006]. The dominant library, REFPROP from NIST, was closed-source, limiting collaboration and broad access [s:003][s:004]. Existing open-source alternatives were immature, covering far fewer fluids—CoolProp shipped with 110 pure and pseudo-pure fluids plus 40 incompressible fluids and humid air, while competitors like FLUIDCAL covered 70 and Zittau only 34 [s:002][s:008]. Transport properties (viscosity, thermal conductivity, surface tension) were even less mature, with only 36 fluids having fluid-specific correlations at the time of publication [s:010][s:031].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The thermodynamic side was actually quite mature—reference-quality equations of state reproducing all experimental data within their uncertainties existed for many fluids [s:006]. The real bottleneck was twofold. First, transport property modeling lagged years behind thermodynamics because high-accuracy transport correlations require a high-accuracy equation of state to evaluate density at given temperature and pressure, creating a dependency chain [s:009]. Second, there was a general shortage of experimental transport property data, forcing reliance on predictive or empirical methods for many fluids [s:009][s:031]. On the computational side, direct evaluation of complex equations of state (like IAPWS 1995 for water) was too slow for engineering simulations requiring millions of property calls [s:029]. The saturation solver near the critical point was another pain point: Newton–Raphson methods lost robustness as temperature approached the critical point, with some fluids like refrigerants R11 and R14 failing more than 0.1 K from the critical point [s:021][s:022]. Finally, no open-source library could handle real mixtures—only pseudo-pure approximations were feasible [s:005].

## 3. What Solution Worked

The solution was CoolProp: an open-source C++ library implementing the full stack of state-of-the-art thermophysical property formulations [s:002]. For thermodynamic properties, it adopted Helmholtz-energy-explicit equations of state where α = α⁰ + αʳ, with all properties derived analytically from partial derivatives with respect to reduced density δ and reduced temperature τ [s:011]. The residual Helmholtz energy αʳ was built from six families of terms selected by optimization routines, with all permutations of third-order analytic derivatives implemented [s:015][s:016]. For saturation calculations, a two-dimensional Newton–Raphson solver (Akasaka method) was used, with a C¹-continuous spline bridging the gap near the critical point where Newton–Raphson fails [s:019][s:021]. For computational speed, two interpolation methods—Tabular Taylor Series Expansion (TTSE) and bicubic interpolation—were implemented, achieving more than 120× speedup over direct EOS evaluation for subcooled water [s:026][s:029]. For transport properties, viscosity was decomposed into dilute-gas (Chapman–Enskog) and residual (Rainwater–Friend initial-density plus higher-order correction) contributions, while thermal conductivity used a three-term decomposition including the Olchowy–Sengers critical enhancement [s:032][s:033][s:034][s:036][s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the fundamental equation:** The nondimensionalized Helmholtz energy α is split into ideal-gas α⁰ and residual αʳ parts, both functions of reduced density δ = ρ/ρ_c and reciprocal reduced temperature τ = T_c/T [s:011].
2. **Derive all properties analytically:** Pressure comes from Z = 1 + δ·(∂αʳ/∂δ), enthalpy from h = RTτ(∂α⁰/∂τ + τ·∂αʳ/∂τ), and entropy from corresponding derivative combinations—no numerical differentiation needed [s:011][s:012].
3. **Build the residual term from six families:** Candidate terms (exponential, Gaussian, polynomial, etc.) are selected by optimization, with coefficients nᵢ, tᵢ, dᵢ fit to experimental data; all third-order analytic partial derivatives are pre-computed [s:015][s:016].
4. **Solve saturation with Newton–Raphson + spline bridge:** For a given T_s, solve the two-equation system (equal pressure, equal Gibbs energy) for ρ′ and ρ″ using a 2D Newton–Raphson solver initialized from ancillary equations; near the critical point, switch to a C¹-continuous spline constrained by the last successful Newton–Raphson point and the known critical density [s:019][s:020][s:021].
5. **Accelerate with tabular interpolation:** Build a regular grid of property values and derivatives; TTSE uses Taylor expansion from the nearest grid point, while bicubic interpolation caches cell-boundary constants aᵢⱼ for faster repeated lookups—both achieving >120× speedup for water at 10 MPa, 475 kJ·kg⁻¹ [s:026][s:027][s:028][s:029].
6. **Decompose transport properties:** Viscosity splits into dilute-gas (Chapman–Enskog with Lennard-Jones parameters σ_η and ε_η/k) and residual (second viscosity virial coefficient B_η plus higher-order correction Δη_h); thermal conductivity adds a critical enhancement term via the simplified Olchowy–Sengers formula [s:032][s:033][s:034][s:036][s:037].
7. **Predict transport for unstudied fluids:** Use extended corresponding states, mapping the target fluid onto a well-characterized reference fluid with a similar p–v–T surface shape [s:041][s:042].

## 5. Concrete Walkthrough / Core Equation

Let's verify the pressure equation from the Helmholtz-energy-explicit formulation. The compressibility factor Z relates to the residual Helmholtz energy derivative as Z = 1 + δ·(∂αʳ/∂δ), and pressure is p = ρRTZ [s:011]. We'll construct a toy residual term from the polynomial family αʳ = n·δ^d·τ^t and check that the analytic derivative gives the expected result. [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

delta, tau, n, d, t = sp.symbols('delta tau n d t', positive=True)

# Toy residual Helmholtz energy: alpha_r = n * delta^d * tau^t
alpha_r = n * delta**d * tau**t

# Analytic derivative d(alpha_r)/d(delta)
d_alpha_r_ddelta = sp.diff(alpha_r, delta)

# Compressibility factor Z = 1 + delta * (d alpha_r / d delta)
Z = 1 + delta * d_alpha_r_ddelta

# Verify: for alpha_r = n*delta^d*tau^t, d(alpha_r)/d(delta) = n*d*delta^(d-1)*tau^t
# So Z = 1 + n*d*delta^d*tau^t
Z_expected = 1 + n * d * delta**d * tau**t

# Check symbolic equality
assert sp.simplify(Z - Z_expected) == 0, "Z formula mismatch"

# Numeric check: n=2, d=3, t=1, delta=0.5, tau=2.0
subs = {n: 2, d: 3, t: 1, delta: sp.Rational(1,2), tau: 2}
Z_num = Z.subs(subs)
Z_num_expected = 1 + 2*3*(sp.Rational(1,2))**3 * 2**1  # = 1 + 6*(1/8)*2 = 1 + 1.5 = 2.5
assert sp.simplify(Z_num - Z_num_expected) == 0, "Numeric Z check failed"
```

The symbolic derivative confirms that Z = 1 + n·d·δ^d·τ^t for a single polynomial residual term, and the numeric check with n=2, d=3, t=1, δ=0.5, τ=2.0 yields Z = 2.5 exactly [d:toy_check].

## 6. Verification & Where It Breaks

The library was validated against 40,000 data points covering the entire fluid surface for refrigerant R245fa, showing that bicubic interpolation is generally several orders of magnitude more accurate than TTSE, though both are acceptable for most technical needs [s:030]. The saturation solver converges reliably from the triple point to within 1×10⁻⁹ K of the critical temperature for fluids with well-constructed equations of state and good ancillary equations [s:022]. However, it breaks down in specific regimes: for refrigerants R11 and R14, the Newton–Raphson saturation solver fails at distances greater than 0.1 K from the critical point, requiring the spline bridge [s:022]. The major limitation of CoolProp—and most other libraries—is the inability to handle real mixtures; only pseudo-pure fluids (where composition is fixed) are supported, because true mixtures introduce composition-dependent phase equilibria that the pure-fluid EOS cannot capture [s:005][s:025]. For pseudo-pure fluids, the ancillary saturation pressure equations become mandatory rather than optional, since the phase equilibrium conditions (equal fugacity/Gibbs energy) cannot be applied directly [s:025]. Transport property predictions via extended corresponding states lack published validation data prior to this work, which the authors address by providing example validation data in Table 4 [s:042].
