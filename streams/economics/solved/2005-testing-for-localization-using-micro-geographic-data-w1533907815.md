---
schema_version: '2.1'
id: W1533907815
kind: solved_problem
title: Testing for Localization Using Micro-Geographic Data
year: 2005
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 717bdac9fed3a5d6be41220589c7773745c6ea2b6bd9f7671980c0e1ef7cb59f
one_sentence_insight: Duranton and Overman test whether an industry's establishments cluster more tightly
  than random chance by comparing continuous-space distance distributions against a counterfactual, rather
  than merely measuring unevenness.
the_trick: Compute all pairwise Euclidean distances between establishments within an industry, build a
  kernel density estimate of those bilateral distances, and compare it against a null distribution generated
  by randomly drawing from the set of all existing manufacturing sites. This yields both local confidence
  intervals at each distance and global confidence bands across all distances, enabling formal statistical
  tests of non-random clustering without relying on arbitrary administrative boundaries.
counterfactual: Without the continuous-space distance-density approach, unevenness in location patterns
  would be conflated with true localisation—75% of US vacuum-cleaner employees work in just four plants,
  yet this need not indicate meaningful clustering. Administrative-boundary methods also fail because
  borders can cut through genuine clusters, as when the East/West Midlands boundary splits the UK textile-machinery
  cluster in half.
enabling_conditions:
- Exhaustive establishment-level geocoding with sub-100-metre positional precision (99.99% of 176,106
  UK establishments)
- A well-defined counterfactual set of all existing manufacturing sites that controls for overall agglomeration
  and zoning restrictions
- Kernel density estimation with reflection method to handle boundary bias at zero distance
- Sufficient number of establishments per industry to generate stable bilateral-distance distributions
problem_structure:
  objects: Sets of georeferenced establishments within an industry, pairwise Euclidean distances between
    them, kernel density estimates of those bilateral distances, and a counterfactual set of all manufacturing
    sites used to generate null distributions.
  unknown: Whether the observed bilateral-distance distribution of an industry deviates significantly
    from the distribution expected under random placement among all manufacturing sites, at each distance
    scale and globally.
  constraints: Space is continuous (no arbitrary administrative bins). The counterfactual must respect
    real-world agglomeration patterns and zoning restrictions. Boundary bias at zero distance must be
    corrected. Confidence statements must hold simultaneously across all distance scales for global claims.
  objective: Determine whether an industry's establishments are localised—concentrated at short distances
    beyond what randomness predicts—by testing whether the observed K-density lies outside confidence
    bands derived from the null distribution.
  regime: Finite-sample regime with large N (up to tens of thousands of establishments per industry) in
    continuous two-dimensional space, distances ranging from 0 to 180 kilometres, and significance assessed
    at the 5% level.
  invariants: The counterfactual set of all manufacturing sites is fixed across industries, ensuring comparability.
    The number of bilateral distances is always n(n−1)/2 for n establishments. The global confidence bands
    are constructed so that no less than 95% of randomly generated K-densities fall within them.
failed_attempts:
- approach: Ellison-Glaeser and similar localisation indices computed over discrete administrative units
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These indices quantify unevenness but provide no indication of statistical significance,
    making it impossible to distinguish genuine localisation from random clustering. Additionally, using
    discrete administrative boundaries introduces scale and border problems—such as the East/West Midlands
    boundary cutting the UK textile-machinery cluster in half—that worsen at finer geographic resolutions.
  span: s:006
- approach: Measures based solely on unevenness of establishment counts across regions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Unevenness in location patterns conflates true localisation with random concentration;
    for example, 75% of US vacuum-cleaner employees work in just four plants, but this extreme unevenness
    need not indicate meaningful clustering beyond what chance produces.
  span: s:005
operator_interface:
  requires:
  - Point-pattern of n >= 2 elements with precise continuous coordinates in a bounded metric space
  - A well-defined counterfactual reference set of all feasible locations (not arbitrary uniform draws)
  - A kernel bandwidth choice compatible with the spatial scale of interest
  produces:
  - Distance-band confidence intervals (local and global) for the K-density of bilateral distances
  - A scalar localisation index Gamma(d) = max(K_hat(d) - K(d), 0) with a significance verdict per distance
    band
  conflicts_with:
  - When the number of establishments n is too small for stable KDE estimation (n(n-1)/2 distances insufficient)
  - When the counterfactual reference set is not representative of feasible locations (e.g., excludes
    viable sites)
  - When causal attribution between clustering mechanisms is required (method detects clustering, not
    its cause)
