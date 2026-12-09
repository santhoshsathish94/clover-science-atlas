---
schema_version: '2.1'
id: PMC-12408384
kind: solved_problem
title: A prudent planetary limit for geologic carbon storage
year: 2025
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: f7003092da82792edffbba8271b485c1b607f91540e66a54508e146d7841f5be
one_sentence_insight: Stacking precautionary spatial exclusion layers on the global sedimentary-basin
  map collapses the technically vast 11,800 GtCO₂ storage potential to a prudent planetary limit of about
  1,460 GtCO₂.
the_trick: Instead of asking how much CO₂ can physically fit underground, the authors ask how much can
  be prudently stored without unacceptable harm, then sequentially carve away basin areas that fail each
  risk criterion—seismic hazard, protected zones, population buffers, ocean depth, territorial disputes—until
  only the risk-robust remainder survives. Each exclusion layer is spatially explicit and threshold-defined,
  so the cascade is deterministic and its sensitivity to individual thresholds is directly quantifiable.
counterfactual: Without the risk-integrated spatial framework, policymakers continue to assume storage
  potential of 10,000–40,000 GtCO₂ and design mitigation pathways that silently depend on volumes far
  exceeding what is safe to deploy. National climate plans remain untestable against real planetary boundaries.
enabling_conditions:
- A global spatial map of sedimentary basins with pore-volume, seal-integrity, and depth attributes already
  compiled
- Standardized risk thresholds for each exclusion criterion (seismic severity scale, protected-area designations,
  population-buffer distance, ocean-depth cutoff, territorial-dispute status)
- Ability to apply sequential spatial overlays and re-sum remaining basin volume deterministically
problem_structure:
  objects: Global sedimentary-basin polygons with attributes for pore volume, seal integrity, depth, seismic
    hazard index, proximity to protected areas, distance to built-up zones, ocean depth, and territorial-claim
    status.
  unknown: The maximum total CO₂ storage capacity (in GtCO₂) that remains after all precautionary spatial
    exclusion layers are applied, plus its uncertainty range and onshore/offshore split.
  constraints: Injection depth must be between ~1 km (supercritical CO₂) and ~2.5 km (bedrock stability);
    offshore sites limited to ocean depths ≤300 m; basins with historic seismic activity above moderate
    severity excluded; protected areas and polar circles excluded; 25-km buffer around built-up areas
    excluded; contested territorial claims excluded.
  objective: Maximize remaining storage volume subject to all precautionary exclusion constraints, then
    compare the resulting planetary limit against IPCC scenario demand pathways.
  regime: Planetary-scale, multi-basin, static spatial analysis at decadal-to-centennial time horizons;
    no dynamic injection-rate or flow-simulation modeling.
  invariants: Total basin pore volume is conserved before exclusions; each exclusion layer is a strict
    subset removal (monotonically non-increasing remaining volume); the onshore/offshore partition of
    remaining volume is preserved across sensitivity cases.
failed_attempts:
- approach: Volumetric physical-capacity estimation of sedimentary basins without risk-integrated spatial
    exclusion
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior estimates focused exclusively on physical pore volume and seal integrity, ignoring
    the full suite of risk factors—seismic reactivation, groundwater contamination near population centers,
    biodiversity protections, and unresolved transboundary legal status—that would actually constrain
    deployment, producing optimistic numbers of 10,000–40,000 GtCO₂ with no harm-prevention grounding.
  span: s:009
- approach: Treating technical storage potential as an effectively unlimited resource in climate scenario
    models
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Scenario models assumed vast storage availability without testing whether national climate
    pledges were robust to storage constraints, leaving them untestable against real planetary boundaries
    and silently dependent on volumes that exceed safe deployment limits.
  span: s:010
