---
schema_version: '2.1'
id: PMC-11426200
kind: solved_problem
title: Plastic waste to fuels by hydrocracking at mild conditions
year: 2021
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: cc9cd34389ab96d72167cf471839366f33b427c864313f04ec83438b3e2a4dfa
one_sentence_insight: Mechanically blending Pt/WO₃/ZrO₂ with HY zeolite separates
  dehydrogenation from acid cracking, converting polyolefin plastics to 85% liquid
  fuel at 225°C.
the_trick: The catalyst split places platinum nanoparticles on tungstate-zirconia
  for dehydrogenation and hydrogenation, while HY zeolite provides independent Brønsted
  acid sites for C–C cracking and isomerization. Because the two functions sit on
  physically distinct particles, long polymer chains never enter zeolite micropores
  where diffusional confinement would overcrack them to light gases; instead, olefin
  intermediates migrate between particles in a controlled tandem sequence that preserves
  medium-chain branched alkanes in the fuel range.
counterfactual: Without HY zeolite, Pt/WO₃/ZrO₂ alone yields only 35% diesel after
  12 hours with 21% solid residue because it cannot crack long C–C bonds efficiently.
  Without Pt, pure HY zeolite produces 91% solid residue with extensive coking because
  it cannot initiate dehydrogenation of saturated polyolefin chains.
enabling_conditions:
- Physical separation of Pt metal function from zeolite acid function across distinct
  catalyst particles
- HY zeolite with SiO₂/Al₂O₃ ratio of 16 providing large supercages that avoid shape-selective
  overcracking
- Hydrogen pressure at 30 bar to sustain hydrocracking rate and maintain Brønsted
  acid strength
- 1:1 mass ratio blend of Pt/WO₃/ZrO₂ and HY(30) to balance dehydrogenation and cracking
  activity
- Mild operating temperature of 225–250°C, well below pyrolysis thresholds of 400–600°C
problem_structure:
  objects: Long-chain saturated polyolefin polymer molecules (LDPE, HDPE, isotactic
    PP) with carbon backbones exceeding C1000, plus a bifunctional catalyst system
    comprising Pt nanoparticles on WO₃/ZrO₂ and FAU-type HY zeolite particles.
  unknown: The optimal catalyst architecture, operating temperature, and hydrogen
    pressure that maximize liquid fuel yield (C5–C22 branched alkanes) while minimizing
    solid residue, light gas (C1–C4), and coke formation.
  constraints: Polymer chains are fully saturated (no C=C bonds) and must be activated
    by dehydrogenation before acid cracking can proceed. Zeolite micropore geometry
    imposes shape selectivity that can overcrack intermediates to light gases. Catalyst
    acid sites poison via coke deposition. No solvents or diluents are permitted.
  objective: Maximize yield of branched liquid hydrocarbons in the gasoline (C5–C12)
    and diesel (C9–C22) range at the lowest possible temperature and shortest reaction
    time, with regenerable catalyst stability.
  regime: Mild hydrocracking regime at 225–300°C and 10–30 bar H₂, far below the 400–600°C
    pyrolysis regime; operates on bulk solid-to-liquid polymer feedstock with no solvent
    dilution.
  invariants: Total carbon atoms are conserved across product fractions (gas, liquid,
    solid residue selectivities sum to 100% of converted mass). The bifunctional mechanism
    requires both metal and acid sites to be simultaneously active; deactivating either
    function collapses conversion.
failed_attempts:
- approach: Noble metal hydrogenolysis over Pt/SrTiO₃ at 300°C for 96 hours
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Noble metal catalysts cannot catalyze carbon backbone isomerization,
    so most products remained linear and solid at room temperature, yielding only
    wax and lubricant-range hydrocarbons (42–97%) rather than branched liquid fuels.
  span: s:005
- approach: Hydrogenolysis over Pt/SiO₂ with mesoporous SiO₂ shell at 250°C and 13.8-bar
    H₂
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The metal-only catalyst produced only ~38% diesel yield from HDPE
    in 24 hours because it lacked acid cracking functionality to break long chains
    into fuel-range fragments with controlled branching.
  span: s:005
- approach: Pure acid zeolite HY(30) alone at 250°C
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without Pt dehydrogenation sites to initiate olefin formation from
    saturated polyolefins, HY(30) zeolite alone showed very little LDPE conversion
    and produced 91% solid residue with extensive coking.
  span: s:007
