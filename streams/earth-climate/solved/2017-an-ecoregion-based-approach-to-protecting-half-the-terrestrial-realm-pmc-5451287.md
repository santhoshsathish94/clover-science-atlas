---
schema_version: '2.1'
id: PMC-5451287
kind: solved_problem
title: An Ecoregion-Based Approach to Protecting Half the Terrestrial Realm
year: 2017
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 7eec4ed7818711c17c9b7de034ebaf2623125dc174a2748c063d2a9489088cd9
one_sentence_insight: Sorting 846 terrestrial ecoregions into four status categories by protected-area
  fraction plus remaining natural habitat reveals that 50% protection is attainable for most ecoregions,
  not just a global average.
the_trick: Instead of computing a single global percentage of land protected, the authors disaggregated
  the planet into 846 ecoregions and classified each one by the sum of its protected fraction and its
  remaining unprotected natural habitat against two thresholds (50% and 20%). This turned a vague global
  aspiration into a concrete, spatially explicit scorecard with four actionable categories—Half Protected,
  Nature Could Reach Half, Nature Could Recover, and Nature Imperiled—each implying a different conservation
  strategy.
counterfactual: Without ecoregion-level disaggregation, the global average of roughly 15% protected land
  would make the 50% target look hopeless, obscuring the fact that 49% of ecoregions (411 of 846) still
  retain enough intact habitat to reach it. Policymakers would lack any guidance on where to invest, which
  regions need expansion versus restoration, and which are already beyond recovery.
enabling_conditions:
- Revised global ecoregion map (Ecoregions2017©Resolve) covering 846 ecoregions across 14 biomes
- World Database of Protected Areas inclusive of IUCN categories I–VI plus community conservancies and
  aboriginal lands
- Tree-cover maps (Hansen et al.) for forested ecoregions and anthropogenic biome exclusion for nonforested
  ones
- Two-threshold classification scheme (50% and 20%) enabling discrete status categories from continuous
  data
problem_structure:
  objects: '846 terrestrial ecoregions, each characterized by two scalar fractions: P (fraction of ecoregion
    area under protection) and H (fraction of unprotected natural habitat remaining).'
  unknown: The status category of each ecoregion and the global distribution of ecoregions across four
    categories, plus the feasibility of reaching 50% protection per ecoregion.
  constraints: P and H are bounded in [0, 1] and non-overlapping (protected area is a subset of the ecoregion,
    remaining habitat is outside it). Classification thresholds are fixed at P + H = 0.50 and P + H =
    0.20. Protected-area data includes all IUCN categories I–VI plus community and aboriginal lands, which
    may include paper parks or areas permitting extraction.
  objective: Determine how many ecoregions already meet, can reach, or are beyond a 50% protection target,
    producing a spatially explicit scorecard to guide conservation investment.
  regime: Global terrestrial scale with 846 discrete spatial units; each unit is a finite-area ecoregion
    with measurable land-cover and protection fractions. No asymptotic or sampling regime—this is a complete
    census of ecoregions.
  invariants: Each ecoregion's total area is fixed; P + H represents the total fraction of natural or
    protected area remaining, which can only decrease over time without intervention. The four-category
    classification is deterministic given (P, H) for each ecoregion.
failed_attempts:
- approach: Aggregate global percentage of land protected (single-number approach)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A single global percentage masked enormous variation across biomes and ecoregions, making
    it impossible to distinguish regions with ample intact habitat from those where 96% of natural habitat
    had already been converted, thus rendering the 50% target unactionable.
  span: s:003
- approach: Aichi Target 11 of 17% protection by 2020
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The 17% target was described as achievable but insufficient and was not derived from
    any science-based analysis of the area needed for comprehensive biodiversity conservation, leaving
    it unable to represent all species and ecosystems.
  span: s:004
- approach: Lack of spatial resolution in conservation planning
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without ecoregion-level data, policymakers could not observe which regions needed expansion
    versus restoration or which were already beyond recovery, making it impossible to guide where to invest
    conservation resources.
  span: s:014
