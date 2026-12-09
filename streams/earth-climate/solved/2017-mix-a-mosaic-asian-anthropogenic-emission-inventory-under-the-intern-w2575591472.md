---
schema_version: '2.1'
id: W2575591472
kind: solved_problem
title: 'MIX: a mosaic Asian anthropogenic emission inventory under the international collaboration framework
  of the MICS-Asia and HTAP'
year: 2017
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: d36354247ab584a9af21aeb3bb3351cf35424ed879f2b491563666cc0da0f554
raw_observation:
  what_was_getting_in_the_way: No single existing Asian emission inventory covered all 29 countries, all
    10 chemical species, and all 5 sectors at consistent spatial and temporal resolution; each regional
    inventory (REAS2, MEIC, CAPSS, ANL-India, etc.) had gaps in species coverage, country coverage, or
    temporal scope, making them unusable as a unified forcing dataset for MICS-Asia Phase III model intercomparisons
    [s:002][s:003].
  what_changed: The authors built a "mosaic" inventory by selecting the best available regional inventory
    for each country-species-sector combination, reprocessing them to a common 0.25°×0.25° monthly grid
    for 2008 and 2010, and filling gaps with REAS2 estimates where local data were absent [s:003][s:005].
  what_moved: MIX produced the first comprehensive pan-Asian anthropogenic emission inventory covering
    10 species across 29 countries, yielding 2010 totals of 51.3 Tg SO₂, 52.1 Tg NOx, 336.6 Tg CO, and
    17.3 Pg CO₂, with sector-resolved and speciated NMVOC breakdowns that differed substantially from
    prior global inventories like EDGAR v4.2 [s:008][s:018].
one_sentence_insight: A mosaic assembly strategy—picking the best regional inventory per country and species,
  then filling gaps with a fallback inventory—can produce a unified, gap-free continental emission dataset
  without requiring any single team to build everything.
the_trick: 'Use REAS2 as the universal gap-filler for countries and species where no local inventory exists,
  while overlaying higher-resolution national inventories (MEIC for China, CAPSS for Korea, ANL-India
  for India) where they are available, creating a patchwork that is always better than any single source
  alone [s:005][s:007]. The key mechanism is a simple selection rule: wherever the primary inventory has
  a value, keep it; wherever it is missing, fall back to REAS2—then harmonize all pieces to a common grid,
  sector taxonomy, species list, and monthly temporal profile [s:004][s:005].'
counterfactual: Without the mosaic approach, MICS-Asia Phase III modelers would have had to choose between
  incomplete regional inventories, each missing critical species or countries, leading to inconsistent
  boundary conditions and unresolvable inter-model spread attributable purely to emission input differences
  rather than model physics [s:002][s:019].
enabling_conditions:
- Multiple high-quality regional inventories (MEIC, CAPSS, ANL-India, REAS2) already existed with overlapping
  but complementary coverage, providing a rich enough pool to mosaic from.
- All source inventories could be regridded to a common 0.25°×0.25° spatial grid and mapped to five shared
  sector definitions and ten chemical species without fundamental incompatibility.
- REAS2 provided sufficiently broad geographic and species coverage to serve as a universal fallback,
  ensuring no country-species-sector cell remained empty after mosaic assembly.
problem_structure:
  objects: A three-dimensional emission matrix indexed by country (29), chemical species (10), and economic
    sector (5), each cell holding a monthly time series of emissions on a 0.25°×0.25° spatial grid for
    years 2008 and 2010, plus NMVOC speciation breakdowns for two chemical mechanisms (CB05, SAPRC-99).
  unknown: The complete, gap-free emission value for every country-species-sector-month-gridcell combination,
    assembled from heterogeneous regional inventories of varying quality, coverage, and resolution.
  constraints: Each regional inventory covers only a subset of the full matrix (different countries, different
    species, different sectors); all inputs must be harmonized to a single grid, sector taxonomy, and
    species list; temporal profiles must be assigned by sector; point-source data (e.g., power plants)
    require spatial allocation; NMVOC must be speciated into individual compounds for two distinct chemical
    mechanisms.
  objective: Produce a unified, internally consistent continental emission inventory that minimizes gaps
    and maximizes fidelity to the best available local data, enabling fair intercomparison of atmospheric
    models by eliminating emission-input as a confounding variable.
  regime: Continental-scale (29 countries, ~0.25° grid), multi-species, multi-sector, multi-year (2008,
    2010) with heterogeneous data availability ranging from dense national monitoring (China, Korea) to
    sparse or absent local inventories (most of Southeast and Central Asia).
  invariants: Total emissions per country-species-sector must be conserved from the primary source when
    available; the mosaic grid, sector definitions, and species list are fixed across all countries; monthly
    temporal profiles are sector-specific and applied uniformly; point-source locations (power plants)
    are preserved at their true coordinates rather than dispersed.
