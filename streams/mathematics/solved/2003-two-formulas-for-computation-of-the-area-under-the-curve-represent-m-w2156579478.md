---
schema_version: '2.1'
id: W2156579478
kind: solved_problem
title: Two formulas for computation of the area under the curve represent measures of total hormone concentration
  versus time-dependent change
year: 2003
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: fe2f177498bfe0e78df35cd3b8b32d57b4cbdbe72b83303a2231ddb785453887
raw_observation:
  what_was_getting_in_the_way: Researchers routinely collapsed repeated hormone measurements into a single
    area-under-the-curve number, but the standard trapezoid formula measured only total concentration
    relative to zero, discarding the shape of change over time that was often the biologically interesting
    signal [s:001][s:002].
  what_changed: The authors algebraically decomposed the standard trapezoid AUC into two distinct formulas—one
    measuring total area above ground (AUC_G) and one measuring area above the first measurement's baseline
    (AUC_I)—by subtracting the rectangle m₁·Σtᵢ from the total area [s:003][s:004][s:005].
  what_moved: In an artificial dataset, AUC_I correlated negatively with the first time point (r = −0.23)
    while AUC_G correlated strongly positively (r = 0.69), and in real cortisol data, cluster analyses
    using AUC_I versus AUC_G produced different group structures with different psychological correlates
    [s:008][s:011][s:012].
one_sentence_insight: The standard AUC conflates two separable signals—absolute concentration level and
  dynamic change—and algebraic decomposition recovers both [s:013].
the_trick: Subtract the baseline rectangle (first measurement × total elapsed time) from the full trapezoid
  sum to isolate the area attributable purely to change above baseline [s:005]. Each trapezoid between
  consecutive measurements is geometrically split into a rectangle of height mᵢ and a triangle of height
  (mᵢ₊₁ − mᵢ), so removing the cumulative baseline rectangle leaves only the change component [s:003][s:004].
counterfactual: Without this decomposition, researchers would continue to lose the change-over-time signal
  whenever they reduced repeated measures to a single AUC value, or would face the statistical complexity
  of analyzing many time points individually [s:002][s:013].
enabling_conditions:
- Repeated hormone measurements taken at known time intervals (uniform or non-uniform) with a well-defined
  first measurement serving as baseline
- Trapezoid rule applicable to consecutive measurement pairs, allowing geometric decomposition into rectangle
  plus triangle components
problem_structure:
  objects: A sequence of n scalar hormone concentration measurements m₁, m₂, …, mₙ taken at successive
    time points with intervals t₁, t₂, …, tₙ₋₁ between consecutive samples.
  unknown: 'Two summary statistics from the same measurement sequence: total area above zero (AUC_G) and
    area above the first measurement''s baseline (AUC_I), each capturing a distinct aspect of the concentration-time
    profile.'
  constraints: Measurements are ordered in time; intervals may be uniform or non-uniform; AUC_I can be
    negative when measurements decrease overall; AUC_I is sensitive to baseline measurement noise in m₁
    while AUC_G distributes error more evenly [s:006][s:014].
  objective: Produce two closed-form summary statistics from the same repeated-measures data that separately
    capture absolute concentration level and dynamic change over time, enabling distinct statistical analyses
    without loss of information.
  regime: Finite repeated-measures designs typical of endocrinological sampling (e.g., cortisol awakening
    response with 5–6 samples over 30–60 minutes), applicable to any number of measurements and any spacing.
  invariants: The algebraic identity AUC_I = AUC_G − m₁·Σtᵢ holds exactly for any measurement sequence
    and any interval spacing; both formulas reduce to the standard trapezoid sum when m₁ = 0.
failed_attempts:
- approach: Standard trapezoid AUC as a single undifferentiated summary statistic
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The trapezoid formula measured area with respect to zero, so it always incorporated the
    absolute level of the first measurement into the final number, making it impossible to distinguish
    a subject with a large but flat hormone profile from one with a small but sharply rising profile if
    both yielded similar total areas [s:003][s:004][s:008].
  span: s:004
