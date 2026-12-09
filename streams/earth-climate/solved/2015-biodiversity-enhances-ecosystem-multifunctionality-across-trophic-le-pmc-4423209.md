---
schema_version: '2.1'
id: PMC-4423209
kind: solved_problem
title: Biodiversity enhances ecosystem multifunctionality across trophic levels and
  habitats
year: 2015
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 5103b38391002f6458f34c6dd6427d867d2c861d29551d5041e9c8fb9b0154d5
one_sentence_insight: Biodiversity's role in sustaining many ecosystem functions simultaneously
  is systematically underestimated when only single functions are measured, and this
  effect strengthens as more functions are considered.
the_trick: Instead of averaging all ecosystem functions into a single multifunctionality
  index, the authors counted how many individual functions exceeded a moving threshold
  (1–99% of the maximum observed mean) and regressed that count against species richness
  using a quasi-Poisson GLMM with an identity link. This threshold-counting approach
  preserves tradeoff information that averaging destroys, and the identity link allows
  direct interpretation of the regression coefficient as the change in number of functions
  sustained per added species.
counterfactual: Without the threshold-counting approach, averaging would mask tradeoffs
  among functions—two functions at opposing extremes (strong tradeoff) would look
  identical to two functions at intermediate values (weak tradeoff)—and the field
  would have systematically underestimated biodiversity's role in multifunctional
  ecosystems.
enabling_conditions:
- A broad dataset of 94 experiments spanning five trophic groups and both aquatic
  and terrestrial habitats, providing generality beyond temperate grasslands.
- A direction-correction step assigning each function an expected ecological direction
  so that higher values always indicate better functioning before threshold analysis.
- A quasi-Poisson GLMM with random slope and intercept per study, allowing study-level
  heterogeneity without pooling away variation.
- Inclusion of the number of functions measured as a covariate, enabling the threshold-effect
  curve to reveal how biodiversity's role scales with multifunctionality breadth.
problem_structure:
  objects: Sets of ecosystem functions (e.g., biomass production, decomposition, resource
    use) measured across experimental richness gradients (R = 1, 2, …) in multiple
    trophic groups (detritivores, primary producers, herbivores, carnivores, dead
    organic matter) and habitats (aquatic, terrestrial). Each function has a mean
    response per treatment; the collection of functions per experiment forms a vector
    of standardized, direction-corrected values.
  unknown: The functional relationship β(threshold) between species richness and the
    count of ecosystem functions exceeding a moving threshold, and whether this relationship
    is consistently positive across thresholds, trophic levels, and habitats.
  constraints: Each function's threshold is defined relative to its own maximum observed
    mean across treatments (1–99%), making thresholds study-specific and function-specific.
    Functions must have an identifiable expected direction from ecological theory;
    functions without one are excluded. The count of functions is bounded by the total
    number measured per experiment, which varies across studies.
  objective: Determine whether increased species richness consistently sustains more
    ecosystem functions simultaneously (positive β across thresholds), and whether
    this effect varies by trophic group, habitat, or number of functions measured.
  regime: Empirical regime of controlled biodiversity experiments with 3+ species
    richness levels, measuring 2+ independent ecosystem functions per experiment,
    across 94 studies spanning aquatic and terrestrial ecosystems and five trophic
    groups.
  invariants: The maximum mean response per function per experiment is fixed by the
    data; direction-corrected values are invariant under subsequent transformations;
    the identity-link coefficient β is directly interpretable as Δ(functions above
    threshold) / Δ(richness) regardless of threshold level.
failed_attempts:
- approach: Averaging standardized function values into a single multifunctionality
    index
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The averaging approach cannot distinguish between scenarios where
    two functions are at their extremes (indicating strong tradeoffs) versus two functions
    at intermediate values (indicating weaker tradeoffs), because averaging collapses
    all information about individual function behavior into a single scalar that is
    insensitive to the shape of the function distribution.
  span: s:011
- approach: Narrow focus on a few functions related to biomass production, resource
    use, and decomposition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior syntheses focused almost exclusively on a few functions, ignoring
    functions with opposing expected directions (e.g., standing stock of resources
    predicted to decrease with consumer biodiversity), which meant that extrapolating
    positive results from a single function to infer biodiversity's role in complex
    systems ignored critical interplay among functions.
  span: s:003
