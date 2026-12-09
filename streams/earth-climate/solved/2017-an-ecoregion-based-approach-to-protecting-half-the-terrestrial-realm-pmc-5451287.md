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
one_sentence_insight: Partitioning Earth's land into 846 ecoregions and scoring each
  against a 50% protection threshold revealed that 24% are already beyond saving while
  37% can still reach the goal.
the_trick: The authors revised the 2001 global ecoregion map into Ecoregions2017©Resolve
  (846 ecoregions across 14 biomes) and measured, for each ecoregion, the fraction
  of area under formal protection and the fraction of remaining natural habitat. Summing
  these two fractions and comparing against fixed thresholds (50% and 20%) sorted
  every ecoregion into one of four actionable categories, converting a vague global
  aspiration into a concrete, auditable scorecard.
counterfactual: Without the ecoregion-level scorecard, the aggregate global figure
  of roughly 15% protected land would have masked the fact that 207 ecoregions have
  lost an average of 96% of their natural habitat, rendering the conservation crisis
  invisible at continental scale.
enabling_conditions:
- Revised high-resolution global ecoregion map (Ecoregions2017©Resolve) covering 846
  terrestrial ecoregions across 14 biomes
- World Database of Protected Areas providing spatial extent of IUCN categories I–VI
  plus community conservancies and aboriginal lands
- Hansen tree-cover maps for forested ecoregions and Anthromes exclusion for nonforested
  ecoregions to quantify remaining natural habitat
- Simple two-variable classification rule (protected fraction p, remaining habitat
  fraction h) with fixed thresholds at 50% and 20%
problem_structure:
  objects: '846 terrestrial ecoregions, each a spatial polygon nested within one of
    14 biomes, characterized by two scalar fractions: protected-area fraction (p)
    and remaining-natural-habitat fraction (h).'
  unknown: For each ecoregion, the protection-status category (Half Protected, Could
    Reach Half, Could Recover, or Imperiled) determined by the pair (p, h) and its
    thresholds.
  constraints: Protected area and remaining natural habitat are mutually exclusive
    spatial extents within each ecoregion; their sum p + h cannot exceed 1.0. Categories
    are defined by hard thresholds at p = 0.50 and s = p + h at 0.50 and 0.20.
  objective: Classify every ecoregion into one of four conservation-status categories
    and aggregate results by biome to identify which regions can still reach 50% protection
    and which are already lost.
  regime: Global terrestrial scale with 846 discrete spatial units; each unit is a
    finite polygon with measurable area fractions, not a continuous field.
  invariants: The total area of each ecoregion is fixed; the sum of protected area
    plus remaining natural habitat is bounded above by 1.0; biome membership is fixed
    by the ecoregion map.
failed_attempts:
- approach: Aggregate global percentage of land protected (single-number metric)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The aggregate figure of approximately 15% of global land protected
    concealed enormous variation across biomes and ecoregions, making it impossible
    to distinguish ecoregions that merely needed modest expansion from those where
    96% of natural habitat had already been converted to anthropogenic land use.
  span: s:003
- approach: Aichi Target 11 at 17% protection as a policy benchmark
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The 17% target was achievable but was not derived from a science-based
    analysis of what level of protection is needed to represent all species and ecosystems,
    leaving it insufficient as a conservation goal.
  span: s:004
- approach: Pre-2017 global ecoregion map (2001 version) without revision
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The 2001 ecoregion map contained inaccuracies in four regions—the
    Arabian Peninsula, some arid and drier ecoregions of Africa, Antarctica, and the
    southeastern United States—meaning the spatial substrate itself was unreliable
    for fine-scale conservation assessment.
  span: s:012