operator_card:
  operator_class: invariant_radial_kernel
  abstract_form: 'Compute all pairwise distances among a set of n points, apply a radially symmetric kernel
    density estimator to the resulting distance distribution, and test its deviation from a null distribution
    generated by resampling from a reference point set, yielding scale-resolved confidence bands and a
    scalar concentration index.

    '
  before_state: 'A set of n points embedded in a continuous metric space, with no known statistical test
    to distinguish genuine concentration from random unevenness; any prior assessment relies on discrete
    binning into arbitrary partitions that introduces boundary artifacts.

    '
  obstacle: 'Discrete administrative or grid-based aggregation imposes arbitrary boundaries that can bisect
    genuine clusters and conflates unevenness with statistically significant concentration; no existing
    index provides a probabilistic significance test against a spatially informed null.

    '
  transformation: '(1) Enumerate all n(n-1)/2 pairwise Euclidean distances among the n points. (2) Apply
    a reflection-corrected radial kernel density estimator to the distance distribution, producing K_hat(d).
    (3) Generate a null distribution of K-densities by randomly sampling the same number of points from
    a reference set of all feasible locations. (4) Construct local confidence intervals at each distance
    d and global confidence bands over the full distance range. (5) Define Gamma(d) = max(K_hat(d) - K(d),
    0) as a scalar concentration index, declaring concentration when K_hat(d) exceeds the upper global
    band.

    '
  invariant_exploited: 'Rotational and translational invariance of the Euclidean distance metric: the
    bilateral-distance distribution is invariant under rigid motions of the embedding space, so the test
    statistic depends only on relative geometry, not absolute position or orientation.

    '
  cost_paid: 'O(n^2) pairwise distance computation (quadratic in the number of points); kernel bandwidth
    selection introduces a smoothing bias-variance tradeoff; the global confidence band construction requires
    a large number of Monte Carlo resamples (thousands) for stable coverage; boundary correction at d
    = 0 via the reflection method adds a small-sample bias near the origin.

    '
  preconditions:
  - Points must have precise continuous coordinates (not binned into discrete cells)
  - The reference set of feasible locations must be well-defined and representative of the domain where
    points could plausibly occur
  - The number of points n must be large enough that n(n-1)/2 distances yield a stable KDE (practically
    n >> 1)
  - The metric space must support a meaningful Euclidean (or equivalent) distance with a natural zero-distance
    boundary
  failure_modes:
  - Small n leads to unstable KDE estimates and wide confidence bands, reducing power to detect concentration
  - If the reference set excludes viable locations (e.g., zoning-restricted sites omitted), the null is
    biased and significance is overstated
  - The method detects concentration but cannot distinguish clustering driven by agglomeration economies
    from clustering driven by fixed natural endowments or historical accident
  - Kernel bandwidth misspecification can either mask genuine concentration (too wide) or create spurious
    significance (too narrow)
sources:
- id: W1533907815
  title: Testing for Localization Using Micro-Geographic Data
  url: https://doi.org/10.1111/0034-6527.00362
solves:
- P-testing-for-localization-using-micro-geographic-data
uses:
- continuous-space-kde-bilateral-distance-localisation-test
breaks_obstacle:
- administrative-aggregation-boundary-artifact
- unevenness-without-significance-testing
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 95295bfacc34
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 64.99
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Duranton and Overman (2005) develop distance-based tests of localisation that treat space as continuous, allowing researchers to assess the statistical significance of departures from randomness in industry location patterns rather than merely measuring unevenness [s:003].
- **The Trick:** Instead of aggregating establishments into arbitrary administrative units, they compute all pairwise Euclidean distances between establishments within an industry, build a kernel density estimate of bilateral distances, and compare it against a counterfactual distribution generated by randomly drawing from the set of all existing manufacturing sites [s:013].
- **Counterfactual:** Without this approach, unevenness in location patterns would be conflated with true localisation—75% of employees in the US vacuum cleaner industry work in just four plants, yet this need not indicate meaningful clustering [s:005].

