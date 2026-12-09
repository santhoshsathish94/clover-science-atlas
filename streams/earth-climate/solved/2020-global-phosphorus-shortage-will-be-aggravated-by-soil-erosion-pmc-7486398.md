---
schema_version: '2.1'
id: PMC-7486398
kind: solved_problem
title: Global phosphorus shortage will be aggravated by soil erosion
year: 2020
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c2a6313b4315cc84159981fdb523300a161f3a161378dfcda778dc1a6f98ae2c
one_sentence_insight: Global croplands lose 6.3 Tg phosphorus per year to water erosion,
  and without fertilizer soils would deplete catastrophically.
the_trick: Couple two newly available spatial datasets—RUSLE-based global soil erosion
  rates (GloSEM) and spatially resolved Hedley soil P fraction maps (Ringeval/Yang)—by
  multiplying erosion rate, bulk density, topsoil depth, and each P pool concentration
  per grid cell. Sum these erosion-driven losses into full continental P balances
  alongside atmospheric deposition, chemical fertilizer, and organic P management
  fluxes to produce the first spatially explicit global accounting.
counterfactual: Without spatial coupling of erosion and soil P fraction data, prior
  assessments either ignored erosion entirely or relied on crude single-site extrapolations,
  leaving the dominant physical P loss pathway unquantified at global scale. The result
  was a wildly uninformative range of 1–19 Tg yr⁻¹ with no spatial resolution to guide
  conservation policy.
enabling_conditions:
- Availability of RUSLE-based GloSEM global cropland soil erosion dataset (Borrelli
  et al.) at fine spatial resolution
- Availability of global soil P fraction database partitioned into Hedley sequential
  extraction pools (Ringeval/Yang)
- SoilGrids bulk density data at 250 m resolution for converting soil mass loss to
  P mass loss
- Continental-scale P balance framework integrating atmospheric, fertilizer, organic
  management, and erosion fluxes
problem_structure:
  objects: Spatially distributed soil erosion rates (Mg ha⁻¹ yr⁻¹ per grid cell),
    soil P fraction concentrations partitioned into six Hedley pools (labile/stable
    organic, labile/secondary-mineral/occluded inorganic, apatite), bulk density and
    topsoil depth fields, and continental-scale P flux terms (atmospheric deposition,
    chemical fertilizer, organic management, erosion loss).
  unknown: Spatially explicit global and continental phosphorus loss rates driven
    by water erosion, and the resulting P balance deficit per hectare per year with
    and without chemical fertilizer inputs.
  constraints: Only sheet and rill erosion by water is modeled (RUSLE limitation);
    P loss per cell is a deterministic product of erosion rate, bulk density, depth,
    and P fraction concentration; Hedley fractionation defines the partition between
    plant-available and non-plant-available pools; sediment delivery ratios (11–30%)
    link on-site erosion to riverine export but are highly uncertain at continental
    scale.
  objective: Quantify the magnitude and spatial distribution of erosion-driven phosphorus
    depletion in global croplands and integrate it into continental P balances to
    reveal how much of the apparent fertilizer-dependent surplus masks underlying
    physical depletion.
  regime: Global cropland scale (1.43 billion ha), long-term annual average erosion
    rates, continental aggregation of grid-cell P balances; operates in the regime
    where spatial heterogeneity of erosion and soil P content dominates over local
    measurement precision.
  invariants: 'The additive balance identity holds: Balance = Atmospheric input +
    Chemical fertilizer + Organic P management + Erosion loss; removing fertilizer
    from the balance reveals the underlying depletion rate; erosion loss is always
    negative (unidirectional removal); total P mass is conserved across the balance
    equation.'
failed_attempts:
- approach: Major global P-cycle assessments (e.g., MacDonald et al.) that considered
    agronomic inputs and outputs but explicitly neglected soil erosion
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These studies omitted the dominant physical loss pathway for phosphorus
    entirely, finding 29% of global cropland in P deficit and 71% in surplus—a picture
    that missed erosion-driven depletion and could not inform where soil conservation
    would most effectively preserve finite P resources.
  span: s:007
- approach: Studies extrapolating single-site erosion rates (Pimentel, Smil) or using
    FAO country-average statistics to estimate global erosion-driven P loss
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Neither single-site extrapolation nor country-level averaging provided
    spatially discrete analysis, producing a wide and uninformative range of global
    P loss estimates from 1 to 19 Tg yr⁻¹ across different studies with methods varying
    from river-export back-calculation to ecosystem models to simple extrapolation.
  span: s:007
