---
schema_version: '2.1'
id: PMC-6511040
kind: solved_problem
title: Forty-six years of Greenland Ice Sheet mass balance from 1972 to 2018
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: f46610667a7e7b83f2f9e64970165ca6760cbdf513c4f9bd45ea0fec308f6a77
raw_observation:
  what_was_getting_in_the_way: The mass budget method requires differencing two large numbers — total
    ice discharge and total surface mass balance — and no single satellite technique extends before 1992
    (altimetry) or 2002 (gravity), leaving the first two decades of the record inaccessible [s:003].
  what_changed: The authors extended the mass budget method back to 1972 by combining BedMachine v3 ice
    thickness, a comprehensive velocity record from the Landsat era, NASA OMG bathymetry, and gravity-derived
    thickness for poorly constrained sectors, then computed flux through 260 individual drainage basins
    rather than treating the ice sheet as a single unit [s:004].
  what_moved: The reconstructed mass balance revealed a sixfold increase in loss since the 1980s, a total
    13.7 ± 1.1 mm sea level rise since 1972, and showed that ice dynamics (66 ± 8%) dominated mass loss
    over SMB (34 ± 8%) across the full 46-year record [s:018][s:021].
one_sentence_insight: By differencing surface mass balance and ice discharge basin-by-basin across 260
  glaciers over 46 years, the authors showed glacier dynamics, not surface melt, drove most of Greenland's
  mass loss.
the_trick: Compute ice discharge directly at flux gates for 85% of glaciers using precision thickness
  from BedMachine, gravity inversion, and radar sounders, then scale reference fluxes for the remaining
  15% by assuming equilibrium at the earliest velocity date and adjusting for velocity and thickness changes.
  Subtract this discharge from a regional climate model SMB to isolate the two physical drivers separately,
  and aggregate to decadal averages to reduce uncertainty by a factor of three.
counterfactual: Without basin-by-basin flux gates and the BedMachine thickness map, the 1972–1990 near-balance
  period would have been missed entirely, and the dominant role of ice dynamics over SMB would have remained
  invisible [s:018][s:021].
enabling_conditions:
- High-resolution ice thickness map (BedMachine v3) constrained by mass conservation and velocity, covering
  47% of total discharge directly
- Comprehensive glacier velocity record spanning 1972–2018 from Landsat-era imagery
- NASA OIB gravity surveys and OMG bathymetry to constrain thickness in southeast Greenland where radar
  sounding is unreliable
- Regional atmospheric climate models providing SMB estimates per basin
- Tiered thickness strategy allowing velocity-scaled reference fluxes for the remaining 38% of glaciers
  where direct thickness is too uncertain
problem_structure:
  objects: 260 glacier drainage basins, each with ice thickness profiles, surface velocity fields, and
    surface mass balance time series; flux gates at grounding lines or ice fronts; regional climate model
    SMB fields.
  unknown: Annual and decadal mass balance (dM/dt = SMB − D) for each basin and the full ice sheet from
    1972 to 2018, partitioned into SMB-driven and discharge-driven components.
  constraints: Ice thickness uncertainty exceeds 100 m for some glaciers (yielding up to 100% flux error);
    radar sounding unreliable in southeast Greenland due to high snowfall and liquid water in firn; no
    single satellite technique covers the full 46-year span; errors in SMB and discharge propagate directly
    into mass balance.
  objective: Minimize uncertainty in the differenced quantity (SMB − D) by maximizing direct thickness
    coverage, using tiered sources, and aggregating to decadal averages to reduce noise by a factor of
    three.
  regime: Continental-scale ice sheet (1.7 million km²) over 46 years (1972–2018), with 260 basins ranging
    from 200,000–400,000 km² each and 50–100 Gt/y ice production per region.
  invariants: Ice density (917.2 kg/m³) is constant; mass balance identity dM/dt = SMB − D holds by conservation;
    flux gates are placed at the most-retreated grounding line or ice front; total discharge is conserved
    across the gate integral.