- approach: Restricting multifunctionality studies to temperate grassland plant communities
    and bacterial biofilms
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The few studies investigating biodiversity and ecosystem multifunctionality
    together were conducted almost entirely in communities of temperate grassland
    plants with a few on bacterial biofilms, leaving the generality of the relationship
    unknown across taxa, trophic levels, and habitats.
  span: s:004
operator_interface:
  requires:
  - A set of ≥2 measurable response variables per experimental unit, each with a known
    or theoretically assignable expected direction of effect
  - A discrete manipulated factor with ≥3 levels (richness gradient) and replicated
    observations per level
  - Per-unit maximum achievable response for each variable (to define relative thresholds)
  produces:
  - A scalar count of variables exceeding a moving threshold, enabling regression
    of multifunctionality against the manipulated factor
  - A threshold-effect curve (β vs. threshold %) revealing how the factor's influence
    changes with the number of variables considered
  conflicts_with:
  - When the number of response variables is very small (e.g., 2), threshold-counting
    degenerates and averaging is equally informative
  - When functions are highly correlated (high pairwise rank correlation), the count
    double-counts a single underlying process, inflating apparent multifunctionality
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: threshold_count_multifunctionality
  abstract_form: 'Replace a single averaged composite score over N response variables
    with a threshold-relative counting function that tallies how many variables exceed
    a moving percentile of their observed maximum, then regress that count against
    a manipulated factor via a mixed-effects model with identity link, yielding a
    slope interpretable as Δ(count)/Δ(factor) and a curve of slopes across thresholds.

    '
  before_state: 'A set of N response variables measured across multiple levels of
    a manipulated factor, where averaging into a single composite index obscures tradeoffs
    (one variable high while another is low) and cannot distinguish strong from weak
    tradeoffs.

    '
  obstacle: 'Averaging standardized values into a single multifunctionality index
    is blind to tradeoffs: two variables at extreme opposite values (strong tradeoff)
    and two at intermediate values (weak tradeoff) yield the same average, making
    it impossible to detect whether the manipulated factor sustains many functions
    simultaneously or merely shifts the mean.

    '
  transformation: '(1) Assign a theoretical direction to each variable so that higher
    always means better. (2) For each variable, identify the maximum observed mean
    across all factor levels. (3) Set thresholds at p% (p ∈ {1,…,99}) of each variable''s
    maximum. (4) For each factor level, count how many variables exceed their respective
    threshold. (5) Fit a quasi-Poisson GLMM with identity link, factor level as fixed
    effect, study as random slope+intercept, and number of variables as covariate.
    (6) Plot the regression coefficient β against threshold p to obtain a threshold-effect
    curve.

    '
  invariant_exploited: 'Monotone threshold-relative counting preserves the ordinal
    ranking of each variable within its own scale while discarding cardinal magnitude,
    so that a variable''s contribution to the count is invariant to its absolute units
    and to the scale of other variables; the identity link in the GLMM preserves the
    additive interpretation Δ(count)/Δ(factor) without re-transformation.

    '
  cost_paid: 'Information loss from cardinal magnitudes: once a variable exceeds the
    threshold, its actual value is irrelevant, so large differences above threshold
    are invisible. The choice of threshold grid (1–99%) is arbitrary and the curve
    near extremes (very low or very high thresholds) is uninformative because no factor
    level can exceed an unachievable maximum. The approach also requires a theoretically
    justified direction assignment for each variable; variables with ambiguous direction
    must be excluded, reducing N.

    '
  preconditions:
  - Each response variable must have a theoretically or empirically justifiable expected
    direction of effect on the manipulated factor
  - The maximum observed mean per variable must be attainable or near-attainable within
    the experimental design (otherwise high thresholds are vacuous)
  - Variables should be sufficiently decorrelated (low pairwise rank correlation)
    so that the count is not dominated by a single underlying process
  failure_modes:
  - When many variables are highly correlated, the count inflates apparent multifunctionality
    by double-counting a single latent process
  - At very high thresholds (near 99%), no factor level may exceed the threshold,
    producing a spurious null effect regardless of the true relationship
  - When the manipulated factor has only 2 levels, the count-vs-level regression degenerates
    to a two-point slope with no curvature information
  - Tradeoffs that are symmetric (one variable up, another down by the same amount)
    can cancel in the count, masking the tradeoff at intermediate thresholds
sources:
- id: PMC-4423209
  title: Biodiversity enhances ecosystem multifunctionality across trophic levels
    and habitats
  url: https://doi.org/10.1038/ncomms7936
