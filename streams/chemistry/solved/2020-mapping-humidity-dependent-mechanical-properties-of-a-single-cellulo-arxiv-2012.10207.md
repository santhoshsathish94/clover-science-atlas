---
schema_version: '2.1'
id: ARXIV-2012.10207
kind: solved_problem
title: Mapping Humidity-dependent Mechanical Properties of a Single Cellulose Fibre
year: 2020
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d4bbae4e0cd4ae5f25994085ffcf0f2d9ae82ad7b9652438fa345f09640b25bc
one_sentence_insight: Cellulose fibres are mechanically inhomogeneous along their
  axis, and this inhomogeneity—especially its humidity dependence—can be mapped point-by-point
  using colloidal probe AFM combined with CLSM swelling data and SEM fibril imaging.
the_trick: Instead of a single conventional three-point bending test, the authors
  performed a scanning three-point bending test every 5 µm along the fibre axis, extracting
  local contact stress, strain, adhesion, dissipation, and bending at each loading
  point. They then combined these with local fibre radius measurements from CLSM at
  every loading point to compute position-resolved stress–strain curves, enabling
  a full mechanical map of the fibre.
counterfactual: Without local fibre radius data from CLSM at each loading point, the
  contact area between probe and fibre could not be estimated, making it impossible
  to convert force–bending data into meaningful local stress and strain values. The
  entire spatially resolved mechanical map would collapse back to a single bulk average.
enabling_conditions:
- Fibre freely suspended with fixed trench distance L = 1 mm, fully exposed to controlled
  humidity at each RH step
- Colloidal probe AFM with 50 µm SiO₂ sphere enabling force–distance curve acquisition
  every 5 µm along the fibre axis
- CLSM cross-section imaging at each RH step providing local fibre radius R_Fibre
  at every loading point
- SEM secondary electron imaging at 3 kV providing local macroscopic fibril orientation
  and fibre topology for structural correlation
- Small bending regime (δ ≈ 2 µm vs L = 1 mm) allowing simplified geometric elongation
  estimation without Euler–Bernoulli beam theory
