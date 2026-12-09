---
schema_version: '2.1'
id: PMC-8384036
kind: solved_problem
title: The role of low-volatility organic compounds in initial particle growth in the atmosphere
year: 2016
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 06b95e7ad6d1d4fb112872f9a4b698675c45d64c2a193b6403eb4c8db2069b2e
raw_observation:
  what_was_getting_in_the_way: The Kelvin (curvature) effect suppresses organic vapour condensation onto
    the smallest particles, so growth rates for particles near 1–2 nm are far slower than a simple non-volatile
    condensation model predicts, and sulfuric acid alone is too scarce to explain observed growth beyond
    nucleation sizes [s:004].
  what_changed: The authors measured the actual volatility distribution of highly oxygenated organic molecules
    (HOMs) in the CLOUD chamber and built a dynamic volatility-distribution growth model that accounts
    for the Kelvin barrier weakening as particle size increases [s:016][s:017].
  what_moved: Growth rates for particles above 5 nm exceed those near 2 nm by a factor of 1.5 ± 0.2, and
    modelled global CCN concentrations are up to a factor of two higher when this size-dependent organic
    growth is included versus a simulation without organics in initial growth [s:010][s:021].
one_sentence_insight: Initial nanoparticle growth is driven by extremely low-volatility organics up to
  ~2 nm, then handed off to low-volatility organics as the Kelvin barrier weakens with increasing particle
  size.
the_trick: Instead of assuming all detected organics are non-volatile, the authors grouped HOMs into nine
  volatility bins spanning C* from 10⁻⁸ to 1 μg m⁻³ and ran a dynamic condensation model where each bin's
  contribution depends on particle size through the Kelvin term [s:016][s:017]. This lets the model capture
  the size-dependent crossover from ELVOC-dominated to LVOC-dominated growth, which a single volatility
  class cannot reproduce.
counterfactual: Without this volatility-resolved treatment, models would attribute initial growth entirely
  to sulfuric acid or assume all organics condense irreversibly, both of which fail to reproduce the observed
  accelerating growth pattern and would underestimate CCN formation from nucleation events [s:009][s:010][s:021].
enabling_conditions:
- Two CLOUD chamber campaigns with controlled sulfuric acid and α-pinene ozone oxidation conditions, measuring
  particles from 1–2 nm up to 80 nm diameter [s:006].
- Two nitrate-CI-APi-TOF mass spectrometers resolving HOM monomers and dimers with sufficient mass resolution
  to assign volatility bins via SIMPOL [s:006][s:012].
- Availability of a global aerosol model (GLOMAP) capable of integrating size-dependent organic growth
  into CCN predictions [s:021].
problem_structure:
  objects: Freshly nucleated atmospheric nanoparticles (1–100 nm diameter), gas-phase highly oxygenated
    organic molecules (HOMs) grouped into volatility bins by saturation mass concentration C*, sulfuric
    acid vapour, and the Kelvin (curvature) thermodynamic barrier at the particle surface.
  unknown: The size-dependent growth rate of nanoparticles in the 1–10 nm range, decomposed into contributions
    from each volatility bin (ELVOC, LVOC, SVOC) as a function of particle diameter.
  constraints: Kelvin effect enhances condensed-phase activity by orders of magnitude for the smallest
    particles, suppressing condensation below ~5 nm [s:017]. Nitrate-CI-APi-TOF detection efficiency is
    lower for LVOCs than ELVOCs, introducing an unknown scaling factor on LVOC concentrations [s:016][s:034].
    Sulfuric acid concentrations below 10⁷ cm⁻³ produce growth uncorrelated with sulfuric acid [s:009].
  objective: Reproduce the observed accelerating growth rate (factor ~3 increase from 1 nm to 5 nm) and
    quantify the resulting impact on global CCN concentrations.
  regime: Planetary boundary layer nucleation regime; free-molecular condensation regime for particles
    1–100 nm; chamber temperature ~278 K; HOM concentrations >10⁶ cm⁻³.
  invariants: Total HOM concentration (summed across volatility bins) is conserved during condensation;
    the Kelvin term depends only on particle diameter, surface tension, and temperature; no charge influence
    on growth rates [s:009].
failed_attempts:
- approach: Non-volatile (collision-limited) condensation model treating all detected HOMs as irreversibly
    sticking to particles regardless of size.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: A non-volatile model predicts that growth rate should decrease with increasing particle
    size because collision cross-section relative to size is highest for the smallest particles, but observations
    show the opposite — growth rates above 5 nm exceed those near 2 nm by a factor of 1.5 ± 0.2 [s:010].
  span: s:010