operator_interface:
  requires:
  - A sequence of ordered scalar measurements indexed by a monotone parameter (e.g., time)
  - A well-defined first measurement serving as baseline reference
  - A single aggregate scalar summary (e.g., area under curve) currently conflating level and shape
  produces:
  - Two independent scalar summaries—one encoding absolute level, one encoding dynamic change—from the
    same input sequence
  - Guaranteed orthogonality of the two summaries with respect to the baseline component
  conflicts_with:
  - When the first measurement is noisy or unreliable, the change-summary inherits disproportionate baseline
    error
  - When measurements are unordered or non-monotone in the indexing parameter, the baseline rectangle
    is ill-defined
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Decompose a conflated aggregate scalar into two components by algebraically subtracting
    a known nuisance rectangle (baseline × extent) from the full aggregate, isolating the dynamic-change
    signal from the absolute-level signal.

    '
  before_state: 'A single scalar summary (e.g., trapezoid area) computed from an ordered sequence of measurements,
    where the summary conflates absolute level and dynamic shape into one number.

    '
  obstacle: 'The aggregate scalar is a superposition of two separable geometric components (baseline rectangle
    + change area), but no prior formula isolated them; the conflated value cannot distinguish a high-flat
    profile from a low-rising one.

    '
  transformation: 'Compute the full aggregate A_G from the standard trapezoid sum, then subtract the baseline
    rectangle m₁·Σtᵢ to obtain A_I = A_G − m₁·Σtᵢ, yielding two algebraically independent summaries from
    the same data.

    '
  invariant_exploited: 'Additive decomposition of the trapezoid sum into a rectangle (height = first measurement,
    width = total extent) plus a residual area; the rectangle is exactly the nuisance component that encodes
    only the baseline level.

    '
  cost_paid: 'A_I is sensitive to noise in the first measurement m₁ (error in m₁ propagates with weight
    Σtᵢ, disproportionately large relative to later measurements); A_I can yield negative values when
    the sequence decreases overall, requiring interpretive policy for sign.

    '
  preconditions:
  - Measurements are ordered along a monotone parameter with known intervals
  - The first measurement is available and serves as a meaningful baseline
  - The aggregate is computed via a method (e.g., trapezoid) whose geometric decomposition admits an exact
    rectangle subtraction
  failure_modes:
  - If the first measurement is an outlier or noisy, A_I inherits amplified baseline error with no averaging
    to dilute it
  - If the sequence is non-monotone or the baseline is not representative, A_I conflates early noise with
    genuine change signal
  - If the aggregate method does not decompose into rectangle + residual (e.g., spline integration), the
    exact subtraction identity does not hold
sources:
- id: W2156579478
  title: Two formulas for computation of the area under the curve represent measures of total hormone
    concentration versus time-dependent change
  url: https://doi.org/10.1016/s0306-4530(02)00108-7
solves:
- P-two-formulas-for-computation-of-the-area-under-the-curve
uses:
- trapezoidal-integration
- baseline-subtraction
breaks_obstacle:
- conflated-scalar-summary-hides-dynamics
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2a399b2c74ec
  domain_engineer:
    role: eng-00
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 65.44
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Researchers routinely collapsed repeated hormone measurements into a single area-under-the-curve (AUC) value for statistical analysis, but the standard trapezoid formula measured only total concentration relative to zero, discarding the change-over-time signal that was often the biologically interesting quantity [s:001][s:002].
- **What Changed:** The authors algebraically decomposed the standard trapezoid AUC into two distinct formulas—one measuring total area above ground (AUC_G) and one measuring area above the first measurement's baseline (AUC_I)—by subtracting the rectangle m₁·Σtᵢ from the total area [s:003][s:004][s:005].
- **What Moved:** The two formulas captured genuinely different information: in an artificial dataset, AUC_I correlated negatively with the first time point (r = −0.23) while AUC_G correlated strongly positively (r = 0.69), and in real cortisol data, cluster analyses using AUC_I versus AUC_G produced different group structures with different psychological correlates [s:008][s:011][s:012].
- **One-Sentence Insight:** The standard AUC conflates two separable signals—absolute concentration level and dynamic change—and algebraic decomposition recovers both [s:013].
- **The Trick:** Subtract the baseline rectangle (first measurement × total elapsed time) from the full trapezoid sum to isolate the area attributable purely to change above baseline [s:005].
- **Counterfactual:** Without this decomposition, researchers would continue to lose the change-over-time signal whenever they reduced repeated measures to a single AUC value, or would face the statistical complexity of analyzing many time points individually [s:002][s:013].