problem_structure:
  objects: A single cellulose fibre (natural, inhomogeneous along its axis) treated
    as a beam clamped at both ends with fixed trench distance L = 1 mm, probed point-by-point
    by a colloidal AFM tip under controlled relative humidity.
  unknown: Position-resolved maps of local Young's modulus, contact stress, strain,
    adhesion, and dissipation along the fibre axis at multiple humidity levels (2%,
    40%, 75%, 90% RH).
  constraints: Fibre cross-section varies along its axis (inhomogeneous geometry);
    contact area A depends on local fibre radius which changes with humidity; bending
    must remain small relative to span length to avoid beam-theory assumptions requiring
    homogeneity; contact area estimation approximates elliptical contact as a rectangle.
  objective: Produce a spatially resolved, humidity-dependent mechanical map (stress–strain
    curves and Young's modulus at each point) along the fibre axis, correlated with
    local structural features from SEM and CLSM.
  regime: Sub-micron to micron scale on a single natural fibre; forces in the nN range;
    humidity from 2% to 90% RH; small-deformation bending regime (δ/L ≈ 0.002).
  invariants: Trench distance L = 1 mm is fixed across all measurements; the colloidal
    probe radius (50 µm) and nominal spring constant (200 N/m) are constant; the same
    fibre is measured at all RH levels enabling direct comparison.
failed_attempts:
- approach: Conventional three-point bending test at fibre centre
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The conventional three-point bending test bends the specimen only
    at the centre and requires the second moment of inertia I to be homogenized along
    the fibre to obtain Young's modulus, which is invalid for a natural fibre whose
    cross-section varies along its axis.
  span: s:018
- approach: AFM indentation for wet cellulose mechanical properties
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: AFM-based indentation methods had been used to test mechanical properties
    of wet cellulose and estimate Young's modulus in the kPa range, but these methods
    did not provide a spatially resolved map of mechanical properties along the fibre
    axis.
  span: s:008
- approach: Breaking load measurement of single fibre vs RH
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The breaking load of a single fibre depending on relative humidity
    had been determined, but without local resolution along the fibre axis, leaving
    position-dependent variations in stiffness, swelling, and adhesion unmeasured.
  span: s:008
operator_interface:
  requires:
  - A quasi-one-dimensional specimen whose cross-sectional geometry varies along its
    axis
  - A controlled external parameter (e.g., humidity, temperature) that can be stepped
    to probe state-dependent response
  - Local geometric measurement capability co-registered with each mechanical loading
    point
  - A contact-mechanics model (e.g., Hertz) linking applied force to contact area
    given local geometry and material stiffness
  produces:
  - Position-resolved stress–strain curves along the specimen axis at each external
    parameter level
  - Local elastic modulus, adhesion, and dissipation maps as functions of position
    and external parameter
  conflicts_with:
  - Specimens whose cross-section is truly homogeneous (local mapping adds no information
    over bulk test)
  - External parameter changes that induce large-scale specimen repositioning or slippage
    between measurement points
  - Contact geometries where the elliptical-to-rectangular approximation of contact
    area introduces unacceptable error
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a spatially inhomogeneous quasi-one-dimensional system
    into discrete local segments, measure local geometry and local response independently
    at each segment under controlled external conditions, then recombine the local
    stress–strain relations into a position-resolved multiscale property map.

    '
  before_state: 'A quasi-one-dimensional specimen with unknown spatial variation in
    geometry and mechanical properties, treated as a single homogeneous entity yielding
    only bulk-averaged property values.

    '
  obstacle: 'The specimen''s cross-sectional geometry and internal structure vary
    along its axis, so any single-value homogenization (e.g., a single second moment
    of inertia) destroys local information and cannot resolve position-dependent property
    changes induced by external conditions.

    '
  transformation: '(1) Partition the specimen axis into discrete loading points at
    fixed spacing. (2) At each point, acquire local geometry via a co-registered imaging
    modality and local mechanical response via force–distance probing. (3) Convert
    force–displacement data at each point into local stress and strain using a contact-mechanics
    relation parameterized by the locally measured geometry. (4) Repeat under stepped
    external conditions to produce a multi-condition, position-resolved property map.

    '
  invariant_exploited: 'Local force–displacement response at a single loading point
    depends only on the local cross-section and local material state, not on distant
    segments—valid because bending is confined to small deflections relative to the
    support span, decoupling each loading point from global beam theory.

    '
  cost_paid: 'Spatial resolution is limited by the loading-point spacing (discretization
    cost); the contact-area model approximates an elliptical contact as a rectangle
    (geometric approximation cost); manual realignment at each external-condition
    step introduces throughput and reproducibility overhead; the small-deflection
    assumption excludes large-deformation regimes.

    '
  preconditions:
  - The specimen must be freely suspended or clamped at two fixed supports so that
    local bending is decoupled from global boundary effects
  - Local cross-sectional dimensions must be measurable at each loading point by an
    independent imaging technique co-registered with the mechanical probe
  - The external parameter (e.g., relative humidity) must be controllable and stable
    long enough for equilibration before measurement
  - The contact-mechanics model used to convert force to stress must be applicable
    at the force and curvature scales involved
  failure_modes:
  - If the specimen cross-section changes abruptly between adjacent loading points,
    the local stress–strain extraction at the transition zone is unreliable due to
    mixed geometry
  - If the external parameter induces large-scale dimensional change (e.g., >10% length
    change), the small-deflection assumption breaks and the strain calculation becomes
    invalid
  - If the contact geometry deviates strongly from the assumed model (e.g., highly
    rough or curved surfaces at the contact scale), the contact-area estimate introduces
    systematic error in stress values
  - Regions near clamping boundaries exhibit artificially elevated contact stress
    due to attachment constraints, confounding local property extraction
sources:
- id: ARXIV-2012.10207
  title: Mapping Humidity-dependent Mechanical Properties of a Single Cellulose Fibre
  url: https://arxiv.org/abs/2012.10207
solves:
- P-mapping-humidity-dependent-mechanical-properties-of-a-si
uses:
- colloidal-probe-force-distance-curve-acquisition
- confocal-local-radius-measurement
- hertz-contact-mechanics-stress-extraction
- scanning-three-point-bending-localization
breaks_obstacle:
- homogeneous-property-assumption-along-inhomogeneous-axis
- bulk-averaging-masks-local-variation
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 61.33
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Cellulose fibres are mechanically inhomogeneous along their axis, and this inhomogeneity—especially its humidity dependence—can be mapped point-by-point using colloidal probe AFM combined with CLSM swelling data and SEM fibril imaging [s:004][s:042].
- **The Trick:** Instead of a single conventional three-point bending test, the authors performed a *scanning* three-point bending test every 5 µm along the fibre axis, extracting local contact stress, strain, adhesion, dissipation, and bending at each loading point, then combined these with local fibre radius measurements from CLSM to compute position-resolved stress–strain curves [s:018][s:019][s:034].
- **Counterfactual:** Without local fibre radius data from CLSM at each loading point, the contact area *A* between probe and fibre could not be estimated, making it impossible to convert force–bending data into meaningful local stress and strain values [s:022][s:025].

