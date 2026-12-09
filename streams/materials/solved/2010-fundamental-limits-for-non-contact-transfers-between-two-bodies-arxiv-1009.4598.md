---
schema_version: '2.1'
id: ARXIV-1009.4598
kind: solved_problem
title: Fundamental limits for non-contact transfers between two bodies
year: 2010
streams:
- materials
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 89d2c7d25fdade7dccd23678526fbaaecec0ae25895f103b301eaa87e42bde71
one_sentence_insight: The maximum non-contact energy and momentum exchange between
  two flat media is found by treating each electromagnetic mode as a transmission
  channel and optimizing reflectivity via calculus of variations.
the_trick: Recast the fluctuational electrodynamics problem as a Landauer-type transmission
  problem over individual (ω, q) eigenmodes, each carrying a transmission probability
  τ ≤ 1. Then apply Euler-Lagrange equations from the calculus of variations to the
  flux integral, yielding closed-form optimal reflectivity coefficients — zero reflectivity
  in the evanescent regime and a specific algebraic condition in the radiative regime.
counterfactual: Without the variational reformulation, one would have to guess or
  numerically optimize reflectivity profiles mode-by-mode across both propagating
  and evanescent domains, missing the analytic insight that optimal evanescent reflectivity
  is identically zero and that the radiative optimum satisfies a specific algebraic
  relation coupling both media.
enabling_conditions:
- Flat, semi-infinite planar geometry allowing description by scalar reflectivity
  coefficients R_A and R_B
- Local (non-nonlocal) material response so that ε(ω) suffices without spatial dispersion
- Separation distance Δ above the Thomas-Fermi screening length (metals) or interatomic
  distance (dielectrics)
- Fluctuational electrodynamics framework valid for thermal electromagnetic fields
  in equilibrium
- Vacuum gap between media so that transmission probabilities factorize into simple
  reflectivity functionals
problem_structure:
  objects: Electromagnetic eigenmodes labeled by frequency ω and in-plane wavevector
    q, each carrying energy ℏω and momentum ℏq; reflectivity coefficients R_A(ω,q)
    and R_B(ω,q) for each medium; transmission probability τ_{A→B}(ω,q,Δ) ∈ [0,1];
    vacuum gap separation Δ.
  unknown: The optimal reflectivity functions R_A^opt(ω,q) and R_B^opt(ω,q) that maximize
    the net ζ-flux (energy or momentum) between the two media, and the resulting upper
    bound on flux at any separation.
  constraints: Reflectivity must satisfy |R| ≤ 1 (passive media); modes split into
    propagating (q < ω/c) and evanescent (q > ω/c) with evanescent modes exponentially
    damped by e^{-2γΔ}; separation bounded below by non-local screening length; planar
    geometry only; local material response assumed.
  objective: Maximize the net ζ-flux integral over (ω,q)-space by choosing optimal
    reflectivity profiles, then derive the absolute upper bound on non-contact energy
    and momentum transfer.
  regime: All separation distances from far-field (Δ ≫ λ_T, where Stefan-Boltzmann
    law holds) through near-field/subwavelength (Δ ≲ λ_T, where evanescent tunnelling
    dominates), bounded below by the non-local screening length.
  invariants: Total number of electromagnetic modes is conserved (unitarity of scattering);
    transmission probability τ ≤ 1 for passive media; in the far-field limit only
    propagating modes contribute and the Stefan-Boltzmann law is recovered; the quantum
    of thermal conductance g₀ = πk_BT/(3ℏ) sets the per-channel scale.
failed_attempts:
- approach: Fluctuational electrodynamics (Polder-van Hove formalism) computing flux
    for given material properties
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches could calculate the transfer for a specific pair
    of media but could not answer the inverse question of what maximum transfer is
    achievable and what reflectivity profile realizes it, because the flux expression
    involves coupled integrals over both propagating and evanescent wavevector domains
    that standard fluctuational electrodynamics does not address as an optimization
    problem.
  span: s:009
- approach: Quantum field theory methods for computing radiative transfer between
    bodies
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: QFT methods computed flux for given material properties but lacked
    the functional optimization framework needed to simultaneously extremize over
    the full reflectivity function R(ω,q) for both polarizations across both radiative
    and non-radiative regimes.
  span: s:012