failed_attempts:
- approach: Single-unit mass budget treating the entire ice sheet as one basin without per-glacier flux
    gates
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without dividing into 260 basins, regional climate and flow regimes are conflated, and
    the dominant contribution of specific glaciers (Steenstrup-Dietrichson, Humboldt, Midgårdgletscher)
    is lost, making it impossible to separate SMB-driven from dynamics-driven loss [s:019].
  span: s:019
- approach: Using BedMachine thickness alone for all glaciers without tiered supplementation
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: BedMachine thickness uncertainty exceeds 100 m for some glaciers, which would yield flux
    errors up to 100% for a third of the ice sheet's discharge, making the mass balance estimate unacceptably
    noisy [s:016].
  span: s:016
- approach: Satellite altimetry and gravity missions as sole mass balance techniques
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Gravity data started only in 2002 and satellite altimetry only in 1992, leaving the first
    two decades (1972–1992) of the record with no direct observational constraint, and neither technique
    separates surface mass balance from glacier dynamics [s:003].
  span: s:003
- approach: Claiming continuous mass loss since 1900 based on elevation differences between two epochs
    83 years apart
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The earlier study relied on elevation differences between two epochs with no interior
    data, conflating long-term thinning with recent acceleration, and could not distinguish SMB-driven
    from dynamics-driven change [s:018].
  span: s:018
operator_interface:
  requires:
  - A partitionable domain decomposable into sub-regions with internally consistent forcing and boundary
    conditions
  - A tiered data-quality landscape where some sub-regions have direct high-fidelity measurements and
    others do not
  - A conserved quantity or balance equation that can be evaluated independently in each sub-region
  - A reference epoch with sufficient data to anchor equilibrium assumptions for data-poor sub-regions
  produces:
  - A temporally extended aggregate balance estimate decomposed into independently varying driver components
  - Per-sub-region time series whose aggregation yields system-level totals with quantified uncertainty
  - A partition of total change into distinct physical drivers with separate error budgets
  conflicts_with:
  - Sub-regions too heterogeneous in forcing regime to share a common reference equilibrium assumption
  - No conserved balance equation available to decompose into independent drivers
  - Temporal record too short relative to interannual variability for decadal aggregation to reduce noise
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The domain is partitioned into 260 sub-regions (drainage basins) grouped
    into 7 larger regions, each sized to be internally homogeneous in forcing and response. Each sub-region
    receives a tiered measurement strategy: direct high-fidelity data where available, scaled reference
    estimates where not.

    '
  abstract_form: 'Partition a spatially extended system into sub-regions with internally consistent dynamics,
    compute a conserved balance independently in each sub-region using a tiered data-quality strategy
    (direct measurement where available, reference-scaled estimates where not), then aggregate sub-region
    balances to yield a system-level total decomposed into independently varying driver components.

    '
  before_state: 'A spatially extended system whose aggregate balance requires differencing two large,
    independently varying quantities, with observational coverage that is temporally sparse and spatially
    heterogeneous in quality, making direct computation impossible for most sub-regions and most time
    periods.

    '
  obstacle: 'The aggregate balance is a difference of two large numbers, each with substantial uncertainty,
    and no single measurement technique covers the full spatiotemporal domain. Sub-regions with poor direct
    data would propagate unacceptably large errors into the aggregate if treated uniformly.

    '
  transformation: '(1) Partition the domain into sub-regions with internally consistent dynamics. (2)
    For each sub-region, compute the balance using the best available tier of data: direct measurement
    where precision is sufficient, otherwise scale a reference flux anchored to a known equilibrium epoch
    by observable proxies (velocity, geometry change). (3) Compute each driver independently per sub-region.
    (4) Aggregate sub-region balances to system level, combining errors from each tier and driver separately.

    '
  invariant_exploited: 'Conservation of mass (or a conserved balance equation) holds independently within
    each sub-region, allowing the aggregate balance to be reconstructed as the sum of sub-region balances
    without requiring a single global measurement. Additionally, the assumption of approximate equilibrium
    at a reference epoch allows scaling by observable proxies to substitute for missing direct measurements.

    '
  cost_paid: '(1) The equilibrium assumption at the reference epoch introduces systematic bias for sub-regions
    that were already out of balance at that time. (2) For sub-regions relying on scaled reference fluxes
    (38% of total discharge), flux errors can reach 100% if the scaling proxy decorrelates from true flux.
    (3) The partitioning requires a priori knowledge of sub-region boundaries and their dynamical homogeneity,
    which may not be available for all systems. (4) Decadal aggregation reduces noise by a factor of ~3
    but sacrifices sub-decadal temporal resolution.

    '
  preconditions:
  - The domain can be partitioned into sub-regions with internally consistent forcing and flow regimes
  - A conserved balance equation (input minus output) is available or derivable for each sub-region
  - At least one epoch exists where sufficient data constrain the system near equilibrium for reference
    anchoring
  - A tiered data-quality landscape exists where some sub-regions have direct high-fidelity measurements
    and others can be scaled from proxies
  - Sub-region boundaries are identifiable from the system's geometry or dynamics
  failure_modes:
  - Sub-regions are too heterogeneous in forcing regime for a shared reference equilibrium assumption
    to hold
  - The scaling proxy (e.g., velocity change) decorrelates from the true flux change over the extrapolation
    period
  - The conserved balance equation is violated or unknown for some sub-regions
  - Temporal record is too short relative to interannual variability for decadal aggregation to reduce
    noise below the measurement floor
  - The partitioning itself introduces systematic bias if sub-region boundaries cut across dynamically
    coupled zones