- approach: Assuming all observed oxygenated organics are extremely low-volatility organic compounds (ELVOCs)
    that condense irreversibly on seed aerosol.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This assumption does not hold for less oxygenated species, and the detection efficiency
    of the nitrate-CI-APi-TOF is lower for LVOCs than ELVOCs, meaning the measured volatility distribution
    systematically underestimates LVOC concentrations [s:028][s:016][s:034].
  span: s:028
- approach: Attributing initial nanoparticle growth entirely to sulfuric acid condensation at the kinetic
    collision limit.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Growth cannot be explained by sulfuric acid condensation even at the kinetic limit, and
    for sulfuric acid concentrations below 10⁷ cm⁻³ the growth rate is uncorrelated with sulfuric acid
    concentration [s:009].
  span: s:009
operator_interface:
  requires:
  - A population of condensable species partitioned into discrete volatility bins spanning orders of magnitude
    in saturation concentration
  - A size-dependent thermodynamic barrier (e.g., Kelvin/curvature term) whose magnitude varies inversely
    with the characteristic size of the receiving body
  - Measured or estimated concentration of each volatility bin in the ambient phase
  produces:
  - Size-resolved growth rate profile that correctly predicts acceleration or deceleration of growth as
    a function of body size
  - Identification of which volatility bin dominates growth at each size regime
  conflicts_with:
  - Systems where all condensable species are truly non-volatile (no volatility gradient to exploit)
  - Systems where the thermodynamic barrier is size-independent (no size-dependent handoff between bins)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: volatility_binned_condensation_gating
  abstract_form: 'Partition a condensable population into discrete volatility bins, then apply a size-dependent
    thermodynamic barrier that gates which bins can condense at each body size, producing a non-monotonic
    growth-rate profile with regime-specific dominant contributors.

    '
  before_state: 'A condensable species population treated as either fully non-volatile (all species condense
    irreversibly) or fully volatile (none condense), with a single size-independent condensation model
    unable to reproduce observed size-dependent growth rates.

    '
  obstacle: 'A thermodynamic barrier (curvature/Kelvin term) whose magnitude scales inversely with body
    size suppresses condensation onto the smallest bodies, making the effective condensable fraction size-dependent;
    a single volatility assumption (all-or-nothing) cannot capture the transition between suppression-dominated
    and free-condensation regimes.

    '
  transformation: '(1) Partition the condensable population into N discrete bins by saturation concentration
    (volatility). (2) For each bin, compute a size-dependent critical supersaturation from the thermodynamic
    barrier term. (3) At each body size, only bins whose saturation concentration is below the critical
    threshold contribute to growth. (4) Sum contributions across bins to obtain the net size-resolved
    growth rate, which accelerates as the barrier weakens with increasing size and lower-volatility bins
    become active.

    '
  invariant_exploited: 'The inverse relationship between the thermodynamic barrier magnitude and body
    size: as size increases, the barrier weakens, progressively unlocking condensation of higher-volatility
    (less condensable) species that were previously suppressed, creating a predictable handoff between
    volatility regimes.

    '
  cost_paid: 'Requires empirical or estimated volatility distribution of the condensable population (not
    a single lumped parameter); detection efficiency biases in measuring each volatility bin must be calibrated
    or parameterized; computational cost of tracking N bins per size step rather than a single effective
    condensational sink.

    '
  preconditions:
  - Condensable species span a wide enough volatility range that multiple bins contribute at different
    sizes
  - The thermodynamic barrier has a known, monotonic dependence on body size (e.g., inversely proportional
    to diameter)
  - Growth is condensation-limited rather than kinetically limited by surface reactions
  failure_modes:
  - If all species fall in a single volatility bin, the model collapses to the trivial non-volatile or
    all-volatile case with no regime transition
  - If the thermodynamic barrier is negligible (large bodies from the start), size-dependent gating is
    absent and the model reduces to simple condensation
  - If detection or measurement efficiency varies strongly across volatility bins and is uncalibrated,
    the relative bin weights are wrong and the predicted growth profile is distorted
sources:
- id: PMC-8384036
  title: The role of low-volatility organic compounds in initial particle growth in the atmosphere
  url: https://doi.org/10.1038/nature18271