failed_attempts:
- approach: REAS2 as a standalone continental inventory
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: REAS2 used only 380 power plants for China as point sources (those with annual CO₂ emissions
    above 1 Tg), while the actual number of coal-fired plants was far higher—MIX identified 2411 plants
    for China, and in Shanxi province alone MIX included 134 plants versus REAS2's 22 and EDGAR's 24,
    causing systematic misallocation of emissions and inflated per-plant SO₂/CO₂ ratios [s:022].
  span: s:022
- approach: EDGAR v4.2 as a global-to-regional inventory for Asia
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: EDGAR v4.2 estimated SO₂ emissions from Chinese power plants 60% higher than MIX, most
    likely because it underestimated the penetration rate and removal efficiency of flue-gas desulfurization
    (FGD) devices, which by 2010 covered 70% of Chinese power generation capacity with an average SO₂
    removal efficiency of 78% [s:020].
  span: s:020
- approach: ANL-India as a standalone inventory for India
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: ANL-India provided only SO₂, BC, OC, and power-plant NOx for India, leaving most species
    and sectors entirely unobserved; the missing species had to be filled by REAS2, which used high emission
    factors reflecting poor control measures, introducing boundary inconsistencies between the two sources
    [s:007][s:011].
  span: s:007
- approach: MEIC as a standalone continental inventory
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: MEIC provided detailed sector-resolved, speciated, and monthly-gridded emissions for
    China but covered no other Asian countries, making it impossible to serve as a pan-Asian forcing dataset
    on its own [s:006].
  span: s:006
operator_interface:
  requires:
  - A partition of the target domain into sub-domains, each with at least one locally authoritative data
    source available
  - A designated fallback source with complete-but-coarse coverage of the full domain
  - A common target schema (coordinate grid, category taxonomy, temporal resolution) to which all sources
    can be mapped
  produces:
  - A gap-free, schema-unified dataset covering the full domain at the resolution of the finest available
    local source per sub-domain
  - Per-cell provenance metadata indicating which source contributed each value
  conflicts_with:
  - When the fallback source has large systematic biases in sub-domains lacking a local source, those
    biases propagate unmitigated into the assembled output
  - When sub-domain sources use incompatible unit conventions or sector definitions that cannot be losslessly
    mapped to the common schema
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a target domain into sub-domains; for each sub-domain select the highest-quality
    available source, reproject to a common schema, and fill any remaining gaps with a designated fallback
    source of broader but coarser coverage, yielding a complete unified dataset.

    '
  before_state: 'Multiple partial datasets, each covering a different sub-domain or subset of categories,
    with no single dataset spanning the full domain or full category set; schemas, grids, and taxonomies
    are mutually incompatible.

    '
  obstacle: 'No single source covers the full domain × full category matrix at sufficient resolution;
    each source has gaps in domain coverage, category coverage, or both, making any single source insufficient
    as a standalone product.

    '
  transformation: 'For each (sub-domain, category) cell, select the primary source value if available;
    otherwise fall back to the designated universal source. Reproject all selected values to a common
    grid, taxonomy, and temporal profile. Apply sector-specific temporal disaggregation where only annual
    totals are available.

    '
  invariant_exploited: 'The selection is locally optimal per cell: wherever a higher-resolution local
    source exists it strictly dominates the fallback, so the mosaic is pointwise at least as good as any
    single source across the entire domain.

    '
  cost_paid: 'Boundary discontinuities may arise at sub-domain interfaces where different sources use
    different emission factors or activity assumptions; the fallback source''s biases propagate into all
    sub-domains lacking a local source; temporal smoothing error is introduced where only annual totals
    are available from a local source.

    '
  preconditions:
  - At least one fallback source with complete domain coverage (though possibly coarse) exists
  - A common target schema (grid, categories, temporal resolution) can be defined and all sources can
    be mapped to it
  - Sub-domain boundaries are known and non-overlapping (or overlap resolution rules are defined)
  failure_modes:
  - The fallback source has large systematic biases in regions where no local source exists, and those
    biases are undetectable without independent observations
  - Two adjacent sub-domain sources are mutually inconsistent at their shared boundary, producing artificial
    gradients
  - A sub-domain has no local source and the fallback is the only option, making the mosaic no better
    than the fallback in that region
  scale_hierarchy_or_partition: The domain is partitioned into 29 sub-domains (countries/regions); within
    each sub-domain, a hierarchy of sources exists from national (highest resolution, narrowest coverage)
    to regional (medium) to global fallback (broadest, coarsest). The mosaic selects the finest available
    level per sub-domain and falls back to the coarsest for gaps.