solves:
- P-biodiversity-enhances-ecosystem-multifunctionality-acros
uses:
- threshold-counting-multifunctionality-index
- quasi-poisson-glmm-identity-link
- direction-corrected-function-alignment
breaks_obstacle:
- averaging-masks-tradeoffs-among-many-functions
- narrow-function-scope-prevents-generalization
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5047f756a6a2
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 63.06
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Biodiversity's importance for ecosystem functioning is systematically underestimated when only single functions are measured; across 94 experiments spanning five trophic groups and both aquatic and terrestrial habitats, increased species richness consistently sustains more ecosystem functions simultaneously, and this effect strengthens as more functions are considered [s:012][s:002].
- **The Trick:** Rather than averaging all functions into a single index (which masks tradeoffs), the authors counted how many individual functions exceeded a moving threshold (1–99% of the maximum observed mean) and regressed that count against species richness using a quasi-Poisson GLMM with an identity link, allowing the slope and intercept to vary by study [s:005][s:017][s:018].
- **Counterfactual:** Without the threshold-counting approach, tradeoffs among functions would remain invisible—averaging cannot distinguish two functions at their extremes (strong tradeoff) from two functions at intermediate values (weak tradeoff), and would have systematically underestimated biodiversity's role in multifunctional ecosystems [s:011][s:012].

## 1. What Was the Problem?

Natural ecosystems perform many interconnected processes, yet prior syntheses of biodiversity–ecosystem functioning research focused almost exclusively on a few functions related to biomass production, resource use, and decomposition [s:003]. This narrow focus led some researchers to question whether biodiversity enhances the functioning of whole ecosystems, because extrapolating positive results from a single function to infer biodiversity's role in complex systems ignores the interplay among functions [s:003]. The few studies that had investigated biodiversity and ecosystem multifunctionality together were conducted almost entirely in communities of temperate grassland plants, with a few on bacterial biofilms, leaving the generality of the relationship unknown [s:004]. The core problem was that no comprehensive test existed for a general relationship between biodiversity and ecosystem multifunctionality across taxa, trophic levels, and habitats [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant approach—averaging standardized function values into a single multifunctionality index—cannot readily identify tradeoffs among functions [s:011]. For example, it cannot distinguish between scenarios where two functions are performing at their extremes, indicative of strong tradeoffs, versus two functions performing at intermediate values, indicative of weaker tradeoffs [s:011]. Additionally, prior syntheses typically focused on a few ecosystem functions related to biomass production, resource use, and decomposition, which meant that functions with opposing expected directions (e.g., standing stock of resources predicted to decrease with consumer biodiversity) were not properly accounted for [s:003][s:014]. The complex interactions among species and functions raised two opposing possibilities: species may appear more functionally unique as more processes are considered, or tradeoffs among functions may decrease multifunctionality if some functions must be low for others to be high [s:004]. Without a method that could simultaneously track many functions and reveal tradeoffs, the field could not resolve whether biodiversity loss threatens ecosystem multifunctionality [s:003][s:004].

## 3. What Solution Worked

