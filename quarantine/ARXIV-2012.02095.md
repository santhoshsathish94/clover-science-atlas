---
schema_version: '2.1'
id: ARXIV-2012.02095
kind: solved_problem
title: The pre-exponential voltage-exponent as a sensitive test parameter for field emission theories
year: 2020
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 4f7866e022f55895bb1fac226c0985e980323c7a41566bae2a11b9a9fa26f38d
one_sentence_insight: The pre-exponential voltage-exponent k in the empirical field-emission equation
  is a sensitive diagnostic parameter that discriminates between competing emission theories.
the_trick: Instead of fitting only the slope B of a Fowler-Nordheim plot (which implicitly assumes k=0),
  one systematically varies k over a continuous range in a "power-k" plot of ln(I_m/V_m^k) versus 1/V_m
  and identifies the value of k that minimises the least-square residual, or equivalently extracts k from
  the slope of a local-gradient plot. The method was validated against controlled simulations where the
  true k was analytically known, confirming accuracy to at least three decimal places for noise-free data.
counterfactual: Without this method, all current-voltage data would be analysed assuming k=0 or k=2, masking
  10–20% corrections from barrier-form factors and making it impossible to distinguish between emission
  theories that predict different k-values. The contributions of pre-exponential voltage-dependent terms
  would remain experimentally inaccessible.
enabling_conditions:
- Noise-free or low-noise simulated current-voltage data generated from known theoretical equations with
  analytically predictable k-values
- Continuous (non-integer) scanning of k over a fine grid (e.g., -5 to +5 in steps of 0.001) rather than
  restricting to integers only
- Availability of controlled emitter geometries (planar or hemisphere-on-cylindrical-post) where the local
  field enhancement factor can be computed independently via COMSOL finite-element methods
- Known work function and voltage-conversion length to generate reference simulated data for validation
problem_structure:
  objects: Current-voltage characteristic (IVC) curves I_m(V_m) from field electron emission, empirical
    FE equation I_m = C V_m^k exp(-B/V_m), local emission current density (LECD) formulae with barrier-form
    correction factors v_F, t_F, and temperature corrections λ_T, power-k coordinate transformations,
    local-gradient functions g_F1 and g_F2, and emitter geometries (planar, hemisphere-on-cylindrical-post).
  unknown: The pre-exponential voltage-exponent k (either k_p for planar or k_t for point-form emitters),
    which encodes the combined effect of all pre-exponential voltage-dependent factors in the emission
    theory.
  constraints: k must be extracted from IVC data that may contain noise; numerical differentiation amplifies
    noise; the planar transmission approximation breaks down for apex radii below ~10–20 nm; ideal FE
    conditions assumed (constant work function, no series resistance, no space-charge effects).
  objective: Identify the value of k that minimises the residual R(k) in the power-k least-residual fit,
    or equivalently the slope of the local-gradient plot, so that k can serve as a discriminating test
    parameter between competing field-emission theories.
  regime: Moderate-to-high applied voltage regime where field emission dominates; voltages large enough
    that b·φ^(3/2)/F_L avoids exponential underflow; planar or quasi-planar emitter geometries with well-defined
    local field enhancement factors.
  invariants: The slope parameter B in the empirical FE equation is invariant under changes in k; for
    the elementary FE equation (v_F = t_F = 1, λ_T = 1), k_p = 2 is an exact invariant; the work function
    φ and voltage-conversion length ζ_a are fixed physical constants for a given emitter material and
    geometry.
failed_attempts:
- approach: Abbott-Henderson least-residual method restricted to integer values of k
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The AH method considered only integral values of k, yet theory shows that non-integral
    k-values are needed (e.g., k_p ≈ 1.236 for a planar emitter with finite-temperature corrections),
    so the true minimum of the residual function was systematically missed.
  span: s:020
- approach: Forbes local-gradient method applied to Dyke and Trolan tungsten IVC data
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The LG method relies on numerical differentiation of IVC data, which amplifies noise;
    when applied to the high-quality Dyke and Trolan tungsten data, noise in the original data or its
    numerical differentiation caused the method to fail entirely.
  span: s:024
- approach: Zubair-Ang extrapolation method for extracting k
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The Zubair-Ang method requires extrapolation to an axis well away from the data range,
    introducing a lever effect that produces significant uncertainty in the extracted value of k.
  span: s:026