operator_interface:
  requires:
  - A partition of the domain into spatially bounded, internally homogeneous units
  - A measurable quantity per unit that can be decomposed into an already-secured fraction and a remaining-available
    fraction
  - A science-based target threshold and a minimum-viability floor to define classification boundaries
  produces:
  - A per-unit status classification (e.g., already-met, reachable, recoverable, imperiled) replacing
    a single opaque aggregate
  - A scorecard revealing which units are feasible targets for intervention versus which require fundamentally
    different strategies
  conflicts_with:
  - When units are too heterogeneous internally, the aggregate-per-unit metric obscures critical sub-unit
    variation
  - When the secured fraction includes nominally designated but functionally inert sub-units (paper-park
    failure mode)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a heterogeneous global domain into bounded units, compute a per-unit aggregate
    ratio of secured-to-total, and classify each unit into discrete status categories via threshold rules,
    replacing a single opaque global metric with an actionable per-unit scorecard.

    '
  before_state: 'A single global aggregate percentage (e.g., fraction of domain under protection) that
    averages over enormous internal variation, making it impossible to distinguish units that are near-target
    from units that are far-beyond-recovery.

    '
  obstacle: 'A monolithic aggregate metric obscures the distribution of a quantity across heterogeneous
    sub-units, preventing identification of which sub-units are feasible targets for intervention and
    which are beyond recovery.

    '
  transformation: 'Partition the domain into spatially bounded units; for each unit compute the sum of
    an already-secured fraction and a remaining-available fraction; apply a two-threshold classification
    rule (target threshold and minimum-viability floor) to sort each unit into one of four discrete status
    categories.

    '
  invariant_exploited: 'Additivity of area fractions within a partition: the sum of the secured fraction
    and the remaining-available fraction is a valid upper bound on the achievable fraction per unit, enabling
    a simple threshold test without modeling internal dynamics.

    '
  cost_paid: 'Boundary effects at unit edges; inability to capture fine-scale internal heterogeneity (e.g.,
    endemism hotspots, sub-unit degradation); reliance on the assumption that area-based fractions are
    a sufficient proxy for the underlying quantity of interest.

    '
  preconditions:
  - The domain admits a partition into units that are internally more homogeneous than the global aggregate
  - A per-unit measurable quantity exists that decomposes into a secured fraction and a remaining-available
    fraction
  - A science-based target threshold and a minimum-viability floor are defined to set classification boundaries
  failure_modes:
  - Units designated as secured but functionally inert (e.g., paper parks) inflate the secured fraction
    without real conservation effect
  - Fine-scale heterogeneity within units (e.g., endemism hotspots, localized degradation) is invisible
    to the aggregate-per-unit metric
  - The threshold classification is a static snapshot; dynamic processes (habitat loss, restoration) can
    shift units across category boundaries over time
sources:
- id: PMC-5451287
  title: An Ecoregion-Based Approach to Protecting Half the Terrestrial Realm
  url: https://doi.org/10.1093/biosci/bix014
solves:
- P-an-ecoregion-based-approach-to-protecting-half-the-terre
uses:
- spatial-partition-into-homogeneous-units
- threshold-classification-on-aggregate-ratio
breaks_obstacle:
- aggregate-metric-masks-heterogeneity
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 56.45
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
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By mapping 846 terrestrial ecoregions against remaining natural habitat and existing protected areas, the authors show that 50% protection is achievable for most ecoregions—98 already exceed it, 313 can reach it with modest expansion, and only 207 are truly imperiled with an average of just 4% natural habitat remaining. [s:002]
- **The Trick:** Instead of asking a single global percentage question, the paper sorts every ecoregion into one of four status categories (Half Protected, Nature Could Reach Half, Nature Could Recover, Nature Imperiled) based on the sum of protected area plus remaining natural habitat, turning a vague aspiration into a concrete, spatially explicit scorecard. [s:009]
- **Counterfactual:** Without the ecoregion-level disaggregation, the global average of ~15% protected land would obscure the fact that 49% of ecoregions (411 of 846) still have enough intact habitat to reach 50% protection, making the target look hopeless when it is actually attainable in nearly half of Earth's ecoregions. [s:014]