## 1. What Was the Problem?
Endocrinological and neuroscientific studies frequently collect repeated hormone measurements over time, generating large multivariate datasets that complicate statistical analysis [s:001]. The standard practice was to collapse these repeated measures into a single area-under-the-curve (AUC) value using the trapezoid formula, which sums trapezoids between consecutive measurements down to a zero baseline [s:003][s:004]. This single number simplified analysis but buried two distinct kinds of information: the overall concentration level (how high the hormone was) and the dynamic pattern of change (how much it rose or fell relative to baseline) [s:008][s:013]. Researchers needed a way to extract both signals from the same repeated-measures data without sacrificing the simplicity of a single summary statistic [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The trapezoid formula was the only standard AUC computation in use, and it measured area with respect to the ground (zero), meaning it always incorporated the absolute level of the first measurement into the final number [s:003][s:004]. Because the distance from the ground is baked into AUC_G, its correlations with individual time points are generally larger than those of a change-only measure, making it harder to isolate the dynamic component [s:008]. No prior formula isolated the change-over-time component independently of the baseline level. The bottleneck was not computational but conceptual: researchers treated "AUC" as a single undifferentiated quantity, when in fact the trapezoid sum contained two separable geometric components—the full area and the baseline rectangle [s:004][s:005].

## 3. What Solution Worked
The authors derived two formulas from the same trapezoid decomposition [s:003]. **AUC_G** (area with respect to ground) is the standard trapezoid sum: AUC_G = Σᵢ₌₁ⁿ⁻¹ (mᵢ₊₁ + mᵢ)·tᵢ / 2, which captures total hormone exposure above zero [s:004]. **AUC_I** (area with respect to increase) subtracts the baseline rectangle from AUC_G: AUC_I = AUC_G − m₁·Σtᵢ, which captures only the area above the starting level, isolating change over time [s:005]. When time intervals are uniform, both formulas simplify further using dedicated uniform-interval forms (formula 3 for AUC_G and formula 6 for AUC_I) [s:004][s:005][s:006]. Both general formulas work with any number of measurements and any spacing [s:004][s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Decompose the trapezoid.** Each trapezoid between consecutive measurements mᵢ and mᵢ₊₁ over interval tᵢ is split into a rectangle of height mᵢ and a triangle of height (mᵢ₊₁ − mᵢ), giving the standard sum AUC_G = Σ (mᵢ₊₁ + mᵢ)·tᵢ / 2 [s:003][s:004].
2. **Identify the baseline rectangle.** The total area AUC_G includes a rectangle of height m₁ (the first measurement) spanning the entire time axis, contributing m₁·Σtᵢ to the total [s:005].
3. **Subtract to isolate change.** Removing this baseline rectangle yields AUC_I = AUC_G − m₁·Σtᵢ, which measures only the area above the starting level—purely the change component [s:005].
4. **Simplify for uniform intervals.** When all tᵢ are equal, dedicated simplified formulas (formula 3 for AUC_G and formula 6 for AUC_I) reduce each to a single-line computation [s:004][s:005][s:006].
5. **Validate with artificial data.** In a four-group artificial dataset (n = 20 per group, six measurements), AUC_I and AUC_G showed different correlation patterns with individual time points: AUC_I correlated negatively with the first measurement (r = −0.23) but positively with later ones, while AUC_G correlated strongly with all time points (r = 0.69 to 0.94) [s:008].
6. **Validate with real cortisol data.** In a real dataset of teachers' cortisol awakening responses, cluster analysis using AUC_I identified a high-increase group (n = 12) associated with higher perceived work stress (t = 5.3, p < 0.01), while cluster analysis using AUC_G identified a high-total-release group (n = 17) with no stress association [s:011][s:012].

## 5. Concrete Walkthrough / Core Equation
Using the paper's Case 1 example with uniform 1-minute intervals and five measurements A = 3.5, B = 7, C = 14, D = 7, E = 10 [s:015]:

- **AUC_G** = (A+B)/2 + (B+C)/2 + (C+D)/2 + (D+E)/2 = 34.75 [s:015].
- **AUC_I** = AUC_G − (n−1)·A = 34.75 − 4×3.5 = 20.75 [s:015].

The identity to verify: AUC_I = AUC_G − (n−1)·m₁ when intervals are uniform (formula 4 applied with uniform t) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Case 1 from the paper: uniform intervals, 5 measurements [s:015]
m = np.array([3.5, 7.0, 14.0, 7.0, 10.0])
t = 1.0  # uniform interval
n = len(m)

# AUC_G via trapezoid sum (formula 2, general case) [s:004]
auc_g = np.sum((m[1:] + m[:-1]) * t / 2)

# AUC_I via formula 4: AUC_G - m1 * sum(t_i) [s:005]
auc_i = auc_g - m[0] * np.sum(np.full(n - 1, t))

# Verify against paper's stated values [s:015]
assert np.isclose(auc_g, 34.75), f"AUC_G = {auc_g}, expected 34.75"
assert np.isclose(auc_i, 20.75), f"AUC_I = {auc_i}, expected 20.75"

# Verify algebraic identity: AUC_I = AUC_G - m1*(n-1)*t (formula 4, uniform t)
auc_i_direct = auc_g - m[0] * (n - 1) * t
assert np.isclose(auc_i, auc_i_direct), "Formula 4 identity failed"
```

## 6. Verification & Where It Breaks
The two formulas were verified against both artificial and real datasets. In the artificial dataset, ANOVA results were consistent across AUC_I and AUC_G for group detection (both showed highly significant group effects), but post hoc Scheffé tests revealed different patterns of between-group differences, confirming the formulas capture distinct information [s:008][s:009]. In the real cortisol dataset, AUC_I-based clustering identified a stress-associated subgroup while AUC_G-based clustering did not, demonstrating practical divergence [s:011][s:012]. A key limitation: AUC_I can produce negative values when measurements decrease overall, since it references the first measurement rather than zero; the authors recommend retaining negative values as an "index of decrease" rather than truncating to zero, to avoid information loss [s:006]. AUC_G does not have this issue since it references zero [s:006]. Additionally, AUC_I accumulates error from the first measurement m₁ disproportionately, making it sensitive to baseline measurement noise, whereas AUC_G distributes error more evenly across measurements [s:014]. The authors recommend computing and reporting both formulas whenever repeated measures are analyzed [s:002].