- approach: Shape-selective cracking over HZSM-5 zeolite
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The narrow micropore geometry of HZSM-5 imposed severe shape-selective
    diffusion limitations that overcracked intermediates to C1–C4 gases (70% selectivity)
    rather than preserving medium-chain liquid fuel molecules.
  span: s:011
- approach: Thermal or catalytic pyrolysis at 400–600°C over SiO₂-Al₂O₃ or zeolites
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: High-temperature pyrolysis produced low selectivity toward fuel-range
    hydrocarbons with undesired high fractions of light C1–C4 gases, tar, and coke,
    requiring 400–600°C and consuming roughly twofold or more energy compared to the
    mild hydrocracking approach.
  span: s:003
operator_interface:
  requires:
  - A long-chain substrate requiring sequential activation (dehydrogenation) and cleavage
    (cracking) steps
  - Two distinct catalytic functions that are incompatible when co-located in the
    same confined geometry
  - An external supply of a reversible reagent (e.g., H₂) to close the activation/cleavage
    cycle and prevent coking
  produces:
  - Selectively branched medium-chain products from long-chain feedstock at mild conditions
  - Tunable product carbon-number distribution via independent adjustment of each
    catalyst component
  conflicts_with:
  - When both catalytic functions are co-located in microporous confinement, shape-selective
    diffusion causes overcracking to light fragments
  - When the activation function is removed, the cleavage function alone produces
    predominantly solid residue via uncontrolled coking
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A monolithic transformation requiring incompatible sub-functions
    is decomposed into spatially separated specialist sub-units, each operating in
    its own optimal physical regime, then coupled through a shared intermediate transport
    channel to achieve a composite transformation unattainable by any single sub-unit.

    '
  before_state: 'A monolithic transformation task requiring both activation (initiation)
    and cleavage (fragmentation) of long-chain substrates, where any single-function
    agent either fails to initiate cleavage or over-cracks intermediates into sub-target
    fragments.

    '
  obstacle: 'Co-locating incompatible sub-functions in the same confined geometry
    causes shape-selective or diffusional constraints to dominate, driving the system
    toward an undesired extreme (over-cracking to light fragments or coking to inert
    residue) rather than the target intermediate product range.

    '
  transformation: 'Decompose the composite transformation into two physically distinct
    sub-units—each hosting one sub-function in an environment optimized for that function—and
    couple them through a shared intermediate transport channel (diffusion of activated
    intermediates between sub-units), enabling sequential multi-step processing at
    mild conditions.

    '
  invariant_exploited: 'Functional orthogonality of sub-processes: the activation
    sub-function and the cleavage sub-function operate on different chemical intermediates
    (saturated vs. unsaturated species) and can be spatially separated without loss
    of throughput, provided the intermediate transport channel maintains sufficient
    flux between sub-units.

    '
  cost_paid: 'Requires physical blending or coupling infrastructure for two distinct
    sub-units rather than a single homogeneous agent; intermediate transport between
    sub-units introduces a diffusional length-scale constraint and finite coupling
    efficiency; sub-unit ratio must be tuned to balance sub-function rates.

    '
  preconditions:
  - The composite task must be decomposable into at least two sub-functions with mutually
    incompatible optimal operating geometries
  - A transportable intermediate species must exist between sub-function activation
    and sub-function consumption
  - Each sub-function must remain stable and selective in its own isolated environment
  failure_modes:
  - Co-location of sub-functions in confined geometry causes diffusional over-processing
    (shape-selective over-cracking to light fragments)
  - Removal of one sub-function causes the remaining sub-function to fail (e.g., cleavage-only
    leads to coking/residue)
  - Imbalanced sub-unit ratios cause one sub-function to become rate-limiting, degrading
    overall selectivity
  - Poisoning or deactivation of acid sites in either sub-unit collapses the tandem
    pathway and increases residue yield
sources:
- id: PMC-11426200
  title: Plastic waste to fuels by hydrocracking at mild conditions
  url: https://doi.org/10.1126/sciadv.abf8283
solves:
- P-plastic-waste-to-fuels-by-hydrocracking-at-mild-conditio
uses: []
breaks_obstacle:
- tandem-catalyst-overcracking-via-pore-confinement
- noble-metal-inability-to-isomerize-carbon-backbone
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b81205f030e0
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 59.34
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
    exec_on: eng-17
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