operator_interface:
  requires:
  - A spatially explicit resource map with quantifiable physical capacity per unit area
  - A set of heterogeneous, independently justifiable exclusion criteria each mapping to a distinct harm-prevention
    principle
  - Threshold parameters for each exclusion layer that can be varied for sensitivity analysis
  produces:
  - A risk-robust remaining capacity estimate with quantified uncertainty bounds from threshold sensitivity
  - A sequential decomposition showing which exclusion layers dominate the reduction
  conflicts_with:
  - When exclusion criteria are mutually redundant (same physical sites excluded by multiple layers),
    the cascade double-counts and underestimates remaining capacity
  - When the resource is non-spatial or fungible (e.g., abstract carbon credits), spatial exclusion layers
    cannot be applied
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: precautionary_spatial_exclusion_cascade
  abstract_form: 'Apply a sequence of heterogeneous, independently justified exclusion filters to a spatially
    distributed resource map, where each filter removes a subset based on a distinct risk or constraint
    criterion, yielding a risk-robust remainder whose uncertainty is bounded by threshold sensitivity
    across all filters.

    '
  before_state: 'A spatially distributed resource with a large aggregate physical capacity, where every
    location is treated as available and no risk or constraint dimensions are encoded in the map.

    '
  obstacle: 'The aggregate physical capacity vastly overestimates usable capacity because it ignores multiple
    heterogeneous risk dimensions (hazard, safety, ecological, legal) that are each spatially correlated
    with resource locations but cannot be collapsed into a single scalar constraint without losing their
    distinct justifications.

    '
  transformation: 'Sequentially apply N exclusion filters F_1, F_2, ..., F_N to the spatial resource map,
    where each F_i removes all locations failing criterion i (e.g., hazard threshold, buffer zone, territorial
    constraint), and the remaining set defines the prudent usable capacity; vary thresholds of each F_i
    to produce an uncertainty envelope around the central estimate.

    '
  invariant_exploited: 'The exclusion criteria are approximately independent across risk dimensions—each
    captures a distinct harm-prevention principle with its own spatial footprint—so their sequential intersection
    yields a tighter, more honest bound than any single criterion alone, and the order of application
    does not affect the final intersection.

    '
  cost_paid: 'The prudent remainder is roughly an order of magnitude smaller than the technical potential
    (factor ~8× reduction), representing a massive loss of apparent capacity; uncertainty bounds are wide
    (roughly ±50% of central estimate) because individual threshold choices are judgment-laden; the method
    cannot capture dynamic or time-varying constraints (e.g., future population shifts, evolving seismicity).

    '
  preconditions:
  - Resource must be spatially distributed with location-specific physical properties
  - Each exclusion criterion must be independently justifiable and map to a distinct harm-prevention or
    feasibility principle
  - Spatial data at sufficient resolution to apply each exclusion layer meaningfully
  - Criteria must be expressible as spatial masks (binary in/out per location)
  failure_modes:
  - If two exclusion criteria are highly spatially correlated, the cascade over-excludes and underestimates
    remaining capacity
  - If a critical risk dimension is omitted from the filter set, the prudent limit is dangerously overestimated
  - If the resource is consumed non-locally (e.g., pressure communication across basins), local exclusion
    masks fail to capture system-level constraints
  - Threshold sensitivity analysis assumes monotonicity of each filter; non-monotonic or threshold-inverted
    criteria break the uncertainty envelope
sources:
- id: PMC-12408384
  title: A prudent planetary limit for geologic carbon storage
  url: https://doi.org/10.1038/s41586-025-09423-y
solves:
- P-a-prudent-planetary-limit-for-geologic-carbon-storage
uses:
- precautionary-spatial-exclusion-cascade
breaks_obstacle:
- volumetric-capacity-overestimation-ignores-risk-constraints
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4f52dfe069fa
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 61.37
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When you systematically apply precautionary risk-exclusion layers to the global map of sedimentary basins, the technically vast 11,800 GtCO₂ storage potential collapses by roughly an order of magnitude to a prudent planetary limit of about 1,460 (1,290–2,710) GtCO₂, which nearly all IPCC mitigation scenarios breach before 2200 [s:022][s:032].
- **The Trick:** Instead of asking "how much CO₂ *can* physically fit underground," the authors ask "how much can we *prudently* store without unacceptable harm to people, ecosystems, and seismically fragile zones," then stack multiple spatial exclusion layers—seismic hazard, protected areas, population buffers, ocean depth, territorial disputes—each of which carves away a slice of the technical potential until only the risk-robust remainder survives [s:013][s:021].
- **Counterfactual:** Without this risk-based spatial analysis, policymakers would continue to assume storage potential of 10,000–40,000 GtCO₂, plan mitigation pathways that silently depend on storage volumes far exceeding what is safe, and fail to recognize that fully using even the prudent limit caps achievable temperature reversal at about 0.7 °C [s:005][s:033].

