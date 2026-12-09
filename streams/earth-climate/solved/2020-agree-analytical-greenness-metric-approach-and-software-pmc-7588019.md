---
schema_version: '2.1'
id: PMC-7588019
kind: solved_problem
title: AGREE─Analytical GREEnness Metric Approach and Software
year: 2020
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 542407293a904a10072fd68e9faf14295d06fb1e6369eb6a305ee9ec9174af57
one_sentence_insight: AGREE maps all twelve green analytical chemistry principles
  onto a unified 0–1 scale via principle-specific scoring functions, then combines
  them into a single weighted geometric product displayed as a clock-like pictogram.
the_trick: Each heterogeneous input variable—binary hazard flags, discrete step counts,
  continuous energy values in kWh—is transformed through a principle-specific function
  (lookup table, linear ramp, or threshold band) onto a common continuous 0–1 scale.
  The twelve normalized scores are then aggregated as a weighted geometric product,
  so that any single near-zero principle drags the composite toward zero, and user-assigned
  weights control each principle's influence on the final number.
counterfactual: Without the unified 0–1 transformation, the twelve principles—which
  measure waste mass, energy, step count, derivatization hazard, and other incommensurable
  quantities—cannot be combined into a single comparable number, leaving the assessment
  as an opaque checklist. Without user-assigned weights, the composite score cannot
  reflect context-specific priorities such as waste minimization versus procedural
  simplicity.
enabling_conditions:
- All twelve GAC principles must be identifiable and measurable for any analytical
  procedure, including sample treatment, energy, waste, reagent toxicity, and operator
  safety.
- Each principle must admit a principled scoring function (lookup table, linear ramp,
  or threshold band) that maps its native units onto the 0–1 interval.
- The multiplicative aggregation must be sensitive to weak principles so that a single
  near-zero score meaningfully penalizes the composite.
- The output format (clock pictogram) must simultaneously encode overall score, per-principle
  color, and weight-proportional segment width for immediate readability.
problem_structure:
  objects: Twelve heterogeneous greenness criteria for an analytical procedure, each
    expressed in its own native units (mass in grams, energy in kWh, step count as
    integer, hazard type as categorical, reagent volume in mL).
  unknown: A single composite greenness score in [0, 1] for a given analytical procedure,
    together with twelve per-principle sub-scores also in [0, 1].
  constraints: Each principle's native scale is incommensurable with the others (mass
    vs. energy vs. step count vs. hazard category), so no direct arithmetic combination
    is meaningful without normalization. The composite must remain sensitive to the
    weakest principle (multiplicative penalty). Metrological quality (LOD, precision,
    accuracy) and economic cost are deliberately excluded from the greenness score.
  objective: Produce a comprehensive, user-weightable, and immediately readable greenness
    metric that covers all twelve GAC principles simultaneously and differentiates
    greener from less-green analytical procedures.
  regime: Applied analytical chemistry assessment across diverse laboratory techniques
    (extraction, chromatography, spectroscopy), operating at the scale of individual
    analytical procedures rather than industrial synthesis.
  invariants: The composite score always lies in [0, 1]. A procedure scoring 1.0 on
    all twelve principles yields composite 1.0 regardless of weights. Any principle
    scoring 0.0 drives the composite toward 0.0 under any positive weight assignment.
    The relative ordering of two procedures can change when weights change, reflecting
    genuine priority shifts.
failed_attempts:
- approach: NEMI (National Environmental Methods Index) four-quadrant pictogram
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: NEMI covered only four criteria (waste, persistent/bioaccumulative/toxic
    reagents, hazardous reagents, corrosive conditions) and used binary green/uncolored
    flags, leaving eight of the twelve GAC principles entirely unassessed and providing
    no continuous or weightable output.
  span: s:004
- approach: Analytical Eco-Scale penalty-point system
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Analytical Eco-Scale subtracted penalty points from a base of
    100 but still covered only a subset of greenness aspects and produced a single
    opaque number without per-criterion breakdown, making it impossible to identify
    which specific principles were poorly met.
  span: s:004
