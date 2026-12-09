---
schema_version: '2.1'
id: PMC-5726375
kind: solved_problem
title: 'BedMachine v3: Complete Bed Topography and Ocean Bathymetry Mapping of Greenland
  From Multibeam Echo Sounding Combined With Mass Conservation'
year: 2017
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: a19e7832ed7a27d4fb35ed4323a087d6390154f85e4d39f15ecc5ec38ca93d1e
one_sentence_insight: Adding multibeam bathymetry as a boundary constraint in a mass
  conservation inversion produces seamless 150 m bed topography of Greenland, revealing
  2–4× more marine-based glaciers and raising sea level rise potential to 7.42 m.
the_trick: The key mechanism is injecting real multibeam echo sounding bathymetry
  directly into the mass conservation cost function as a boundary condition at glacier
  calving fronts, forcing the modeled ice thickness to match the terminus geometry
  derived from surface elevation minus seafloor depth. This anchors the inversion
  precisely where radar cannot penetrate—crevasse-cluttered, warm-ice, deep-valley
  termini—propagating accurate bed depths upstream into regions with no radar coverage.
  The constraint exploits the simple identity H_front = surface_elevation − bathymetry,
  turning an otherwise unconstrained boundary into a hard data point.
counterfactual: Without bathymetry constraints at calving fronts, the mass conservation
  inversion remains poorly constrained near glacier termini where radar cannot reach,
  leaving 30–100% of marine-terminating glaciers' exposure to warm Atlantic Water
  unknown. The inversion drifts freely at exactly the locations that control grounding
  line stability and retreat risk.
enabling_conditions:
- Newly collected multibeam echo sounding bathymetry from 30 sources including NASA
  OMG mission covering west and southeast Greenland fjords
- Dense radar ice thickness compilations (>580,000 km flight tracks from CReSIS/Operation
  IceBridge and five other surveys) providing interior constraints
- High-resolution 150 m satellite velocity vectors (2008–2009) enabling mass conservation
  inversion in fast-flowing coastal regions
- RACMO 2.3 surface mass balance and altimetry-derived thickening/thinning rates supplying
  the remaining mass conservation terms
- Simple geometric identity (H_front = surface_elev − bathymetry) converting ocean
  depth into an ice thickness boundary condition
problem_structure:
  objects: A 2D/3D scalar field of ice thickness H(x,y) over Greenland's bed and fjord
    floor, constrained by sparse point measurements (radar flight lines), boundary
    observations (multibeam bathymetry at calving fronts), and physical laws (mass
    conservation linking thickness, velocity, accumulation, and elevation change).
  unknown: The complete bed topography and ocean bathymetry map at 150 m horizontal
    resolution, i.e., the subglacial and submarine elevation field B(x,y) = S(x,y)
    − H(x,y) everywhere around Greenland's margins.
  constraints: Ice thickness must satisfy the mass conservation equation ∂H/∂t = accumulation
    − divergence of flux (where flux depends on H, velocity, and slope). Radar thickness
    observations are available only along flight lines. Bathymetry observations exist
    only in surveyed fjords. The ice/ocean interface must be seamless. Surface elevation
    is known from satellite DEMs.
  objective: Minimize a cost function combining misfit to observed radar thickness
    along flight lines, misfit to bathymetry-constrained terminus thickness at calving
    fronts, and a regularization penalty, then interpolate to fill gaps.
  regime: Continental-scale (~1.7 million km²) with 150 m grid resolution, combining
    sparse point data (radar lines, bathymetry casts) with dense areal data (satellite
    velocity, DEM, mass balance) in a regime where direct observation covers less
    than 10% of the domain.
  invariants: Total ice volume (integrated thickness) is conserved under mass conservation.
    The bed elevation is continuous across the grounding line. Mass conservation must
    hold along flow paths connecting interior radar lines to terminus boundaries.
failed_attempts:
- approach: Kriging-only interpolation of radar ice thickness (Bamber et al. 2013)
    with IBCAO v3 for ocean bathymetry
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Kriging relies entirely on radar flight lines as point measurements,
    but no radar-derived ice thickness measurement was available within 50 km of many
    glacier termini due to crevasse clutter, warm ice preventing signal penetration,
    and sidewall reflectors in deep valleys, leaving the most critical ocean-ice interaction
    zones completely unconstrained.
  span: s:007
- approach: Mass conservation inversion without bathymetry boundary constraints (BedMachine
    v2)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The mass conservation inversion's accuracy degrades along flow away
    from radar lines, and without bathymetry data at calving fronts the inversion
    was poorly constrained in exactly the regions that matter most for ocean-ice interaction,
    making terminus bed depths non-identifiable from interior radar data alone.
  span: s:013
