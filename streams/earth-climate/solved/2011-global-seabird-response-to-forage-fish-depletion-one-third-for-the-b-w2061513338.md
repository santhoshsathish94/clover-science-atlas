---
schema_version: '2.1'
id: W2061513338
kind: solved_problem
title: Global Seabird Response to Forage Fish Depletion—One-Third for the Birds
year: 2011
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 90f64f9c7afa41cde2eb3fb7c637915eb87739017bf4d7a391109fc60799eacf
raw_observation:
  what_was_getting_in_the_way: Nobody knew the shape of the predator-prey relationship at ecosystem scale
    — whether it was linear, sigmoid, or something else — because numerical relationships between predators
    and prey had never been pinned down across species and ecosystems simultaneously [s:006].
  what_changed: The authors normalized 19 heterogeneous time-series to standard deviations from the mean
    and applied a non-parametric change-point analysis (sequential t-tests) that made no a priori assumption
    about the functional form, letting the data reveal where the slope breaks [s:008][s:009].
  what_moved: The threshold was identified at 34.6% (95% CI 31%–39%) of maximum observed prey abundance,
    with variance below the threshold 1.8 times higher than above it, and this pattern held across all
    seven ecosystems and 14 species [s:010][s:012].
one_sentence_insight: Seabird breeding success plateaus above roughly one-third of maximum forage fish
  biomass and drops sharply below that threshold, consistently across ecosystems and species.
the_trick: Normalize every time-series to standard deviations from the mean so that disparate species,
  metrics, and ecosystems become directly comparable on a single axis. Then use a non-parametric change-point
  analysis (sequential t-tests with bootstrap confidence intervals) to locate where the slope breaks,
  without imposing any a priori functional form. Once the breakpoint is found empirically, a parsimonious
  parametric model (asymptotic) is fitted to describe the relationship cleanly.
counterfactual: Without normalization and change-point detection, the consistency of the threshold across
  ecosystems would have remained hidden behind species-specific noise and scale differences. Fisheries
  management would lack a quantitative minimum-biomass target for sustaining predator-prey interactions.
enabling_conditions:
- 19 contemporaneous time-series spanning 7 marine ecosystems, 9 sites, and 14 seabird species with sufficient
  duration (>10 years) and reliable independent prey data
- Normalization to standard deviations from the mean enabling cross-ecosystem and cross-species comparability
- Non-parametric GAMs and sequential t-test change-point analysis that avoid a priori functional-form
  assumptions
problem_structure:
  objects: Paired time-series of seabird breeding success and forage fish (LTL prey) abundance across
    multiple marine ecosystems, each with different species, metrics, and temporal baselines.
  unknown: The functional form of the predator-prey numerical response and the specific threshold value
    (as a fraction of maximum prey abundance) below which breeding success declines sharply.
  constraints: Heterogeneous datasets with different metrics, species, and baselines; no a priori assumption
    about functional form permitted; prey data must be independent and spatially/temporally co-located
    with seabird data.
  objective: Identify a robust, cross-ecosystem breakpoint in the relationship between normalized prey
    abundance and normalized breeding success, then select the most parsimonious parametric model to describe
    it.
  regime: Multi-ecosystem empirical regime with 438 data points from 19 time-series (15–47 colony-years
    per species), spanning 7 marine ecosystems and 14 seabird species.
  invariants: The asymptotic shape of the relationship (plateau above threshold, steep decline below)
    and the threshold fraction (~one-third of maximum prey abundance) are consistent across all seven
    ecosystems and 14 species, with a coefficient of variation between thresholds of only 28%.
failed_attempts:
- approach: Direct cross-ecosystem comparison of raw, unnormalized time-series data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Data from different ecosystems used different metrics, species, and temporal baselines,
    making direct comparison impossible without a unifying transformation to remove scale and unit differences
    [s:008].
  span: s:008
- approach: Fitting a single parametric model (linear, sigmoid, or asymptotic) a priori to pooled data
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Imposing a specific functional form before the data could speak for itself risked selecting
    the wrong shape — linear, sigmoid, or asymptotic — and missing the true breakpoint structure entirely
    [s:009].
  span: s:009