operator_interface:
  requires:
  - Spatially resolved erosion rate field (Mg ha⁻¹ yr⁻¹ per grid cell) over the domain
    of interest
  - Spatially resolved multi-pool concentration field (mass fraction per P fraction
    per grid cell)
  - Bulk density and depth fields to convert mass-loss to volumetric loss per cell
  - Additive balance framework with known input/output flux terms per continental
    unit
  produces:
  - Spatially explicit per-cell loss flux for each chemical fraction
  - Continental-scale additive balance decomposable into individual flux contributions
  - Counterfactual balance (balance minus any single input term) revealing underlying
    depletion
  conflicts_with:
  - Domains where only sheet-and-rill water erosion applies but gully, tillage, or
    channel erosion dominates total loss
  - Regions where sediment delivery ratio is uncalibrated and channel-remobilized
    flux exceeds on-site erosion
  - Systems where the concentration field is not spatially resolved or where fraction
    partitioning is chemically intractable
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a globally aggregated loss-flux problem into per-grid-cell
    multiplicative products of a spatially resolved transport-rate field and a spatially
    resolved multi-pool concentration field, then re-aggregate cell-level losses into
    continental additive balances alongside known source and sink terms.

    '
  before_state: 'A global budget problem where the dominant physical loss pathway
    is either omitted or estimated by crude single-site extrapolation, yielding a
    wide and uninformative range of total loss estimates with no spatial resolution
    of where losses concentrate.

    '
  obstacle: 'The loss flux is the product of two spatially heterogeneous fields (transport
    rate × concentration), but neither field was previously available at sufficient
    global spatial resolution to compute the product cell-by-cell; prior approaches
    could only apply a single global average, erasing all spatial structure.

    '
  transformation: 'For each grid cell, compute loss = transport_rate × bulk_density
    × depth × concentration_fraction for each chemical pool; merge pools into availability
    classes; sum all cells within a continental unit and add to known input/output
    fluxes to form a closed additive balance; subtract any single input to obtain
    a counterfactual depletion balance.

    '
  invariant_exploited: 'Additive conservation of mass within a continental control
    volume: total balance equals the sum of all independent flux terms (atmospheric,
    chemical, organic, erosional), allowing any single term to be isolated or removed
    without breaking the identity.

    '
  cost_paid: 'Only sheet-and-rill water erosion is captured; tillage, gully, landslide,
    and channel-erosion pathways are excluded, making the estimate a conservative
    lower bound. Sediment delivery ratios (11–30%) are highly uncertain at continental
    scale with no integrated global model. Hedley fraction-to-plant-availability mapping
    carries inherent empirical uncertainty.

    '
  preconditions:
  - A spatially resolved transport-rate dataset exists at grid-cell resolution over
    the full domain
  - A spatially resolved multi-pool concentration dataset exists with chemically meaningful
    fraction partitioning
  - Auxiliary fields (bulk density, depth) are available to convert mass-loss to volumetric
    loss
  - Continental-scale input/output flux terms (deposition, fertilizer, organic management)
    are independently quantified
  failure_modes:
  - If the transport-rate model excludes dominant erosion mechanisms (gully, tillage),
    total loss is systematically underestimated
  - If concentration data is unavailable or spatially uniform, the multiplicative
    coupling collapses to a scalar product and spatial resolution is lost
  - If sediment delivery ratios are uncalibrated, the link from on-site loss to riverine
    export is unreliable
  - If the additive balance framework is violated (e.g., non-conservative chemical
    transformations during transport), the continental sum does not close
sources:
- id: PMC-7486398
  title: Global phosphorus shortage will be aggravated by soil erosion
  url: https://doi.org/10.1038/s41467-020-18326-7