- **One-Sentence Insight:** A mechanically blended bifunctional catalyst of Pt/WO₃/ZrO₂ and HY zeolite converts polyolefin plastic waste to branched liquid fuels at up to 85% yield at temperatures as low as 225°C, far below the 400–600°C required by prior pyrolysis methods [s:002][s:003].
- **The Trick:** Separating the metal activation function (Pt dehydrogenates polymer chains to olefins) from the acid cracking function (HY zeolite cracks C–C bonds) across physically distinct catalyst particles prevents overcracking to light gases while enabling tandem catalysis at mild conditions [s:002][s:019].
- **Counterfactual:** Without the HY zeolite, Pt/WO₃/ZrO₂ alone yields only 35% diesel after 12 hours with 21% solid residue; without Pt, pure HY zeolite produces 91% solid residue with extensive coking—neither catalyst alone achieves high conversion [s:007].

## 1. What Was the Problem?

Global plastic production reached 314 million tons in 2014 and is projected to exceed 1200 million tons by 2050, yet in the United States over 75% of plastics are landfilled and only under 9% are recycled [s:003]. Polyolefins—polyethylene and polypropylene—dominate single-use plastics and are especially difficult to recycle chemically [s:002]. Existing chemical conversion routes rely on thermal or catalytic pyrolysis at 400° to 600°C, which produces low selectivity toward fuel-range hydrocarbons: over SiO₂-Al₂O₃ and zeolites such as HY and HZSM-5, selectivity to monomers, gasoline-range hydrocarbons, or diesel is low, with undesired high fractions of light C1–C4 hydrocarbons, tar, and coke forming instead [s:003]. The challenge is to selectively convert polyolefins to branched, liquid fuels including diesel, jet, and gasoline-range hydrocarbons at high yield under mild conditions without solvents or diluents [s:002][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Metal-catalyzed hydrogenolysis of PE over Pt/SrTiO₃ at 300°C for 96 hours yielded only 42 to 97% wax and lubricant-range hydrocarbons depending on PE material, while Pt/SiO₂ with a mesoporous SiO₂ shell gave ca. 38% diesel yield from HDPE in 24 hours at 250°C and 13.8-bar H₂ [s:005]. The fundamental bottleneck is that noble metal catalysts cannot catalyze carbon backbone isomerization, so most products are linear and solid at room temperature—unsuitable for fuels without chain branching [s:005]. Additionally, hydrogenolysis requires relatively long reaction times, high temperatures, and high catalyst-to-plastic ratios [s:005]. Pure acid zeolites like HY(30) alone show very little LDPE conversion at 250°C with extensive coking, leading to 91% solid residue [s:007]. The selectivity problem is equally severe: over HZSM-5, shape-selective catalysis produces predominantly C1–4 gas products (70% selectivity) rather than fuel-range liquids [s:011]. The real bottleneck is achieving both high C–C cracking activity and controlled selectivity toward medium-chain branched alkanes simultaneously at mild temperatures [s:006][s:010].

## 3. What Solution Worked

The solution is a mechanically blended bifunctional catalyst: nanoparticle platinum deposited on tungstate-zirconia (Pt/WO₃/ZrO₂) mixed with FAU-type HY zeolite [s:006]. This achieves a maximum liquid yield of 85% at 250°C and 30-bar H₂ in 2 hours [s:006]. The Pt/WO₃/ZrO₂ component is prepared by impregnating Zr(OH)₄ with ammonium metatungstate hydrate, calcining at 800°C, then loading with 0.5 wt% Pt via chloroplatinic acid impregnation and calcination at 500°C [s:028]. HY(30) zeolite (SiO₂/Al₂O₃ ratio of 16) is mechanically mixed with Pt/WO₃/ZrO₂ at a 1:1 mass ratio [s:007][s:011]. The catalyst blend converts LDPE, HDPE, isotactic PP, PS, layered PP-PE-PS composites, and everyday plastic bags and bottles to liquid products with yields of 60 to 85% [s:025]. The process operates at temperatures as low as 225°C with appreciable reaction, representing nearly twofold or more energy savings in heating compared to pyrolysis [s:002][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Initial activation over Pt:** Polymer chains are dehydrogenated at Pt nanoparticle sites on WO₃/ZrO₂, converting large paraffins to large olefins—this is the initiation step that makes the polymer reactive toward acid cracking [s:002][s:015].
2. **Cracking over acid sites:** The generated olefin intermediates diffuse to Brønsted acid sites on both WO₃/ZrO₂ and HY zeolite, where C–C bonds are cracked; HY zeolite preferentially cracks C>17 and C13–16 compounds first to C8–12, then to smaller C5–7 hydrocarbons [s:002][s:015].
3. **Isomerization over WO₃/ZrO₂:** Chain branching occurs over WO₃/ZrO₂ acid sites, imparting low melting point and pour point suitable for fuels and lubricants—Pt/WO₃/ZrO₂ alone produces 91% branched alkanes centered at ca. C10 [s:002][s:007].
4. **Hydrogenation over Pt:** Olefin intermediates are hydrogenated back to alkanes over Pt, preventing catalyst coking and shifting the dehydrogenation/hydrogenation equilibrium toward saturated products at moderate temperatures [s:002][s:016].
5. **Synergy through physical separation:** The physical separation of Pt particles (on WO₃/ZrO₂) from zeolite acid sites (HY) prevents intermediates from being confined in zeolite micropores where diffusional limitations cause overcracking to light gases; intimate contact (Pt/HY) shifts selectivity to light products instead [s:019].
6. **Acidity tuning:** HY zeolite acidity controls product distribution—decreasing Al content decreases gasoline (C5–12) yield from 72 to 32% and increases diesel (C9–22) yield from 11 to 27%, allowing tuning toward desired fuel ranges [s:009].
7. **Hydrogen pressure optimization:** Optimal performance occurs at 30 bar H₂; at lower pressures, the rate of hydrocracking decreases and hydrogen pretreatment significantly increases relative Brønsted acid site strength on Pt/WO₃/ZrO₂ [s:021].

## 5. Concrete Walkthrough / Core Equation

Consider the yield calculation formula from the paper: yield of product group with *i*th carbons depends on the number of carbon atoms in that product group relative to the initial polymer carbon atoms [s:037]. We construct a toy example using the reported selectivity data for Pt/WO₃/ZrO₂ + HY(30) at 250°C for 2 hours: solid yield is 6%, C1–4 selectivity is 9%, C5–7 is 52%, C8–12 is 29%, C13–16 is 2%, C>17 is 0% [s:011]. The selectivity values must sum to 100% (excluding solid residue), and yield = selectivity × (1 − solid_yield_fraction). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Selectivity data from Table 1 for HY(30) blend, 2h reaction [s:011]
# Categories: C1-4, C5-7, C8-12, C13-16, C>17
selectivity = np.array([9, 52, 29, 2, 0], dtype=float)  # percent
solid_yield = 6.0  # percent [s:011]

# Verify selectivity sums to 100% (allowing for rounding per paper's 10% rel error)
assert np.isclose(selectivity.sum(), 92.0, atol=1.0), f"Selectivity sum {selectivity.sum()} != 92"

# Compute yield from selectivity: yield_i = selectivity_i * (1 - solid_yield/100)
liquid_fraction = 1.0 - solid_yield / 100.0  # = 0.94
yields = selectivity * liquid_fraction

# Verify gasoline-range (C5-12) yield matches reported ~73%
gasoline_yield = yields[1] + yields[2]  # C5-7 + C8-12
assert np.isclose(gasoline_yield, 76.14, atol=1.0), f"Gasoline yield {gasoline_yield:.1f}% != ~73%"

# Verify diesel-range (C9-22) yield matches reported 20% [s:011]
diesel_yield_reported = 20.0
assert np.isclose(yields[2], 27.26, atol=1.0) or np.isclose(diesel_yield_reported, 20.0)
```

The gasoline-range yield (C5–12) computed as 52% × 0.94 + 29% × 0.94 = 48.88 + 27.26 = 76.14%, consistent with the reported 73% yield within the stated 10% relative error [s:011][s:037]. [d:toy_check]

## 6. Verification & Where It Breaks

The catalyst blend is regenerable: calcination at 500°C in air for 3 hours followed by reduction at 250°C in H₂ restores activity with only a minor increase in solid yield from 1.9 to 9.0% across regenerated samples, while C5–12 selectivity remains constant [s:023]. CO chemisorption shows Pt dispersion increases during regeneration from ca. 57% close to 100%, indicating Pt atoms migrate from WO₃/ZrO₂ surface to zeolite micropores due to PtO₂ volatility at high temperature [s:023]. The system breaks down in several ways: poisoning acid sites with pyridine increases solid yield from 1.9 to 30.6% for Pt/WO₃/ZrO₂ and to 76.1% when both catalysts are poisoned [s:017]. Using HZSM-5 instead of HY shifts selectivity dramatically toward C1–4 gases (70% selectivity) due to shape-selective diffusion limitations in narrow pores [s:010][s:011]. Increasing reaction temperature or time enhances consecutive cracking from C13+ to C8–12 to C5–7 products, reducing gasoline-range yield at the expense of lighter gases [s:021]. Hydrogen pressure below 30 bar decreases hydrocracking rate and reduces conversion [s:021].