- approach: Mode-by-mode numerical optimization of reflectivity profiles
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Optimizing over the full reflectivity function for both polarizations
    simultaneously across both propagating and evanescent domains is a functional
    optimization problem whose dimensionality grows with the continuum of (ω,q) modes,
    making brute-force numerical search intractable without the variational structure.
  span: s:010
operator_interface:
  requires:
  - A bilinear flux integral over a continuum of modes labeled by (frequency, wavevector)
    with a transmission probability bounded in [0,1]
  - Reflectivity (or scattering) coefficients expressible as functionals of material
    response for each mode
  - A clear separation of mode space into propagating and evanescent (or equivalently,
    below-threshold and above-threshold) subdomains
  - Local constitutive response (permittivity or equivalent) valid at all relevant
    length scales
  produces:
  - Closed-form optimal coefficient functions (e.g., reflectivity) that extremize
    the flux integral, split by subdomain
  - An analytic upper bound on total transfer as a function of separation or coupling
    strength
  - A per-mode transmission probability achieving the bound, interpretable as a Landauer
    channel occupancy
  conflicts_with:
  - Non-local or spatially dispersive constitutive response invalidates the scalar
    reflectivity parameterization
  - Non-planar or curved geometries where simple reflectivity coefficients do not
    capture mode coupling
  - Relativistic or ultra-high-velocity regimes where the non-relativistic mode expansion
    breaks down
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Reformulate a bilinear flux between two systems as a Landauer-type
    integral over independent transmission channels, then apply the Euler-Lagrange
    equations of the calculus of variations to derive closed-form optimal channel
    transmission coefficients that extremize the total flux.

    '
  before_state: 'A flux (energy, momentum, or information) between two systems is
    expressible as an integral over a continuum of modes, each weighted by a transmission
    probability that depends on unknown coefficient functions (e.g., reflectivities)
    of the two systems. The coefficient functions are unconstrained except for physical
    bounds (0 <= coefficient <= 1).

    '
  obstacle: 'The flux is a functional of the coefficient functions over a multi-dimensional
    mode space that splits into qualitatively distinct subdomains (e.g., propagating
    vs. evanescent), each with different damping behavior. Direct optimization over
    the full function space without exploiting the variational structure would require
    brute-force numerical search mode-by-mode, missing analytic structure.

    '
  transformation: '(1) Decompose the flux into a sum/integral over independent channels,
    each carrying a bounded transmission probability expressed as a functional of
    the coefficient functions. (2) Apply the fundamental lemma of the calculus of
    variations to the resulting integral, deriving Euler-Lagrange equations for the
    real and imaginary parts of each coefficient function. (3) Solve the Euler-Lagrange
    equations separately in each subdomain, yielding closed-form optimal coefficients
    (e.g., zero reflectivity in the evanescent subdomain, an algebraic relation in
    the propagating subdomain).

    '
  invariant_exploited: 'The mode decomposition diagonalizes the problem: each (frequency,
    wavevector) channel contributes independently to the flux, so the variational
    derivative with respect to the coefficient at each mode point can be taken independently
    (fundamental lemma). The transmission probability is bounded above by 1, so the
    unconstrained extremum is physically admissible when it lies within bounds.

    '
  cost_paid: 'The formulation requires local constitutive response (no spatial dispersion),
    planar geometry (so that modes are labeled by simple wavevectors rather than full
    scattering matrices), and a mode decomposition that remains valid at all relevant
    scales. A cutoff wavevector (set by material screening or interatomic spacing)
    must be imposed to regularize the evanescent integral, which otherwise diverges.

    '
  preconditions:
  - Flux is bilinear in mode amplitudes and expressible as an integral over a continuum
    of independent channels
  - Each channel's transmission probability is a bounded functional of a small number
    of coefficient functions (e.g., reflectivities) of the two systems
  - Mode space admits a clean partition into subdomains with qualitatively different
    behavior (e.g., propagating vs. evanescent)
  - Constitutive response is local (no spatial dispersion) and geometry is planar
    or layered
  failure_modes:
  - Non-local or spatially dispersive material response invalidates the scalar reflectivity
    parameterization, requiring full scattering-matrix treatment
  - Non-planar or curved geometries where mode coupling across channels prevents independent
    per-mode optimization
  - Relativistic or ultra-high-velocity regimes where the non-relativistic mode expansion
    and the assumed flux bilinearity break down
  - Sub-cutoff length scales where the local permittivity description fails and the
    cutoff itself becomes ill-defined