The authors assembled data from 94 published experiments spanning a broad range of taxa and ecosystems, manipulating the richness of ≥3 species in one of five groups: dead organic matter, detritivores, primary producers, herbivores, and carnivores, with studies evenly divided between aquatic and terrestrial habitats [s:005]. They quantified multifunctionality using a threshold-counting approach: for each function in each experiment, they identified the maximum mean response across all treatments, then determined which treatments attained a given threshold (1–99%) of that maximum, tallying the number of functions exceeding the threshold for each richness level [s:005][s:016]. They modeled this count against richness using a generalized mixed effects model with a quasi-Poisson error distribution and identity link, allowing slope and intercept to vary by study, and included the number of functions measured as a covariate [s:017][s:018]. They also assigned an expected direction to each function based on ecological theory, transforming values so that higher always meant better functioning [s:014][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data assembly:** The authors revisited 192 studies and identified 94 experiments that measured ≥2 independent ecosystem functions, extracting means, variances, sample sizes, metadata, and species names for monocultures [s:013].
2. **Direction correction:** Each function was assigned an expected direction of the biodiversity effect based on ecological theory or the authors' original presentation; functions where the expected direction could not be identified were excluded [s:014]. Transformed values were carried through all subsequent analyses [s:015].
3. **Threshold identification:** For each function in each experiment, the maximum mean response across all treatments was identified, and thresholds from 1% to 99% of that maximum were set [s:016]. The number of functions exceeding each threshold was tallied for each richness level [s:016].
4. **GLMM fitting:** A quasi-Poisson GLMM with identity link was fit for every threshold level (99 models total), with richness as the fixed effect, number of functions as a covariate, and study as a random effect on both slope and intercept [s:017][s:018]. The identity link allowed direct interpretation of regression coefficients as the change in number of functions per added species [s:018].
5. **Threshold-effect curve construction:** Linear coefficients (β) from each regression were plotted against the corresponding threshold, revealing that biodiversity always had a significant positive or neutral effect but never a significant negative effect on multifunctionality, regardless of how many functions were measured [s:007].
6. **Trophic and habitat decomposition:** A modified GLMM including System and Trophic Group effects revealed stronger biodiversity effects for herbivores than plants, consistent across aquatic and terrestrial habitats [s:008][s:019].
7. **Complementarity check:** An index quantifying the proportion of functions maximized or minimized by different species in monoculture showed that 69% (±0.02) of functions were maximized and 71% (±0.02) were minimized by different species, confirming species complementarity [s:009][s:020].

## 5. Concrete Walkthrough / Core Equation

Consider a toy experiment with 3 species richness levels (R = 1, 2, 3) and 4 ecosystem functions, each with a known maximum mean response across treatments [d:toy_check]. We set thresholds at 50% of each function's maximum and count how many functions exceed that threshold at each richness level [d:toy_check]. The GLMM identity-link slope β represents the change in the number of functions exceeding the threshold per unit increase in richness [d:toy_check]. We verify that the linear regression of function count on richness yields the expected positive slope, confirming the core identity: β = Δ(functions above threshold) / Δ(richness) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy: 3 richness levels, 4 functions, thresholds at 50% of max
# Function values per treatment (rows = richness 1,2,3; cols = F1..F4)
func_values = np.array([
    [0.3, 0.2, 0.4, 0.1],  # richness = 1
    [0.5, 0.4, 0.3, 0.3],  # richness = 2
    [0.7, 0.6, 0.5, 0.5],  # richness = 3
])

# Max mean per function across treatments
max_vals = func_values.max(axis=0)  # [0.7, 0.6, 0.5, 0.5]

# Threshold = 50% of max
thresholds = 0.5 * max_vals  # [0.35, 0.30, 0.25, 0.25]

# Count functions above threshold per richness level
counts = (func_values >= thresholds).sum(axis=1)  # [1, 3, 4]

# Linear regression slope (OLS) of counts vs richness
richness = np.array([1, 2, 3], dtype=float)
beta = np.polyfit(richness, counts.astype(float), 1)[0]

# Verify: slope is positive and equals cov(r,c)/var(r)
r_mean, c_mean = richness.mean(), counts.mean()
beta_manual = np.sum((richness - r_mean) * (counts - c_mean)) / np.sum((richness - r_mean)**2)
assert np.isclose(beta, beta_manual), "OLS slope mismatch"
assert beta > 0, "Biodiversity effect should be positive"
```

## 6. Verification & Where It Breaks

The threshold-counting approach was validated through a sensitivity analysis in which each study was individually removed and the threshold analyses re-run at 20%, 40%, 60%, and 80% thresholds; in all cases, the 95% confidence intervals overlapped, indicating that no single study had an inordinate influence on the results [s:022]. The authors also confirmed that mean pairwise rank correlations among functions were low (r = 0.19) and tended to decline with an increasing number of functions, ruling out the explanation that correlated functions merely reflect the same underlying process [s:009]. However, the approach has limitations: in a number of individual cases, biodiversity had a negative effect on multifunctionality, and the proportion of negative effects tended to increase with more functions measured, possibly reflecting increasing frequency of tradeoffs or short experimental time scales [s:010]. The analysis also revealed a dip in the biodiversity effect around the 50% threshold, particularly when many functions were measured, which the authors attributed to functions negatively affected by biodiversity [s:010]. For carnivores, the extremely small sample size (N = 3) meant the authors had little confidence in the observed pattern [s:008]. Finally, defining the maximum threshold at an unachievable high value inevitably leads to finding no biodiversity effect at high thresholds because no biodiversity level can reach the threshold, so care should be taken to avoid over-interpreting biodiversity effects near zero at high or low thresholds [s:016].