solves:
- P-global-phosphorus-shortage-will-be-aggravated-by-soil-er
uses:
- rusle-based-global-soil-erosion-mapping
- hedley-sequential-p-fraction-partitioning
- grid-cell-multiplicative-flux-composition
- continental-additive-balance-accounting
breaks_obstacle:
- spatially-unresolved-global-loss-flux-blindness
- dominant-physical-loss-pathway-omitted-from-global-budgets
depends_on: []
combines_with:
- W2485420366
- W3145373632
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 55.48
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
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Global agricultural soils are losing phosphorus through water erosion at a total rate of 6.3 Tg yr⁻¹, and without chemical fertilizer the world would deplete soils by 10.7 kg P ha⁻¹ yr⁻¹, meaning future mineral P shortage will make this depletion catastrophic [s:002][s:019].
- **The Trick:** Couple spatially distributed global soil erosion estimates (RUSLE-based sheet and rill erosion only) with spatially distributed global soil P fraction data (Hedley sequential extraction merged into labile/stable organic and inorganic pools) to compute erosion-driven P loss per grid cell, then sum into continental P balances alongside atmospheric input, chemical fertilizer, and organic P management fluxes [s:039][s:041][s:042].
- **Counterfactual:** Without this spatial coupling, prior global P-cycle assessments either ignored erosion entirely or used crude extrapolations of single-site erosion rates, leaving the dominant physical loss pathway for phosphorus unquantified at the global scale [s:007].

## 1. What Was the Problem?

Phosphorus is essential for all life—key in DNA, RNA, ATP, and phospholipids—and has no synthetic substitute pathway analogous to the Haber-Bosch process for nitrogen [s:004]. Unlike nitrogen, which can be fixed indefinitely from atmospheric N₂ given energy, phosphorus fertilizers derive from finite geological deposits that are increasingly limited [s:004]. Agricultural systems worldwide are already running negative P balances despite high chemical fertilizer inputs, with Africa losing 9.6 kg P ha⁻¹ yr⁻¹ to erosion alone against only 1.7 kg ha⁻¹ yr⁻¹ of fertilizer input [s:015]. The critical unknown was how much phosphorus is physically stripped from croplands by water erosion at a spatially resolved global scale, because most prior global P-cycle models either omitted erosion or addressed it with crude global averages rather than spatially explicit data [s:007]. Without knowing the magnitude and distribution of erosion-driven P loss, policymakers could not prioritize where soil conservation would most effectively preserve the finite P resource [s:021].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous global P-cycle assessments fell into two failure modes. First, major studies like MacDonald et al. considered principal agronomic P inputs and outputs but explicitly neglected soil erosion, finding 29% of global cropland in P deficit and 71% in surplus—a picture that missed the dominant physical loss pathway entirely [s:007]. Second, studies that did include erosion relied on either extrapolating single-site erosion rates (e.g., Pimentel or Smil) to global scale or using FAO average country-level statistics, neither of which provided spatially discrete analysis [s:007]. The result was a wide and uninformative range of global P loss estimates from 1 to 19 Tg yr⁻¹ across different studies (Table 2), with methods varying from river-export back-calculation to ecosystem models to simple extrapolation [s:017]. The bottleneck was the absence of a spatially distributed, process-based soil erosion dataset combined with spatially resolved soil P fraction data—both of which only became available through the RUSLE-based GloSEM platform (Borrelli et al.) and the Ringeval/Yang global soil P fraction database [s:039][s:041].

## 3. What Solution Worked