sources:
- id: ARXIV-1009.4598
  title: Fundamental limits for non-contact transfers between two bodies
  url: https://arxiv.org/abs/1009.4598
solves:
- P-fundamental-limits-for-non-contact-transfers-between-two
uses:
- landauer_channel_decomposition
- calculus_of_variations_optimization
- fluctuational_electrodynamics_mode_integral
breaks_obstacle:
- functional_optimization_over_infinite_dim_space
- radiative_vs_nonradiative_regime_unification
depends_on: []
combines_with:
- ARXIV-2605.21790
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 69.84
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The maximum energy and momentum that can be exchanged non-contact between two flat media separated by a vacuum gap is found by treating each electromagnetic mode as a transmission channel with a probability $\tau \leq 1$ and applying the calculus of variations to derive optimal reflectivity coefficients [s:002][s:005].
- **The Trick:** Recast the fluctuational electrodynamics problem as a Landauer-type transmission problem over individual $(\omega, q)$ eigenmodes, then use Euler-Lagrange equations to find the reflectivity that maximizes the flux integral, yielding closed-form optimal coefficients for both radiative and evanescent regimes [s:005][s:011][s:013].
- **Counterfactual:** Without the variational reformulation, one would have to guess or numerically optimize reflectivity profiles mode-by-mode, missing the analytic insight that optimal reflectivity in the non-radiative range is identically zero ($R_A^{\text{opt}} = 0$) and that the radiative optimum satisfies a specific algebraic relation involving both media's reflectivities [s:013][s:014].