- approach: RTopo-2 using BedMachine v2 mass conservation for grounded ice but IBCAO
    for ocean bathymetry
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: RTopo-2 inherited the unconstrained terminus problem from BedMachine
    v2 for grounded ice and relied on the coarse IBCAO global bathymetry grid for
    ocean regions, providing no fjord-scale bathymetry constraints at calving fronts
    where warm Atlantic Water penetration determines glacier stability.
  span: s:021
operator_interface:
  requires:
  - A sparse set of direct observations along known flight/measurement lines
  - A physical conservation law (mass, momentum, etc.) that relates the unobserved
    interior to boundary conditions
  - At least one independent boundary measurement type (e.g., bathymetry) that constrains
    the field where direct observations are absent
  - A secondary interpolation method (kriging, spline) for regions too far from any
    constraint
  produces:
  - A seamless, gap-free field estimate at uniform resolution spanning observed and
    unobserved regions
  - Quantified uncertainty bounds derived from residual misfit between model and observations
  - Boundary-anchored interior estimates whose accuracy degrades with distance from
    nearest constraint
  conflicts_with:
  - Regions where both direct observations and boundary constraints are simultaneously
    absent (interior remains unconstrained)
  - Regions where the physical conservation law is violated by unmodeled processes
    (e.g., basal sliding regime shifts)
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A variational cost function minimizes misfit between a physics-constrained
    model field and sparse direct observations, augmented by a boundary-constraint
    penalty term that anchors the solution at locations where direct observations
    are structurally impossible but an independent measurement type provides a proxy
    constraint.

    '
  before_state: 'A spatial field governed by a known conservation law, with sparse
    direct observations along measurement lines and a structural data gap at boundaries
    where the direct measurement modality cannot penetrate (due to clutter, attenuation,
    or geometric obstruction).

    '
  obstacle: 'The direct measurement modality is physically blocked at the domain boundary
    (e.g., surface crevasses scatter radar, warm ice attenuates signal, sidewall geometry
    confuses interpretation), leaving the conservation-law inversion underdetermined
    precisely at the boundary where it most strongly constrains the interior.

    '
  transformation: 'Augment the standard variational cost function J = ||H_model −
    H_obs||² + λ·regularization with an additional penalty term λ_b·||H_model − H_boundary||²
    evaluated at the structurally unobservable boundary, where H_boundary is derived
    from an independent measurement modality (e.g., bathymetry subtracted from surface
    elevation). The combined cost function is then minimized over the full domain,
    propagating boundary information upstream into the data-gap region.

    '
  invariant_exploited: 'Mass (or equivalent scalar) conservation provides a deterministic
    relationship between the field at the boundary and the field throughout the interior
    along flow paths; the boundary value therefore carries non-redundant information
    about the entire upstream domain.

    '
  cost_paid: 'Requires an independent second measurement modality at the boundary
    (e.g., multibeam bathymetry) that is itself spatially sparse; regions lacking
    both modalities remain unconstrained. The regularization weight λ_b must be tuned,
    and the method degrades gracefully (not catastrophically) when boundary data are
    absent, reverting to the unconstrained inversion.

    '
  preconditions:
  - A conservation law (mass, momentum, charge) that deterministically relates boundary
    values to interior values along known transport pathways
  - At least one independent, spatially sparse measurement modality available at the
    structurally unobservable boundary
  - Direct observations (of any quality) available in the interior to anchor the conservation-law
    inversion away from the boundary
  - A secondary interpolation scheme (kriging, spline, natural neighbor) to fill regions
    beyond the reach of both direct and boundary constraints
  failure_modes:
  - Both direct observations and boundary measurements are simultaneously absent in
    a region, leaving the conservation-law inversion unconstrained and the field purely
    interpolated
  - The conservation law is locally violated by unmodeled physics (e.g., sudden basal
    lubrication, geothermal melt), causing the boundary constraint to propagate incorrect
    interior values
  - The independent boundary measurement modality has systematic bias (e.g., acoustic
    shadow in bathymetry), which is amplified by the penalty term into the interior
    solution
sources:
- id: PMC-5726375
  title: 'BedMachine v3: Complete Bed Topography and Ocean Bathymetry Mapping of Greenland
    From Multibeam Echo Sounding Combined With Mass Conservation'
  url: https://doi.org/10.1002/2017gl074954
solves:
- P-bedmachine-v3-complete-bed-topography-and-ocean-bathymet
uses:
- variational_cost_function_with_observational_constraints
- boundary_condition_anchoring_of_interior_field
- multiscale_heterogeneous_data_fusion
breaks_obstacle:
- unconstrained_interior_from_sparse_boundary_data
- radar_clutter_at_termini_blocks_direct_measurement
- heterogeneous_data_hierarchy_without_seamless_merge
depends_on: []
combines_with:
- W2883478268
provenance:
  memory_snapshot_sha: 9cd07c2515f9
  domain_engineer:
    role: eng-07
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.4
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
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