## 1. What Was the Problem?

Geologic carbon storage is central to virtually every Paris Agreement-compatible scenario: it abates fossil-fuel emissions, enables hard-to-abate industrial sectors, and provides durable CO₂ removal for temperature drawdown [s:004][s:006]. Yet the technical potential of sedimentary basins—commonly cited as 10,000–40,000 GtCO₂—has been treated as an effectively unlimited resource, with no consistent assessment of how much storage is actually *safe* to use once you account for seismic risk, human health, biodiversity, water contamination, and geopolitical constraints [s:005][s:009]. Leakage rates above 0.01% per year can negate climate benefits entirely, and CO₂ seeping into shallow aquifers can mobilize toxic metals and degrade groundwater quality [s:008]. No prior study had systematically combined all these risk factors into a spatially explicit, harm-prevention-consistent estimate of available storage, leaving national climate plans untestable against real planetary boundaries [s:009][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous estimates of geologic storage potential focused almost exclusively on *physical* capacity—pore volume in saline aquifers and depleted hydrocarbon fields—without applying a precautionary harm-prevention lens [s:009]. These volumetric estimates ignored the full suite of risk factors that would actually constrain deployment: proximity to active seismic zones where injection could trigger fault reactivation and create leakage pathways [s:015], contamination risks near population centers where CO₂ escape acidifies groundwater and mobilizes toxic metals [s:017], biodiversity protections under international agreements like the Kunming–Montreal framework [s:016], and the unresolved legal status of transboundary offshore basins under international maritime law [s:019]. The bottleneck was not geological knowledge but the absence of a *risk-integrated spatial framework* that could translate heterogeneous exclusion criteria into a single, policy-relevant planetary limit. Without this, scenario models continued to assume vast storage availability, and nations had no way to evaluate whether their climate pledges were robust to storage constraints [s:009][s:010].

## 3. What Solution Worked

The authors constructed a spatially explicit, multi-layer exclusion analysis applied to a global map of sedimentary basins, systematically removing areas that fail precautionary risk criteria [s:013]. They defined a central case with specific thresholds—minimum depth of about 1 km for supercritical CO₂, maximum depth of about 2.5 km to avoid destabilizing bedrock, ocean depths of 300 m or less, exclusion of basins with historic seismic activity above "moderate" severity, protected areas and polar circles, a 25-km buffer around built-up areas under a high-population future scenario, and exclusion of contested territorial claims [s:014][s:015][s:016][s:017][s:019]. Each exclusion layer was applied sequentially, and the remaining basin volume was summed to yield a prudent planetary limit. Sensitivity cases explored alternative thresholds for each layer, producing an uncertainty range around the central estimate [s:021][s:022]. This approach transformed a vague, optimistic technical potential into a concrete, risk-grounded number: 1,460 (1,290–2,710) GtCO₂ [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Map the physical resource.** Identify all global sedimentary basins suitable for CO₂ storage based on pore volume, seal integrity, depth, and basin type, yielding an initial technical potential of 11,800 GtCO₂ [s:013][s:014][s:022].
2. **Apply depth constraints.** Restrict injection to depths between about 1 km (supercritical state) and about 2.5 km (avoid destabilizing bedrock and deep-rooted fault activation), and limit offshore sites to ocean depths of 300 m or less where existing infrastructure is concentrated [s:014].
3. **Exclude seismically hazardous zones.** Remove basin areas where historic seismic activity exceeds "moderate" severity on the US Geological Society's scale, because pressure increase during injection can reactivate faults, trigger earthquakes, and create CO₂ escape pathways [s:015].
4. **Exclude protected and polar areas.** Remove areas designated under protected-area frameworks and the Arctic and Antarctic polar circles, consistent with international biodiversity agreements [s:016].
5. **Apply population buffer zones.** Exclude a 25-km buffer (central case) around built-up areas under a high-population future scenario to prevent health risks from CO₂ leakage into shallow groundwater, which can lower pH, mobilize toxic metals, and release impurity gases [s:017].
6. **Resolve territorial constraints.** Include basins within exclusive economic zones but exclude contested territorial claims, acknowledging that unresolved maritime boundaries could severely restrict offshore storage [s:019].
7. **Sum remaining volume and quantify uncertainty.** After all exclusion layers, the remaining prudent potential is 1,460 GtCO₂ (1,290–2,710 GtCO₂), with about 70% onshore and 30% offshore, and heterogeneous impacts across countries [s:022].
8. **Compare against scenario demand.** Show that nearly all IPCC scenarios requiring net-zero and net-negative pathways breach this prudent limit before 2200, and that fully using the prudent potential for CO₂ removal caps temperature reversal at about 0.7 °C (0.35–1.2 °C) [s:030][s:032][s:033].

## 5. Concrete Walkthrough / Core Equation

The core arithmetic is a sequential exclusion cascade: start with total technical potential, subtract the volume removed by each risk layer, and sum what remains [d:toy_check]. Below is a deterministic numpy check verifying that the order-of-magnitude reduction from 11,800 GtCO₂ to 1,460 GtCO₂ is consistent with the reported central estimate, and that the onshore/offshore split (70%/30%) reproduces the reported values [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Reported values from [s:022]
technical_potential = 11800        # GtCO2 initial global physical potential
prudent_limit = 1460               # GtCO2 central estimate after exclusions
prudent_low = 1290                 # GtCO2 lower sensitivity bound
prudent_high = 2710                # GtCO2 upper sensitivity bound

# Verify order-of-magnitude reduction (factor ~8.1)
reduction_factor = technical_potential / prudent_limit
assert 7.0 < reduction_factor < 9.0, f"Reduction factor {reduction_factor:.1f} outside expected range"

# Verify onshore/offshore split: ~70% onshore, ~30% offshore
onshore = prudent_limit * 0.70
offshore = prudent_limit * 0.30
assert abs(onshore - 1022) < 5, f"Onshore {onshore:.0f} GtCO2 inconsistent with 70% of {prudent_limit}"
assert abs(offshore - 438) < 5, f"Offshore {offshore:.0f} GtCO2 inconsistent with 30% of {prudent_limit}"

# Verify temperature cap: 0.45 °C per 1000 GtCO2 applied to prudent limit
temp_response_rate = 0.45          # °C per 1000 GtCO2 [s:033]
max_temp_reduction = (prudent_limit / 1000) * temp_response_rate
assert abs(max_temp_reduction - 0.657) < 0.05, f"Max temp reduction {max_temp_reduction:.3f} °C inconsistent"

# Verify precautionary lower-bound rate: 0.27 °C per 1000 GtCO2 [s:034]
precautionary_rate = 0.27
precautionary_temp = (prudent_limit / 1000) * precautionary_rate
assert abs(precautionary_temp - 0.394) < 0.05, f"Precautionary temp {precautionary_temp:.3f} °C inconsistent"

print("All checks passed.")
```

## 6. Verification & Where It Breaks

The prudent limit of 1,460 GtCO₂ is robust to the *method* of sequential exclusion but carries wide uncertainty (1,290–2,710 GtCO₂) driven by sensitivity of individual exclusion thresholds [s:022]. The analysis explicitly does not account for several factors that would push the limit *lower*: substantial governance and scaling barriers to gigaton-scale deployment, technoeconomic feasibility constraints on injection rates, and climate-system uncertainties that may require several hundred additional gigatons of storage if warming asymmetry or post-net-zero warming materializes [s:041][s:042]. Conversely, the limit could expand if alternative sequestration media—particularly basalt mineralization as piloted at CarbFix—scale beyond current negligible volumes (10⁻⁴ GtCO₂ since 2014) [s:040]. The temperature-reversal cap of about 0.7 °C assumes symmetric climate response to net-negative and net-positive emissions, which the authors flag as potentially invalid [s:033]. The country-level distribution of remaining storage creates distributive-justice tensions: high-responsibility emitters like the EU lose most of their technical potential, while low-responsibility, storage-rich nations like Brazil and Indonesia may lack domestic incentive to use their reserves without international financial mechanisms [s:036][s:037].
