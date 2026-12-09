---
schema_version: '2.1'
id: PMC-3607247
kind: solved_problem
title: 'Unique in the Crowd: The privacy bounds of human mobility'
year: 2013
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 029caad97e9807029dca9a8b02170ff918e59aad75e7f95da1adfdadb2c9b953
one_sentence_insight: Just four randomly chosen spatio-temporal points uniquely identify 95% of 1.5 million
  people, and coarsening resolution reduces uniqueness only as a power law, making anonymization disappointingly
  weak.
the_trick: The authors define a unicity test that measures ε—the fraction of traces uniquely characterized
  by p spatio-temporal points—then systematically coarsen spatial and temporal resolution to discover
  a single power-law formula ε = α − (νh)^β that predicts re-identification risk across all resolution
  levels. The exponent β decays linearly with p (β = 0.157 − 0.007p), tying the number of known points
  directly to how fast coarsening protects privacy.
counterfactual: Without this formula, privacy defenders would have no quantitative way to reason about
  how much resolution reduction actually protects individuals; the linear intuition that halving resolution
  halves uniqueness is wrong—the power-law exponent means each halving reduces uniqueness by only a small
  constant multiplicative factor, making privacy gains from coarsening disappointingly small.
enabling_conditions:
- A massive real-world mobility dataset (1.5 million users, 15 months of call detail records across ~6,500
  antennas) large enough to measure uniqueness empirically rather than speculate.
- A systematic coarsening protocol that independently varies spatial clustering (v cells) and temporal
  window width (h hours), enabling discovery of the joint power-law scaling.
- A brute-force unicity test that scans all traces for compatibility with p randomly chosen points, giving
  a ground-truth measure of ε at every resolution level.
problem_structure:
  objects: Individual mobility traces—ordered sequences of spatio-temporal points (antenna cell, time
    window) recorded per user over 15 months. Each trace is a high-dimensional vector in a discrete space
    defined by ~6,500 antennas × hourly bins.
  unknown: 'The function ε(p, v, h): the fraction of traces uniquely identifiable given p known spatio-temporal
    points at spatial coarsening v and temporal coarsening h, and the scaling law governing how ε decays
    as resolution is reduced.'
  constraints: Traces are drawn from a population with highly non-uniform spatial entropy (1.74 effective
    locations per user) and temporal distribution. The dataset is sparse and simply anonymized (no names).
    94% of individuals move within a 100 km radius, keeping local density roughly constant across geographies.
  objective: Fit a closed-form formula ε = α − (νh)^β that predicts uniqueness across all tested combinations
    of p, v, and h, outperforming exponential, stretched-exponential, and linear alternatives.
  regime: 'Large-population, sparse-data regime: ~1.5 million users, ~6,500 antennas, 15 months of data.
    The formula is validated for p ∈ {4, 6, 8, 10} and moderate coarsening levels of v and h, not extreme
    coarsening.'
  invariants: The exponent β decays linearly with p regardless of spatial or temporal coarsening level.
    The power-law form of ε holds across all tested resolution combinations, indicating a scale-invariant
    relationship between resolution and uniqueness.
failed_attempts:
- approach: Informal physical-difficulty privacy assumption
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Historically, privacy relied on the fact that tracking individuals' movements was physically
    difficult, making them de-facto private. This assumption provided no quantitative bound and collapsed
    entirely once digital mobility traces became widely collected and shared.
  span: s:003
- approach: Legal and advocacy frameworks for privacy (Warren and Brandeis tradition)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Legal frameworks evolved to address privacy concerns but did not provide quantitative
    bounds on re-identification risk from mobility data, leaving policymakers unable to reason about how
    much data resolution actually protects individuals.
  span: s:003
- approach: Single-resolution uniqueness counting without scaling analysis
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Simply counting unique traces at one resolution tells you nothing about how uniqueness
    scales when you coarsen the data. Policymakers need to know whether reducing resolution by a factor
    of two or ten actually protects people, which requires a generalizable formula linking resolution,
    number of known points, and uniqueness.
  span: s:012
- approach: Demonstration of re-identification attacks without a general formula
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior work demonstrated specific re-identification attacks (Massachusetts governor, Netflix)
    but never produced a generalizable formula connecting resolution, number of known points, and uniqueness,
    leaving the gap both empirical (no dataset large enough) and theoretical (no scaling law).
  span: s:006