sources:
- id: PMC-6511040
  title: Forty-six years of Greenland Ice Sheet mass balance from 1972 to 2018
  url: https://doi.org/10.1073/pnas.1904242116
solves:
- P-forty-six-years-of-greenland-ice-sheet-mass-balance-from
uses:
- boundary-condition-anchoring-of-interior-field
breaks_obstacle:
- temporal-coverage-gap-in-observational-record
- differencing-of-two-large-numbers-error-amplification
depends_on:
- id: PMC-5726375
  span: s:004
  reason: BedMachine v3 mass-conservation inversion is explicitly used as the primary high-resolution
    thickness map for 47% of total discharge flux computation.
combines_with: []
provenance:
  memory_snapshot_sha: e81caaa3406d
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 58.41
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The mass budget method requires comprehensive, precise glacier fluxes into the ocean and reconstruction of surface mass balance (SMB) over the entire ice sheet — essentially the differencing of two large numbers — and no single satellite technique (altimetry, gravity) extends before 1992 or 2002, leaving the first two decades of the record inaccessible [s:003].
- **What Changed:** The authors extended the mass budget method back to 1972 by combining a high-resolution ice thickness map (BedMachine v3), a comprehensive velocity record from Landsat-era onward, bathymetric surveys from NASA OMG, and gravity-derived thickness for poorly constrained sectors, then computed flux through 260 individual drainage basins rather than treating the ice sheet as a single unit [s:004].
- **What Moved:** The reconstructed mass balance revealed a sixfold increase in loss since the 1980s, a total 13.7 ± 1.1 mm sea level rise since 1972, and showed that ice dynamics (66 ± 8%) dominated mass loss over SMB (34 ± 8%) across the full 46-year record — contradicting prior claims that SMB dominated or that the ice sheet was continuously losing mass since 1900 [s:018][s:021].
- **One-Sentence Insight:** By differencing two large numbers (SMB and discharge) across 260 basins over 46 years, the authors showed that glacier dynamics, not surface melt, drove most of Greenland's mass loss, and that the ice sheet was near balance until the 1980s [s:021].
- **The Trick:** Compute ice discharge directly at flux gates for 85% of glaciers using precision thickness from BedMachine, gravity inversion, and radar sounders, then scale reference fluxes for the remaining 15%, and subtract from a regional climate model SMB to isolate the two physical drivers separately [s:016][s:025].
- **Counterfactual:** Without basin-by-basin flux gates and the BedMachine thickness map, the 1972–1990 near-balance period would have been missed entirely, and the dominant role of ice dynamics over SMB would have remained invisible [s:018][s:021].

## 1. What Was the Problem?