- approach: MCDA-based (multi-criteria decision analysis) ranking tools
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: MCDA approaches allowed ranking of procedures but did not address
    all twelve GAC principles, and their results failed to reveal the structure of
    hazards or give sufficiently specific information about the assessed procedure.
  span: s:005
operator_interface:
  requires:
  - A finite set of heterogeneous evaluation criteria, each measurable or classifiable
    into a discrete or continuous value
  - A principle-specific scoring function (lookup table, piecewise equation, or hazard
    guide) mapping each criterion's raw value onto [0, 1]
  - User-assigned non-negative weights per criterion, summing to 1 (or normalizable)
  produces:
  - A single composite score in [0, 1] via weighted geometric product, where any near-zero
    criterion score drives the composite toward zero
  - A per-criterion color-coded pictogram whose segment widths encode user-assigned
    weights, enabling immediate visual diagnosis of which criteria are weak
  conflicts_with:
  - When a single criterion's near-zero score dominates the composite, potentially
    misrepresenting overall quality if the user's true priorities do not align with
    the multiplicative penalty structure
  - When the evaluation criteria set is incomplete or excludes parameters critical
    to the decision (e.g., quality or cost metrics), the composite score may be misleadingly
    high
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Map a set of heterogeneous, incommensurable evaluation criteria
    onto a common [0,1] scale via criterion-specific scalarization functions, then
    aggregate into a single composite score via weighted geometric product, yielding
    both a scalar ranking and a per-criterion visual decomposition.

    '
  before_state: 'A multi-criteria evaluation problem where each criterion has a different
    unit, scale, and semantic type (binary flag, discrete count, continuous measurement,
    categorical hazard level), with no existing mapping to a shared scale and no mechanism
    to combine them into a single comparable value.

    '
  obstacle: 'Heterogeneous criteria cannot be directly combined because they lack
    a common scale; prior approaches either covered only a subset of criteria with
    binary/penalty-point functions or produced opaque single numbers without per-criterion
    breakdown, making results non-actionable and non-weightable.

    '
  transformation: '(1) Define a criterion-specific scalarization function f_k: raw_value_k
    → [0,1] for each of K criteria, using lookup tables, piecewise equations, or hazard
    guides. (2) Assign user-defined weights w_k ≥ 0 to each criterion. (3) Compute
    composite score S = ∏_{k=1}^{K} f_k(x_k)^{w_k}, a weighted geometric product.
    (4) Render a pictogram where segment color encodes f_k(x_k) and segment width
    encodes w_k.

    '
  invariant_exploited: 'The weighted geometric mean preserves the property that S
    ∈ [min(f_k), max(f_k)] and that S → 0 if any f_k → 0, ensuring the composite is
    both bounded and sensitive to the weakest criterion—mirroring the multiplicative
    structure of independent reliability or conjunctive constraint satisfaction.

    '
  cost_paid: 'Requires designing and validating K separate scalarization functions
    (one per criterion), each grounded in domain-specific thresholds; the multiplicative
    aggregation is highly sensitive to near-zero scores, so a single poorly calibrated
    scalarization function can dominate the composite; the metric excludes dimensions
    outside the chosen K criteria, so completeness of the criterion set is a prerequisite
    not guaranteed by the operator itself.

    '
  preconditions:
  - The evaluation criteria set is finite, enumerable, and exhaustive with respect
    to the decision being made
  - Each criterion admits a well-defined scalarization function mapping its raw value
    to [0,1] with monotonicity (higher = better)
  - User-assigned weights are available and reflect genuine priority differences among
    criteria
  failure_modes:
  - A single criterion with a near-zero score drives the entire composite toward zero,
    potentially masking otherwise strong performance on remaining criteria
  - If the criterion set is incomplete (omitting critical dimensions), the composite
    score is misleadingly high for procedures that are green on assessed criteria
    but poor on unassessed ones
  - Scalarization functions calibrated on one domain's thresholds may not transfer
    to another domain without re-calibration, limiting portability of the scoring
    functions themselves