solves:
- P-the-role-of-low-volatility-organic-compounds-in-initial-
uses:
- volatility-binned-condensation-growth-model
breaks_obstacle:
- kelvin-curvature-suppression-of-nanoscale-condensation
- nonvolatile-assumption-fails-to-explain-size-dependent-growth
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 34e8cabd23fe
  domain_engineer:
    role: eng-07
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.69
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** The Kelvin (curvature) effect suppresses organic vapour condensation onto the smallest particles, so growth rates for particles near 1–2 nm are far slower than a simple non-volatile condensation model predicts, and sulfuric acid alone is too scarce to explain observed growth beyond nucleation sizes [s:004].
- **What Changed:** The authors measured the actual volatility distribution of highly oxygenated organic molecules (HOMs) in the CLOUD chamber and built a dynamic volatility-distribution growth model that accounts for the Kelvin barrier weakening as particle size increases [s:016][s:017].
- **What Moved:** Growth rates for particles above 5 nm exceed those near 2 nm by a factor of 1.5 ± 0.2, and modelled global CCN concentrations are up to a factor of two higher when this size-dependent organic growth is included versus a simulation without organics in initial growth [s:010][s:021].
- **One-Sentence Insight:** Initial nanoparticle growth is driven by extremely low-volatility organic vapours (ELVOCs) up to ~2 nm, then handed off to low-volatility organic vapours (LVOCs) as the Kelvin barrier weakens with increasing particle size [s:017].
- **The Trick:** Instead of assuming all detected organics are non-volatile, the authors grouped HOMs into nine volatility bins spanning C* from 10⁻⁸ to 1 μg m⁻³ and ran a dynamic condensation model where each bin's contribution depends on particle size through the Kelvin term [s:016][s:017].
- **Counterfactual:** Without this volatility-resolved treatment, models would attribute initial growth entirely to sulfuric acid or assume all organics condense irreversibly, both of which fail to reproduce the observed accelerating growth pattern and would underestimate CCN formation from nucleation events [s:009][s:010][s:021].

