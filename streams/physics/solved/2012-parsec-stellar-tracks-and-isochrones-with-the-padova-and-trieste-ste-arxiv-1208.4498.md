---
schema_version: '2.1'
id: ARXIV-1208.4498
kind: solved_problem
title: 'parsec: stellar tracks and isochrones with the PAdova and TRieste Stellar
  Evolution Code'
year: 2012
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f7efc9677fafd8f7a73943e3a91ee5e74a96c091ed1acfde26a8d46f9b91b768
one_sentence_insight: PARSEC computes self-consistent stellar evolutionary tracks
  for arbitrary chemical compositions by coupling high-temperature OPAL opacities
  to low-temperature ÆSOPUS molecular opacities and implementing metallicity-dependent
  convective core overshoot.
the_trick: The code builds two families of pre-tabulated opacity and equation-of-state
  grids ("H-rich" and "H-free") spanning 3.2 ≤ log(T/K) ≤ 8.7 and −8 ≤ log(R) ≤ 1,
  then interpolates in 4–5 dimensions with pre-computed logarithmic derivatives to
  ensure smooth convergence without calling expensive external codes on-the-fly. For
  overshoot, it replaces fixed mass thresholds with a metallicity-dependent linear
  transition between M_O1 and M_O2 = M_O1 + 0.3 M☉, where M_O1 is determined by running
  preliminary tracks to find the minimum mass maintaining a persistent convective
  core.
counterfactual: Without the variable overshoot transition, stars in the 1.0–1.5 M☉
  range develop convective cores that grow too large, producing turn-off morphologies
  not observed in colour-magnitude diagrams and contradicting helioseismology constraints
  on the solar convective core. Without the coupled OPAL/ÆSOPUS opacity tables, tracks
  cannot be computed for non-solar abundance patterns such as α-enhanced or α-depleted
  mixtures.
enabling_conditions:
- OPAL high-temperature opacities (log T ≥ 4.2) and ÆSOPUS low-temperature molecular
  opacities (log T ≤ 4.1) with a smooth transition interval where logarithmic differences
  are below 0.05 dex
- Pre-tabulated opacity and equation-of-state grids with fine spacing (Δ log T = 0.01)
  and pre-computed logarithmic derivatives for stable interpolation
- Caffau et al. (2011) updated solar abundances yielding Z☉ = 0.01524, replacing older
  determinations
- Nuclear network solving 26 chemical species via 42 reaction rates from JINA reaclib
  with semi-implicit extrapolation
- FreeEOS equation-of-state code pre-tabulated for 19 heavy elements in both H-rich
  and H-free families
problem_structure:
  objects: Stellar models parameterized by initial mass M, chemical composition (X,
    Y, Z, individual element abundances), and internal structure variables (temperature
    T, density R, luminosity L, chemical profiles). Opacity tables κ(T, R, X, Z, R_C)
    and equation-of-state tables are multi-dimensional interpolation grids.
  unknown: The full evolutionary track—time series of luminosity, effective temperature,
    surface composition, internal structure profiles, and phase lifetimes—for a star
    of given initial mass and arbitrary chemical mixture, from pre-main-sequence through
    thermally-pulsing AGB or carbon ignition.
  constraints: Opacities must be chemically consistent for any abundance pattern (not
    just solar). The transition between high-T OPAL and low-T ÆSOPUS opacities must
    be smooth (logarithmic differences < 0.05 dex). Convective overshoot parameters
    must vary with metallicity and helium content. Nuclear equilibrium cannot be assumed;
    a full 26-species network with 42 rates is required.
  objective: Produce self-consistent stellar evolutionary tracks and isochrones that
    match observed colour-magnitude diagrams of open and globular clusters across
    a wide metallicity range, while maintaining numerical convergence and computational
    feasibility for large grids.
  regime: Stellar masses from ~0.1 M☉ to ~300 M☉, metallicities from Z ≈ 0 to supersolar,
    covering main-sequence through AGB or carbon ignition phases. Temperatures span
    log(T/K) = 3.2 to 8.7; densities span log(R) = −8 to 1.
  invariants: Total stellar mass is conserved (modulo stellar winds). Nuclear burning
    converts hydrogen to helium and heavier elements following the adopted reaction
    network. The chemical composition at the surface changes due to diffusion, dredge-out,
    and mass loss, but the total baryon count in the interior is conserved during
    each evolutionary step.