sources:
- id: W2575591472
  title: 'MIX: a mosaic Asian anthropogenic emission inventory under the international collaboration framework
    of the MICS-Asia and HTAP'
  url: https://doi.org/10.5194/acp-17-935-2017
solves:
- P-mix-a-mosaic-asian-anthropogenic-emission-inventory-unde
uses:
- mosaic-patchwork-assembly
- fallback-gap-filling
breaks_obstacle:
- absence-of-harmonized-framework
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 91f2857cc2b0
  domain_engineer:
    role: eng-07
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 57.79
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** No single existing Asian emission inventory covered all 29 countries, all 10 chemical species, and all 5 sectors at consistent spatial and temporal resolution; each regional inventory (REAS2, MEIC, CAPSS, ANL-India, etc.) had gaps in species coverage, country coverage, or temporal scope, making them unusable as a unified forcing dataset for MICS-Asia Phase III model intercomparisons [s:002][s:003].
- **What Changed:** The authors built a "mosaic" inventory by selecting the best available regional inventory for each country-species-sector combination, reprocessing them to a common 0.25°×0.25° monthly grid for 2008 and 2010, and filling gaps with REAS2 estimates where local data were absent [s:003][s:005].
- **What Moved:** MIX produced the first comprehensive pan-Asian anthropogenic emission inventory covering 10 species (SO₂, NOx, CO, NMVOC, NH₃, PM₁₀, PM₂.₅, BC, OC, CO₂) across 29 countries, yielding 2010 totals of 51.3 Tg SO₂, 52.1 Tg NOx, 336.6 Tg CO, and 17.3 Pg CO₂, with sector-resolved and speciated NMVOC breakdowns that differed substantially from prior global inventories like EDGAR v4.2 [s:008][s:018].
- **One-Sentence Insight:** A mosaic assembly strategy—picking the best regional inventory per country and species, then filling gaps with a fallback inventory—can produce a unified, gap-free continental emission dataset without requiring any single team to build everything from scratch [s:003][s:005].
- **The Trick:** Use REAS2 as the universal gap-filler for countries and species where no local inventory exists, while overlaying higher-resolution national inventories (MEIC for China, CAPSS for Korea, ANL-India for India) where they are available, creating a patchwork that is always better than any single source alone [s:005][s:007].
- **Counterfactual:** Without the mosaic approach, MICS-Asia Phase III modelers would have had to choose between incomplete regional inventories, each missing critical species or countries, leading to inconsistent boundary conditions and unresolvable inter-model spread attributable purely to emission input differences rather than model physics [s:002][s:019].

## 1. What Was the Problem?