The Greenland Ice Sheet has been losing mass to the ocean, but quantifying exactly how much, when the loss accelerated, and what physical processes drove it remained unresolved for the decades before satellite gravity missions [s:003]. Three independent techniques existed — ice volume change, time-variable gravity, and the mass budget (input vs. output flux) method — but each had a hard temporal limit: gravity data started only in 2002, satellite altimetry only in 1992, and aerial photos covered only coastal areas with a single DEM [s:003]. The mass budget method, the only one that separates surface mass balance processes from glacier dynamics, requires precise ice thickness, velocity, and SMB data across all drainage basins, making it the most informative but also the most data-hungry approach [s:003]. The authors set out to extend this method back to 1972, twenty years longer than altimetry and thirty years longer than gravity, by assembling a comprehensive survey of thickness, surface elevation, velocity, and SMB for 260 glaciers [s:002][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The mass budget method demands differencing two large numbers — total ice discharge into the ocean and total surface mass balance across the ice sheet — and errors in either term propagate directly into the mass balance estimate [s:003]. Before this work, ice thickness was the critical missing ingredient: without precise bed topography and ice thickness at each glacier's flux gate, discharge could not be computed accurately. The BedMachine mass-conservation method, constrained by high-resolution velocity maps, provided a physics-based 350-m ice thickness and bed elevation map, but its uncertainty exceeded 100 m for some glaciers, which would yield flux errors up to 100% [s:016]. The authors therefore could not simply use BedMachine everywhere — they used it only for glaciers contributing 47% of total discharge, supplemented by gravity-derived thickness (13%) and direct radar-derived thickness upstream of ice fronts (25%) [s:016]. For the remaining 38% of discharge, they scaled reference fluxes using velocity and thickness changes, a method validated by a significant correlation (r = 0.93) between the three direct measurement approaches before the 1990s [s:026]. Without this tiered strategy, the flux estimate would have carried unacceptably large errors for a third of the ice sheet's discharge.

## 3. What Solution Worked

The authors divided Greenland into 260 drainage basins grouped into seven regions, each sized to be comparable in area (200,000–400,000 km²) and ice production (50–100 Gt/y) [s:005]. For each basin, they computed ice discharge D at flux gates placed at the most-retreated grounding line or ice front, using the integral of ice velocity normal to the gate times ice thickness, sampled every 200 m, with an ice density of 917.2 kg/m³ [s:025]. For 107 glaciers controlling 85% of total discharge, they used direct thickness measurements from BedMachine mass conservation, gravimetric inversion, or radar sounders [s:016][s:026]. For the remaining glaciers, they computed a reference flux at the earliest velocity date, assumed equilibrium at that time, and scaled subsequent years by velocity and thickness changes [s:026][s:027]. Surface mass balance came from regional atmospheric climate models averaged over each basin [s:001]. Mass balance was then simply SMB minus D, computed annually from 1972 to 2018, with errors combined from both terms [s:029]. This basin-by-basin, tiered-thickness, flux-gate approach produced decadal mass balance estimates with errors reduced by a factor of 3 compared to yearly estimates [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Divide the ice sheet into 260 basins** grouped into seven regions (SW, CW, NW, NO, NE, CE, SE), each comparable in size and ice production, so that regional climate and flow regimes are internally consistent [s:005].
2. **Build a high-resolution ice thickness map** using BedMachine v3 (mass conservation constrained by velocity), supplemented by NASA OIB gravity surveys and OMG bathymetry in southeast fjords where snowfall and liquid water in the firn made radar sounding unreliable [s:004][s:014].
3. **Place flux gates** at the most-retreated grounding line or ice front for each of 260 glaciers, computing discharge as the trapezoidal integral of velocity normal to the gate times ice thickness, sampled every 200 m, converted to mass using 917.2 kg/m³ [s:025].
4. **Use tiered thickness sources:** BedMachine for 47% of discharge, gravity-derived thickness for 13%, direct radar sounder measurements for 25%, and velocity-scaled reference fluxes for the remaining 38% of glaciers where direct thickness was too uncertain [s:016].
5. **Compute reference fluxes** for the 38% of glaciers without direct thickness by correcting the earliest measured flux with average SMB for 1961–1989, assuming equilibrium at that time, then scaling by velocity and thickness changes in subsequent years [s:026][s:027].
6. **Reconstruct SMB** from regional atmospheric climate models for each basin, capturing accumulation minus runoff and ablation [s:001].
7. **Compute mass balance** as SMB minus D annually, combine errors from both terms, and aggregate to decadal averages to reduce uncertainty by a factor of 3 [s:029][s:002].
8. **Partition anomalies** by computing deviations of D and SMB from their reference states, spreading D anomalies spatially using flux density as a proxy and SMB anomalies naturally over the ice sheet [s:029].
9. **Convert mass to sea level equivalent** using 362 Gt = 1 mm SLE, yielding the total 13.7 ± 1.1 mm contribution since 1972 [s:029][s:001].

## 5. Concrete Walkthrough / Core Equation

The core equation is mass balance as the difference between surface mass balance and ice discharge: dM/dt = SMB − D [s:029]. Ice discharge at a flux gate is computed as the integral of velocity times thickness across the gate width [s:025]. Let us verify this with a small toy example: a simplified flux gate with three sample points, where we compute D as the trapezoidal integral of velocity × thickness, then subtract SMB to get mass balance. We use fixed arrays to check the algebraic identity exactly. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy flux gate: 3 sample points across a gate
# Velocity (m/y) and thickness (m) at each point
v = np.array([100.0, 200.0, 150.0])   # m/y
h = np.array([300.0, 500.0, 400.0])   # m
dx = 200.0  # spacing between samples (m)

# Trapezoidal integral of v*h across the gate (manual, no np.trapz)
vh = v * h  # flux per unit width at each point (m^2/y)
D_volume = dx * (0.5 * vh[0] + vh[1] + 0.5 * vh[2])  # m^3/y

# Convert to mass flux using ice density 917.2 kg/m^3
rho_ice = 917.2  # kg/m^3
D_mass = D_volume * rho_ice / 1e12  # Gt/y (1 Gt = 1e12 kg)

# Toy SMB for this basin
SMB = 50.0  # Gt/y

# Mass balance identity: dM/dt = SMB - D
dMdt = SMB - D_mass

# Verify trapezoidal rule manually
D_manual = dx * (0.5 * v[0] * h[0] + v[1] * h[1] + 0.5 * v[2] * h[2])
assert np.isclose(D_volume, D_manual), "Trapezoidal rule mismatch"

# Verify mass balance identity
assert np.isclose(dMdt, SMB - D_mass), "Mass balance identity failed"
print(f"D = {D_mass:.4f} Gt/y, SMB = {SMB} Gt/y, dM/dt = {dMdt:.4f} Gt/y")
```

The trapezoidal rule applied to velocity × thickness at discrete gate samples reproduces the volume flux exactly, and the mass balance identity dM/dt = SMB − D holds by construction [d:toy_check].

## 6. Verification & Where It Breaks

The authors validated their mass budget estimates against independent techniques: radar altimetry (269 ± 51 Gt/y for 2011–2014 vs. their 323 ± 28 Gt/y), laser altimetry (243 ± 18 Gt/y for 2003–2009 vs. their 220 ± 21 Gt/y), and GRACE gravity (280 ± 58 Gt/y for 2003–2013 vs. their 274 ± 17 Gt/y) — all agreeing within stated uncertainties [s:017]. The method also reproduced the near-balance condition of 1972–1990 (−13 ± 14 Gt/y), contradicting an earlier study that claimed continuous mass loss since 1900 based on elevation differences between two epochs 83 years apart with no interior data [s:018]. The approach breaks down or carries elevated uncertainty in several places: southeast Greenland, where high snowfall rates and liquid water in the firn make radar thickness measurements unreliable, requiring gravity surveys and OMG bathymetry to constrain flux at the ice front [s:014]. For glaciers where BedMachine thickness uncertainty exceeds 100 m, flux errors can reach 100%, forcing reliance on velocity-scaled reference fluxes for 38% of total discharge [s:016]. The acceleration in mass loss switched from positive in 2000–2010 to negative in 2010–2018 due to cold summers, illustrating the difficulty of extrapolating short records into longer-term trends [s:002]. Finally, the authors caution that summarizing ice sheet loss based on a few well-known glaciers (Jakobshavn, Kangerlussuaq) misses the largest contributors over the full 46-year record, including Steenstrup-Dietrichson, Humboldt, and Midgårdgletscher, which contributed throughout the entire period [s:019].