failed_attempts:
- approach: Fixed-abundance Padova stellar evolution codes (Bressan et al. 1993, Bertelli
    et al. 1994, Girardi et al. 2000) with opacity tables locked to specific abundance
    patterns
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior codes could not compute tracks for arbitrary chemical mixtures
    because their opacity tables were computed for fixed abundance patterns, making
    it impossible to predict stellar evolution for galaxies with α-enhanced or α-depleted
    patterns, varying CNO abundances, or non-solar heavy element distributions.
  span: s:002
- approach: Fixed convective overshoot mass thresholds (M_O1 = 1 M☉, M_O2 = 1.5 M☉)
    independent of metallicity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A single fixed mass threshold failed because the minimum mass maintaining
    a persistent convective core (M_O1) varies with metallicity and helium content—reaching
    ~0.95 M☉ at very low and very high metallicities, 1.1 M☉ at solar metallicity,
    and 1.15 M☉ at Z = 0.02—producing turn-off morphologies inconsistent with observed
    colour-magnitude diagrams in the 1.0–1.5 M☉ range.
  span: s:030
- approach: Disconnected OPAL and molecular opacity tables without careful transition
    matching
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The transition region between OPAL (high-T, log T ≥ 4.2) and molecular
    opacities (low-T, log T ≤ 4.1) required careful matching to avoid discontinuities
    that would destabilize stellar model convergence, and ÆSOPUS solves the equation
    of state for ~800 chemical species to provide accurate low-T opacities for any
    specified set of 92 elements.
  span: s:013
operator_interface:
  requires:
  - A target chemical composition (X, Y, Z, and heavy-element ratios) within the tabulated
    grid bounds
  - A pre-computed opacity/EOS grid spanning the required temperature-density domain
    with stored logarithmic derivatives
  - A preliminary run (or equivalent calibration) to determine the metallicity-dependent
    transition mass M_O1 for the overshoot scheme
  produces:
  - Self-consistent evolutionary tracks for arbitrary chemical mixtures with continuous
    first derivatives in composition space
  - A metallicity-dependent convective boundary condition calibrated to reproduce
    observed turn-off morphologies
  conflicts_with:
  - Chemical compositions outside the tabulated grid bounds (e.g., Z > Z_max or exotic
    C/O ratios beyond R_C = 1.0)
  - Regimes where breathing pulses dominate late-stage evolution, as these are independent
    of the adopted mixing scheme
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a continuous physical parameter space into disjoint sub-domains,
    each governed by a different high-fidelity model, then splice them with a smooth
    interpolation kernel (pre-tabulated on a fine grid with stored logarithmic derivatives)
    to produce a single globally consistent solution; simultaneously, replace a fixed
    transition threshold with a metallicity-dependent linear ramp calibrated against
    external observations.

    '
  before_state: 'A physical system whose governing equations require input tables
    (opacity, equation of state) computed for a fixed set of discrete compositions,
    with a sharp discontinuity at the boundary between two temperature/density regimes,
    and a convective boundary condition governed by a single fixed mass threshold
    independent of composition.

    '
  obstacle: '(1) The two high-fidelity models cover disjoint sub-domains with a narrow
    transition zone where neither is individually accurate, and direct switching produces
    a discontinuity that destabilizes iterative solvers. (2) The fixed transition
    threshold fails because the critical mass at which a qualitative regime change
    occurs is itself a function of the composition variable, creating a composition-dependent
    boundary that cannot be captured by a single scalar.

    '
  transformation: '(a) Build two families of pre-tabulated grids ("H-rich" and "H-free")
    spanning the full parameter domain at fine resolution (Δ log T = 0.01), each family
    covering a different sub-domain of the physical regime; store logarithmic derivatives
    on the same grid. (b) Interpolate bilinearly in the primary variables and parabolically
    in composition variables, using stored derivatives to enforce C¹ continuity across
    the splice boundary. (c) Replace the fixed threshold M_O1 with a composition-dependent
    value determined by a preliminary calibration run, and introduce a linear ramp
    of width ΔM = 0.3 between M_O1 and M_O2 = M_O1 + ΔM, with the ramp amplitude calibrated
    against external observational constraints.

    '
  invariant_exploited: 'The logarithmic difference between the two high-fidelity models
    in the overlap/transition zone is bounded (< 0.05 dex), ensuring that a smooth
    interpolation does not introduce significant error; the linear overshoot ramp
    preserves monotonicity of the mixed-core mass as a function of stellar mass at
    fixed composition.

    '
  cost_paid: 'Pre-computation of O(N_X × N_Y × N_R_C) opacity/EOS tables at fine grid
    spacing; O(N_el) nuclear network (26 species, 42 reactions) solved at every timestep;
    preliminary calibration tracks required for each new metallicity to determine
    M_O1; the linear ramp is acknowledged as a conservative approximation requiring
    future revision.

    '
  preconditions:
  - The two sub-domain models must agree to within a small tolerance in the transition
    zone (verified a posteriori)
  - The composition grid must densely enough sample the relevant composition space
    to avoid interpolation error exceeding physical tolerances
  - A preliminary calibration run must be available to determine the composition-dependent
    transition mass
  - The physical regime change must be monotonic and well-characterized enough to
    justify a linear interpolation between two calibrated endpoints
  failure_modes:
  - Compositions outside the tabulated grid bounds produce extrapolation errors with
    no controlled bound
  - Late-stage evolutionary phases (e.g., thermal pulses) where the mixing scheme
    is not the dominant uncertainty, making the calibrated ramp irrelevant
  - The linear ramp between M_O1 and M_O2 is a conservative approximation; asteroseismological
    constraints are ambiguous and may require a non-linear or composition-dependent
    ramp shape
  - The preliminary calibration run assumes no microscopic diffusion; including diffusion
    shifts M_O1 and invalidates the pre-calibrated transition mass