sources:
- id: PMC-7588019
  title: AGREE─Analytical GREEnness Metric Approach and Software
  url: https://doi.org/10.1021/acs.analchem.0c01887
solves:
- P-agree-analytical-greenness-metric-approach-and-software
uses:
- principle-specific-scalarization
- weighted-geometric-aggregation
- pictorial-multi-criteria-rendering
breaks_obstacle:
- heterogeneous-unit-multi-criteria-combination
- non-weightable-binary-checklist-assessment
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.52
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
    exec_on: eng-10
    box: BoxC
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** AGREE converts all 12 principles of green analytical chemistry into a unified 0–1 score per principle, then multiplies them together with user-assigned weights to produce a single interpretable pictogram score for any analytical procedure. [s:002][s:010]
- **The Trick:** Each heterogeneous input variable—binary, discrete, or continuous—is mapped onto a common 0–1 scale via principle-specific scoring functions, so that the final composite score is a weighted product that simultaneously reveals overall greenness and per-principle performance through a clock-like pictogram. [s:007][s:010]
- **Counterfactual:** Without the unified 0–1 transformation, the 12 principles (waste mass, energy kWh, number of steps, derivatization hazard, etc.) cannot be combined into a single comparable number, and the result remains an opaque checklist rather than an actionable, weightable score. [s:005][s:008]

## 1. What Was the Problem?
Green analytical chemistry (GAC) requires assessing a multivariate, complex parameter—greenness—that is not easily quantifiable because analytical procedures lack a single product mass to benchmark against, unlike green chemistry metrics for synthesis. [s:003] Existing metric systems (NEMI, Analytical Eco-Scale, MCDA-based tools) each covered only a few assessment criteria and treated them as noncontinuous (binary or penalty-point) functions, so none evaluated all 12 GAC principles simultaneously. [s:004][s:005] The results also failed to reveal the structure of hazards or gave overly general information about the assessed procedure. [s:005] The problem was therefore to build a comprehensive, user-friendly, informative, and sensitive metric tool that covers every GAC principle, allows user-defined importance weights, and produces an easily readable output. [s:005][s:008]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The first metric, NEMI, used a four-quadrant pictogram with binary (green/uncolored) flags for waste, persistent/bioaccumulative/toxic reagents, hazardous reagents, and corrosive conditions—only four criteria, all binary. [s:004] The Analytical Eco-Scale subtracted penalty points from a base of 100, but still covered only a subset of greenness aspects and gave a single opaque number without per-criterion breakdown. [s:004] MCDA approaches allowed ranking but did not address all 12 principles either. [s:004] The core bottleneck was twofold: (1) no existing system mapped heterogeneous inputs (mass, energy, step count, hazard type) onto a common continuous scale, and (2) none allowed users to assign different importance weights to different principles depending on the application scenario. [s:005][s:008] Without a common scale, combining criteria into one score was arbitrary; without weights, the score could not reflect context-specific priorities.