operator_interface:
  requires:
  - Monotone current-voltage data generated from a known parametric family with a tunable exponent parameter
  - Ability to generate or simulate noise-free reference data with analytically known parameter values
    for validation
  - A continuous parameter scan range that encompasses both integer and non-integer candidate values
  produces:
  - A real-valued exponent parameter extracted to at least three decimal places from noise-free data
  - A residual-vs-parameter curve whose minimum identifies the best-fit exponent and whose curvature indicates
    extraction precision
  conflicts_with:
  - Noisy experimental data where numerical differentiation amplifies errors and corrupts local-gradient
    extraction
  - Systems with non-constant work function, series resistance, or space-charge effects that violate the
    single-exponential-plus-power-law form
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'A parametric exponent in a power-exponential model is extracted by scanning a continuous
    grid of candidate exponent values, reparameterizing the data into power-corrected coordinates for
    each candidate, fitting a linear model, and selecting the exponent that minimizes the residual sum
    of squares.

    '
  before_state: 'A dataset of paired input-output observations believed to follow a power-exponential
    relationship with an unknown real-valued exponent, where prior methods either assumed a fixed exponent
    or searched only over a discrete (integer) subset of candidates.

    '
  obstacle: 'The true exponent is non-integer and its value discriminates between competing generative
    theories; prior extraction methods either restrict the search to integers (missing the true value),
    rely on numerical differentiation of noisy data (amplifying errors), or require extrapolation far
    from the data domain (introducing lever-arm uncertainty).

    '
  transformation: 'For each candidate exponent k on a fine continuous grid, transform the output variable
    by dividing by the input raised to the k-th power, fit a straight line in reciprocal-input coordinates
    via ordinary least squares, compute the residual sum of squares R(k), and identify the global minimum
    of R(k) as the extracted exponent.

    '
  invariant_exploited: 'When the correct exponent is used, the reparameterized data collapses onto an
    exactly linear relationship in reciprocal-input coordinates; any deviation from the correct exponent
    introduces systematic curvature, making the residual a strictly convex function of the exponent near
    its minimum.

    '
  cost_paid: 'A dense grid scan over the exponent parameter (O(N_k × N_data) for N_k grid points and N_data
    observations), plus sensitivity to data noise that corrupts the residual minimum; for noisy data the
    local-gradient variant requires numerical differentiation which amplifies high-frequency errors.

    '
  preconditions:
  - The data-generating process must conform to a power-exponential functional form with a single dominant
    exponent parameter
  - The voltage (or input) range must be wide enough that the exponential term spans sufficient dynamic
    range to resolve the exponent
  - The data must be noise-free or have controlled noise levels for the residual minimum to be meaningful
    at sub-integer precision
  failure_modes:
  - Noisy data causes the residual curve to flatten or develop spurious minima, degrading extraction precision
    below the integer level
  - If the true generative model deviates from the assumed power-exponential form (e.g., multiple competing
    exponents or additional voltage-dependent terms), the extracted exponent becomes model-dependent and
    non-unique
  - The local-gradient variant fails when numerical differentiation of discrete data amplifies noise,
    producing systematically biased exponent estimates
sources:
- id: ARXIV-2012.02095
  title: The pre-exponential voltage-exponent as a sensitive test parameter for field emission theories
  url: https://arxiv.org/abs/2012.02095
solves:
- P-the-pre-exponential-voltage-exponent-as-a-sensitive-test
uses:
- power_k_coordinate_reparameterization
- least_residual_parameter_scan
- local_gradient_differentiation
breaks_obstacle:
- integer_only_parameter_search
- numerical_differentiation_noise_amplification
- lever_arm_extrapolation_uncertainty
depends_on: []
combines_with:
- ARXIV-2006.07641
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 58.3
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
- **One-Sentence Insight:** The pre-exponential voltage-exponent *k* in the empirical field-emission equation $I_m = C V_m^k \exp[-B/V_m]$ is a sensitive diagnostic parameter whose value depends on the specific emission theory used, enabling discrimination between competing theories by comparing theoretically predicted and experimentally extracted *k*-values [s:003].
- **The Trick:** Rather than fitting only the slope $B$ of a Fowler-Nordheim plot (which assumes $k=0$), one systematically varies $k$ in a "power-$k$" plot $\ln\{I_m/V_m^k\}$ vs $1/V_m$ and identifies the value of $k$ that minimises the residual, or equivalently extracts $k$ from the slope of a local-gradient plot of $g_{F1}$ or $g_{F2}$ against $V_m$ [s:022][s:023].
- **Counterfactual:** Without this method, all current-voltage data would be analysed assuming $k=0$ (the original Lauritsen convention) or $k=2$ (the original Fowler-Nordheim prediction), masking the $\sim$10–20% corrections from barrier-form factors $t_F^{-2}$, $\lambda_T$, and the $-\eta/6$ voltage-dependent term, and making it impossible to distinguish between emission theories that predict different $k$-values [s:020][s:021][s:035].