operator_interface:
  requires:
  - A partition of the domain into a fixed finite set of mutually exclusive and exhaustive
    units
  - Two independently measurable per-unit quantities whose sum is bounded and comparable
    to a fixed threshold
  - A revised spatial substrate (partition boundaries updated to current state of
    knowledge)
  produces:
  - A per-unit categorical status label derived from a piecewise threshold function
    of two summed measures
  - An aggregate distribution of unit counts across categories, exposing heterogeneity
    masked by global averages
  conflicts_with:
  - When units are not spatially contiguous or when boundary revision is impossible,
    the partition substrate is invalid
  - When the two per-unit measures cannot be independently quantified at the partition
    resolution, the classification collapses
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a heterogeneous domain into a fixed finite set of mutually
    exclusive units, measure two complementary per-unit quantities, sum them, and
    apply a piecewise threshold function to assign each unit a discrete status category,
    thereby replacing a single aggregate metric with a per-unit diagnostic scorecard
    that exposes hidden heterogeneity.

    '
  before_state: 'A heterogeneous domain assessed only by a single global aggregate
    metric (e.g., total fraction protected), which obscures wide variation across
    sub-regions and makes it impossible to distinguish units that are near-target
    from units that have already collapsed.

    '
  obstacle: 'The aggregate metric is a single scalar that averages over enormous sub-regional
    variation; no existing framework simultaneously measures two complementary per-unit
    quantities at a resolution fine enough to classify each unit''s status relative
    to a fixed target, leaving the conservation (or analogous) crisis invisible at
    the scale where action is needed.

    '
  transformation: '(1) Revise the partition into N mutually exclusive, exhaustive
    units. (2) For each unit u, independently measure quantity A(u) (e.g., already-protected
    fraction) and quantity B(u) (e.g., remaining natural fraction). (3) Compute S(u)
    = A(u) + B(u). (4) Apply a piecewise threshold function f(S, A) mapping each unit
    to one of K discrete categories based on fixed cutoffs on S and A. (5) Tabulate
    the distribution of unit counts across categories, optionally aggregated by a
    higher-level grouping.

    '
  invariant_exploited: 'Additivity of the two per-unit measures: the sum S(u) = A(u)
    + B(u) is a meaningful upper bound on the total fraction of the unit that is or
    could be in a desired state, because A and B are disjoint by construction (protected
    area is a subset of the unit, remaining habitat is outside protected area). This
    additivity allows a single scalar threshold to partition units into actionable
    categories.

    '
  cost_paid: 'Requires a revised, authoritative partition (spatial substrate) that
    must be maintained and updated; the two per-unit measures must each be independently
    quantified at the partition resolution, doubling measurement effort; the piecewise
    threshold function introduces boundary sensitivity near cutoff values (units just
    above or below a threshold may receive qualitatively different labels); the framework
    is necessary but not sufficient—it cannot capture within-unit heterogeneity, quality
    of management, or fine-scale endemism.

    '
  preconditions:
  - The domain admits a partition into a fixed finite set of mutually exclusive and
    exhaustive units at a resolution finer than the aggregate but coarser than individual
    elements
  - Two per-unit quantities can be independently measured and are disjoint (their
    sum does not double-count)
  - A fixed, externally justified threshold exists against which the summed quantity
    is compared
  - The partition boundaries are revised to reflect current state of knowledge before
    measurement
  failure_modes:
  - When the partition is stale or inaccurate, units are misclassified and the scorecard
    misleads
  - When one of the two per-unit measures is systematically overestimated (e.g., paper
    parks counted as protected), the classification overstates progress
  - When within-unit heterogeneity is extreme (e.g., high endemism concentrated in
    a small sub-area), the unit-level average underestimates the crisis
  - When the two measures are not truly disjoint (overlap or double-counting), the
    sum S(u) exceeds the true fraction and thresholds become invalid
  - When the domain is too heterogeneous for any single partition to be meaningful
    (e.g., transitional zones between units), boundary effects dominate
sources:
- id: PMC-5451287
  title: An Ecoregion-Based Approach to Protecting Half the Terrestrial Realm
  url: https://doi.org/10.1093/biosci/bix014
solves:
- P-an-ecoregion-based-approach-to-protecting-half-the-terre
uses:
- revised-spatial-partition-substrate
- dual-measure-per-unit-summation
- threshold-based-categorical-classification
breaks_obstacle:
- aggregate-metric-conceals-unit-level-crisis
- no-unified-framework-for-unit-scale-assessment
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a9b37a1c2c03
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 59.05
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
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