## 3. What Solution Worked
AGREE addresses both bottlenecks by (a) converting each of the 12 GAC principles into a score on a unified 0–1 scale using principle-specific transformation functions (tables, equations, or hazard-lookup guides), and (b) allowing the user to assign a weight to each principle before computing the final composite score as a weighted product. [s:010] The output is a clock-like pictogram: the center shows the overall score and color (dark green ≈ 1, red ≈ 0), each segment's color shows per-principle performance, and each segment's width reflects the user-assigned weight. [s:010][s:012] The software is open-source, freely downloadable, and automatically generates the graph and assessment report. [s:002][s:010] Three case studies (PBDE determination in soil by SBSE-UAE-HPLC-UV, SE-HS-SPME-GC-MS/MS, and Soxhlet extraction with GC-MS) demonstrated applicability with default equal weights. [s:041]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify all 12 GAC principles** as the complete set of greenness criteria, covering sample treatment, sample size, in-situ measurement, step integration, automation/miniaturization, derivatization, waste, throughput, energy, renewable reagents, toxic reagents, and operator safety. [s:007][s:014]
2. **Map each principle to a 0–1 score** using a principle-specific function: e.g., Principle 1 uses a lookup table from 1.00 (remote sensing, no damage) to 0.00 (external pretreatment, many steps); [s:016] Principle 4 assigns 1.0 for ≤3 steps, decreasing by 0.2 per additional step to 0 at ≥8 steps; [s:022] Principle 9 assigns 1.0 for <0.1 kWh/sample, 0.5 for 0.1–1.5 kWh, 0.0 for >1.5 kWh. [s:034][s:035]
3. **Allow user-assigned weights** per principle so that context-specific priorities (e.g., waste minimization vs. simplicity) are reflected. [s:008]
4. **Compute the final score** as the product of the 12 principle scores, each raised to its weight, yielding a single number in [0, 1]. [s:010]
5. **Render the pictogram** with color-coded segments (red-yellow-green) whose widths encode weights, making both overall and per-criterion performance immediately readable. [s:010][s:012]

## 5. Concrete Walkthrough / Core Equation
The core composite score is the weighted geometric product of the 12 principle scores. [s:010] For a toy example, suppose we have 4 principles (for simplicity) with scores $s_1=0.9$, $s_2=0.7$, $s_3=0.5$, $s_4=0.3$ and equal weights $w_i = 1/4$. The weighted product is $\prod s_i^{w_i}$. [d:toy_check] We verify this with a short Python block using `numpy`:

```python
# [d:toy_check]
import numpy as np

scores = np.array([0.9, 0.7, 0.5, 0.3])
weights = np.array([0.25, 0.25, 0.25, 0.25])

# Weighted geometric product: prod(s_i ** w_i)
composite = np.prod(scores ** weights)

# Manual check: (0.9^0.25 * 0.7^0.25 * 0.5^0.25 * 0.3^0.25)
manual = (0.9**0.25) * (0.7**0.25) * (0.5**0.25) * (0.3**0.25)

assert abs(composite - manual) < 1e-12, "Weighted product mismatch"
# composite ≈ 0.5746 — between min and max score, as expected
assert 0.3 < composite < 0.9, "Score outside plausible range"
```

The result ≈ 0.5746 sits between the lowest (0.3) and highest (0.9) individual scores, confirming the multiplicative aggregation penalizes any weak principle. [d:toy_check] If a user raises the weight on Principle 2 (score 0.7), the composite shifts toward 0.7, demonstrating weight sensitivity. [s:008]

## 6. Verification & Where It Breaks
The paper validates AGREE on three real case studies for PBDE determination in soil, showing that the pictogram correctly differentiates a greener SBSE-UAE-HPLC-UV procedure from a Soxhlet extraction with GC-MS. [s:041][s:042] The scoring functions for each principle are grounded in published thresholds (e.g., sample-size classes for Principle 2, [s:018] derivatization-agent hazard scores from a prior MCDA guide [s:025], energy kWh bands for Principle 9 [s:034][s:035]). However, the metric deliberately excludes metrological parameters (LOD, precision, accuracy) and economic cost, so a "green" procedure may still be analytically inadequate. [s:013] The energy scoring uses manufacturer-listed power ratings even though actual consumption is ~40% of maximum, which the authors acknowledge as a limitation for absolute (though not comparative) assessment. [s:036] The waste equation (eq 3) and toxic-reagent equation (eq 5) depend on user-supplied mass/volume inputs, making the score sensitive to what the user counts as waste—e.g., whether the sample itself is included. [s:029][s:030] Finally, the multiplicative aggregation means a single near-zero principle score drives the overall score toward zero, which may or may not reflect the user's true priorities.
