---
schema_version: '2.1'
id: PMC-3346787
kind: solved_problem
title: Estimated Global Mortality Attributable to Smoke from Landscape Fires
year: 2012
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 27e4b68de2b57081b5445dee3d74b5c4dfd5432fa4027408948b300b4a00012c
one_sentence_insight: Landscape fire smoke causes roughly 339,000 premature deaths annually worldwide,
  with sub-Saharan Africa and Southeast Asia bearing the heaviest burden.
the_trick: The authors split WHO subregions into "sporadically" and "chronically" smoke-affected categories
  and applied fundamentally different concentration–response functions to each—short-term daily coefficients
  for episodic exposure and long-term annual coefficients for sustained exposure—because acute and chronic
  PM exposures have independent, non-additive health effects. For chronically affected subregions they
  set the counterfactual to the mean of the smallest 12-month running average across all exposure cells
  rather than zero, acknowledging that fire is a natural part of the earth system.
counterfactual: Without the dual sporadic/chronic classification, applying a single concentration–response
  function globally shifts total mortality estimates between 0.41× and 1.00× the principal value, because
  episodic smoke exposure in some regions is fundamentally mischaracterized as chronic (or vice versa).
  Assuming a zero counterfactual instead of a data-driven minimum inflates estimates by up to 1.54× the
  principal value, since it ignores that fire is a natural earth-system process.
enabling_conditions:
- Global 3-D chemical transport model (GEOS-Chem) with paired simulations isolating fire-specific PM2.5
  from background aerosol
- Satellite AOD retrievals from MODIS and MISR to downscale and validate model surface concentrations
  in regions lacking ground monitors
- A clear epidemiological criterion (≥50% population or land area smoke-affected ≥3 months/year for ≥5
  years) to classify subregions as sporadic vs. chronic
- Established concentration–response coefficients from large cohort studies (ACS long-term, short-term
  daily meta-analyses) applicable to PM2.5
- Global Fire Emission Database providing monthly-resolved burned-area and fuel-load estimates to drive
  the emission inventory
problem_structure:
  objects: Spatial exposure cells (2° × 2.5° grid, ~4,208 cells) each carrying a time-resolved PM2.5 concentration
    from landscape fire smoke; WHO subregion population and baseline mortality rates; concentration–response
    functions mapping PM2.5 increments to relative risk of mortality.
  unknown: Annual attributable mortality (deaths) per exposure cell and aggregated globally and by WHO
    subregion, decomposed into short-term (sporadic) and long-term (chronic) contributions.
  constraints: Surface PM2.5 observations are unavailable for most high-fire regions; fire is a natural
    earth-system process so zero-exposure counterfactual is unrealistic; PM composition from fire smoke
    (organic carbon + black carbon) differs from urban PM; concentration–response coefficients must be
    borrowed from non-fire-specific cohorts.
  objective: Minimize bias in the global mortality estimate by selecting the most appropriate exposure
    metric, concentration–response function, and counterfactual, while quantifying uncertainty across
    2,192 model variants.
  regime: Global scale, decadal average (1997–2006), with interannual variability driven by ENSO (El Niño
    vs. La Niña roughly doubling the toll).
  invariants: Total fire aerosol emissions (23.5 Tg/year from inventory, 36.9 Tg/year after satellite
    scaling); the relative risk coefficients are fixed per concentration–response function; baseline mortality
    rates are held constant across model variants.
failed_attempts:
- approach: Direct surface measurement of PM2.5 from landscape fire smoke
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Surface measurements of PM2.5 are not available for most regions with high fire emissions,
    making direct exposure assessment impossible in the hardest-hit areas such as sub-Saharan Africa and
    Southeast Asia.
  span: s:015
- approach: Borrowing concentration–response coefficients from urban air pollution studies without distinguishing
    exposure patterns
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: No studies had reported on the mortality impacts of long-term exposure to landscape fire
    smoke specifically, forcing researchers to borrow concentration–response coefficients from urban air
    pollution studies where PM composition differs substantially, and previous global burden estimates
    assumed purely chronic exposure which was inappropriate for episodic fire smoke.
  span: s:023
- approach: Assuming zero-exposure counterfactual for all regions
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Fire is a natural part of the earth system, so assuming zero exposure would be unrealistic,
    yet human-influenced fires (especially tropical deforestation fires) could in principle be curtailed;
    the choice between zero and a data-driven minimum produced estimates varying by up to 1.54 times the
    principal estimate.
  span: s:025