## 1. What Was the Problem?
The tendency for industries to cluster has fascinated economists since at least 1890, and clusters are seen by many as key for regional development [s:004]. However, determining whether an industry is truly localised—concentrating over and above overall manufacturing activity—requires distinguishing genuine clustering from random unevenness [s:005]. Traditional measures only capture unevenness without providing statistical significance tests [s:006]. The problem worsens when using administrative boundaries: in the UK, manufacture of machinery for textile is highly localised but the border between East and West Midlands regions cuts the main cluster in half [s:006]. Any good measure must avoid these aggregation problems and provide probabilistic statements about non-randomness [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous studies offered localisation indices with no indication of statistical significance [s:006]. The Ellison-Glaeser approach and similar measures only quantify unevenness, not whether that unevenness exceeds what would occur by chance [s:005]. Using discrete administrative units creates scale and border problems that worsen at finer geographic resolutions [s:006]. The literature could not answer basic questions: how general is clustering, and how strong is it? [s:004]. Without statistical significance tests, researchers could not distinguish industries that are genuinely localised from those exhibiting random clustering patterns [s:006].

## 3. What Solution Worked
Duranton and Overman developed a continuous-space approach using kernel density estimation of bilateral distances between establishments [s:010]. They calculate Euclidean distances between every pair of establishments in an industry, generating n(n−1)/2 unique bilateral distances [s:010]. The counterfactual treats all existing manufacturing sites as the set of possible locations, controlling for overall agglomeration and UK zoning restrictions [s:013]. They construct both local confidence intervals at each distance and global confidence bands across all distances from 0 to 180 kilometres [s:014][s:015]. This allows them to test whether an industry's distance distribution deviates significantly from randomness [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Data Collection:** Use exhaustive establishment-level data from the 1996 Annual Respondent Database covering 176,106 establishments with location precision below 100 metres for 99.99% of observations [s:008].
2. **Distance Calculation:** For each industry, compute all pairwise Euclidean distances between establishments, generating n(n−1)/2 unique bilateral distances [s:010].
3. **Kernel Density Estimation:** Apply kernel smoothing to the bilateral distances, using the reflection method to handle boundary problems at zero distance [s:012].
4. **Counterfactual Construction:** Define the set of all existing manufacturing sites as possible locations, then randomly sample sites to generate null distributions of K-densities [s:013].
5. **Local Confidence Intervals:** For each distance from 0 to 180 kilometres, calculate confidence intervals by comparing the observed K-density against the null distribution [s:014].
6. **Global Confidence Bands:** Construct bands such that no less than 95% of randomly generated K-densities lie within them, enabling global statements about localisation [s:015].
7. **Localisation Index:** Define Γ(d) ≡ max(K̂(d) − K(d), 0) as an index of global localisation, detected when K-density lies above the upper confidence band [s:016].
8. **Results:** Find that 52% of four-digit industries are localised at 5% confidence level, with localisation mostly below 50 kilometres [s:003].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with two industries: Industry A has 5 establishments at positions forming a tight cluster, while Industry B has 5 establishments spread randomly across a region. We compute bilateral distances for each industry and compare against a null distribution generated from all manufacturing sites [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy example: 5 establishments in a 100x100 grid
# Industry A: clustered (all near center)
industry_a = np.array([[48, 52], [50, 48], [52, 50], [49, 51], [51, 49]])
# Industry B: dispersed (spread out)
industry_b = np.array([[10, 10], [90, 10], [10, 90], [90, 90], [50, 50]])

# Compute pairwise distances
def pairwise_distances(points):
    n = len(points)
    distances = []
    for i in range(n):
        for j in range(i+1, n):
            dist = np.sqrt(np.sum((points[i] - points[j])**2))
            distances.append(dist)
    return np.array(distances)

dist_a = pairwise_distances(industry_a)
dist_b = pairwise_distances(industry_b)

# Verify: clustered industry has smaller mean distance
assert np.mean(dist_a) < np.mean(dist_b), "Clustered industry should have smaller mean distance"
assert np.max(dist_a) < np.max(dist_b), "Clustered industry should have smaller max distance"
print(f"Industry A mean distance: {np.mean(dist_a):.2f}")
print(f"Industry B mean distance: {np.mean(dist_b):.2f}")
```

## 6. Verification & Where It Breaks
The authors validate their approach using exhaustive UK establishment data, finding that 52% of four-digit industries show localisation at 5% confidence [s:003]. The method successfully identifies that localisation mostly occurs at small scales below 50 kilometres, with a highly skewed distribution of localisation intensity [s:003][s:020]. Cutlery (SIC2861) remains among the most localised industries, while food-related industries with high transport costs show dispersion [s:020]. However, the analysis does not directly address specialisation of particular local economies, focusing instead on patterns relative to general manufacturing [s:017]. The approach also cannot distinguish between clustering driven by external economies versus fixed natural endowments [s:017]. When censoring for the smallest establishments, only 43% of industries show global localisation compared to 52% in baseline simulations [s:023].