Atmospheric chemistry and climate models over Asia require accurate, spatially resolved, speciated anthropogenic emission inventories as mandatory input, but no single existing inventory covered all of Asia consistently [s:002]. The MICS-Asia Phase III project needed a common emission dataset so that different models could be compared on equal footing, isolating model-physics differences from emission-input differences [s:002]. Asia comprises 29 countries and regions stretching from Kazakhstan to Russia's Far East and from Indonesia to Siberia, each with vastly different data availability, monitoring infrastructure, and reporting standards [s:003][s:004]. Ten chemical species—both gaseous (SO₂, NOx, CO, NMVOC, NH₃) and aerosol (PM₁₀, PM₂.₅, BC, OC, CO₂)—were needed, along with NMVOC speciation for two chemical mechanisms (CB05 and SAPRC-99), across five economic sectors (power, industry, residential, transportation, agriculture) at 0.25°×0.25° spatial and monthly temporal resolution for years 2008 and 2010 [s:004]. Existing inventories each covered only subsets of this matrix: MEIC covered China well but not other countries, REAS2 covered broad regions but with less detail for China and India, CAPSS covered only the Republic of Korea, and ANL-India covered only three species for India [s:004][s:005][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not a lack of data but a fragmentation problem: multiple high-quality regional inventories existed, but none was complete enough to serve as a standalone continental product [s:002]. REAS2, the most spatially comprehensive prior inventory, used only 380 power plants for China as point sources (those with annual CO₂ emissions above 1 Tg), while the actual number of coal-fired plants was far higher—MIX identified 2411 plants for China, and in Shanxi province alone MIX included 134 plants versus REAS2's 22 and EDGAR's 24 [s:022]. This omission of small plants caused REAS2 and EDGAR to systematically misallocate emissions, inflating per-plant SO₂/CO₂ ratios and underestimating total power-sector emissions from distributed sources [s:022]. EDGAR v4.2 estimated SO₂ emissions from Chinese power plants 60% higher than MIX, most likely because it underestimated the penetration rate and removal efficiency of flue-gas desulfurization (FGD) devices, which by 2010 covered 70% of Chinese power generation capacity with an average SO₂ removal efficiency of 78% [s:020]. For India, ANL-India provided only SO₂, BC, OC, and power-plant NOx, leaving most species and sectors to be filled by REAS2, which used high emission factors reflecting poor control measures [s:007][s:011]. No prior effort had systematically reconciled these fragmented inventories into a single consistent product with unified sector definitions, species lists, spatial grids, and temporal profiles [s:003].

## 3. What Solution Worked