operator_interface:
  requires:
  - A spatially resolved exposure field decomposable into a background baseline and a source-specific
    increment via differential simulation (with vs. without source)
  - A binary or categorical regime classifier that partitions spatial units into distinct exposure-pattern
    classes (e.g., episodic vs. persistent) based on temporal coverage thresholds
  - A concentration-response function calibrated for each exposure-pattern class, with known functional
    form (linear or log-linear) and coefficient
  - A data-driven counterfactual baseline derivable from the lower quantile of the exposure distribution
    within each regime class
  produces:
  - Attributable mortality per spatial unit computed as baseline_mortality × (RR^(exposure − counterfactual)
    − 1), aggregated to regional and global totals
  - A sensitivity envelope spanning model variants, CRF functional forms, and counterfactual definitions
  - Regime-classified exposure maps distinguishing episodic from persistent source contributions
  conflicts_with:
  - When exposure is uniformly chronic across all regions, the regime-split transformation collapses to
    a single-CRF application and the dual-pathway machinery adds no value
  - When the source-specific emission inventory is unavailable or the differential simulation cannot isolate
    the source increment, the exposure decomposition fails
  - When the concentration-response function is unknown or non-monotonic, the multiplicative attributable-mortality
    formula is inapplicable
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the problem of attributing mortality to a specific source's emissions
    into a preexisting concentration-response mortality estimation framework by decomposing exposure into
    source-specific and background components and routing each spatial unit through the CRF pathway (short-term
    or long-term) matching its exposure regime
  abstract_form: 'Decompose a composite exposure field into a source-specific increment via differential
    simulation, partition spatial units into discrete exposure-regime classes by temporal coverage thresholds,
    and apply distinct pre-calibrated response functions to each class to compute attributable burden.

    '
  before_state: 'A composite exposure field mixing a specific source''s contribution with background levels,
    a single population-at-risk field, and no established concentration-response function for the source-specific
    component; direct application of any existing response function would conflate source-specific and
    background effects or misapply the temporal exposure regime.

    '
  obstacle: 'No concentration-response function exists for the source-specific exposure; borrowing one
    from a different exposure context requires justifying temporal-regime alignment; and defining a counterfactual
    is non-trivial when the source is partially natural, making a zero-exposure baseline unrealistic.

    '
  transformation: '(1) Run a transport model with and without the source to isolate the source-specific
    exposure increment from the background. (2) Classify each spatial unit into regime classes (e.g.,
    episodic vs. persistent) by thresholding the fraction of time and area exceeding a detection boundary.
    (3) Apply a short-term response function to episodic-regime units and a long-term response function
    to persistent-regime units. (4) Set the counterfactual to the empirical minimum of the exposure distribution
    within each regime class rather than zero. (5) Compute attributable mortality per unit as baseline_mortality
    × (RR^(exposure − counterfactual) − 1) and aggregate.

    '
  invariant_exploited: 'Additive separability of source-specific and background exposure in the transport
    model (differential simulation isolates the increment); and the epidemiological principle that acute
    and chronic exposure pathways have independent, non-overlapping health effects, justifying distinct
    response functions per regime.

    '
  cost_paid: 'Requires two full transport model simulations (with and without source) to isolate the increment;
    requires borrowing CRF coefficients from external cohorts whose exposure composition may differ from
    the source-specific PM; the regime-classification threshold (e.g., 50% coverage for ≥3 months/year
    over ≥5 years) is a structural choice that shifts total estimates by up to a factor of ~2.4; the counterfactual
    definition introduces up to 1.54× sensitivity; and the CRF functional form (linear vs. log-linear)
    alone can double the estimate.

    '
  preconditions:
  - A transport or dispersion model capable of running paired simulations (with and without source) to
    isolate the source-specific exposure increment
  - At least two validated exposure-pattern regimes (episodic vs. persistent) distinguishable by temporal
    coverage thresholds
  - Pre-calibrated concentration-response functions available for each regime, even if borrowed from a
    different exposure context
  - Sufficient spatial resolution to classify individual grid cells into regime classes
  - A data-driven method to define a non-zero counterfactual baseline from the empirical exposure distribution
  failure_modes:
  - If the source-specific emission inventory is missing or the differential simulation cannot cleanly
    separate the increment, the exposure decomposition is invalid
  - If the borrowed CRF coefficient is inappropriate for the source's PM composition (e.g., different
    toxicity per μg/m³), the mortality estimate is biased by an unknown multiplicative factor
  - If the regime-classification threshold is set poorly, units are misrouted to the wrong CRF pathway,
    producing systematic over- or under-estimation
  - If the exposure is truly uniform in temporal pattern across all regions, the regime split adds complexity
    without improving accuracy
  - If the source is entirely anthropogenic and fully curtailable, a zero counterfactual may be more appropriate
    than the empirical minimum, and the data-driven baseline underestimates the attributable burden