## 1. What Was the Problem?
Cellulose fibres are the most important raw material in the paper-making industry, and their flexibility governs quality during sheet formation and paper production [s:007]. However, modelling of single cellulose fibres is usually performed by assuming homogeneous properties—such as strength and Young's modulus—for the whole fibre, and the inhomogeneity in size and swelling behaviour along the fibre is often disregarded [s:004]. This assumption is problematic because cellulose fibres are natural materials whose dimensions and internal structure vary along the fibre axis [s:019]. Prior tensile tests reported Young's moduli between 20 and 80 GPa for single fibres, but these bulk averages mask local variations [s:007]. The mechanical properties of fibres were found to strongly vary along the fibre axis, particularly in a humid environment [s:009]. For better numerical models and for applications in electronics, sensor technology, microfluidics, and medicine, a more detailed characterization of the fibre at the local level is required [s:004][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The conventional three-point bending test bends the specimen only at the centre, requiring the second moment of inertia *I* to be homogenized along the fibre to obtain Young's modulus [s:018]. Since a cotton linter fibre is a natural fibre, its dimensions along the fibre cannot be modelled using a single value for the cross section [s:019]. This means the conventional approach cannot capture local variations in stiffness, swelling, or adhesion. AFM-based indentation methods had been used to test mechanical properties of wet cellulose and estimate Young's modulus in the kPa range, and viscoelastic properties of pulp fibres had been investigated with AFM at varying relative humidity [s:008]. However, these methods did not provide a spatially resolved map of mechanical properties along the fibre axis. The breaking load of a single fibre depending on RH had been determined, but without local resolution [s:008]. The key bottleneck was the lack of a method that simultaneously measured local fibre geometry (via CLSM) and local mechanical response (via colloidal probe AFM) at many points along the fibre, enabling position-resolved stress–strain extraction [s:018][s:019][s:034].

## 3. What Solution Worked
The authors developed a method based on colloidal probe AFM to map mechanical properties along a single cellulose fibre axis at controlled relative humidity values of 2 %, 40 %, 75 %, and 90 % [s:013]. A 50 µm SiO₂ colloidal probe was attached to a cantilever with a nominal spring constant of 200 N/m, and force–distance curves were acquired every 5 µm along the freely suspended fibre [s:013]. The fibre was clamped at both ends with a fixed trench distance *L* of 1 mm, freely suspended and fully exposed to the humid environment [s:010]. At each loading point, local bending δ, adhesion, and dissipation were extracted from force–distance curves, and local contact stress σ and strain ε were calculated using the fibre radius *R*_Fibre measured by CLSM at every loading point [s:010][s:025]. SEM imaging provided local macroscopic fibril orientation and fibre topology [s:028]. By combining CLSM swelling data, AFM mechanical maps, and SEM structural images, the authors produced a comprehensive mechanical image of the fibre that revealed how adhesion, dissipation, bending ability, and Young's modulus vary along the fibre axis and with humidity [s:034][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Fibre preparation and mounting:** A cellulose fibre was extracted from linter paper (Rapid-Köthen process) and mounted on a 3D-printed holder with a fixed trench distance *L* = 1 mm, freely suspended and fully exposed to humidity [s:010].
2. **CLSM swelling measurement:** At each RH step (2 %, 40 %, 75 %, 90 %), the fibre was exposed for 45 minutes, then CLSM cross-sections were taken along the fibre to measure local fibre radius *R*_Fibre at every loading point [s:011][s:013].
3. **SEM structural imaging:** Secondary electron imaging at 3 kV acceleration voltage revealed macroscopic fibril orientation and fibre topology at each region of interest [s:028].
4. **Colloidal probe AFM scanning:** Force–distance curves were acquired every 5 µm along the fibre axis using a 50 µm SiO₂ colloidal probe with a peak force setpoint of 2100 nN [s:013][s:016].
5. **Contact area estimation:** The contact area *A* = (*S*₁ + *S*₂) · 2*c* was computed from the colloidal probe geometry, local fibre radius, applied force, and reduced elastic modulus *E** [s:022][s:023][s:025].
6. **Stress and strain extraction:** Contact stress σ was calculated as force divided by contact area *A*, and strain ε was obtained by dividing elongation Δ*L* by trench length *L* [s:019][s:020].
7. **Stress–strain curve construction:** For each ROI, stress–strain curves were plotted at each RH, and Young's modulus was determined from the linear-elastic region via Hooke's law [s:039][s:040].
8. **Correlation with structure:** Regions with disordered macroscopic fibrils showed stronger swelling and higher adhesion increases with RH, while ordered regions showed less swelling and lower adhesion changes [s:033][s:037].

## 5. Concrete Walkthrough / Core Equation
The core equation for contact stress is σ = *F* / *A*, where *A* = (*S*₁ + *S*₂) · 2*c* [s:022][s:025]. The contact radius *c* depends on the applied force *F*, the reduced elastic modulus *E**, and the reduced radius of curvature *R* [s:023][s:024]. Let us construct a toy example: suppose a colloidal probe with *R*_Colloidal = 50 µm presses against a fibre with *R*_Fibre = 5 µm under an applied force *F* = 1000 nN, with *E**_Colloidal = 35 GPa and *E**_Fibre = 21 GPa (the value at 40 % RH) [s:025]. The Poisson's ratios are ν_Colloidal = 0.17 and ν_Fibre = 0.3 [s:025]. The reduced elastic modulus is 1/*E** = (1 − ν²_Colloidal)/*E*_Colloidal + (1 − ν²_Fibre)/*E*_Fibre, and the reduced radius is 1/*R* = 1/*R*_Colloidal + 1/*R*_Fibre [s:024]. The contact radius *c* follows from the Hertz-type relation involving *F*, *E**, and *R* [s:023]. We verify that *c* increases with force and decreases with stiffer materials, consistent with contact mechanics [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:025]
R_colloidal = 50e-6   # 50 µm
R_fibre = 5e-6        # 5 µm (example fibre radius)
E_colloidal = 35e9    # 35 GPa
E_fibre = 21e9        # 21 GPa at 40% RH [s:025]
nu_colloidal = 0.17   # [s:025]
nu_fibre = 0.3        # [s:025]
F = 1000e-9           # 1000 nN applied force

# Reduced elastic modulus [s:024]
inv_Estar = (1 - nu_colloidal**2) / E_colloidal + (1 - nu_fibre**2) / E_fibre
E_star = 1.0 / inv_Estar

# Reduced radius of curvature [s:024]
R = 1.0 / (1.0 / R_colloidal + 1.0 / R_fibre)

# Contact radius from Hertz contact mechanics: c = (3*F*R / (4*E*))^(1/3) [s:023]
c = (3 * F * R / (4 * E_star)) ** (1.0 / 3.0)

# Verify c is positive and physically reasonable (sub-micron for nN forces)
assert c > 0, "Contact radius must be positive"
assert c < R_fibre, "Contact radius must be smaller than fibre radius"

# Verify that increasing force increases contact radius
F2 = 2000e-9
c2 = (3 * F2 * R / (4 * E_star)) ** (1.0 / 3.0)
assert c2 > c, "Higher force must yield larger contact radius"

# Verify that stiffer material yields smaller contact radius
E_fibre_stiff = 95e9  # 95 GPa at 2% RH for ROI II [s:040]
inv_Estar_stiff = (1 - nu_colloidal**2) / E_colloidal + (1 - nu_fibre**2) / E_fibre_stiff
E_star_stiff = 1.0 / inv_Estar_stiff
c_stiff = (3 * F * R / (4 * E_star_stiff)) ** (1.0 / 3.0)
assert c_stiff < c, "Stiffer material must yield smaller contact radius"

print(f"E* = {E_star/1e9:.2f} GPa, R = {R*1e6:.2f} µm, c = {c*1e6:.4f} µm")
print("All assertions passed.")
```

## 6. Verification & Where It Breaks
The method was validated by correlating mechanical maps with SEM structural images and CLSM swelling data across four RH levels [s:034][s:042]. The Young's moduli extracted from stress–strain curves showed physically reasonable values: for ROI I, the modulus decreased from 25.4 ± 7.6 GPa at 2 % RH to 4.0 ± 1.2 GPa at 90 % RH; for ROI II, from 95.4 ± 28.6 GPa to 13.1 ± 3.9 GPa; and for ROI III, from 94.4 ± 28.3 GPa to 17.6 ± 5.2 GPa [s:040]. These values are consistent with typical Young's moduli for plant-based cellulose of 20–80 GPa, though some ROI values at low RH exceed this range, reaching up to 138 GPa for highly crystalline cellulose [s:040]. The method has limitations: the contact area estimation approximates an elliptical contact with a rectangle, which simplifies the true geometry [s:022]. The elongation Δ*L* was estimated from simple geometrical assumptions by limiting bending to small values (maximum δ ≈ 2 µm compared to *L* = 1 mm), avoiding Euler–Bernoulli beam theory that requires homogeneous parameters [s:027]. The contact stress at both fixed ends of the fibre was higher due to the attachment and should not be interpreted as higher fibre strength [s:038]. The method also relies on manual realignment of the colloidal probe at each step and inspection for slippage, which introduces practical constraints on throughput [s:014].