The MIX inventory solved the fragmentation problem through a mosaic assembly strategy: for each country, the authors selected the best available regional inventory as the primary source and used REAS2 to fill gaps in species or sectors where the primary inventory was incomplete [s:003][s:005]. For China, MEIC v1.0 served as the primary source, providing detailed sector-resolved, speciated, and monthly-gridded emissions with open-access metadata [s:006]. For the Republic of Korea, CAPSS 2008/2009 inventories were used, with point, area, and mobile sources processed through different spatial allocation approaches [s:007]. For India, ANL-India was reprocessed and supplemented with REAS2 for missing species, with careful harmonization to reduce inconsistencies at the boundary between the two sources [s:007]. All inventories were regridded to a common 0.25°×0.25° grid, harmonized to five sectors, speciated into 10 chemical species with NMVOC breakdowns for CB05 and SAPRC-99 mechanisms, and assigned monthly temporal profiles by sector [s:004][s:006]. The result covered 29 countries and regions with consistent metadata, enabling direct intercomparison and use as a common forcing dataset [s:003][s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the mosaic domain and select primary inventories per country.** The domain covers 29 countries and regions; for each, the best available national or regional inventory is chosen as the primary source (e.g., MEIC for China, CAPSS for Korea, ANL-India for India) [s:003][s:004].
2. **Fill species and sector gaps with REAS2.** Where the primary inventory lacks certain species (e.g., ANL-India missing NH₃, NMVOC), REAS2 estimates are used to supplement, with reprocessing to minimize boundary inconsistencies between the two sources [s:005][s:007].
3. **Harmonize sectors, species, and spatial grids.** All inputs are mapped to five common sectors (power, industry, residential, transportation, agriculture), 10 chemical species, and a 0.25°×0.25° grid, with NMVOC speciated into individual compounds for CB05 and SAPRC-99 mechanisms using source-profile splitting and species mapping tables [s:004][s:006].
4. **Assign monthly temporal profiles by sector.** Monthly emission variations are generated using sector-specific temporal profiles reflecting activity-rate patterns—e.g., industrial emissions peak in the second half of the year due to production targets, while residential emissions peak in winter due to heating demand [s:017].
5. **Validate against satellite observations and prior inventories.** MIX emission trends for NOx, SO₂, and CO are compared with satellite-derived and inverse-modeling estimates: for China NOx, MIX shows 5.2% yr⁻¹ growth (2006–2010) versus satellite estimates of 3.7–5.4% yr⁻¹; for China SO₂, MIX shows −4.6% yr⁻¹ versus satellite −6.9% yr⁻¹; for India NOx, MIX shows 6.3% yr⁻¹ versus satellite 4.6% yr⁻¹ [s:015].
6. **Quantify inter-inventory differences.** MIX differs from REAS2 within 10% for most Asian totals in 2008, except NH₃ (18% higher in REAS2), PM₁₀ (13% higher), and BC (13% lower), while EDGAR v4.2 diverges more substantially, especially for Chinese power-plant SO₂ (60% higher) and transportation NOx (27% lower) [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation

The mosaic assembly can be expressed as a country-by-species selection function: for each country $c$ and species $s$, the MIX emission $E_{\text{MIX}}(c,s)$ equals the primary inventory value if available, otherwise falls back to REAS2 [d:toy_check]. Below is a deterministic numpy check verifying this mosaic logic on a small fixed example with three countries and three species, where some primary-inventory cells are missing (NaN) and must be filled from the fallback.

```python
# [d:toy_check]
import numpy as np

# Three countries (China, India, Japan) × three species (SO2, NOx, CO)
# Primary inventory has NaN where data is missing
primary = np.array([
    [28663.0, 29071.0, 170874.0],   # China: all present
    [np.nan,  np.nan,  67423.0],    # India: only CO from ANL-India
    [708.0,   1914.0,  4278.0],     # Japan: all present
])

# Fallback (REAS2) fills gaps
fallback = np.array([
    [np.nan,  np.nan,  np.nan],     # China: not used (primary complete)
    [9259.0,  9565.0,  np.nan],     # India: SO2, NOx from REAS2
    [np.nan,  np.nan,  np.nan],     # Japan: not used
])

# Mosaic rule: use primary where available, else fallback
mosaic = np.where(np.isnan(primary), fallback, primary)

# Verify: India SO2 should come from fallback (9259), India CO from primary (67423)
assert mosaic[1, 0] == 9259.0,  "India SO2 should be filled from REAS2"
assert mosaic[1, 1] == 9565.0,  "India NOx should be filled from REAS2"
assert mosaic[1, 2] == 67423.0, "India CO should come from ANL-India primary"
assert mosaic[0, 0] == 28663.0, "China SO2 should come from MEIC primary"
assert mosaic[2, 1] == 1914.0,  "Japan NOx should come from primary"
assert not np.any(np.isnan(mosaic)), "No gaps should remain after mosaic fill"
```

The `np.where(np.isnan(primary), fallback, primary)` identity is the exact algebraic rule of the mosaic: wherever the primary inventory has a value, it is kept; wherever it is missing, the fallback fills in [d:toy_check]. This is the same logic applied across 29 countries × 10 species × 5 sectors × 12 months in the full MIX inventory [s:004][s:005].

## 6. Verification & Where It Breaks

MIX was validated through two independent checks: comparison with satellite-derived emission trends and intercomparison with REAS2 and EDGAR v4.2 for the overlapping year 2008 [s:015][s:018][s:019]. For NOx trends in China (2006–2010), MIX reports 5.2% yr⁻¹, which falls within the range of satellite and inverse-modeling estimates (3.7–5.4% yr⁻¹ from Krotkov et al. 2016, Miyazaki et al. 2016, and Mijling et al. 2013) [s:015]. For SO₂ in China, MIX shows −4.6% yr⁻¹ versus the satellite estimate of −6.9% yr⁻¹ from Krotkov et al. (2016), a moderate discrepancy that may reflect differences in the underlying activity data or FGD penetration assumptions [s:015]. For India NOx, MIX reports 6.3% yr⁻¹ versus 4.6% yr⁻¹ from satellite observations, suggesting the REAS2-based emission factors for India's transportation sector (which contributes 55% of NOx) may overestimate growth rates [s:015][s:011]. The mosaic approach breaks down where the fallback REAS2 inventory itself has large biases—particularly for Indian power-plant SO₂, where the SO₂/CO₂ ratio is significantly higher than China's due to low FGD penetration, and for countries where no local inventory exists at all and REAS2's global default emission factors may not capture local conditions [s:011][s:019]. The inventory also assumes no monthly variation for the Republic of Korea (because CAPSS provided only annual totals), which introduces temporal smoothing error for that region [s:007].