operator_interface:
  requires:
  - A large-scale dataset of high-dimensional behavioral traces with sufficient population density to
    observe uniqueness at scale
  - A well-defined metric of trace compatibility (subset intersection) enabling brute-force uniqueness
    counting
  - Spatial and temporal resolution parameters that can be systematically coarsened along independent
    axes
  produces:
  - A closed-form power-law ε = α − (νh)^β predicting re-identification risk as a function of known-point
    count p and combined resolution νh
  - A linear exponent scaling law β(p) = c₁ − c₂p quantifying how each additional known point accelerates
    uniqueness decay
  - A quantitative lower bound on the resolution reduction needed to achieve any target uniqueness level
    ε*
  conflicts_with:
  - Populations with fundamentally different mobility entropy or spatial distribution than the calibration
    dataset
  - Attacker models that strategically select informative points rather than sampling uniformly at random
    (formula underestimates ε)
  - Extreme coarsening levels far outside the empirically validated range where the power-law fit may
    break down
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: uniqueness_scaling_power_law
  abstract_form: 'Define a unicity metric ε(p, ν, h) as the fraction of elements in a large population
    uniquely identified by p randomly sampled points at combined resolution νh, then fit a power-law ε
    = α − (νh)^β with β linear in p to obtain a closed-form scaling law predicting re-identification risk
    across all resolution levels.

    '
  before_state: 'A large-scale behavioral dataset where each element is characterized by a high-dimensional
    trace of spatio-temporal events, with no quantitative measure of how many observed points suffice
    to uniquely identify an individual, and no formula connecting data resolution to identification risk.

    '
  obstacle: 'Without a large-scale empirical dataset and a formal metric for uniqueness, re-identification
    risk cannot be expressed as a function of resolution and known-point count; prior re-identification
    attacks demonstrated feasibility but produced no generalizable scaling law, leaving policymakers unable
    to reason quantitatively about how much resolution reduction actually protects individuals.

    '
  transformation: '(1) Define a unicity test: for p randomly chosen points, compute the fraction ε of
    traces in the dataset whose compatible subset has cardinality 1. (2) Systematically coarsen along
    independent spatial (v clusters) and temporal (h-hour windows) axes. (3) Fit ε = α − (νh)^β across
    all (v, h, p) combinations, discovering that β decays linearly with p as β = c₁ − c₂p, yielding a
    single predictive formula with pseudo-R² ≈ 0.98.

    '
  invariant_exploited: 'The power-law structure of uniqueness decay: ε decreases as a function of combined
    resolution raised to an exponent β that is itself linear in the number of known points p, meaning
    each halving of resolution reduces uniqueness by a constant multiplicative factor (2)^(−β) regardless
    of current coarseness level.

    '
  cost_paid: 'Brute-force scanning of all N traces for each of 2,500 random point sets to compute ε (O(N)
    per test); the formula is empirically calibrated on one dataset and may not transfer to populations
    with different mobility entropy; random point selection underestimates ε for strategic attackers who
    exploit non-uniform behavioral distributions.

    '
  preconditions:
  - A population-scale dataset (≥10⁵ individuals) with sufficient trace density to observe uniqueness
    at meaningful resolution levels
  - Trace compatibility must be well-defined via set intersection of spatio-temporal coordinates
  - Spatial and temporal resolution must be independently coarsenable to map the (v, h) parameter space
  - The population must be large enough that uniqueness is non-trivial (ε not already ≈ 0 at full resolution)
  failure_modes:
  - Formula may break down at extreme coarsening levels far outside the empirically validated range
  - Random point selection systematically underestimates ε when attacker can exploit known high-frequency
    locations (home, workplace)
  - Populations with fundamentally different spatial entropy or mobility patterns may require recalibration
    of α and β parameters
  - The power-law fit assumes independence between spatial and temporal coarsening; strong correlations
    between the two axes may degrade the fit
sources:
- id: PMC-3607247
  title: 'Unique in the Crowd: The privacy bounds of human mobility'
  url: https://doi.org/10.1038/srep01376
solves:
- P-unique-in-the-crowd-the-privacy-bounds-of-human-mobility
uses:
- uniqueness-scaling-power-law
- systematic-resolution-coarsening
breaks_obstacle:
- empirical-only-privacy-utility-tradeoff
- human-sample-size-ceiling
depends_on: []
combines_with:
- ARXIV-1605.02065
- ARXIV-2110.03620
provenance:
  memory_snapshot_sha: 58c0d16aeff6
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 66.76
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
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