- **One-Sentence Insight:** By mapping Earth's 846 terrestrial ecoregions against remaining natural habitat and existing protected areas, the authors showed that 98 ecoregions (12%) already exceed Half Protected, 313 (37%) can still reach the target, and 207 (24%) are in peril with an average of only 4% of natural habitat remaining [s:002].
- **The Trick:** Rather than treating the planet as a single undifferentiated land mass, the authors partitioned it into 846 ecoregions nested within 14 biomes and classified each one into four protection-status categories based on the sum of protected area plus remaining natural habitat, turning a vague global aspiration into a concrete, auditable scorecard [s:008][s:009].
- **Counterfactual:** Without the ecoregion-level scorecard, the global 15% protection figure [s:003] would have masked the fact that 207 ecoregions have lost an average of 96% of their natural habitat [s:025], making the conservation crisis invisible at aggregate scale.

## 1. What Was the Problem?

The Convention on Biological Diversity set a target to protect 17% of terrestrial land and inland water areas by 2020 through Aichi target 11, and approximately 15% of global land was already protected [s:003]. However, 17% is not a science-based level of protection that will achieve representation of all species or ecosystems, as required by the CBD [s:004]. Reviews of conservation plans demonstrated the scientific basis for a 50% protection target to achieve comprehensive biodiversity conservation [s:004]. The core problem was that no one had systematically assessed whether this 50% goal was actually attainable, which ecoregions could still reach it, and which were already beyond saving [s:006]. The authors needed to answer two basic questions: Is the aspirational goal of protecting half of nature in the terrestrial realm possible, and which half should be protected, and how much of it has already been conserved [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The existing global metric—approximately 15% of land protected [s:003]—was an aggregate number that concealed enormous variation across biomes and ecoregions. Aichi target 11 at 17% was achievable but insufficient because it was not derived from a science-based analysis of what is needed to represent all species and ecosystems [s:004]. Prior assessments lacked a unified spatial framework that simultaneously measured remaining natural habitat and existing protected areas at a resolution fine enough to guide ecoregion-scale conservation plans [s:007]. The 2001 map of terrestrial ecoregions existed but needed revision in four regions—the Arabian Peninsula, some desert and drier ecoregions of Africa, Antarctica, and the southeastern United States—to accurately reflect current biogeographic understanding [s:012]. Without this revised spatial substrate and a clear four-category classification scheme, the conservation community could not distinguish ecoregions that merely needed modest expansion from those where 96% of natural habitat had already been converted to anthropogenic land use [s:025].

## 3. What Solution Worked

The authors revised the 2001 global ecoregion map into Ecoregions2017©Resolve, covering 846 terrestrial ecoregions across 14 biomes [s:008][s:012]. They then measured, for each ecoregion, the extent of protected areas (using the World Database of Protected Areas, inclusive of IUCN categories I–VI plus community conservancies and aboriginal lands) and the extent of remaining natural habitat (using tree-cover maps for forested ecoregions and excluding anthropogenic biomes for nonforested ones) [s:007]. Each ecoregion was sorted into one of four categories: Half Protected (>50% protected), Nature Could Reach Half (<50% protected but protected + remaining habitat >50%), Nature Could Recover (protected + remaining habitat between 20% and 50%), and Nature Imperiled (protected + remaining habitat ≤20%) [s:009]. This produced a global scorecard: 98 ecoregions (12%) are Half Protected, 313 (37%) are Nature Could Reach Half, 228 (27%) are Nature Could Recover, and 207 (24%) are Nature Imperiled [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Revise the spatial substrate.** The 2001 ecoregion map was updated to Ecoregions2017©Resolve, with changes in four regions (Arabian Peninsula, African arid zones, Antarctica, southeastern US), yielding 846 ecoregions across 14 biomes [s:012][s:008].
2. **Measure protected area extent.** For each ecoregion, the authors summed protected area from the World Database of Protected Areas, including IUCN categories I–VI, community conservancies, aboriginal ownership, and private lands [s:007].
3. **Measure remaining natural habitat.** In forested ecoregions, tree-cover maps (Hansen et al.) were used; in nonforested ecoregions, anthropogenic biomes ("Anthromes") were excluded to isolate natural habitat [s:007].
4. **Classify each ecoregion.** The sum of protected area plus remaining natural habitat was compared against thresholds: >50% → Half Protected; >50% but protected <50% → Nature Could Reach Half; 20–50% → Nature Could Recover; ≤20% → Nature Imperiled [s:009].
5. **Aggregate by biome.** Results were tabulated across all 14 biomes, revealing that forested biomes (476 ecoregions) and nonforested biomes (370 ecoregions) are evenly represented in the Nature Imperiled category [s:020][s:026].
6. **Identify success cases.** Three countries—Namibia (47% protected), Nepal (community-managed forests), and Bhutan (51% protected, constitutional 60% forest mandate)—demonstrated that Half Protected is achievable even in developing nations [s:031][s:032][s:038].

## 5. Concrete Walkthrough / Core Equation

The classification rule for each ecoregion is a simple piecewise function of two inputs: the fraction of ecoregion area that is protected (`p`) and the fraction that is remaining natural habitat outside protected areas (`h`). The sum `p + h` determines the category [s:009]. Below is a deterministic check using fixed arrays that verifies the four-category classification against known thresholds [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Per [s:009]:
#   Half Protected: "More than 50% of the total ecoregion area is protected" → p > 0.50
#   Nature Could Reach Half: "sum of total ecoregion protected and unprotected
#     natural habitat remaining is more than 50%" → s > 0.50
#   Nature Could Recover: "sum ... less than 50% but more than 20%" → 0.20 < s < 0.50
#   Nature Imperiled: "sum ... less than or equal to 20%" → s <= 0.20
#
# Categories: 0=Half Protected, 1=Could Reach Half, 2=Could Recover, 3=Imperiled

def classify(p, h):
    s = p + h
    if p > 0.50:
        return 0
    elif s > 0.50:
        return 1
    elif s > 0.20:
        return 2
    else:
        return 3

# Fixed test cases: (protected_frac, remaining_habitat_frac, expected_category)
cases = np.array([
    [0.55, 0.10, 0],  # p=0.55 > 0.50 → Half Protected
    [0.30, 0.35, 1],  # p=0.30, s=0.65 > 0.50 → Could Reach Half
    [0.15, 0.20, 2],  # s=0.35, 0.20 < s < 0.50 → Could Recover
    [0.05, 0.10, 3],  # s=0.15 <= 0.20 → Imperiled
    [0.50, 0.00, 2],  # p=0.50 NOT > 0.50; s=0.50 NOT > 0.50; 0.20 < s → Could Recover
    [0.10, 0.10, 3],  # s=0.20 <= 0.20 → Imperiled
    [0.10, 0.11, 2],  # s=0.21, 0.20 < s < 0.50 → Could Recover
])

for row in cases:
    p, h, expected = row
    assert classify(p, h) == expected, f"Failed for p={p}, h={h}"
```

The function first checks whether protected area alone exceeds 50% (Half Protected). If not, it checks whether the sum of protected plus remaining habitat exceeds 50% (Nature Could Reach Half). If that sum falls between 20% and 50%, the ecoregion is Nature Could Recover. If the sum is 20% or less, it is Nature Imperiled [s:009].

## 6. Verification & Where It Breaks

The analysis operates at global scale and inevitably involves error [s:019]. The authors could not differentiate "paper parks"—designated protected areas that remain unprotected due to lack of enforcement—from well-managed reserves [s:019]. Protected areas subjected to severe bushmeat-hunting pressures or overgrazing by domestic livestock are also ignored at this scale, despite being major threats [s:019]. Some protected areas permit industrial extraction expressly allowed by governments, which is plainly inconsistent with conservation objectives [s:019]. The classification also does not account for fine-scale endemism or beta-diversity (turnover of species with distance or along gradients), meaning simple metrics of habitat loss and percent protection may underestimate the conservation crisis in biomes with higher endemism such as tropical and subtropical grasslands, savannas, and shrublands, Mediterranean forests, woodlands, and scrub, and tropical moist and dry forests [s:027]. In the most heavily altered ecoregions—such as the tall grass prairie where 99% of land is devoted to agriculture—achieving Half Protected is inconceivable because of extreme rates of conversion [s:010]. The framework therefore provides a necessary but not sufficient scorecard: it identifies where conservation is possible and where it is already lost, but cannot by itself guarantee effective management or capture species-level biodiversity value [s:019][s:027].