## 1. What Was the Problem?
Field electron emission (FE) current $I_m$ is empirically described by $I_m = C V_m^k \exp[-B/V_m]$, where $B$ is a constant and $C$ and $k$ are constants or vary weakly with $V_m$ [s:003]. For decades, experimentalists plotted $\ln\{I_m\}$ vs $1/V_m$ (equivalent to assuming $k=0$) or used $k=2$ from the original Fowler-Nordheim theory, without systematically testing which $k$ best fits the data [s:020]. The problem was that different FE theories—differing in their treatment of barrier-form correction factors $v_F$, $t_F$, and temperature corrections $\lambda_T$—predict different values of $k$, yet no reliable, sensitive experimental method existed to extract $k$ from real or simulated current-voltage characteristics (IVCs) [s:003][s:021]. Without a robust extraction procedure, $k$ could not serve as a discriminating test parameter between alternative emission theories, and the contributions of pre-exponential voltage-dependent terms (such as $-\eta/6 \approx -0.7644$ for $\phi = 4.600$ eV) remained experimentally inaccessible [s:021][s:035].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three prior methods for extracting $k$ existed but each had critical limitations. First, the Abbott-Henderson (AH) least-residual method considered only integral values of $k$, yet theory shows non-integral $k$-values are needed (e.g., $k_p \approx 1.236$ for a planar emitter with finite-temperature corrections) [s:020][s:021][s:022]. Second, the Forbes local-gradient method, which uses $g_{F1} \equiv -d\ln\{I_m\}/d\{1/V_m\} = kV_m + B$, failed when applied to the high-quality Dyke and Trolan tungsten IVC data, apparently due to noise in the original data or its numerical differentiation [s:024]. Third, the Zubair-Ang method requires extrapolation to an axis well away from the data, introducing a lever effect that produces significant uncertainty in the extracted value [s:026]. The fundamental bottleneck was that numerical differentiation of noisy experimental IVC data amplified errors, making $k$-extraction unreliable, and no one had validated these methods against controlled simulations where the true $k$ was known [s:024][s:027].