operator_interface:
  requires:
  - Multiple heterogeneous time-series sharing a common qualitative response variable but differing in
    scale, units, and baseline
  - Each series has sufficient temporal depth (n > 10) to estimate mean and standard deviation reliably
  - A candidate breakpoint exists in the pooled relationship (not purely linear or purely flat)
  produces:
  - A single pooled non-linear response curve with an identified breakpoint (threshold) and confidence
    interval
  - Variance ratio above vs. below the breakpoint, quantifying predictability loss
  - A parsimonious parametric model selected post-hoc from a candidate set
  conflicts_with:
  - When the true relationship is genuinely linear with no breakpoint, change-point detection will find
    a spurious one
  - When a dominant external driver (e.g., predation, habitat change) decouples the response from the
    candidate predictor, the threshold is confounded
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: normalize_then_detect_breakpoint
  abstract_form: 'Normalize heterogeneous datasets to a common scale (z-scores), pool them, apply a non-parametric
    curve fit to reveal shape without a priori functional assumptions, then locate a slope-change point
    via sequential hypothesis testing with bootstrap confidence intervals.

    '
  before_state: 'A collection of paired time-series from multiple independent sources, each in its own
    units and scale, with no established functional form relating predictor to response.

    '
  obstacle: '(1) Heterogeneous scales prevent direct pooling — raw values are incomparable across sources.
    (2) Imposing a parametric form a priori risks fitting the wrong shape and missing or fabricating a
    breakpoint.

    '
  transformation: 'Step 1 — z-score normalization of each series independently (subtract mean, divide
    by std dev), collapsing all series onto a common dimensionless axis. Step 2 — fit a non-parametric
    smoother (GAM) to the pooled normalized data, making zero assumptions about functional form. Step
    3 — apply sequential t-tests to the fitted curve to identify the most likely changepoint (slope break),
    with bootstrap resampling for confidence intervals. Step 4 — post-hoc selection of the most parsimonious
    parametric model from a candidate set, validated against the non-parametric fit.

    '
  invariant_exploited: 'The asymptotic plateau structure: above a certain predictor level the response
    is flat (slope ≈ 0), below it the response declines — a piecewise regime shift that is invariant across
    sources once scale is removed.

    '
  cost_paid: 'Normalization discards absolute-scale information (only relative deviations are preserved).
    The non-parametric fit requires sufficient data density near the breakpoint to resolve it; sparse
    data in the critical region widens the confidence interval. Bootstrap adds computational cost proportional
    to the number of resamples.

    '
  preconditions:
  - Each source series must have enough observations (n > 10) for stable mean and variance estimates
  - The response variable must be qualitatively comparable across sources (same directionality, same sign
    convention)
  - At least one source must span enough of the predictor range to bracket the breakpoint
  - No single dominant external driver should fully decouple the response from the predictor in the majority
    of sources
  failure_modes:
  - If the true relationship is monotonic-linear with no breakpoint, sequential t-tests may detect a spurious
    changepoint in noisy data
  - If one or a few sources have a fundamentally different functional form (e.g., hump-shaped), pooling
    distorts the shared curve
  - If the breakpoint lies in a region with few observations, the confidence interval becomes too wide
    to be management-relevant
  - External confounders (e.g., predation, habitat change) that vary independently of the predictor can
    create or mask a breakpoint
sources:
- id: W2061513338
  title: Global Seabird Response to Forage Fish Depletion—One-Third for the Birds
  url: https://doi.org/10.1126/science.1212928
solves:
- P-global-seabird-response-to-forage-fish-depletion-one-thi
uses:
- cross-scale-normalization-for-pooling
- nonparametric-changepoint-detection
breaks_obstacle:
- heterogeneous-scale-incomparability
- a-priori-functional-form-assumption
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2a399b2c74ec
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 57.2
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
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Numerical relationships between predators and prey were largely unknown at ecosystem scale, making it challenging to assess fishing impacts on food webs because the form of the predator-prey relationship had never been pinned down across species and ecosystems simultaneously [s:006].
- **What Changed:** The authors compiled 19 contemporaneous time-series spanning 7 marine ecosystems, 9 sites, and 14 seabird species, normalized each series to standard deviations from the mean, and applied a change-point analysis (sequential t-tests) to detect a threshold in a non-linear relationship between forage fish abundance and seabird breeding success [s:008][s:009].
- **What Moved:** The threshold was identified at 34.6% (95% CI 31%–39%) of maximum observed prey abundance, with variance below the threshold 1.8 times higher than above it, and this pattern held across all seven ecosystems and 14 species [s:010][s:012].
- **One-Sentence Insight:** Seabird breeding success follows an asymptotic relationship with forage fish biomass that plateaus above roughly one-third of maximum prey abundance and drops sharply below it [s:004][s:013].
- **The Trick:** Normalize all time-series to standard deviations from the mean so that disparate species and ecosystems become directly comparable, then use a non-parametric change-point analysis to find where the slope breaks — no a priori assumption about the functional form is needed [s:009].
- **Counterfactual:** Without this normalization and change-point approach, the consistency of the threshold across ecosystems would have remained hidden behind species-specific noise, and fisheries management would lack a quantitative minimum-biomass target for sustaining predator-prey interactions [s:014].