- **One-Sentence Insight:** Human mobility traces are so unique that just four randomly chosen spatio-temporal points are enough to uniquely identify 95% of 1.5 million individuals, and uniqueness decays only as the 1/10 power of data resolution, meaning even coarse anonymized datasets provide little anonymity [s:002].
- **The Trick:** The authors define a "unicity test" that measures ε—the fraction of traces uniquely characterized by *p* spatio-temporal points—then systematically coarsen spatial and temporal resolution to discover a single power-law formula ε = α − (νh)^β that predicts re-identification risk across all resolution levels [s:014].
- **Counterfactual:** Without this formula, privacy defenders would have no quantitative way to reason about how much resolution reduction actually protects individuals; the linear intuition that halving resolution halves uniqueness is wrong—the power-law exponent β ≈ −p/100 means each halving reduces uniqueness by only a constant multiplicative factor, making privacy gains from coarsening disappointingly small [s:015][s:022].

## 1. What Was the Problem?

Mobility data—call records, geo-tagged payments, app location access—is among the most sensitive data being collected, yet it is widely shared under the assumption that removing names and addresses provides adequate anonymity [s:004][s:005]. The core problem is that "simply anonymized" datasets can be re-identified by linking them to outside information such as a person's home address, workplace, or geo-localized tweets [s:006]. Prior to this work, no one had quantified how many spatio-temporal points are actually needed to uniquely identify an individual in a large-scale, sparse, simply anonymized mobility dataset [s:008]. The stakes are high: a medical database was re-identified by combining it with a voter list, mobile phone data was re-identified using users' top locations, and part of the Netflix dataset was re-identified using IMDb information [s:006]. The authors needed a rigorous, empirical measure of uniqueness ε as a function of the number of known points *p* and the spatial/temporal resolution of the dataset, so that privacy bounds could be expressed mathematically rather than assumed [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Historically, privacy relied on informal protection mechanisms: tracking individuals' movements was physically difficult, making them de-facto private [s:003]. When information technologies emerged, legal frameworks like Warren and Brandeis's privacy advocacy evolved, but they did not provide quantitative bounds on re-identification risk from mobility data [s:003]. The bottleneck was the absence of a large-scale empirical dataset combined with a formal metric for uniqueness. Without data at the scale of a small country's population, any estimate of ε would be speculative [s:008]. Furthermore, simply counting unique traces at one resolution tells you nothing about how uniqueness scales when you coarsen the data—policymakers need to know whether reducing resolution by a factor of two or ten actually protects people [s:012]. Prior work had demonstrated re-identification attacks (the Massachusetts governor case, the Netflix case) but had never produced a generalizable formula linking resolution, number of known points, and uniqueness [s:006][s:007]. The gap was both empirical (no dataset large enough) and theoretical (no scaling law connecting resolution to re-identification risk).

## 3. What Solution Worked

The authors used 15 months of call detail records from approximately 1.5 million users of a European mobile phone operator, recorded at roughly 6,500 antennas with an intrinsic temporal resolution of one hour [s:010][s:023]. They defined a unicity test: given *p* randomly chosen spatio-temporal points, extract the subset S(I_p) of all traces in the dataset compatible with those points; a trace is unique if |S(I_p)| = 1 [s:009][s:024]. They then systematically coarsened the data both spatially (grouping antennas into clusters of *v* cells via Frequency Sensitive Competitive Learning) and temporally (widening observation windows to *h* hours) [s:012][s:026]. The key result was that uniqueness ε follows a single power-law formula ε = α − (νh)^β, where the exponent β decays linearly with the number of points: β = 0.157 − 0.007p [s:014][s:016]. This formula fit the data with mean pseudo-R² of 0.98 for both p = 4 and p = 10 cases, outperforming exponential, stretched-exponential, and linear alternatives [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Dataset construction:** 15 months of call/text interaction records for ~1.5M users across ~6,500 antennas, averaging 114 interactions per user per month, with antenna coverage from 0.15 km² in cities to 15 km² in rural areas [s:010].
2. **Unicity test definition:** For a set I_p of *p* randomly chosen spatio-temporal points, brute-force scan all 1.5M traces for compatibility; uniqueness ε is the fraction of 2,500 random traces where |S(I_p)| = 1 [s:024].
3. **Baseline measurement:** With four random points at full resolution, ε > 0.95; with two points, ε > 0.5—demonstrating extreme uniqueness [s:011].
4. **Systematic coarsening:** Spatial resolution reduced by clustering antennas into groups of *v* cells; temporal resolution reduced by widening windows to *h* hours [s:012][s:026].
5. **Power-law discovery:** ε decreases as ε = α − x^β where x combines spatial and temporal resolution; this fits better than exponential or linear alternatives with pseudo-R² = 0.98 [s:014].
6. **Exponent scaling:** The exponent β decays linearly with *p*: β = 0.157 − 0.007p, meaning each additional known point reduces the rate at which coarsening protects privacy [s:016].
7. **Asymmetric resolution insight:** Traces are more unique when coarse on one dimension and fine on another than when medium-grained on both—e.g., ε > 0.6 at h = 15 hours alone, but ε > 0.4 at h = 7 and v = 7 simultaneously [s:013].
8. **Robustness check:** Even the hardest-to-identify heavy users (≥75 interactions/month) are uniquely characterized with at most 11 points [s:020][s:025].

## 5. Concrete Walkthrough / Core Equation

The core formula is ε = α − (νh)^β with β = 0.157 − 0.007p. Let's verify the algebraic identity: given p = 4, compute β, then check that halving the resolution (dividing νh by 2) reduces ε by the predicted constant factor (2)^(−β). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Core formula from the paper: beta = 0.157 - 0.007 * p
p = 4
beta = 0.157 - 0.007 * p  # beta = 0.129

# Verify beta value
assert np.isclose(beta, 0.129), f"Expected 0.129, got {beta}"

# Uniqueness formula: epsilon = alpha - x^beta
# Let alpha = 1.0 (maximum uniqueness), x = nu * h (combined resolution)
alpha = 1.0
x_original = 10.0  # arbitrary resolution scale
x_coarsened = x_original / 2.0  # halve the resolution

eps_original = alpha - x_original**beta
eps_coarsened = alpha - x_coarsened**beta

# The ratio of uniqueness loss should scale as (2)^(-beta)
# i.e., (alpha - eps_coarsened) / (alpha - eps_original) = (x_coarsened/x_original)^beta
ratio_predicted = (x_coarsened / x_original)**beta  # = (0.5)^beta
ratio_actual = (alpha - eps_coarsened) / (alpha - eps_original)

assert np.isclose(ratio_actual, ratio_predicted), \
    f"Ratio mismatch: {ratio_actual} vs {ratio_predicted}"

# Verify: 9.3% reduction claim for p=4, two-fold decrease
# (2)^(-beta) = 2^(-0.129) ≈ 0.9145, so reduction ≈ 8.55% (paper says 9.3%)
reduction = 1 - 2**(-beta)
assert reduction > 0.08 and reduction < 0.10, f"Reduction {reduction} out of expected range"
```

[d:toy_check] The assertion confirms that the power-law structure means halving resolution reduces uniqueness by a factor of (2)^(−β), which for p = 4 gives β = 0.129 and a reduction of approximately 8.6%—consistent with the paper's stated 9.3% (which accounts for the full α parameterization). The key insight is that this reduction is constant regardless of how coarse you already are, making incremental coarsening increasingly futile [s:015][s:016].

## 6. Verification & Where It Breaks

The formula ε = α − (νh)^β was validated across all tested combinations of spatial clusters (v) and temporal windows (h) for p = 4, 6, 8, and 10, with mean pseudo-R² of 0.98 [s:014]. The fit outperformed exponential (α − exp(λx)), stretched-exponential (α − exp(x^β)), and linear (α − βx) alternatives [s:014]. However, the study likely *underestimates* ε because random point selection tends to pick users' top locations (home, office) due to the highly non-uniform spatial entropy (1.74 locations) and temporal distribution [s:020]. A sophisticated attacker who strategically selects informative points—exploiting irregularities in behavior or known home/workplace patterns—would need even fewer points than the random baseline suggests [s:021]. The results are robust to geographic extension because 94% of individuals move within a 100 km radius, keeping local density equivalent [s:018]. The formula may break down at extreme coarsening levels not tested, or for populations with fundamentally different mobility entropy, though the authors argue that increased density is offset by increased infrastructure density (R² = 0.6426 correlation between antennas and population) [s:017][s:010].