## 1. What Was the Problem?
The Convention on Biological Diversity set a target of protecting 17% of terrestrial land by 2020 (Aichi Target 11), and roughly 15% of global land was already protected. [s:003] However, 17% is not a science-based level sufficient to represent all species and ecosystems or to conserve global biodiversity as required by the CBD. [s:004] Reviews of conservation plans demonstrated the scientific basis for a 50% protection target, and ecoregion-scale conservation plans across diverse habitats converged on the need to conserve about half of a given region. [s:004] The problem was that no one had systematically assessed, at global scale, whether this 50% target was actually achievable—how many ecoregions already met it, how many could reach it, and how many were beyond saving. [s:006]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior global assessments relied on aggregate percentages of land protected, which masked enormous variation across biomes and ecoregions. [s:003] The Aichi Target 11 of 17% was described as "achievable but insufficient"—it was not derived from any science-based analysis of what area is needed for comprehensive biodiversity conservation. [s:004] Without ecoregion-level data, policymakers could not distinguish between regions that already had enough intact habitat to reach 50% protection and those where 96% of natural habitat had already been converted to anthropogenic land use. [s:025] The bottleneck was not a lack of ambition but a lack of spatial resolution: a single global number could not guide where to invest conservation resources, which ecoregions needed expansion versus restoration, or which were already beyond recovery. [s:014]

## 3. What Solution Worked
The authors revised the 2001 map of terrestrial ecoregions (Olson et al.) into Ecoregions2017©Resolve, covering 846 ecoregions across 14 terrestrial biomes. [s:012] For each ecoregion, they quantified the extent of protected areas (using the World Database of Protected Areas, inclusive of IUCN categories I–VI plus community conservancies and aboriginal lands) and the extent of remaining natural habitat (using tree-cover maps for forested ecoregions and excluding anthropogenic biomes for nonforested ones). [s:007] They then sorted all 846 ecoregions into four categories: Half Protected (>50% protected), Nature Could Reach Half (protected + remaining habitat >50%), Nature Could Recover (protected + remaining habitat between 20–50%), and Nature Imperiled (protected + remaining habitat ≤20%). [s:009] This produced a concrete scorecard: 98 ecoregions (12%) already Half Protected, 313 (37%) could reach Half Protected, 228 (27%) could recover, and 207 (24%) were imperiled. [s:014]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Revise the ecoregion map.** The 2001 global ecoregion map was updated to Ecoregions2017©Resolve, with changes in four regions (Arabian Peninsula, some African deserts, Antarctica, southeastern United States), yielding 846 ecoregions across 14 biomes. [s:012]
2. **Quantify protected area per ecoregion.** The World Database of Protected Areas was used, including IUCN categories I–VI plus community conservancies, aboriginal ownership, and private lands, to measure the fraction of each ecoregion under protection. [s:007]
3. **Quantify remaining natural habitat per ecoregion.** Tree-cover maps (Hansen et al.) were used for forested ecoregions; anthropogenic biomes ("Anthromes") were excluded in nonforested ecoregions to estimate intact natural habitat. [s:007]
4. **Sort into four status categories.** Each ecoregion was classified as Half Protected, Nature Could Reach Half, Nature Could Recover, or Nature Imperiled based on the sum of protected area and remaining natural habitat relative to the 50% and 20% thresholds. [s:009]
5. **Produce a biome-level scorecard.** Results were tabulated across all 14 biomes, revealing that boreal forests had the greatest potential to reach Half Protected due to vast intact forest blocks, while tropical dry forests were the most endangered biome. [s:014] [s:022] [s:026]
6. **Identify success cases.** Namibia (47% protected via communal conservancies), Nepal (community forestry and buffer-zone revenue sharing), and Bhutan (51% protected, constitutional mandate for 60% forest cover) demonstrated that the 50% target was achievable even in developing nations. [s:031] [s:032] [s:033] [s:038]