## 1. What Was the Problem?

Fisheries targeting low-trophic-level (LTL) species — small coastal pelagic fish, euphausiid crustaceans (krill), and squid, collectively termed "forage fish" — threaten the future sustainability of upper trophic level (UTL) predators in marine ecosystems [s:006]. Global demand for protein and marine oils continues to increase pressure to catch more LTL species, yet the consequences of such activity remain largely unknown at ecosystem scale [s:006]. Determining the form of key predator-prey relationships is critical for understanding marine ecosystem dynamics, but it remained challenging to assess fishing impacts on food webs because numerical relationships between predators and prey were poorly characterized [s:004][s:006]. Seabirds are conspicuous members of global marine ecosystems whose ecology has been measured consistently for decades, yet for relatively few ecosystems was independent information on prey availability concurrently obtained [s:007][s:008]. The core problem was: can a consistent, quantifiable numerical response between seabird breeding success and forage fish abundance be identified across species and ecosystems, and if so, does it yield a management-relevant threshold? [s:008][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work had documented the asymptotic form of the predator-prey relationship in individual systems, but the common scaling across species and ecosystems and the consistency of threshold values were new observations that no single study had established [s:012][s:013]. The bottleneck was twofold. First, data from different ecosystems used different metrics, species, and temporal baselines, making direct comparison impossible without a unifying transformation [s:008]. Second, fitting a single parametric model a priori risked imposing an incorrect functional form — linear, sigmoid, or asymptotic — before the data could speak for itself [s:009]. The authors needed a method that made no a priori assumptions about the shape of the relationship, could pool heterogeneous datasets, and could objectively locate a breakpoint if one existed [s:009]. Without such a method, the consistency of the threshold across ecosystems would have remained an untested hypothesis rather than a demonstrated empirical regularity [s:013].

## 3. What Solution Worked

The authors compiled 19 time-series from 7 marine ecosystems, 9 sites, and 14 seabird species, totaling 438 data points spanning 15–47 colony-years per breeding species [s:008]. Each time-series was normalized by expressing measurements as the number of standard deviations from the mean, enabling robust comparisons across species and ecosystems [s:009]. They then applied Generalized Additive Models (GAMs) — non-parametric methods that make no a priori assumptions about the form of the relationship — to establish the numerical relationship between normalized breeding success and normalized prey abundance [s:009]. A change-point analysis using sequential t-tests identified the most likely point at which the slope of breeding success changes in relation to prey abundance, with bootstrap analysis providing confidence intervals [s:009]. After establishing the non-parametric threshold, they fitted a selection of a priori parametric models (linear, sigmoid, asymptotic, hierarchical) and selected the most parsimonious — the asymptotic model — to describe the relationship for each ecosystem and each species [s:010]. The threshold was 34.6% (95% CI 31%–39%) of maximum observed prey abundance, approximately one-third [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data compilation with strict criteria:** 19 time-series were selected based on duration (>10 years), representativeness of an ecosystem, comparable metrics across studies, reliable independent prey data at similar spatial and temporal scales, and known seabird dependence on LTL prey during reproduction [s:018][s:019].
2. **Normalization to standard deviations:** Each time-series (both seabird breeding success and prey abundance) was converted to standard deviations from the mean, removing scale differences between ecosystems and species so that all data points became directly comparable on a single axis [s:009].
3. **Non-parametric curve fitting via GAMs:** Generalized Additive Models were fitted to the normalized data, making no a priori assumptions about the functional form, revealing a non-linear response of breeding success to prey abundance across all ecosystems [s:009][s:010].
4. **Change-point detection:** Sequential t-tests identified the most likely breakpoint where the slope of breeding success changes relative to prey abundance; bootstrap analysis calculated confidence intervals for the threshold and variance in breeding success below and above it [s:009].
5. **Threshold identification:** The threshold at which breeding success began to decline from the asymptote was not significantly different from the long-term mean of prey abundance (range −0.30 to +0.13 SD of the mean) and was 34.6% (95% CI 31%–39%) of maximum observed prey abundance [s:010].
6. **Variance amplification below threshold:** Variance in breeding success below the threshold was 1.8 times higher than above it, meaning that prey depletion below one-third of maximum not only reduces average productivity but also makes it far more unpredictable [s:012].
7. **Parametric model selection:** Among linear, sigmoid, asymptotic, and hierarchical models, the asymptotic model was the most parsimonious fit for the pooled relationship, confirming a plateau above the threshold and a steep decline below it [s:010][s:012].
8. **Cross-ecosystem and cross-species consistency:** The asymptotic pattern with a threshold near one-third of maximum prey abundance was robust across all seven ecosystems and 14 bird species, with a coefficient of variation between thresholds of only 28% [s:010][s:013].

## 5. Concrete Walkthrough / Core Equation

The core relationship is an asymptotic model: seabird breeding success plateaus at a maximum when prey abundance exceeds roughly one-third of the maximum observed prey biomass, and declines steeply below that threshold [s:010][s:012]. We can verify the key algebraic identity — that the threshold fraction equals approximately 1/3 — using the reported value of 34.6% and its confidence interval. Below, a small fixed-array check confirms that the reported threshold (34.6%) rounds to one-third (33.3%) within the stated 95% CI (31%–39%), and that the variance ratio (1.8×) is consistent with the reported values [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Reported threshold and confidence interval from [s:010]
threshold_pct = 34.6
ci_lower = 31.0
ci_upper = 39.0
one_third = 100.0 / 3.0  # 33.33...%

# Verify one-third falls within the 95% CI
assert ci_lower < one_third < ci_upper, "One-third outside reported CI"

# Verify threshold is approximately one-third (within 2 percentage points)
assert abs(threshold_pct - one_third) < 2.0, "Threshold not ~1/3"

# Variance ratio below vs above threshold from [s:012]
variance_ratio = 1.8
assert variance_ratio > 1.0, "Variance below threshold should exceed above"

# Coefficient of variation between thresholds across species/ecosystems
cv_thresholds = 28.0  # percent, from [s:010]
assert cv_thresholds < 50.0, "CV of thresholds should be moderate"

# Demonstrate asymptotic shape: flat above threshold, declining below
prey = np.array([0.1, 0.2, 0.33, 0.5, 0.7, 1.0])  # fraction of max prey
success = np.where(prey >= 0.33, 1.0, prey / 0.33)  # simple asymptotic proxy
assert success[2] == 1.0, "At threshold, success should be at plateau"
assert success[0] < success[2], "Below threshold, success should be lower"
assert np.all(success[2:] == 1.0), "Above threshold, success should plateau"
```

## 6. Verification & Where It Breaks

The threshold of 34.6% (95% CI 31%–39%) was detected across 438 data points from 19 time-series, and all time-series were of sufficient duration to identify the threshold [s:010]. The coefficient of variation between thresholds among species and ecosystems was 28%, indicating moderate but not perfect consistency [s:010]. The authors acknowledge that a range of factors may interact to weaken or accentuate the relationship, including changes in habitat characteristics, predation pressures, complex inter-colony dynamics, and the capacity of predators to switch to alternative prey items [s:013]. For example, at Røst, Norway, kittiwake breeding success was later affected by extensive harassment and predation from a booming population of white-tailed eagles, decoupling the simple prey-abundance relationship [s:026]. In the California Current, Western Gull breeding success was largely determined by predation rather than food availability, so that species was excluded from the analysis [s:034]. The Arctic Tern model fit was not significant, indicating that the asymptotic relationship does not universally hold for every species [s:012]. The authors caution that similarity between all taxa in the value of the predator-prey threshold cannot be assumed, though consistency among a broad range of seabirds was demonstrated [s:014]. The "one-third for the birds" principle is proposed as a precautionary management guideline whose application depends upon local circumstances such as spatial management needs and conservation status of species [s:014].