sources:
- id: PMC-3346787
  title: Estimated Global Mortality Attributable to Smoke from Landscape Fires
  url: https://doi.org/10.1289/ehp.1104422
solves:
- P-estimated-global-mortality-attributable-to-smoke-from-la
uses:
- distributed-lag-nonlinear-exposure-response
- large-window-moving-average-background-statistics
breaks_obstacle:
- cross-discipline-attribution-to-health-outcome-gap
- low-exposure-cohort-extrapolation-gap
depends_on: []
combines_with:
- PMC-6156628
- PMC-7611104
provenance:
  memory_snapshot_sha: eb8da89ef8d3
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 63.3
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Landscape fire smoke kills approximately 339,000 people every year worldwide, with sub-Saharan Africa (157,000) and Southeast Asia (110,000) bearing the heaviest burden, and El Niño years roughly doubling the toll to 532,000 versus 262,000 in La Niña years [s:003].
- **The Trick:** The authors separated WHO subregions into "sporadically" and "chronically" smoke-affected categories and applied fundamentally different concentration–response functions to each—short-term daily coefficients for sporadic regions and long-term annual coefficients for chronic regions—because acute and chronic PM exposures have independent health effects [s:018].
- **Counterfactual:** For chronically affected subregions, the theoretical minimum PM2.5 was set to the mean of the smallest 12-month running average across all exposure cells in that subregion over the decade, rather than assuming zero, acknowledging that fire is a natural part of the earth system [s:025].