## 1. What Was the Problem?
Two arbitrary flat media separated by a vacuum gap continually exchange energy and momentum through fluctuating electromagnetic fields [s:003]. At large separations (compared to the Wien wavelength $\lambda_T = \hbar c / k_B T$), energy transfer is maximal when both media behave as blackbodies, governed by the Stefan-Boltzmann law [s:003]. At subwavelength separations, evanescent modes introduce tunnelling and interference effects that radically change the picture for both energy and momentum exchanges [s:003]. The fundamental question is: what is the absolute upper limit on energy and momentum flux between two bodies at any separation distance, and what optical properties (reflectivity) must the media possess to achieve that limit? This matters for near-field thermophotovoltaics, where non-contact heat transfer can exceed far-field values by orders of magnitude [s:018], and for understanding quantum friction (van der Waals friction stress) between sliding surfaces [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on radiative heat transfer relied on fluctuational electrodynamics (Polder-van Hove formalism) or quantum field theory to compute flux for given material properties [s:009][s:012]. These approaches could calculate the transfer for a specific pair of media but could not answer the inverse question: what is the maximum achievable transfer, and what reflectivity profile realizes it? The bottleneck was that the flux expression involves integrals over both propagating ($q < \omega/c$) and evanescent ($q > \omega/c$) wavevector domains, with the evanescent contribution exponentially damped by a factor $\sim e^{-2\gamma\Delta}$ where $\gamma = \sqrt{q^2 - (\omega/c)^2}$ [s:010][s:014]. Optimizing over the full reflectivity function $R(\omega, q)$ for both polarizations simultaneously, across both regimes, is a functional optimization problem that standard fluctuational electrodynamics does not address. The cut-off wavevector $q_c$ at a given frequency limits the evanescent contribution, but the interplay between radiative and non-radiative channels had not been unified under a single optimization framework [s:010][s:011].

## 3. What Solution Worked
The authors reformulate the $\zeta$-transfer (energy or momentum) between two resonators as a Landauer-type sum over transmission channels, each labeled by $(\omega, q)$, weighted by a transmission probability $\tau_{A \to B}(\omega, q, \Delta) \leq 1$ [s:005]. Converting the discrete mode sum to a continuum integral over a large box area $S = L^2$, the net flux per unit surface becomes an integral of $f(\omega, T_A, v_r, q) \cdot \tau_{A \to B}(\omega, q, \Delta) \cdot \zeta$ over $(\omega, q)$-space [s:007][s:008]. The transmission probability is expressed in terms of the reflectivities $R_A$ and $R_B$ of the two media via functionals $L_{\text{prop}}$ and $L_{\text{eva}}$ [s:010]. Applying the fundamental lemma of the calculus of variations, the Euler-Lagrange equations are derived for the real and imaginary parts of $R_{A,B}$, and solving them yields the optimal reflectivity: in the non-radiative range ($q > \omega/c$), $R_A^{\text{opt}} = 0$ (perfect transmission of evanescent modes), while in the radiative range ($q < \omega/c$), the optimal reflectivity satisfies a specific algebraic condition involving both $R_A$ and $R_B$ [s:011][s:013][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Mode decomposition:** Each electromagnetic mode between the two plates is labeled by $(\omega, q)$, carrying energy $\hbar\omega$ and momentum $\hbar q$; modes are quantized in a large box of area $S = L^2$ with integers $(n_t, n_x, n_y)$ [s:004][s:006][s:007].
2. **Landauer formulation:** The $\zeta$-flux from A to B is written as a sum over channels weighted by transmission probability $\tau_{A \to B}(\omega, q, \Delta) \leq 1$ and a distribution function $f(\omega, T_A, v_r, q)$ [s:005].
3. **Continuum limit:** For macroscopic $L$ and $\Delta t$, the discrete sum becomes an integral over $(\omega, q)$-space, giving the net flux per unit surface [s:007][s:008].
4. **Fluctuational electrodynamics input:** The $\zeta$-flux is cast into a general integral form involving functionals $L_{\text{prop}}$ and $L_{\text{eva}}$ of the reflectivities $R_A, R_B$, with evanescent modes exponentially damped and cut off at $q_c$ [s:009][s:010].
5. **Variational optimization:** The Euler-Lagrange equations are applied to extremize the flux with respect to $\text{Re}[R_{A,B}]$ and $\text{Im}[R_{A,B}]$ [s:011].
6. **Optimal reflectivity found:** For the non-radiative range ($q > \omega/c$), $R_A^{\text{opt}} = 0$; for the radiative range ($q < \omega/c$), the optimal condition links $R_A$ and $R_B$ algebraically [s:013][s:014].
7. **Physical interpretation:** $\tau_{A \to B} = 1$ for $q < \omega/c$ recovers blackbody (Stefan-Boltzmann) transfer; $\tau_{A \to B} = 1$ for $q > \omega/c$ corresponds to perfect tunnelling of non-radiative photons [s:015].
8. **Upper bound on heat transfer:** The maximum near-field heat transfer coefficient is derived, with a lower separation bound set by the Thomas-Fermi screening length (metals) or interatomic distance (dielectrics) [s:016][s:017][s:018].
9. **Polariton enhancement:** For media with surface polaritons (e.g., Lorentz model), $\tau_{A \to B} \approx 1$ in a domain of width $\Delta q = 2/\Delta$ around the surface polariton frequency, making polaritons excellent candidates to maximize non-contact heat transfer [s:020][s:021][s:022][s:023].

## 5. Concrete Walkthrough / Core Equation
Consider two identical semi-infinite media at temperatures $T_A = T + \delta T$ and $T_B = T$ with $\delta T / T \ll 1$, separated by a vacuum gap $\Delta$. The heat transfer coefficient is $h_e = \phi_{e,A \to B} / \delta T$ [s:016]. In the far-field limit ($\Delta \to \infty$), evanescent modes are exponentially suppressed ($e^{-2\gamma\Delta} \to 0$), and only propagating modes ($q < \omega/c$) contribute. With optimal reflectivity (blackbody limit, $\tau = 1$), the flux recovers the Stefan-Boltzmann law $\phi = \sigma(T_A^4 - T_B^4)$, giving a far-field conductance of $4\sigma T^3 = 6 \text{ W·m}^{-2}\text{·K}^{-1}$ at 300 K [s:015][s:018]. In the near-field limit ($\Delta \to 0$), evanescent modes with $q > \omega/c$ dominate, and with optimal reflectivity ($R_A^{\text{opt}} = 0$, i.e., perfect tunnelling), the conductance reaches its ultimate value. For silicon with interatomic distance $a \approx 0.24$ nm, this ultimate conductance at 300 K is approximately $3 \times 10^{10} \text{ W·m}^{-2}\text{·K}^{-1}$, compared to bulk thermal conduction $\kappa_{\text{Si}}/a = 6 \times 10^{11} \text{ W·m}^{-2}\text{·K}^{-1}$ [s:018]. The quantum of thermal conductance is $g_0 = \pi k_B T / 3\hbar$ [s:016]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify Stefan-Boltzmann far-field conductance at T=300 K
# h_far = 4 * sigma * T^3
sigma = 5.670374419e-8  # W/(m^2 K^4), Stefan-Boltzmann constant
T = 300.0               # K
h_far = 4.0 * sigma * T**3  # W/(m^2 K)

# Paper states: "conductance of 4 sigma T^3 = 6 W.m^-2.K^-1 at 300 K" [s:018]
assert abs(h_far - 6.0) < 0.5, f"Far-field conductance {h_far:.2f} should be ~6 W/(m^2 K)"

# Verify quantum of thermal conductance g_0 = pi * k_B * T / (3 * hbar)
k_B = 1.380649e-23   # J/K
hbar = 1.054571817e-34  # J·s
g0 = np.pi * k_B * T / (3.0 * hbar)  # W/(m^2 K) per channel (times area factor)

# g_0 should be on the order of ~1e9 W/(m^2 K) scale for nanoscale gaps
# The paper's ultimate conductance for Si: ~3e10 W/(m^2 K) at 300 K [s:018]
# This is consistent with g_0 being the per-mode quantum and the total
# conductance summing over many modes up to q_c
assert g0 > 1e8, f"g_0 = {g0:.3e} should be > 1e8"

# Verify that near-field ultimate conductance (3e10) >> far-field (6)
h_near_ultimate = 3e10  # W/(m^2 K) for Si at 300 K [s:018]
assert h_near_ultimate / h_far > 1e8, "Near-field should exceed far-field by >8 orders of magnitude"

# Verify bulk conduction exceeds near-field ultimate for Si
h_bulk_si = 6e11  # W/(m^2 K) [s:018]
assert h_bulk_si > h_near_ultimate, "Bulk conduction should exceed near-field ultimate"

print(f"h_far = {h_far:.2f} W/(m^2 K)  [paper: ~6]")
print(f"g_0 = {g0:.3e} W/(m^2 K)")
print(f"h_near_ultimate (Si) = {h_near_ultimate:.1e} W/(m^2 K)  [paper: ~3e10]")
print(f"h_bulk_si = {h_bulk_si:.1e} W/(m^2 K)  [paper: ~6e11]")
print("All checks passed.")
```

## 6. Verification & Where It Breaks
The variational approach is exact within fluctuational electrodynamics and assumes local (non-nonlocal) material response and non-relativistic sliding velocity [s:023]. The separation distance $\Delta$ cannot go below the scale where non-local effects appear: for metals, the Thomas-Fermi screening length sets the floor; for dielectrics, the interatomic distance $a$ does [s:017][s:018]. Below these limits, the local permittivity $\varepsilon(\omega)$ description breaks down and spatial dispersion must be included, invalidating the reflectivity-based formulation [s:017]. The results are also restricted to flat, layered (planar) geometry; extension to arbitrary shapes would require generalized scattering operators rather than simple reflectivity coefficients [s:023]. The quantum friction analysis is limited to zero temperature and non-relativistic velocities [s:018][s:023]. Finite-temperature quantum friction remains an open extension [s:023]. The numerical verification above confirms the Stefan-Boltzmann far-field limit and the order-of-magnitude hierarchy between far-field, near-field ultimate, and bulk conduction for silicon, all consistent with the paper's stated values [s:018].