sources:
- id: ARXIV-1208.4498
  title: 'parsec: stellar tracks and isochrones with the PAdova and TRieste Stellar
    Evolution Code'
  url: https://doi.org/10.1111/j.1365-2966.2012.21948.x
solves:
- P-parsec-stellar-tracks-and-isochrones-with-the-padova-and
uses:
- multi-source-opacity-table-splicing
- metallicity-dependent-overshoot-calibration
- pre-tabulated-multidimensional-interpolation
breaks_obstacle:
- fixed-composition-opacity-tables
- metallicity-blind-convective-boundary
- opacity-regime-discontinuity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4e540d7b6378
  domain_engineer:
    role: eng-04
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 61.66
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** PARSEC solves the problem of computing self-consistent stellar evolutionary tracks for arbitrary chemical compositions by coupling high-temperature OPAL opacities to low-temperature ÆSOPUS molecular opacities, while implementing a metallicity-dependent, mass-variable convective core overshoot scheme calibrated against open cluster observations [s:002][s:004][s:030].
- **The Trick:** The code builds two families of pre-tabulated opacity and equation-of-state grids ("H-rich" and "H-free") spanning $3.2 \leq \log(T/\mathrm{K}) \leq 8.7$ and $-8 \leq \log(R) \leq 1$, then interpolates in 4–5 dimensions (including $Z$, $X$ or $Y$, and $R_{\rm C}$) with pre-computed logarithmic derivatives to ensure smooth convergence without calling expensive external codes on-the-fly [s:016][s:017][s:018][s:019].
- **Counterfactual:** Without the variable overshoot transition ($M_{\rm O1}$ to $M_{\rm O2}$ depending on metallicity), stars in the $1.0$–$1.5\,M_\odot$ range would develop convective cores that grow too large, producing turn-off morphologies not observed in colour-magnitude diagrams and contradicting helioseismology constraints on the solar convective core [s:027][s:030].