## 1. What Was the Problem?
Landscape fires—including wild and prescribed forest fires, tropical deforestation fires, peat fires, agricultural burning, and grass fires—release approximately 2 petagrams of carbon into the atmosphere annually, affecting radiative forcing and hydrological cycles [s:004]. The most important health risk from this smoke is particulate matter ≤ 2.5 μm in aerodynamic diameter (PM2.5), composed primarily of organic carbon and black carbon [s:005]. Yet the health impacts of landscape fire smoke (LFS) were rarely highlighted in discussions about fires and their role in the earth system [s:004]. No prior study had quantified the global mortality burden attributable specifically to LFS, despite extensive literature on urban air pollution and household solid fuel use [s:006]. The challenge was to estimate exposure to smoke-specific PM2.5 for each spatial unit globally, select appropriate concentration–response functions, and define counterfactual exposure values—all under moderate to high uncertainty [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three bottlenecks blocked prior attempts. First, surface measurements of PM2.5 are not available for most regions with high fire emissions, making direct exposure assessment impossible in the hardest-hit areas [s:015]. Second, no studies had yet reported on the mortality impacts of long-term exposure to LFS specifically, forcing researchers to borrow concentration–response coefficients from urban air pollution studies where PM composition differs substantially [s:023]. Third, defining a counterfactual was deeply uncertain: fire is a natural part of the earth system, so assuming zero exposure would be unrealistic, yet human-influenced fires (especially tropical deforestation fires that rarely burn naturally) could in principle be curtailed [s:025]. Previous global burden estimates for urban air pollution and household solid fuel use assumed purely chronic exposure to PM, which was inappropriate for LFS because fire smoke is episodic in many parts of the world [s:034].

## 3. What Solution Worked
The authors combined a global 3-D chemical transport model (GEOS-Chem, at 2° × 2.5° horizontal resolution with 30 vertical layers) with satellite-derived aerosol optical depth (AOD) observations from MODIS and MISR to estimate surface PM2.5 from landscape fires [s:010][s:011]. Their best exposure estimate used a weighted formula: LFS PM2.5 = [(2 × MODEL) + MODIS + MISR] / 4, giving equal weight to the model and the sum of the two satellite-scaled estimates [s:011][s:012]. They then classified each of 21 WHO subregions as sporadically or chronically affected based on whether ≥ 50% of population and/or land area was covered by smoke-affected exposure cells for at least 3 months per year for ≥ 5 years [s:009][s:019]. For sporadic regions they applied a short-term relative risk of 0.11% per 1 μg/m³ increase; for chronic regions they applied the American Cancer Society long-term coefficient of 0.64% per 1 μg/m³ increase [s:022][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Emission inventory construction:** Monthly resolved emissions were obtained from the Global Fire Emission Database, combining satellite observations of burned area with fuel-load estimates from a biogeochemical model, yielding 23.5 Tg/year of total aerosol emissions from fires averaged over 1997–2006 [s:010][s:012].
2. **Chemical transport modeling:** GEOS-Chem simulated transport, transformation, and deposition of organic carbon and black carbon aerosols; two simulation sets (with and without landscape fire emissions) were run to isolate the fire-specific PM2.5 contribution [s:010].
3. **Satellite downscaling:** Modeled PM2.5 was scaled using MODIS and MISR AOD observations while maintaining the model's seasonal, regional, and vertical aerosol distributions, producing a best-estimate total fire emission of 36.9 Tg/year [s:011][s:012].
4. **Exposure validation:** Estimated AOD correlated well with ground-based AERONET measurements—Pearson's r of 0.81 in southern Africa, 0.90 in northern Africa, and 0.76 in Southeast Asia [s:015].
5. **Sporadic vs. chronic classification:** Of 4,208 exposure cells, 732 were classified as chronically affected and 3,476 as sporadically affected; 7 of 21 WHO subregions were chronically affected [s:019].
6. **Mortality computation:** For sporadic cells, daily threshold exceedances were multiplied by relative risk increments; for chronic cells, annual mean PM2.5 above the counterfactual was multiplied by the long-term relative risk coefficient [s:020][s:023][s:024].
7. **Sensitivity testing:** 2,192 model variants were tested; the interquartile range of all estimates was 260,000–600,000 deaths annually, with log-linear concentration–response functions more than doubling the principal estimate [s:029].

## 5. Concrete Walkthrough / Core Equation
Let us verify the chronic-exposure attributable mortality formula from Equation 3 [d:toy_check]. The formula is: Attributable Mortality = M × (RRCI^(PM − CF) − 1), where M is baseline annual deaths, RRCI is the relative risk coefficient (0.64% per μg/m³, i.e., 1.0064), PM is the estimated annual smoke-specific PM2.5, and CF is the counterfactual concentration [s:024]. We construct a small toy scenario with three exposure cells and verify the formula reproduces the expected arithmetic exactly [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters for 3 exposure cells
M = np.array([1000, 2000, 500])       # baseline annual deaths per cell
PM = np.array([10.0, 25.0, 5.0])      # annual smoke PM2.5 (μg/m³)
CF = np.array([2.0, 5.0, 1.0])        # counterfactual PM2.5 (μg/m³)
RRCI = 1.0064                          # 0.64% per μg/m³ (principal analysis)

# Compute attributable mortality per Equation 3
attributable = M * (RRCI ** (PM - CF) - 1)

# Manual check for cell 0: 1000 * (1.0064^(10-2) - 1) = 1000 * (1.0064^8 - 1)
expected_0 = 1000 * (1.0064**8 - 1)
assert np.isclose(attributable[0], expected_0, rtol=1e-12), "Cell 0 mismatch"

# Manual check for cell 1: 2000 * (1.0064^(25-5) - 1) = 2000 * (1.0064^20 - 1)
expected_1 = 2000 * (1.0064**20 - 1)
assert np.isclose(attributable[1], expected_1, rtol=1e-12), "Cell 1 mismatch"

# Manual check for cell 2: 500 * (1.0064^(5-1) - 1) = 500 * (1.0064^4 - 1)
expected_2 = 500 * (1.0064**4 - 1)
assert np.isclose(attributable[2], expected_2, rtol=1e-12), "Cell 2 mismatch"

# Verify total is positive and finite
assert np.all(attributable > 0) and np.all(np.isfinite(attributable))
```

## 6. Verification & Where It Breaks
The exposure estimates were validated against independent ground-based datasets: AERONET AOD correlations reached 0.81–0.90 in Africa and 0.76 in Southeast Asia, and median PM2.5–visibility correlations were 0.57 in sub-Saharan Africa and 0.60 in South America [s:015]. The principal estimate of 339,000 annual deaths was lower than estimates for urban air pollution (800,000) and household solid fuel use (1,600,000), which is consistent with LFS being a smaller but still substantial contributor [s:030]. However, several limitations constrain confidence. The authors used emission factors at the lower end of the literature range, and the sum of black carbon and organic carbon emission factors was often lower than observed PM2.5 emission factors, likely causing GEOS-Chem to underestimate smoke-specific PM2.5 [s:031]. The choice between linear and log-linear concentration–response functions was the single largest sensitivity driver: switching to log-linear more than doubled the mortality estimate [s:029]. The counterfactual definition also mattered greatly—assuming zero global exposure versus a data-driven minimum produced estimates varying by up to 1.54 times the principal estimate [s:029]. Finally, the distinction between chronic and sporadic exposure patterns, while epidemiologically motivated, introduced a structural assumption that shifted total estimates between 0.41 and 1.00 times the principal value depending on which pattern was applied globally [s:014].