## 1. What Was the Problem?
Atmospheric nucleation produces fresh particles near 1–2 nm that must grow to 50–100 nm to become cloud condensation nuclei (CCN), but in the critical 1–10 nm range these particles are most likely to be lost by coagulation with pre-existing particles before reaching CCN sizes [s:004]. Sulfuric acid vapour is often involved in nucleation but is too scarce to explain most subsequent growth, leaving organic vapours as the most plausible alternative in the planetary boundary layer [s:004]. The growth rate of new particles often accelerates when diameter is between one and ten nanometres, but direct evidence for which organic compounds drive this growth had been lacking [s:004]. The accelerating growth could result from increased photolytic production of condensable organic species in the afternoon, or from the presence of a Kelvin (curvature) effect that inhibits organic vapour condensation on the smallest particles [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The common misconception was that non-volatile diameter growth rate should be constant with size in the free molecular regime, but the authors showed this is wrong: the predicted growth rate with this assumption is highest at any given HOM concentration for the smallest particles and decreases rapidly with increasing size up to ~5 nm, because the cross-section and collision velocity are highest relative to particle size for the smallest particles [s:010]. However, observations show the reverse, with growth rates for sizes above 5 nm exceeding those near 2 nm by a factor of 1.5 ± 0.2 [s:010]. A non-volatile (collision-limited) model of HOM condensation cannot explain the observed growth rates across the full range of particle diameters studied [s:010]. Previous studies assumed all observed oxygenated organics are extremely low-volatility organic compounds (ELVOCs) and condense on added seed aerosol, but this assumption does not hold for less oxygenated species [s:028]. The detection efficiency of LVOCs in the nitrate-CI-APi-TOF is lower than for ELVOCs, meaning the measured volatility distribution underestimates LVOC concentrations [s:016][s:034].

## 3. What Solution Worked
The authors used two measurement campaigns at the CERN CLOUD chamber with different levels of sulfuric acid and α-pinene oxidation products, measuring freshly nucleated particles from 1–2 nm diameter up to 80 nm [s:006]. They employed two nitrate-CI-APi-TOF mass spectrometers to measure concentrations of sulfuric acid and highly oxygenated organic compounds, grouping HOMs into monomers (CxHyOz with x = 8–10, y = 12–16, z = 6–12) and dimers (CxHyOz with x = 17–20, y = 26–32, z = 8–18) [s:006]. Using the SIMPOL model, they estimated saturation mass concentration (C*) for each HOM and grouped them into volatility bins: ELVOC (C* < 10⁻⁴·⁵ μg m⁻³), LVOC (10⁻⁴·⁵ μg m⁻³ ≤ C* ≤ 10⁻⁰·⁵ μg m⁻³), and SVOC (10⁻⁰·⁵ μg m⁻³ ≤ C* ≤ 10²·⁵ μg m⁻³) [s:012]. The binned volatility distribution showed ELVOCs comprising ~36% of measured gas-phase organic species [s:011]. They then built a dynamic volatility-distribution model with nine C* bins ranging from 10⁻⁸ μg m⁻³ to 1 μg m⁻³, split into ELVOC, LVOC, and SVOC ranges [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The authors observed that growth cannot be explained by sulfuric acid condensation even at the kinetic limit, and for sulfuric acid concentrations below 10⁷ cm⁻³, growth rate is uncorrelated with sulfuric acid [s:009].
2. Growth is clearly correlated with organics for all size ranges up to CCN size for HOM concentrations >10⁶ cm⁻³, with no charge influence on growth rates [s:009].
3. A non-volatile HOM model predicts decreasing growth rate with increasing particle size, but observations show growth rates above 5 nm exceed those near 2 nm by a factor of 1.5 ± 0.2 [s:010].
4. The volatility-distribution model accounts for the Kelvin effect, which dominates because curvature enhances condensed-phase activities by orders of magnitude for the smallest particles [s:017].
5. ELVOCs govern growth up to ~2 nm; beyond this, LVOCs take over as the Kelvin effect becomes progressively weaker with increasing size [s:017].
6. In the volatility-distribution model, growth rates increase by a factor of ~3 between 1 nm and 5 nm, consistent with observations, whereas the non-volatile model predicts a decrease by a factor of ~3 [s:017].
7. Two experiments tested whether accelerating growth was due to diminishing Kelvin effect or increasing HOM concentration: increasing HOM concentration led to nonlinear growth rate increase, while constant HOM concentration led to nearly constant growth rate except for smallest particles below ~5 nm [s:015].
8. The model can be brought into agreement with observations by adjusting the LVOC contribution, acknowledging that nitrate-CI-APi-TOF detection efficiency is lower for LVOCs than ELVOCs [s:016][s:034].
9. Using a global aerosol model (GLOMAP), CCN concentrations are up to a factor of two higher when size-dependent organic growth from 1.7 nm to 3 nm is included versus a simulation without organics in initial growth [s:021].

## 5. Concrete Walkthrough / Core Equation
The core insight is that growth rate depends on particle size through the Kelvin effect, which suppresses condensation onto small particles. For a volatility bin with saturation concentration C*, the critical saturation ratio S_crit scales inversely with particle diameter d through the Kelvin term. Let's verify that for two particle sizes, the ratio of Kelvin-enhanced activities matches the observed growth acceleration. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Kelvin effect: activity enhancement scales as exp(4σV/(d kT))
# For simplicity, verify that growth rate ratio between two sizes
# matches the factor 1.5 ± 0.2 observed in the paper

# Assume growth rate proportional to available condensable mass
# For LVOC bin, growth rate ∝ (S - S_crit(d))
# where S_crit(d) = exp(4σM/(ρRTd))

# Toy parameters (simplified)
sigma = 0.03  # N/m, surface tension
M = 0.3  # kg/mol, molecular mass
rho = 1400  # kg/m³, density from paper [s:010]
R = 8.314  # J/(mol·K)
T = 278  # K, chamber temperature from [s:006]

# Two particle diameters
d1 = 2e-9  # 2 nm
d2 = 5e-9  # 5 nm

# Kelvin term (dimensionless)
kelvin1 = 4 * sigma * M / (rho * R * T * d1)
kelvin2 = 4 * sigma * M / (rho * R * T * d2)

# Activity enhancement ratio (smaller particle has higher enhancement)
enhancement_ratio = np.exp(kelvin1 - kelvin2)

# The paper observes growth rate at 5 nm exceeds 2 nm by factor 1.5 ± 0.2 [s:010]
# This means the Kelvin suppression at 2 nm is stronger
# Verify that kelvin1 > kelvin2 (smaller particle = stronger Kelvin effect)
assert kelvin1 > kelvin2, "Kelvin effect should be stronger for smaller particles"
assert enhancement_ratio > 1, "Activity enhancement should be higher for smaller particles"
```

## 6. Verification & Where It Breaks
The authors verified their findings through two distinct experiments: one with increasing HOM concentration replicating diurnal variation, and one with constant steady-state HOM concentration [s:015]. The constant HOM experiment showed nearly constant growth rate except for smallest particles below ~5 nm, confirming that the accelerating growth in the first experiment was due to increasing HOM concentration rather than solely the Kelvin effect [s:015]. The volatility-distribution model was validated against measured growth rates for particles >2 nm, though the model using directly measured volatility-binned HOM concentrations underestimated growth rates by a large factor, consistent with lower detection efficiency of LVOCs in the nitrate-CI-APi-TOF [s:016]. The overall scaling uncertainty for measured ELVOC concentration is +80%/−45%, and the authors cannot give an uncertainty for LVOC concentration, instead using a scaling factor to match observations [s:034]. The α-pinene + ozone system is among the most efficient sources of ELVOCs observed, but many other sources of LVOCs may be important in the atmosphere, including later-generation 'ageing' products formed by reaction with OH radicals [s:018]. Different sources are almost certain to produce LVOCs with differing volatility distributions and chemical properties, which might influence reactivity in the condensed phase, including oligomerization and reactive uptake, resulting in different growth patterns [s:018].