## 1. What Was the Problem?
Prior Padova stellar evolution codes (Bressan et al. 1993, Bertelli et al. 1994, Girardi et al. 2000) could not compute tracks for arbitrary chemical mixtures because their opacity tables were fixed to specific abundance patterns, and they lacked pre-main-sequence (PMS) phases entirely [s:002][s:003]. The input physics—equation of state, opacities, nuclear reaction rates—needed a thorough revision to remain consistent with updated solar abundance determinations, particularly the Caffau et al. (2011) revision yielding $Z_\odot = 0.01524$ [s:008][s:009]. Additionally, the treatment of convective core overshoot in the critical mass range $M \sim 1.0$–$1.5\,M_\odot$ (where stars transition from radiative to convective cores) used fixed limiting masses ($M_{\rm O1} = 1\,M_\odot$, $M_{\rm O2} = 1.5\,M_\odot$) that did not account for metallicity-dependent effects on the onset of convective instability [s:030]. The code also needed to handle microscopic diffusion and extend calculations from the PMS through the thermally-pulsing AGB phase or carbon ignition [s:003][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck was chemical consistency: opacity tables and equations of state were computed for fixed abundance patterns, making it impossible to predict stellar evolution for galaxies with $\alpha$-enhanced or $\alpha$-depleted patterns, varying CNO abundances, or non-solar heavy element distributions [s:004]. The transition region between OPAL (high-$T$, $\log(T/\mathrm{K}) \geq 4.2$) and molecular opacities (low-$T$, $\log(T/\mathrm{K}) \leq 4.1$) required careful matching, and ÆSOPUS solves the equation of state for $\approx 800$ chemical species (almost $300$ atoms and $500$ molecular species) to provide accurate low-$T$ opacities for any specified set of $92$ elements from H to U [s:013][s:014]. For convective overshoot, a fixed mass threshold failed because the minimum mass maintaining a persistent convective core ($M_{\rm O1}$) varies with metallicity and helium content—reaching $\sim 0.95\,M_\odot$ at very low and very high metallicities, $1.1\,M_\odot$ at solar metallicity, and $1.15\,M_\odot$ at $Z = 0.02$ [s:032]. Using a single fixed value produced turn-off morphologies inconsistent with observed colour-magnitude diagrams in the $1.0$–$1.5\,M_\odot$ range [s:027].

## 3. What Solution Worked
PARSEC couples OPAL high-temperature opacities ($4.2 \leq \log(T/\mathrm{K}) \leq 8.7$) with ÆSOPUS low-temperature molecular opacities ($3.2 \leq \log(T/\mathrm{K}) \leq 4.1$), bridging the transition interval $4.0 \leq \log(T/\mathrm{K}) \leq 4.2$ where logarithmic differences between the two sources are lower than $0.05$ dex for most cases [s:013][s:014][s:015]. The code pre-computes "H-rich" opacity tables ($N_X = 10$ values of $X$ from $0$ to $1-Z$) and "H-free" tables ($N_Y = 10$ values of $Y$, each with three C/O ratios $R_{\rm C} = 0.0, 0.5, 1.0$) on a fine grid with $\Delta \log T = 0.01$ [s:016][s:017]. Interpolation uses bilinear schemes in $R$ and $T$, parabolic schemes in $X$ and $Z$, and pre-computed logarithmic derivatives to ensure continuity of first derivatives and stable convergence [s:018][s:019]. For overshoot, PARSEC adopts a metallicity-dependent transition: $\Lambda_{\rm c} = 0$ for $M \leq M_{\rm O1}$, linear increase to $\Lambda_{\rm max} = 0.5$ for $M_{\rm O1} \leq M \leq M_{\rm O2}$, and $\Lambda_{\rm c} = \Lambda_{\rm max}$ for $M > M_{\rm O2}$, where $M_{\rm O2} = M_{\rm O1} + 0.3\,M_\odot$ [s:028][s:029][s:033][s:034]. The nuclear network solves for $N_{\rm el} = 26$ chemical species using $42$ reaction rates from the JINA reaclib database [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Adopt updated solar abundances:** Use Caffau et al. (2011) values for key elements, yielding $Z_\odot = 0.01524$, and Grevesse & Sauval (1998) for all other species, covering $90$ chemical elements from Li to U [s:008][s:009].
2. **Build opacity tables:** For each chemical mixture, compute "H-rich" tables with $N_X = 10$ hydrogen abundances and "H-free" tables with $N_Y = 10$ helium abundances and three C/O ratios, spanning $3.2 \leq \log(T/\mathrm{K}) \leq 8.7$ and $-8 \leq \log(R) \leq 1$ with fine grid spacing $\Delta \log T = 0.01$ [s:016][s:017].
3. **Pre-compute logarithmic derivatives:** Store $\partial \log \kappa / \partial T$ and $\partial \log \kappa / \partial R$ on the same grid to ensure smooth interpolation and stable stellar model convergence [s:019].
4. **Implement variable overshoot:** Determine $M_{\rm O1}$ by running preliminary tracks without diffusion to find the minimum mass maintaining a persistent convective core after $20\%$ of initial hydrogen is consumed; set $M_{\rm O2} = M_{\rm O1} + 0.3\,M_\odot$; adopt $\Lambda_{\rm max} = 0.5$ (equivalent to $0.25\,H_P$ in other formalisms) [s:030][s:033][s:034].
5. **Treat overshoot region as radiative:** Unlike previous releases that assumed adiabatic overshoot, PARSEC treats the overshoot region as radiative, producing a larger mixed core and faster numerical convergence [s:036].
6. **Apply envelope overshoot:** Adopt $\Lambda_{\rm e} = 0.05\,H_P$ based on solar calibration, which lowers the RGB bump luminosity by $\sim 0.3$ mag compared to models without envelope overshooting, consistent with observations in globular clusters [s:039][s:041].
7. **Solve nuclear network:** Evolve abundances of $26$ chemical species using $42$ reaction rates from JINA reaclib with semi-implicit extrapolation scheme that does not assume nuclear equilibrium [s:024][s:025].
8. **Compute equation of state:** Use FreeEOS code pre-tabulated for $19$ heavy elements, with "H-rich" ($N_X = 10$) and "H-free" ($31$ tables) sets, interpolating with the same scheme as opacities [s:020][s:021][s:022].

## 5. Concrete Walkthrough / Core Equation
Consider a $1.2\,M_\odot$ star at solar metallicity $Z = 0.01524$. From Figure 3, $M_{\rm O1} \approx 1.1\,M_\odot$ and $M_{\rm O2} = M_{\rm O1} + 0.3 = 1.4\,M_\odot$ [s:032][s:034]. Since $M_{\rm O1} < 1.2 < M_{\rm O2}$, the overshoot parameter increases linearly: $\Lambda_{\rm c} = \Lambda_{\rm max} \times (M - M_{\rm O1}) / (M_{\rm O2} - M_{\rm O1}) = 0.5 \times (1.2 - 1.1) / (1.4 - 1.1) = 0.5 \times 0.1 / 0.3 \approx 0.167$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Given values from paper
M_star = 1.2  # solar masses
M_O1 = 1.1    # solar masses (from Fig. 3 at solar Z)
M_O2 = M_O1 + 0.3  # = 1.4 solar masses
Lambda_max = 0.5

# Compute overshoot parameter
if M_star <= M_O1:
    Lambda_c = 0.0
elif M_star >= M_O2:
    Lambda_c = Lambda_max
else:
    Lambda_c = Lambda_max * (M_star - M_O1) / (M_O2 - M_O1)

# Verify linear interpolation
expected = 0.5 * (1.2 - 1.1) / (1.4 - 1.1)
assert np.isclose(Lambda_c, expected, rtol=1e-10), f"Overshoot calculation failed: {Lambda_c} != {expected}"
assert np.isclose(Lambda_c, 0.16666666666666666, rtol=1e-10), "Expected ~0.167"
```
[d:toy_check]

## 6. Verification & Where It Breaks
PARSEC tracks are validated against open clusters: the overshoot calibration for $M_{\rm O2}$ is supported by modeling of M67 (indicating $\Lambda_{\rm c} \simeq 0.5$ at $\sim 1.3\,M_\odot$ for solar-metallicity stars) and SMC cluster NGC 419 (turn-off masses $\sim 1.65$–$1.9\,M_\odot$) [s:034]. The envelope overshoot $\Lambda_{\rm e} = 0.05\,H_P$ produces an RGB bump $\sim 0.3$ mag fainter than models without envelope overshooting, consistent with observations in globular clusters showing $0.2$–$0.4$ mag fainter bumps [s:039][s:041]. However, asteroseismology results remain ambiguous: $\alpha$ Cen A suggests negligible overshooting at $\sim 1.1\,M_\odot$, while HD 203608 ($[Z/X] \simeq -0.5$) indicates overshooting with $\alpha_{\rm ov} = 0.17$ (equivalent to $\alpha_{\rm ov} \simeq 0.32$ in PARSEC formalism) [s:035]. The linear overshoot transition between $M_{\rm O1}$ and $M_{\rm O2}$ is acknowledged as a conservative approach requiring future revision [s:035]. Breathing pulses at the end of core-He burning remain problematic—they occur independently of the adopted mixing scheme (overshoot or semi-convection) and can dramatically shorten the subsequent AGB phase, affecting the luminosity function of brightest M and C stars [s:042]. The code does not yet address the effect of envelope overshoot on light element abundances (e.g., $^7$Li) during PMS evolution, which may be more efficient than in the main sequence phase [s:040].