## 5. Concrete Walkthrough / Core Equation
The core classification rule is a simple threshold function on two quantities per ecoregion: the fraction of ecoregion area that is protected ($P$) and the fraction that is unprotected natural habitat remaining ($H$). [s:009] The sum $P + H$ determines the category: if $P + H > 0.50$, the ecoregion is either Half Protected (if $P > 0.50$) or Nature Could Reach Half; if $0.20 < P + H \leq 0.50$, it is Nature Could Recover; if $P + H \leq 0.20$, it is Nature Imperiled. [s:009] [d:toy_check]

Consider a toy ecoregion of 1000 km² where 300 km² is protected and 250 km² of natural habitat remains outside protected areas. Then $P = 0.30$, $H = 0.25$, and $P + H = 0.55 > 0.50$, so this ecoregion falls into "Nature Could Reach Half." [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def classify_ecoregion(P, H):
    """Classify ecoregion into one of four protection categories.
    P = fraction protected, H = fraction remaining natural habitat (unprotected).
    Returns: 0=Half Protected, 1=Nature Could Reach Half,
             2=Nature Could Recover, 3=Nature Imperiled
    """
    total = P + H
    if P > 0.50:
        return 0  # Half Protected
    elif total > 0.50:
        return 1  # Nature Could Reach Half
    elif total > 0.20:
        return 2  # Nature Could Recover
    else:
        return 3  # Nature Imperiled

# Toy ecoregion: 30% protected, 25% remaining habitat
assert classify_ecoregion(0.30, 0.25) == 1  # Nature Could Reach Half (P+H=0.55)

# Toy ecoregion: 55% protected, 10% remaining habitat
assert classify_ecoregion(0.55, 0.10) == 0  # Half Protected (P>0.50)

# Toy ecoregion: 15% protected, 20% remaining habitat
assert classify_ecoregion(0.15, 0.20) == 2  # Nature Could Recover (P+H=0.35)

# Toy ecoregion: 5% protected, 10% remaining habitat
assert classify_ecoregion(0.05, 0.10) == 3  # Nature Imperiled (P+H=0.15)

# Boundary: exactly 50% protected
assert classify_ecoregion(0.50, 0.05) == 1  # Nature Could Reach Half (P=0.50, not >0.50)

# Boundary: exactly 20% total
assert classify_ecoregion(0.10, 0.10) == 3  # Nature Imperiled (P+H=0.20, not >0.20)
```
[d:toy_check]

## 6. Verification & Where It Breaks
The analysis acknowledges several sources of error. It cannot differentiate "paper parks"—designated protected areas that remain unprotected due to lack of enforcement—from well-managed ones. [s:019] Protected areas subjected to severe bushmeat-hunting pressures or overgrazing by domestic livestock are also ignored at this scale, despite being major threats. [s:019] Some protected areas permit industrial extraction activities that are plainly inconsistent with conservation objectives, yet these still count toward the protected fraction. [s:019] The method also does not account for fine-scale endemism or beta-diversity (species turnover along gradients), which means simple metrics of habitat loss and percent protection may underestimate the conservation crisis in biomes like tropical and subtropical grasslands, Mediterranean forests, and tropical moist and dry forests—regions with higher endemism that are disproportionately at risk. [s:027] The 50% threshold itself is aspirational and science-based but not a precise ecological formula; in the most heavily altered ecoregions (e.g., tall grass prairie with 99% converted to agriculture), achieving Half Protected is described as "inconceivable." [s:010] The framework provides a scorecard, not a guarantee—effective implementation, community engagement, and robust ecoregion strategies are essential to turn the classification into actual conservation outcomes. [s:039] [s:040]