- **One-Sentence Insight:** By fusing newly collected multibeam echo sounding bathymetry with a mass conservation inversion of radar ice-thickness data, BedMachine v3 produces a seamless 150 m resolution bed topography and ocean bathymetry map of Greenland that reveals 2–4 times more glaciers grounded below 200 m than previous mappings, raising the total sea level rise potential to 7.42 ± 0.05 m [s:002][s:003].
- **The Trick:** The key trick is to include fjord bathymetry measurements directly in the mass conservation cost function as a boundary constraint at glacier calving fronts, forcing the modeled ice thickness to match the observed terminus geometry and propagating accurate bed depths upstream into regions where radar data are absent [s:013].
- **Counterfactual:** Without bathymetry constraints at calving fronts, the mass conservation inversion remains poorly constrained near glacier termini—precisely where radar cannot penetrate due to crevasse clutter, warm ice, and sidewall reflectors—leaving 30–100% of marine-terminating glaciers' exposure to Atlantic Water unknown [s:007][s:031].

## 1. What Was the Problem?

Greenland's subglacial bed topography and fjord bathymetry are primary controls on ice flow dynamics, grounding line migration, calving behavior, and subglacial drainage patterns [s:002]. Fjord bathymetry specifically regulates how far warm Atlantic Water (AW, typically found deeper than 200–300 m below sea level) can penetrate inland and undercut marine-terminating glaciers, driving enhanced melt, calving, retreat, and flow acceleration [s:004]. Prior to this work, bed topography remained extremely difficult to map along Greenland's coastal margins because radar-derived ice thickness data of sufficient quality were lacking near calving fronts, and fjord bathymetry measurements were often scarce or nonexistent [s:007]. In many cases, no radar-derived ice thickness measurement was available within 50 km of glacier termini, despite these being the most critical regions for ice sheet models [s:007]. The problem was therefore both a data gap and a physical constraint gap: without knowing whether sills block or admit AW, and without knowing whether beds are prograde or retrograde inland, predictions of glacier retreat and sea level rise carried enormous uncertainty [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Radar sounders detect the ice/bed interface only at nadir beneath the aircraft, but glacier termini present three fundamental obstacles: (1) high density of surface crevasses that reflect off-nadir radar signal (surface clutter), (2) warmer ice that potentially prevents the radar signal from reaching the bed due to water pockets, and (3) deep valleys that make interpretation of radar echograms difficult due to sidewall reflectors [s:007]. Previous products like Bamber et al. (2013) relied solely on kriging for bed topography under the ice sheet and IBCAO v3 for ocean bathymetry, with no bathymetry constraints at calving fronts [s:021]. RTopo-2 used mass conservation products from BedMachine v2 for grounded ice but still relied on IBCAO for ocean bathymetry [s:021]. The mass conservation method's accuracy degrades along flow away from radar lines, and without bathymetry data at termini, the inversion was poorly constrained in exactly the regions that matter most for ocean-ice interaction [s:007][s:013]. In southeast Greenland specifically, glaciers are on average ~1,000 m higher than in the west, carved through mountain ranges into deep, highly entrenched valleys, making them particularly difficult to sound by radar [s:027].

## 3. What Solution Worked

The solution combines three elements: (1) newly collected multibeam echo sounding (MBES) bathymetry data from 30 different sources including NASA's Oceans Melting Greenland (OMG) mission, (2) an improved mass conservation (MC) approach that incorporates bathymetry measurements directly into the cost function as a boundary constraint at calving fronts, and (3) high-resolution satellite-derived inputs including 150 m velocity vectors, RACMO 2.3 surface mass balance, and altimetry-derived thickening/thinning rates [s:008][s:012][s:013]. The MC cost function minimizes misfit between modeled ice thickness H (satisfying mass conservation) and observed radar thickness H_obs along flight lines, plus a regularization term, while a second term forces the MC ice thickness to match the ice front thickness estimated by subtracting surface elevation from ocean bathymetry at the terminus [s:013]. For 70% of glaciers remapped with this bathymetry constraint, the bed estimate from BedMachine v2 (without bathymetry) was within 100 m of actual bathymetry measurements [s:013]. The final product achieves 150 m horizontal resolution with seamless transitions across the ice/ocean interface [s:002][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Compile radar ice thickness data** from six sources (CReSIS/Operation IceBridge with >580,000 km of flight tracks, HiCARS, PARIS, AWI, DTU, UU) collected between 1993 and 2016, providing the primary constraint on ice thickness along flight lines [s:009].
2. **Compile multibeam echo sounding bathymetry** from 30 sources including OMG along west and southeast Greenland, Slabon et al. along the northwest coast, and complete mapping of Petermann Fjord and Hall Basin by the Swedish icebreaker Oden [s:011].
3. **Apply mass conservation inversion** combining radar thickness, 150 m satellite velocity data (2008–2009), RACMO 2.3 surface mass balance (1960–1989 average), and altimetry-derived thickening/thinning rates (2003–2006) to solve for ice thickness satisfying mass conservation [s:012].
4. **Add bathymetry constraint to the MC cost function** at glacier calving fronts, forcing modeled ice thickness to match terminus thickness estimated by subtracting surface elevation from ocean bathymetry—this anchors the inversion where radar data are absent [s:013].
5. **Apply MC primarily where ice velocities exceed 50 m/yr** (coastal fast-flow regions where MC is most reliable), increasing the surface area mapped with MC by 44% since BedMachine v2, primarily along the east coast [s:014].
6. **Fill interior regions with kriging** applied 5 km away from MC maps, using all MC results as additional point measurements [s:015].
7. **Deduce subglacial topography** by subtracting ice thickness from the GIMP surface digital elevation model (nominal date 2007), then combine with bathymetry data in fjords using natural neighbor interpolation [s:016].
8. **Use synthetic fjord bathymetry** in uncharted or poorly charted fjords, enforcing a parabolic across-flow profile consistent with bed depth at glacier termini and guided by available measurements [s:016].
9. **Merge with RTopo-2/IBCAO** at 50 km from the coast to produce a complete seamless map at 150 m horizontal resolution on a Polar Stereographic North projection [s:016][s:017].

## 5. Concrete Walkthrough / Core Equation

The core mass conservation cost function balances three terms: misfit to observed radar thickness along flight lines, misfit to bathymetry-constrained terminus thickness, and a regularization penalty [s:013]. Here is a concrete toy example demonstrating the bathymetry constraint term: given a glacier terminus where surface elevation is 150 m above sea level and multibeam bathymetry shows the seafloor at −400 m below sea level, the ice front thickness must equal surface elevation minus bathymetry (i.e., 150 − (−400) = 550 m). The MC solution is forced toward this value at the terminus. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy scenario: glacier terminus cross-section
# Surface elevation at terminus (m above sea level)
surface_elev = 150.0

# Ocean bathymetry at terminus (m below sea level, negative)
bathymetry = -400.0

# Ice front thickness from bathymetry constraint:
# H_front = surface_elev - bathymetry
H_front = surface_elev - bathymetry  # = 150 - (-400) = 550 m

# Verify the constraint identity
assert H_front == 550.0, "Bathymetry constraint: H_front = s - b"

# Toy MC cost function at terminus (single point)
# J = (H_model - H_obs)^2 + lambda * (H_model - H_front)^2
H_model = 520.0  # current MC estimate
H_obs = None     # no radar measurement at terminus (the whole point!)
lam = 1.0        # regularization weight

# Without bathymetry constraint (H_obs only, but H_obs is None → unconstrained)
# With bathymetry constraint:
J_with_bath = lam * (H_model - H_front)**2  # = 1.0 * (520 - 550)^2 = 900

# Gradient pushing H_model toward H_front
dJ_dH = 2 * lam * (H_model - H_front)  # = 2 * 1.0 * (-30) = -60
# Negative gradient means H_model should increase toward 550 m

assert J_with_bath == 900.0
assert dJ_dH == -60.0
```

## 6. Verification & Where It Breaks

The new map is validated against multibeam echo sounding data at calving fronts: for 70% of glaciers remapped with bathymetry constraints, the BedMachine v2 estimate (without bathymetry) was within 100 m of actual measurements, which was less than the error estimate [s:013]. The total ice volume of 2.99 ± 0.02 × 10⁶ km³ yields a sea level rise potential of 7.42 ± 0.05 m, only 7 cm larger than previous estimates by Stocker et al. (2013), confirming internal consistency [s:020]. The map successfully explains recent calving front retreat patterns: glaciers retreating most are those resting on retrograde beds (e.g., Hayes Gletscher, Illullip Sermia), while stable glaciers sit on prograde slopes or sills (e.g., Skinfaxe, stable since at least the 1930s) [s:025][s:026][s:029]. However, the method breaks down where radar data are insufficient to constrain MC and bathymetry is unavailable: east Greenland between Storstrømmen and north of the Geikie Plateau remains underconstrained, and many fjords rely on synthetic bathymetry [s:032]. The true horizontal resolution varies from 150 m (MBES regions) to 400 m (MC regions) to ~1,000 m (kriging/RTopo-2/gravity inversion regions), meaning fine-scale features in poorly sampled areas carry higher uncertainty [s:017].