## 3. What Solution Worked
The authors validated two extraction methods—least-residual (LR) and local-gradient (LG)—against controlled simulations where the input current-voltage data were generated from known theoretical equations with analytically predictable $k$-values [s:027][s:030]. For planar emitters, the LR method was modernised to scan over a continuous range of $k$ (e.g., $-5 \le k \le +5$) rather than only integers, fitting a straight line to each power-$k$ plot and identifying the $k$ that minimises the sum of least-square deviations $R(k)$ [s:030][s:031]. For point-form emitters, the hemisphere-on-cylindrical-post (HCP) model was used with COMSOL finite-element calculations of the local field enhancement factor $\gamma_{PL}$ across 1000 surface segments, and the total current was obtained by integrating the local emission current density over the emitter surface [s:037][s:039]. The LR method was shown to extract $k$-values accurate to at least three decimal places for noise-free simulated data, while the LG method gave systematically higher values by about 4% [s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the empirical FE equation** $I_m = C V_m^k \exp[-B/V_m]$ and rewrite it in power-$k$ coordinates as $\ln\{I_m/V_m^k\} = \ln\{C\} - B/V_m$, so that for the correct $k$, the plot is a straight line [s:017].
2. **Generate simulated IVC data** from a chosen local emission current density (LECD) formula—for example, the Murphy-Good equation with specific approximations for $v_F$, $t_F$, and $\lambda_T$—using a known geometry (planar or HCP) and known work function $\phi = 4.600$ eV [s:029][s:033].
3. **Apply the least-residual method:** for each trial $k$ in a fine grid, construct the power-$k$ plot, fit a straight line by least squares, compute the residual $R(k)$, and identify the minimum of the parabolic-like $R(k)$ curve [s:030][s:031].
4. **Apply the local-gradient method:** compute $g_{F1} = -d\ln\{I_m\}/d\{1/V_m\}$ or $g_{F2} = (V_m^2/I_m)\,dI_m/dV_m$ and plot against $V_m$; the slope gives $k$ directly [s:022][s:023].
5. **Validate against known $k$-values:** for the elementary FE equation (where $v_F = t_F = 1$), the expected $k_p = 2$ is recovered exactly; for the full Murphy-Good equation with high-precision $v_F$ and $t_F$, the extracted $k_p$ shifts to lower values reflecting the $-\eta/6$ and $t_F^{-2}$ corrections [s:033][s:035].
6. **Extend to point-form emitters** by computing $\gamma_{PL}$ via COMSOL for HCP models (SWCNT: $r_c = 1$ nm, $h = 2.5$ µm; MWCNT: $r_c = 4$ nm, $h = 5$ µm), integrating LECD over 1000 surface segments, and extracting $k_t$ from the total IVC [s:037][s:039][s:041].

## 5. Concrete Walkthrough / Core Equation
Consider a toy planar emitter where the LECD follows the simplified form $J = a\phi^{-1} F_L^2 \exp[-b\phi^{3/2}/F_L]$ (elementary equation, $v_F = t_F = 1$, $\lambda_T = 1$) [s:033]. With $F_L = V_m/\zeta_a$ and $\zeta_a = 200$ nm, we generate $J(V_m)$ data, then test whether the LR method recovers $k_p = 2$ [d:toy_check]. The key relation is that $\ln\{J/V_m^k\}$ vs $1/V_m$ should be linear only when $k = 2$, because $J \propto V_m^2 \exp[-B/V_m]$ in this elementary case [s:020][s:033].

```python
# [d:toy_check]
import numpy as np

# --- Toy planar emitter: elementary FE equation J ∝ V² exp(-B/V) ---
# Constants (tungsten-like)
phi = 4.600            # eV, work function
a_FN = 1.541434e-6     # A/(eV·V²), FN constant a
b_FN = 2.942268e9      # (eV^{3/2}·nm), FN constant b
zeta_a = 200.0         # nm, voltage conversion length

# Voltage grid — must be large enough that b*phi^1.5/FL < ~700 to avoid underflow
Vm = np.linspace(5000.0, 15000.0, 1000)
assert np.all(Vm > 0), "All voltages must be positive"

# Local field and current density (elementary: v_F = t_F = 1, λ_T = 1)
FL = Vm / zeta_a
J = a_FN * phi**(-1) * FL**2 * np.exp(-b_FN * phi**1.5 / FL)
assert np.all(J > 0), "All current densities must be positive"

# Least-residual method: scan k, find minimum residual
k_range = np.arange(-1.0, 5.0, 0.001)
residuals = np.empty(len(k_range))

for i, k in enumerate(k_range):
    y = np.log(J / Vm**k)       # power-k coordinates
    x = 1.0 / Vm
    coeffs = np.polyfit(x, y, 1)
    y_fit = np.polyval(coeffs, x)
    residuals[i] = np.sum((y - y_fit)**2)

k_extracted = k_range[np.argmin(residuals)]

# Verify: elementary equation has k_p = 2 exactly
assert abs(k_extracted - 2.0) < 0.01, f"Expected k≈2, got {k_extracted}"
print(f"Extracted k = {k_extracted:.4f} (expected 2.0000)")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The LR method was validated on noise-free simulated data for both planar and HCP emitter geometries. For planar emitters, it recovered $k_p = 2$ exactly for the elementary equation and extracted values accurate to at least three decimal places for more complex LECD formulae [s:035][s:036]. The LG method gave systematically higher values by about 4%, attributed to slight curvature in the local-gradient plots [s:036]. For HCP models, the extracted $k_t$ values depended strongly on emitter shape and LECD formula: for SWCNT with high-precision formulae, $k = 1.611$; for MWCNT, $k = 1.625$; but with Elinson-Shrednik approximations, $k = 2.451$ (SWCNT) and $k = 2.464$ (MWCNT) [s:041]. The method breaks down with noisy experimental data—the original attempt to apply the LG method to Dyke and Trolan tungsten data failed due to noise amplification in numerical differentiation [s:024]. The planar transmission approximation itself becomes inaccurate for apex radii below about 10–20 nm (possibly up to 100 nm or even 1 µm by recent estimates), limiting applicability to very sharp emitters [s:013]. Additionally, the method assumes ideal FE systems with constant work function, no series resistance, and no space-charge effects [s:010][s:011].