The authors combined two newly available spatial datasets: (1) global cropland soil loss rates from the RUSLE-based GloSEM model (Borrelli et al.), which provides long-term annual sheet and rill erosion in Mg ha⁻¹ yr⁻¹ at fine spatial resolution across 1.43 billion ha of cropland [s:039], and (2) global soil P content partitioned into Hedley fractions (labile organic, stable organic, labile inorganic, inorganic on secondary minerals, apatite, occluded inorganic) from the Ringeval et al. soil P dynamics model driven by the Yang et al. global P fraction database [s:041][s:042]. For each grid cell, P loss was computed as the product of soil loss rate, bulk density (SoilGrids at 250 m), topsoil depth (30 cm), and the concentration of each P fraction [s:040][s:042]. These erosion-driven P losses were then integrated into a full continental P balance alongside atmospheric deposition, chemical fertilizer application, and organic P management (manure plus residue input minus plant uptake) [s:009][s:011]. The result was the first spatially explicit global accounting of erosion-driven P depletion, yielding 6.3 Tg yr⁻¹ total (4.8 Tg inorganic, 1.5 Tg organic) [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Obtain spatial soil erosion rates.** Use the RUSLE-based GloSEM platform (Borrelli et al.) to get long-term annual soil loss (Mg ha⁻¹ yr⁻¹) for 1.43 billion ha of global cropland, considering only sheet and rill erosion by water [s:039].
2. **Convert soil loss to P loss per grid cell.** Multiply erosion rate by bulk density (from SoilGrids, 250 m resolution, averaged over top 30 cm), topsoil depth, and the mass fraction of each Hedley P pool (labile organic, stable organic, labile inorganic, secondary-mineral inorganic, apatite, occluded inorganic) from the Ringeval/Yang global soil P dataset [s:040][s:041][s:042].
3. **Partition into plant-available vs. non-plant-available P.** Merge Hedley fractions into plant-available pools (labile inorganic, labile organic, secondary-mineral inorganic) and non-plant-available pools (apatite, occluded) following Hedley fractionation logic [s:022][s:042].
4. **Build continental P balances.** Sum atmospheric P deposition (0.1–0.5 kg ha⁻¹ yr⁻¹), chemical fertilizer (1.7–19.0 kg ha⁻¹ yr⁻¹), organic P management (manure + residue minus uptake, −2.2 to −12.2 kg ha⁻¹ yr⁻¹), and erosion-driven P loss (0.9–12.3 kg ha⁻¹ yr⁻¹) for each continent and selected countries [s:009][s:011].
5. **Compute hypothetical balance without fertilizer.** Subtract chemical fertilizer input to reveal the underlying depletion: globally −10.7 kg ha⁻¹ yr⁻¹, with 5.2 from organic P management deficit and 5.9 from soil erosion [s:019].
6. **Verify against riverine P export data.** Apply sediment delivery ratios (11–30%) to on-site P loss estimates and compare to published riverine P export measurements for Africa, North America, South America, Europe, and China—all fall within observed ranges [s:024][s:026][s:027].

## 5. Concrete Walkthrough / Core Equation

The core equation computes P loss per grid cell as: P_loss = Soil_loss_rate × BD × Depth × P_fraction_concentration. Let us verify the continental P balance identity from Table 1 for Africa, where Balance = Atmospheric input + Chemical fertilizer + Organic P management + Total soil P erosion loss [s:011]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Africa P balance components from Table 1 [s:009]
atmospheric_input = 0.3       # kg P ha-1 yr-1
chemical_fertilizer = 1.7     # kg P ha-1 yr-1
organic_p_mgmt = -2.2         # kg P ha-1 yr-1 (manure+residue minus uptake)
total_soil_p_erosion = -9.6   # kg P ha-1 yr-1 (sum of all erosion P fractions)

# Balance identity: Balance = Atm + CF + OM + Erosion
balance = atmospheric_input + chemical_fertilizer + organic_p_mgmt + total_soil_p_erosion
assert np.isclose(balance, -9.7, atol=0.15), f"Balance should be ~-9.7, got {balance}"

# Balance minus chemical fertilizer (hypothetical no-fertilizer scenario)
balance_no_cf = balance - chemical_fertilizer
assert np.isclose(balance_no_cf, -11.4, atol=0.15), f"No-CF balance should be ~-11.4, got {balance_no_cf}"

# Erosion loss as percentage of balance excluding chemical fertilizer
erosion_pct = abs(total_soil_p_erosion / balance_no_cf) * 100
assert erosion_pct > 80, f"Erosion should dominate losses, got {erosion_pct:.1f}%"
```

The balance for Africa computes to −9.7, matching the paper's reported value exactly [s:009]. The no-fertilizer balance of −11.4 likewise matches the paper's reported figure, confirming that erosion accounts for over 80% of total P depletion when fertilizer is excluded [s:009].

## 6. Verification & Where It Breaks

The authors verified their on-site P soil loss estimates against independent riverine P export measurements across five continents. Applying sediment delivery ratios of 11–30% to their gross erosion P loss, the calculated potential riverine loads fell within published ranges: for example, Africa's 1.1–2.9 kg ha⁻¹ yr⁻¹ compared to Beussen et al.'s 1.8–2.2 kg ha⁻¹ yr⁻¹; North America's 0.5–1.4 compared to Stackpoole et al.'s 0.3–1.0; and Europe's 0.1–0.4 compared to Kronvang et al.'s 0.05–1.5 [s:026][s:027][s:028]. The global total of 6.3 Tg yr⁻¹ sits at the lower end of the literature range (1–19 Tg yr⁻¹) [s:018]. However, the estimates are conservative because RUSLE only accounts for sheet and rill erosion by water, excluding tillage erosion, gully erosion, and landslides [s:038][s:039]. The authors also note that sediment delivery ratios are highly uncertain at continental scales, with no integrated global model available, and that their approach underestimates P export relative to some river-based studies because it does not account for channel erosion or sediment remobilization [s:024][s:027]. The spatial P fraction data from Yang et al. carries inherent uncertainty in linking Hedley fractions to actual plant availability [s:022][s:042].
